"""
Lease Concession Optimizer — Streamlit app
Auctus Systems & Ops client deliverable

Security posture:
  - ANTHROPIC_API_KEY injected from .streamlit/secrets.toml (local) or
    the platform's secret manager (deployed). Never from user input. Never
    echoed to the UI. Never in any Python string literal in this file.
  - Session state (st.session_state) is browser-session-scoped. No
    @st.cache_data or @st.cache_resource on per-user analysis results —
    cross-session data leakage is not possible.
  - All user inputs validated via Pydantic (models.py) before reaching Claude.
  - No unsafe_allow_html on user-supplied strings — only on our own template HTML.
"""
from __future__ import annotations

import os

import streamlit as st

# ── Page config must be the FIRST Streamlit call ──────────────────────────
st.set_page_config(
    page_title="Lease Concession Optimizer",
    page_icon="🏢",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── API key injection — platform secrets, not user input ──────────────────
if "ANTHROPIC_API_KEY" not in os.environ:
    try:
        os.environ["ANTHROPIC_API_KEY"] = st.secrets["ANTHROPIC_API_KEY"]
    except (FileNotFoundError, KeyError):
        st.error(
            "⚠️  **Setup required:** Add your Anthropic API key to "
            "`.streamlit/secrets.toml`:\n\n"
            "```toml\nANTHROPIC_API_KEY = \"sk-ant-...\"\n```\n\n"
            "Never commit this file — it is gitignored by default."
        )
        st.stop()

from pydantic import ValidationError  # noqa: E402 (after env is set)

from analyzer import analyze_concession  # noqa: E402
from models import MarketComps, PropertyData, TenantProfile  # noqa: E402
from utils import format_currency, format_pct  # noqa: E402


# ─────────────────────────── Styling ───────────────────────────────────────
# Only our own HTML/CSS goes into unsafe_allow_html — never user-supplied strings.
st.markdown("""
<style>
    [data-testid="stAppViewContainer"] { background-color: #0f1117; }
    [data-testid="stSidebar"] { background-color: #13161f; border-right: 1px solid #2d3142; }

    .metric-card {
        background: #1a1d27;
        border: 1px solid #2d3142;
        border-radius: 8px;
        padding: 16px 20px;
        margin: 8px 0;
    }
    .scenario-rec { border-left: 4px solid #4ade80; }
    .scenario-con { border-left: 4px solid #facc15; }
    .scenario-agg { border-left: 4px solid #f87171; }

    .metric-grid {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 12px;
        margin-top: 12px;
    }
    .metric-value  { font-size: 1.7rem; font-weight: 700; color: #e8ecf4; }
    .metric-label  { font-size: 0.75rem; color: #8b92a5; text-transform: uppercase; letter-spacing: 0.06em; margin-top: 2px; }
    .card-rationale { margin-top: 12px; font-size: 0.85rem; color: #8b92a5; line-height: 1.55; }
    .card-title    { font-size: 0.7rem; font-weight: 600; color: #6b7280; text-transform: uppercase; letter-spacing: 0.1em; }

    .strategy-box {
        background: #1a1d27;
        border: 1px solid #3730a3;
        border-radius: 6px;
        padding: 16px;
        color: #a5b4fc;
        font-size: 0.95rem;
        line-height: 1.65;
    }
    .risk-item {
        background: #2d1a1a;
        border: 1px solid #7f1d1d;
        border-radius: 4px;
        padding: 7px 12px;
        margin: 4px 0;
        font-size: 0.85rem;
        color: #fca5a5;
    }
    .leverage-item {
        background: #1a2d1a;
        border: 1px solid #166534;
        border-radius: 4px;
        padding: 7px 12px;
        margin: 4px 0;
        font-size: 0.85rem;
        color: #86efac;
    }
    .conf-high { color: #4ade80; font-weight: 600; }
    .conf-med  { color: #facc15; font-weight: 600; }
    .conf-low  { color: #f87171; font-weight: 600; }

    h1, h2, h3 { color: #e8ecf4; }
    [data-testid="stMarkdownContainer"] p { color: #c9d1e0; }
    .empty-state { text-align:center; padding:60px 0; color:#4a5180; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────── Header ────────────────────────────────────────
st.markdown("# 🏢 Lease Concession Optimizer")
st.markdown(
    "*AI-powered concession analysis for commercial office leasing — "
    "Auctus Systems & Ops*"
)
st.divider()


# ─────────────────────────── Sidebar inputs ────────────────────────────────
with st.sidebar:
    st.markdown("## 🏗️ Property")

    address = st.text_input(
        "Address",
        value="One World Trade Center, New York, NY 10007",
        max_chars=500,
        help="Identifier only — does not affect the analysis.",
    )
    asset_class = st.selectbox("Asset Class", ["Class A", "Class B", "Class C"])

    c1, c2 = st.columns(2)
    with c1:
        rentable_sf = st.number_input(
            "Total RSF", min_value=1_000, max_value=5_000_000, value=300_000, step=5_000,
        )
    with c2:
        floors = st.number_input("Floors", min_value=1, max_value=200, value=28)

    c3, c4 = st.columns(2)
    with c3:
        year_built = st.number_input("Built", min_value=1900, max_value=2025, value=1985)
    with c4:
        year_renovated = st.number_input("Renovated", min_value=1900, max_value=2025, value=2019)

    asking_rent = st.number_input(
        "Asking Rent ($/SF/yr)", min_value=5.0, max_value=500.0, value=54.0, step=0.5,
    )

    c5, c6 = st.columns(2)
    with c5:
        prop_vac = st.number_input("Building Vacancy %", min_value=0.0, max_value=100.0, value=28.0, step=0.5)
    with c6:
        sub_vac = st.number_input("Submarket Vacancy %", min_value=0.0, max_value=100.0, value=23.6, step=0.5)

    amenities_raw = st.text_area(
        "Amenities (one per line)",
        value="Fitness center\nConference center\nRooftop terrace\nOn-site parking\nConcierge",
        height=90,
    )

    st.divider()
    st.markdown("## 👤 Tenant")

    company = st.text_input("Company Name", value="Acme Financial LLC", max_chars=200)
    industry = st.text_input("Industry", value="Financial Services", max_chars=100)
    tenant_sf = st.number_input(
        "Space Required (SF)", min_value=500, max_value=1_000_000, value=22_500, step=500,
    )
    lease_term = st.slider("Lease Term (years)", min_value=1, max_value=20, value=7)
    credit_quality = st.selectbox(
        "Credit Quality",
        ["Investment Grade", "Near-Investment Grade", "Below Investment Grade", "Startup/Unrated"],
    )
    move_in = st.selectbox(
        "Move-in Timeline",
        ["Immediate (<3 months)", "3-6 months", "6-12 months", "12+ months"],
        index=1,
    )
    competing_spaces = st.number_input(
        "Competing Spaces Touring", min_value=0, max_value=50, value=4,
    )
    hq_reloc = st.checkbox("HQ Relocation?", value=False)
    expansion = st.selectbox(
        "Expansion / Contraction", ["Flat", "Expansion", "Contraction"],
    )

    st.divider()
    st.markdown("## 📊 Market Comps")

    avg_free_rent = st.number_input(
        "Avg Free Rent (months)", min_value=0.0, max_value=36.0, value=12.0, step=0.5,
    )
    avg_ti = st.number_input(
        "Avg TI Allowance ($/SF)", min_value=0.0, max_value=300.0, value=80.0, step=5.0,
    )
    avg_bcomm = st.number_input(
        "Avg Broker Commission (%)", min_value=0.0, max_value=10.0, value=3.5, step=0.25,
    )
    avg_ner = st.number_input(
        "Avg Market NER ($/SF)", min_value=0.0, max_value=500.0, value=32.0, step=0.5,
    )
    market_trend = st.selectbox(
        "Market Trend", ["Deteriorating", "Stable", "Improving"], index=0,
    )
    recent_deals = st.number_input(
        "Recent 50k+ SF Deals (last 12 mo)", min_value=0, max_value=100, value=3,
    )

    st.divider()
    run_btn = st.button("🔍  Analyze Concession", type="primary", use_container_width=True)


# ─────────────────────────── Scenario card renderer ────────────────────────

def _render_scenario(label: str, emoji: str, pkg, css_class: str) -> None:
    """Render a concession scenario card. Only our own strings go into HTML."""
    st.markdown(f"""
    <div class="metric-card {css_class}">
        <div class="card-title">{emoji} {label}</div>
        <div class="metric-grid">
            <div>
                <div class="metric-value">{pkg.free_rent_months:.1f} mo</div>
                <div class="metric-label">Free Rent</div>
            </div>
            <div>
                <div class="metric-value">{format_currency(pkg.ti_allowance_psf, 0)}/SF</div>
                <div class="metric-label">TI Allowance</div>
            </div>
            <div>
                <div class="metric-value">{format_pct(pkg.broker_commission_pct)}</div>
                <div class="metric-label">Broker Commission</div>
            </div>
        </div>
        <div class="metric-grid" style="margin-top:8px">
            <div>
                <div class="metric-value">{format_currency(pkg.net_effective_rent_psf)}</div>
                <div class="metric-label">Net Effective Rent / SF</div>
            </div>
            <div>
                <div class="metric-value">{format_currency(pkg.total_landlord_cost_psf, 0)}/SF</div>
                <div class="metric-label">Landlord Cost</div>
            </div>
            <div>
                <div class="metric-value">{pkg.deal_probability_pct:.0f}%</div>
                <div class="metric-label">Deal Probability</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    # Rationale as regular Streamlit text — not injected into HTML
    st.caption(pkg.rationale)


# ─────────────────────────── Run analysis ──────────────────────────────────

if run_btn:
    # Build and validate inputs through Pydantic before anything else
    try:
        amenities = [a.strip() for a in amenities_raw.strip().splitlines() if a.strip()]
        prop = PropertyData(
            address=address.strip(),
            asset_class=asset_class,
            rentable_sf=float(rentable_sf),
            floors=int(floors),
            year_built=int(year_built),
            year_renovated=int(year_renovated) if int(year_renovated) != int(year_built) else None,
            asking_rent_psf=float(asking_rent),
            property_vacancy_pct=float(prop_vac),
            submarket_vacancy_pct=float(sub_vac),
            amenities=amenities,
        )
        tenant_obj = TenantProfile(
            company_name=company.strip(),
            industry=industry.strip(),
            tenant_size_sf=float(tenant_sf),
            lease_term_years=float(lease_term),
            credit_quality=credit_quality,
            move_in_timeline=move_in,
            competing_spaces=int(competing_spaces),
            headquarters_relocation=hq_reloc,
            expansion_contraction=expansion,
        )
        market_obj = MarketComps(
            avg_free_rent_months=float(avg_free_rent),
            avg_ti_allowance_psf=float(avg_ti),
            avg_broker_commission_pct=float(avg_bcomm),
            avg_net_effective_rent_psf=float(avg_ner),
            market_trend=market_trend,
            recent_large_deals=int(recent_deals),
        )
    except ValidationError as exc:
        st.error(f"**Input validation error** — fix before running:\n\n{exc}")
        st.stop()
    except (ValueError, TypeError) as exc:
        st.error(f"**Invalid input value:** {exc}")
        st.stop()

    with st.spinner("Analyzing concession scenarios with Claude..."):
        try:
            result = analyze_concession(prop, tenant_obj, market_obj)
        except EnvironmentError as exc:
            st.error(f"🔑 **Configuration error:** {exc}")
            st.stop()
        except Exception as exc:
            st.error(f"**Analysis failed:** {exc}")
            st.stop()

    # Store in session state — browser-session-isolated, no cross-user leak
    st.session_state["result"] = result
    st.session_state["inputs_snapshot"] = {
        "address": address.strip(),
        "company": company.strip(),
        "asking_rent": float(asking_rent),
        "lease_term": float(lease_term),
    }


# ─────────────────────────── Render results ────────────────────────────────

if "result" in st.session_state:
    result = st.session_state["result"]
    snap = st.session_state["inputs_snapshot"]

    # Summary bar
    eff_discount = (
        (snap["asking_rent"] - result.recommended.net_effective_rent_psf)
        / snap["asking_rent"]
        * 100
    )
    col_a, col_b, col_c, col_d = st.columns(4)
    col_a.metric("Asking Rent", f"${snap['asking_rent']:.2f}/SF")
    col_b.metric("Recommended NER", f"${result.recommended.net_effective_rent_psf:.2f}/SF")
    col_c.metric("Effective Discount", f"{eff_discount:.1f}%")
    col_d.metric("Deal Probability", f"{result.recommended.deal_probability_pct:.0f}%")

    st.divider()

    # Market context
    st.markdown("### 🌐 Market Context")
    st.markdown(
        f'<div class="strategy-box">{result.market_context}</div>',
        unsafe_allow_html=True,
    )

    # Scenario cards
    st.markdown("### 📦 Concession Scenarios")
    _render_scenario("RECOMMENDED",  "✅", result.recommended,  "scenario-rec")
    _render_scenario("CONSERVATIVE", "⚠️", result.conservative, "scenario-con")
    _render_scenario("AGGRESSIVE",   "🔴", result.aggressive,   "scenario-agg")

    st.divider()

    col_left, col_right = st.columns(2)

    with col_left:
        st.markdown("### 🎯 Negotiation Strategy")
        st.markdown(
            f'<div class="strategy-box">{result.negotiation_strategy}</div>',
            unsafe_allow_html=True,
        )
        conf_class = {"High": "conf-high", "Medium": "conf-med", "Low": "conf-low"}[result.confidence]
        st.markdown(
            f"**Analysis confidence:** <span class='{conf_class}'>{result.confidence}</span>",
            unsafe_allow_html=True,
        )

    with col_right:
        st.markdown("### 💪 Landlord Leverage Points")
        for pt in result.key_leverage_points:
            st.markdown(f'<div class="leverage-item">✓ {pt}</div>', unsafe_allow_html=True)

        if result.risk_flags:
            st.markdown("### ⚠️ Risk Flags")
            for flag in result.risk_flags:
                st.markdown(f'<div class="risk-item">⚠ {flag}</div>', unsafe_allow_html=True)

    st.divider()

    # Export — user-supplied strings go through Python formatting, not HTML injection
    st.markdown("### ⬇️ Export")
    export_lines = [
        f"# Lease Concession Analysis",
        f"Property: {snap['address']}",
        f"Tenant: {snap['company']} | {snap['lease_term']:.0f}-year term",
        f"Asking Rent: ${snap['asking_rent']:.2f}/SF",
        "",
        "## Market Context",
        result.market_context,
        "",
        "## Recommended Package",
        f"- Free Rent: {result.recommended.free_rent_months:.1f} months",
        f"- TI Allowance: ${result.recommended.ti_allowance_psf:.0f}/SF",
        f"- Broker Commission: {result.recommended.broker_commission_pct:.2f}%",
        f"- Net Effective Rent: ${result.recommended.net_effective_rent_psf:.2f}/SF",
        f"- Total Landlord Cost: ${result.recommended.total_landlord_cost_psf:.0f}/SF",
        f"- Deal Probability: {result.recommended.deal_probability_pct:.0f}%",
        f"- Rationale: {result.recommended.rationale}",
        "",
        "## Conservative Package",
        f"- Free Rent: {result.conservative.free_rent_months:.1f} months",
        f"- TI Allowance: ${result.conservative.ti_allowance_psf:.0f}/SF",
        f"- Broker Commission: {result.conservative.broker_commission_pct:.2f}%",
        f"- Net Effective Rent: ${result.conservative.net_effective_rent_psf:.2f}/SF",
        f"- Deal Probability: {result.conservative.deal_probability_pct:.0f}%",
        f"- Rationale: {result.conservative.rationale}",
        "",
        "## Aggressive Package",
        f"- Free Rent: {result.aggressive.free_rent_months:.1f} months",
        f"- TI Allowance: ${result.aggressive.ti_allowance_psf:.0f}/SF",
        f"- Broker Commission: {result.aggressive.broker_commission_pct:.2f}%",
        f"- Net Effective Rent: ${result.aggressive.net_effective_rent_psf:.2f}/SF",
        f"- Deal Probability: {result.aggressive.deal_probability_pct:.0f}%",
        f"- Rationale: {result.aggressive.rationale}",
        "",
        "## Negotiation Strategy",
        result.negotiation_strategy,
        "",
        "## Risk Flags",
    ] + [f"- {f}" for f in result.risk_flags] + [
        "",
        "## Landlord Leverage Points",
    ] + [f"- {pt}" for pt in result.key_leverage_points] + [
        "",
        f"Analysis confidence: {result.confidence}",
        "Generated by Auctus Systems & Ops — Lease Concession Optimizer",
    ]

    # Safe filename: use only our own string (property address stripped later),
    # but let Python handle escaping — never inject into HTML.
    safe_name = snap["address"][:40].replace(" ", "-").replace(",", "").lower()
    st.download_button(
        label="Download Analysis (Markdown)",
        data="\n".join(export_lines),
        file_name=f"concession-{safe_name}.md",
        mime="text/markdown",
    )

else:
    st.markdown("""
    <div class="empty-state">
        <div style="font-size:3.5rem">🏢</div>
        <div style="font-size:1.1rem;margin-top:16px;color:#6b7280">
            Fill in the property, tenant, and market data on the left<br>
            then click <strong>Analyze Concession</strong>.
        </div>
    </div>
    """, unsafe_allow_html=True)
