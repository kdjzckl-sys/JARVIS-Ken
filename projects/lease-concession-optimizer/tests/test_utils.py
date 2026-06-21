"""
Financial utility function tests — pure math, zero API calls, zero I/O.
"""
import pytest

from utils import format_currency, format_pct, net_effective_rent, total_landlord_cost_psf


class TestNetEffectiveRent:

    def test_baseline_calculation(self):
        """
        10-yr lease, $40 asking, 12 mo free rent, $80 TI, 3.5% commission.

        Step 1 — Effective rent: 40 × (120-12)/120 = 40 × 0.9 = 36.00
        Step 2 — TI amortized: 80/10 = 8.00
        Step 3 — Broker: 40×10=400 gross, 400×0.035=14.00, 14/10=1.40/yr
        NER = 36.00 − 8.00 − 1.40 = 26.60
        """
        ner = net_effective_rent(
            asking_rent=40.0,
            free_rent_months=12.0,
            ti_allowance_psf=80.0,
            lease_term_years=10.0,
            broker_commission_pct=3.5,
        )
        assert abs(ner - 26.6) < 0.01

    def test_no_concessions_returns_asking_rent(self):
        """Zero concessions → NER equals asking rent exactly."""
        ner = net_effective_rent(
            asking_rent=50.0,
            free_rent_months=0.0,
            ti_allowance_psf=0.0,
            lease_term_years=5.0,
            broker_commission_pct=0.0,
        )
        assert abs(ner - 50.0) < 1e-9

    def test_zero_lease_term_returns_zero(self):
        """Guard against division by zero — returns 0.0, not an exception."""
        ner = net_effective_rent(
            asking_rent=50.0,
            free_rent_months=6.0,
            ti_allowance_psf=60.0,
            lease_term_years=0.0,
            broker_commission_pct=3.0,
        )
        assert ner == 0.0

    def test_ner_lower_than_asking_with_any_concession(self):
        ner = net_effective_rent(
            asking_rent=55.0,
            free_rent_months=1.0,  # even minimal concessions
            ti_allowance_psf=1.0,
            lease_term_years=7.0,
            broker_commission_pct=0.1,
        )
        assert ner < 55.0

    def test_full_free_rent_period_makes_ner_zero_or_negative(self):
        """If free rent = lease term, effective rent component is 0."""
        ner = net_effective_rent(
            asking_rent=40.0,
            free_rent_months=36.0,  # = lease term
            ti_allowance_psf=0.0,
            lease_term_years=3.0,
            broker_commission_pct=0.0,
        )
        assert ner <= 0.0

    def test_high_ti_drives_ner_negative(self):
        """Extreme TI on short lease can produce negative NER."""
        ner = net_effective_rent(
            asking_rent=20.0,
            free_rent_months=0.0,
            ti_allowance_psf=200.0,  # $200/SF on 2-yr term = $100/yr amortized
            lease_term_years=2.0,
            broker_commission_pct=0.0,
        )
        assert ner < 0.0

    def test_short_vs_long_term_same_ti_different_ner(self):
        """Longer term amortizes TI over more years → higher NER."""
        ner_short = net_effective_rent(40.0, 0.0, 60.0, 3.0, 0.0)
        ner_long  = net_effective_rent(40.0, 0.0, 60.0, 10.0, 0.0)
        assert ner_long > ner_short

    def test_commission_scales_with_rent(self):
        """Higher asking rent → higher absolute broker cost → lower NER delta."""
        ner_low  = net_effective_rent(30.0, 0.0, 0.0, 5.0, 3.0)
        ner_high = net_effective_rent(80.0, 0.0, 0.0, 5.0, 3.0)
        # NER low = 30 - 0 - (30×5×0.03/5) = 30 - 0.9 = 29.1
        # NER high = 80 - 0 - (80×5×0.03/5) = 80 - 2.4 = 77.6
        assert abs(ner_low  - 29.1) < 0.01
        assert abs(ner_high - 77.6) < 0.01

    def test_negative_lease_term_returns_zero(self):
        """Negative lease term treated same as zero — no crash."""
        ner = net_effective_rent(40.0, 0.0, 0.0, -1.0, 0.0)
        assert ner == 0.0


class TestTotalLandlordCostPsf:

    def test_ti_only(self):
        cost = total_landlord_cost_psf(
            ti_allowance_psf=80.0,
            broker_commission_pct=0.0,
            asking_rent=40.0,
            lease_term_years=10.0,
        )
        assert abs(cost - 80.0) < 1e-9

    def test_broker_only(self):
        # 40 × 10 = 400 gross, 400 × 0.035 = 14.0 broker cost
        cost = total_landlord_cost_psf(
            ti_allowance_psf=0.0,
            broker_commission_pct=3.5,
            asking_rent=40.0,
            lease_term_years=10.0,
        )
        assert abs(cost - 14.0) < 0.01

    def test_ti_plus_broker(self):
        # TI=80, broker=14 (from above) → total = 94
        cost = total_landlord_cost_psf(
            ti_allowance_psf=80.0,
            broker_commission_pct=3.5,
            asking_rent=40.0,
            lease_term_years=10.0,
        )
        assert abs(cost - 94.0) < 0.01

    def test_zero_concessions(self):
        cost = total_landlord_cost_psf(0.0, 0.0, 40.0, 7.0)
        assert cost == 0.0

    def test_cost_scales_with_rent(self):
        cost_low  = total_landlord_cost_psf(50.0, 3.0, 30.0, 5.0)
        cost_high = total_landlord_cost_psf(50.0, 3.0, 60.0, 5.0)
        assert cost_high > cost_low


class TestFormatters:

    def test_currency_two_decimals(self):
        assert format_currency(1234.567) == "$1,234.57"

    def test_currency_zero_decimals(self):
        # 1234.6 → unambiguously rounds up to $1,235 (no banker's-rounding edge)
        assert format_currency(1234.6, decimals=0) == "$1,235"

    def test_currency_large_number(self):
        assert format_currency(1_000_000.0, decimals=0) == "$1,000,000"

    def test_currency_zero(self):
        assert format_currency(0.0) == "$0.00"

    def test_pct_one_decimal(self):
        assert format_pct(3.5) == "3.5%"

    def test_pct_two_decimals(self):
        assert format_pct(3.567, decimals=2) == "3.57%"

    def test_pct_zero(self):
        assert format_pct(0.0) == "0.0%"

    def test_pct_hundred(self):
        assert format_pct(100.0) == "100.0%"
