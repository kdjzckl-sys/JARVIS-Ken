"""
Lease Concession Optimizer — Claude analysis engine.

Security controls:
  - ANTHROPIC_API_KEY loaded from environment only; never hardcoded, never logged.
  - User data sandboxed as JSON inside <DATA> tags in the user message (see prompts.py).
  - Structured output enforced via tool_choice={"type": "any"}: model MUST call the tool;
    free-form text output (which could bypass schema validation) is not possible.
  - Output validated through Pydantic models before being returned to the caller.
  - No eval, no exec, no dynamic code paths on user-supplied strings.
  - No cross-session state: this module is stateless; all context is passed per-call.
"""
from __future__ import annotations

import os
from typing import Any

import anthropic
from pydantic import ValidationError

from models import AnalysisResult, ConcessionPackage, MarketComps, PropertyData, TenantProfile
from prompts import SYSTEM_PROMPT, build_user_message

# ─────────────────────────── Tool schema ───────────────────────────────────

_PKG_SCHEMA: dict[str, Any] = {
    "type": "object",
    "properties": {
        "free_rent_months":       {"type": "number", "minimum": 0},
        "ti_allowance_psf":       {"type": "number", "minimum": 0},
        "broker_commission_pct":  {"type": "number", "minimum": 0, "maximum": 10},
        "net_effective_rent_psf": {"type": "number", "minimum": 0},
        "total_landlord_cost_psf":{"type": "number", "minimum": 0},
        "deal_probability_pct":   {"type": "number", "minimum": 0, "maximum": 100},
        "rationale":              {"type": "string"},
    },
    "required": [
        "free_rent_months", "ti_allowance_psf", "broker_commission_pct",
        "net_effective_rent_psf", "total_landlord_cost_psf",
        "deal_probability_pct", "rationale",
    ],
}

OUTPUT_TOOL: dict[str, Any] = {
    "name": "output_analysis",
    "description": (
        "Output the complete lease concession analysis. "
        "Call exactly once with all fields populated."
    ),
    "input_schema": {
        "type": "object",
        "properties": {
            "recommended":  {**_PKG_SCHEMA, "description": "Balanced recommended package — the opening offer"},
            "conservative": {**_PKG_SCHEMA, "description": "Conservative package — fewer concessions, lower deal probability"},
            "aggressive":   {**_PKG_SCHEMA, "description": "Aggressive package — maximize deal velocity at higher landlord cost"},
            "market_context": {
                "type": "string",
                "description": "2-3 sentences contextualizing the market and benchmarking the recommendation vs comps",
            },
            "negotiation_strategy": {
                "type": "string",
                "description": "Specific tactical negotiation guidance for this tenant situation",
            },
            "risk_flags": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Risk factors that could affect deal execution",
            },
            "confidence": {
                "type": "string",
                "enum": ["High", "Medium", "Low"],
                "description": "Confidence level given available data quality and market conditions",
            },
            "key_leverage_points": {
                "type": "array",
                "items": {"type": "string"},
                "description": "Genuine value levers the landlord can use in negotiation",
            },
        },
        "required": [
            "recommended", "conservative", "aggressive",
            "market_context", "negotiation_strategy",
            "risk_flags", "confidence", "key_leverage_points",
        ],
    },
}

# ─────────────────────────── Client factory ────────────────────────────────

def _get_client() -> anthropic.Anthropic:
    """
    Build an Anthropic client from the environment.

    Raises EnvironmentError (not KeyError or AttributeError) so callers can
    produce a clean user-facing message without leaking implementation details.
    """
    api_key = os.environ.get("ANTHROPIC_API_KEY")
    if not api_key:
        raise EnvironmentError(
            "ANTHROPIC_API_KEY is not set. "
            "Add it to .streamlit/secrets.toml (local) or the platform's "
            "secret manager (deployed). Never put it in requirements.txt or app.py."
        )
    return anthropic.Anthropic(api_key=api_key)


# ─────────────────────────── Main entry point ──────────────────────────────

def analyze_concession(
    property_data: PropertyData,
    tenant: TenantProfile,
    market: MarketComps,
    model: str = "claude-3-5-sonnet-20241022",
) -> AnalysisResult:
    """
    Run a lease concession analysis via Claude and return a structured result.

    The model is forced to use the `output_analysis` tool (tool_choice="any"),
    guaranteeing structured output. The raw tool input is then validated through
    Pydantic before being returned — so callers get a typed object, not a dict.

    Args:
        property_data: Validated property information.
        tenant:        Validated tenant profile.
        market:        Validated market comps.
        model:         Claude model ID. Pin this in production.

    Returns:
        AnalysisResult with three scenario packages + negotiation guidance.

    Raises:
        EnvironmentError:    ANTHROPIC_API_KEY not set.
        ValueError:          Model did not call the output tool (unexpected).
        ValidationError:     Model returned structurally valid JSON but field
                             values failed Pydantic validation.
        anthropic.APIError:  Network or API-layer failure.
    """
    client = _get_client()

    user_message = build_user_message(
        property_data=property_data.model_dump(),
        tenant_profile=tenant.model_dump(),
        market_comps=market.model_dump(),
    )

    response = client.messages.create(
        model=model,
        max_tokens=4096,
        system=SYSTEM_PROMPT,
        tools=[OUTPUT_TOOL],
        tool_choice={"type": "any"},  # forces tool call; no free-form text escape
        messages=[{"role": "user", "content": user_message}],
    )

    # Extract the tool-use block
    tool_use_blocks = [b for b in response.content if b.type == "tool_use"]
    if not tool_use_blocks:
        raise ValueError(
            f"Model did not call the output_analysis tool. "
            f"Stop reason: {response.stop_reason!r}. "
            f"Raw content blocks: {response.content!r}."
        )

    raw: dict[str, Any] = tool_use_blocks[0].input

    # Validate through Pydantic — raises ValidationError on schema mismatch
    return AnalysisResult(
        recommended=ConcessionPackage(**raw["recommended"]),
        conservative=ConcessionPackage(**raw["conservative"]),
        aggressive=ConcessionPackage(**raw["aggressive"]),
        market_context=raw["market_context"],
        negotiation_strategy=raw["negotiation_strategy"],
        risk_flags=raw.get("risk_flags", []),
        confidence=raw["confidence"],
        key_leverage_points=raw.get("key_leverage_points", []),
    )
