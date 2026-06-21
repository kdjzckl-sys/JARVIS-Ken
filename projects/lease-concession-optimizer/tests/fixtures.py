"""
Synthetic test fixtures — no real property addresses, company names, or API keys.
All data is made up for testing purposes only.
"""
from models import (
    AnalysisResult,
    ConcessionPackage,
    MarketComps,
    PropertyData,
    TenantProfile,
)

# ─────────────────────────── Property fixtures ─────────────────────────────

PROPERTY_CLASS_A = PropertyData(
    address="100 Test Avenue, New York, NY 10001",
    asset_class="Class A",
    rentable_sf=300_000,
    floors=30,
    year_built=1990,
    year_renovated=2020,
    asking_rent_psf=55.0,
    property_vacancy_pct=25.0,
    submarket_vacancy_pct=23.6,
    amenities=["Fitness center", "Conference center"],
)

PROPERTY_CLASS_B = PropertyData(
    address="50 Office Boulevard, Chicago, IL 60601",
    asset_class="Class B",
    rentable_sf=120_000,
    floors=12,
    year_built=1975,
    year_renovated=2010,
    asking_rent_psf=28.0,
    property_vacancy_pct=40.0,
    submarket_vacancy_pct=35.0,
    amenities=["Parking"],
)

PROPERTY_NO_RENOVATION = PropertyData(
    address="75 Legacy Lane, Houston, TX 77001",
    asset_class="Class C",
    rentable_sf=50_000,
    floors=6,
    year_built=1968,
    year_renovated=None,
    asking_rent_psf=18.0,
    property_vacancy_pct=55.0,
    submarket_vacancy_pct=32.0,
    amenities=[],
)

# ─────────────────────────── Tenant fixtures ───────────────────────────────

TENANT_INVESTMENT_GRADE = TenantProfile(
    company_name="TestCorp IG",
    industry="Financial Services",
    tenant_size_sf=25_000,
    lease_term_years=7.0,
    credit_quality="Investment Grade",
    move_in_timeline="3-6 months",
    competing_spaces=3,
    headquarters_relocation=False,
    expansion_contraction="Flat",
)

TENANT_STARTUP = TenantProfile(
    company_name="StartupCo",
    industry="Technology",
    tenant_size_sf=5_000,
    lease_term_years=3.0,
    credit_quality="Startup/Unrated",
    move_in_timeline="Immediate (<3 months)",
    competing_spaces=8,
    headquarters_relocation=True,
    expansion_contraction="Expansion",
)

TENANT_LARGE_IG = TenantProfile(
    company_name="MegaCorp",
    industry="Insurance",
    tenant_size_sf=100_000,
    lease_term_years=15.0,
    credit_quality="Investment Grade",
    move_in_timeline="6-12 months",
    competing_spaces=1,
    headquarters_relocation=True,
    expansion_contraction="Flat",
)

# ─────────────────────────── Market fixtures ───────────────────────────────

MARKET_SOFT = MarketComps(
    avg_free_rent_months=12.0,
    avg_ti_allowance_psf=80.0,
    avg_broker_commission_pct=3.5,
    avg_net_effective_rent_psf=32.0,
    market_trend="Deteriorating",
    recent_large_deals=2,
)

MARKET_TIGHT = MarketComps(
    avg_free_rent_months=6.0,
    avg_ti_allowance_psf=50.0,
    avg_broker_commission_pct=3.0,
    avg_net_effective_rent_psf=45.0,
    market_trend="Improving",
    recent_large_deals=12,
)

MARKET_STABLE = MarketComps(
    avg_free_rent_months=9.0,
    avg_ti_allowance_psf=65.0,
    avg_broker_commission_pct=3.25,
    avg_net_effective_rent_psf=38.0,
    market_trend="Stable",
    recent_large_deals=5,
)

# ─────────────────────────── Mock API response data ────────────────────────

MOCK_PKG_DATA = {
    "free_rent_months": 12.0,
    "ti_allowance_psf": 80.0,
    "broker_commission_pct": 3.5,
    "net_effective_rent_psf": 32.5,
    "total_landlord_cost_psf": 113.5,
    "deal_probability_pct": 72.0,
    "rationale": "Balanced package at market comps; recommended opening offer.",
}

MOCK_CONSERVATIVE_DATA = {
    "free_rent_months": 8.0,
    "ti_allowance_psf": 60.0,
    "broker_commission_pct": 3.0,
    "net_effective_rent_psf": 35.5,
    "total_landlord_cost_psf": 89.0,
    "deal_probability_pct": 50.0,
    "rationale": "Below-market concessions; protects headline rent.",
}

MOCK_AGGRESSIVE_DATA = {
    "free_rent_months": 18.0,
    "ti_allowance_psf": 100.0,
    "broker_commission_pct": 4.0,
    "net_effective_rent_psf": 27.0,
    "total_landlord_cost_psf": 140.0,
    "deal_probability_pct": 88.0,
    "rationale": "Above-market concessions; maximizes deal velocity.",
}

MOCK_TOOL_INPUT = {
    "recommended": MOCK_PKG_DATA,
    "conservative": MOCK_CONSERVATIVE_DATA,
    "aggressive": MOCK_AGGRESSIVE_DATA,
    "market_context": "Submarket vacancy at 23.6% gives tenants moderate leverage.",
    "negotiation_strategy": "Lead with TI allowance; protect headline rent; anchor free rent at 12 months.",
    "risk_flags": ["3 competing spaces signals moderate walkaway risk"],
    "confidence": "High",
    "key_leverage_points": ["Class A amenities", "2020 renovation", "Strong transit access"],
}

# Pre-built result for convenience
MOCK_RESULT = AnalysisResult(
    recommended=ConcessionPackage(**MOCK_PKG_DATA),
    conservative=ConcessionPackage(**MOCK_CONSERVATIVE_DATA),
    aggressive=ConcessionPackage(**MOCK_AGGRESSIVE_DATA),
    market_context=MOCK_TOOL_INPUT["market_context"],
    negotiation_strategy=MOCK_TOOL_INPUT["negotiation_strategy"],
    risk_flags=MOCK_TOOL_INPUT["risk_flags"],
    confidence="High",
    key_leverage_points=MOCK_TOOL_INPUT["key_leverage_points"],
)
