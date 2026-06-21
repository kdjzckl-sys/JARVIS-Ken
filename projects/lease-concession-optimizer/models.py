"""
Pydantic models for the Lease Concession Optimizer.

All user-supplied fields are validated at the boundary before reaching Claude.
This is the first injection-defense layer: if it doesn't parse, it never gets
turned into a prompt.
"""
from __future__ import annotations

from typing import List, Literal, Optional

from pydantic import BaseModel, Field, field_validator, model_validator


# ─────────────────────────── Input models ──────────────────────────────────

class PropertyData(BaseModel):
    address: str = Field(..., min_length=1, max_length=500)
    asset_class: Literal["Class A", "Class B", "Class C"]
    rentable_sf: float = Field(..., gt=0, le=10_000_000, description="Total rentable SF")
    floors: int = Field(..., ge=1, le=200)
    year_built: int = Field(..., ge=1800, le=2030)
    year_renovated: Optional[int] = Field(None, ge=1800, le=2030)
    asking_rent_psf: float = Field(..., gt=0, le=1_000, description="Annual $/SF")
    property_vacancy_pct: float = Field(..., ge=0, le=100, description="% of building vacant")
    submarket_vacancy_pct: float = Field(..., ge=0, le=100, description="% vacancy in submarket")
    amenities: List[str] = Field(default_factory=list)

    @field_validator("amenities")
    @classmethod
    def strip_amenities(cls, v: List[str]) -> List[str]:
        return [a.strip() for a in v if a.strip()]

    @model_validator(mode="after")
    def renovated_not_before_built(self) -> "PropertyData":
        if self.year_renovated is not None and self.year_renovated < self.year_built:
            raise ValueError("year_renovated must be >= year_built")
        return self


class TenantProfile(BaseModel):
    company_name: str = Field(..., min_length=1, max_length=200)
    industry: str = Field(..., min_length=1, max_length=100)
    tenant_size_sf: float = Field(..., gt=0, le=10_000_000, description="SF required by tenant")
    lease_term_years: float = Field(..., gt=0, le=30, description="Proposed lease term in years")
    credit_quality: Literal[
        "Investment Grade",
        "Near-Investment Grade",
        "Below Investment Grade",
        "Startup/Unrated",
    ]
    move_in_timeline: Literal[
        "Immediate (<3 months)",
        "3-6 months",
        "6-12 months",
        "12+ months",
    ]
    competing_spaces: int = Field(..., ge=0, le=100, description="Other spaces tenant is actively touring")
    headquarters_relocation: bool = Field(False, description="Is this a HQ relocation?")
    expansion_contraction: Literal["Expansion", "Contraction", "Flat"] = "Flat"


class MarketComps(BaseModel):
    avg_free_rent_months: float = Field(..., ge=0, le=60, description="Average free rent in submarket")
    avg_ti_allowance_psf: float = Field(..., ge=0, le=500, description="Average TI allowance in submarket")
    avg_broker_commission_pct: float = Field(..., ge=0, le=10, description="Typical broker commission %")
    avg_net_effective_rent_psf: float = Field(..., ge=0, le=500, description="Avg NER in submarket")
    market_trend: Literal["Improving", "Stable", "Deteriorating"]
    recent_large_deals: int = Field(
        0, ge=0, description="Number of 50k+ SF deals in submarket in last 12 months"
    )


# ─────────────────────────── Output models ─────────────────────────────────

class ConcessionPackage(BaseModel):
    free_rent_months: float = Field(..., ge=0)
    ti_allowance_psf: float = Field(..., ge=0)
    broker_commission_pct: float = Field(..., ge=0)
    net_effective_rent_psf: float = Field(..., ge=0)
    total_landlord_cost_psf: float = Field(..., ge=0)
    deal_probability_pct: float = Field(..., ge=0, le=100)
    rationale: str


class AnalysisResult(BaseModel):
    recommended: ConcessionPackage
    conservative: ConcessionPackage
    aggressive: ConcessionPackage
    market_context: str = Field(..., description="2-3 sentence market read")
    negotiation_strategy: str = Field(..., description="Tactical guidance for this specific tenant")
    risk_flags: List[str] = Field(default_factory=list)
    confidence: Literal["High", "Medium", "Low"]
    key_leverage_points: List[str] = Field(default_factory=list)
