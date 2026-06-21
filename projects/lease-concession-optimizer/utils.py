"""
Financial utility functions for the Lease Concession Optimizer.

All functions are pure (no side effects, no I/O) so they're trivially testable.
Net Effective Rent (NER) is the primary optimization target for the landlord —
it's the real economic yield after accounting for all concession costs.
"""
from __future__ import annotations


def net_effective_rent(
    asking_rent: float,
    free_rent_months: float,
    ti_allowance_psf: float,
    lease_term_years: float,
    broker_commission_pct: float,
) -> float:
    """
    Net Effective Rent per SF per year.

    Formula:
        Step 1 — Effective rent (after free period):
            = Asking Rent × (Lease Term months − Free Rent Months) / Lease Term months

        Step 2 — TI cost amortized over term:
            = TI Allowance PSF / Lease Term Years

        Step 3 — Broker commission amortized over term:
            = (Asking Rent × Lease Term Years × Commission %) / Lease Term Years

        NER = Step 1 − Step 2 − Step 3

    Args:
        asking_rent: Gross face rent in $/SF/year.
        free_rent_months: Months of rent abatement granted to tenant.
        ti_allowance_psf: Tenant improvement allowance in $/SF (landlord-funded).
        lease_term_years: Lease duration in years.
        broker_commission_pct: Broker commission as a percentage of total gross rent.

    Returns:
        Net effective rent in $/SF/year. May be negative for extreme concession packages.
    """
    if lease_term_years <= 0:
        return 0.0

    lease_months = lease_term_years * 12.0

    # Step 1: rent revenue after free period
    paying_months = max(0.0, lease_months - free_rent_months)
    effective_rent = asking_rent * (paying_months / lease_months)

    # Step 2: TI amortized
    ti_amortized = ti_allowance_psf / lease_term_years

    # Step 3: broker commission amortized
    gross_lease_value_psf = asking_rent * lease_term_years
    broker_cost_psf_yr = (gross_lease_value_psf * broker_commission_pct / 100.0) / lease_term_years

    return effective_rent - ti_amortized - broker_cost_psf_yr


def total_landlord_cost_psf(
    ti_allowance_psf: float,
    broker_commission_pct: float,
    asking_rent: float,
    lease_term_years: float,
) -> float:
    """
    Total out-of-pocket cost to the landlord per SF.

    = TI Allowance + Broker Commission (absolute $/SF)

    This is the cash the landlord writes checks for, not amortized — useful
    for cash-flow and balance-sheet thinking.

    Returns:
        Total landlord cost in $/SF (lump-sum equivalent).
    """
    gross_value_psf = asking_rent * lease_term_years
    broker_cost = gross_value_psf * broker_commission_pct / 100.0
    return ti_allowance_psf + broker_cost


def format_currency(value: float, decimals: int = 2) -> str:
    """Format a float as a currency string, e.g. 1234.5 → '$1,234.50'."""
    return f"${value:,.{decimals}f}"


def format_pct(value: float, decimals: int = 1) -> str:
    """Format a float as a percentage string, e.g. 3.5 → '3.5%'."""
    return f"{value:.{decimals}f}%"
