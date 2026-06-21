"""
Pydantic model validation tests — zero API calls, zero external I/O.

These tests verify that the input boundary rejects malformed or malicious
data before it can reach Claude.
"""
import pytest
from pydantic import ValidationError

from models import MarketComps, PropertyData, TenantProfile


class TestPropertyData:

    def test_valid_class_a(self):
        prop = PropertyData(
            address="100 Test Ave, NY 10001",
            asset_class="Class A",
            rentable_sf=300_000,
            floors=30,
            year_built=1990,
            asking_rent_psf=55.0,
            property_vacancy_pct=25.0,
            submarket_vacancy_pct=23.6,
        )
        assert prop.asset_class == "Class A"
        assert prop.amenities == []

    def test_valid_class_b_with_amenities(self):
        prop = PropertyData(
            address="50 Test Blvd, Chicago",
            asset_class="Class B",
            rentable_sf=80_000,
            floors=10,
            year_built=1980,
            asking_rent_psf=28.0,
            property_vacancy_pct=35.0,
            submarket_vacancy_pct=30.0,
            amenities=["  Parking  ", "Fitness center", ""],
        )
        # Whitespace stripped, empty entries removed
        assert prop.amenities == ["Parking", "Fitness center"]

    def test_invalid_asset_class_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="100 Test Ave",
                asset_class="Class D",  # not in Literal
                rentable_sf=10_000,
                floors=5,
                year_built=2000,
                asking_rent_psf=30.0,
                property_vacancy_pct=10.0,
                submarket_vacancy_pct=12.0,
            )

    def test_renovation_before_built_rejected(self):
        with pytest.raises(ValidationError, match="year_renovated"):
            PropertyData(
                address="100 Test Ave",
                asset_class="Class B",
                rentable_sf=10_000,
                floors=5,
                year_built=2010,
                year_renovated=2005,  # before built
                asking_rent_psf=30.0,
                property_vacancy_pct=10.0,
                submarket_vacancy_pct=12.0,
            )

    def test_negative_asking_rent_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="100 Test Ave",
                asset_class="Class A",
                rentable_sf=10_000,
                floors=5,
                year_built=2000,
                asking_rent_psf=-5.0,  # negative
                property_vacancy_pct=10.0,
                submarket_vacancy_pct=12.0,
            )

    def test_vacancy_over_100_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="100 Test Ave",
                asset_class="Class A",
                rentable_sf=10_000,
                floors=5,
                year_built=2000,
                asking_rent_psf=30.0,
                property_vacancy_pct=105.0,  # over 100
                submarket_vacancy_pct=12.0,
            )

    def test_empty_address_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="",  # empty string
                asset_class="Class A",
                rentable_sf=10_000,
                floors=5,
                year_built=2000,
                asking_rent_psf=30.0,
                property_vacancy_pct=10.0,
                submarket_vacancy_pct=12.0,
            )

    def test_address_at_max_length_accepted(self):
        prop = PropertyData(
            address="A" * 500,
            asset_class="Class C",
            rentable_sf=5_000,
            floors=2,
            year_built=1990,
            asking_rent_psf=15.0,
            property_vacancy_pct=50.0,
            submarket_vacancy_pct=40.0,
        )
        assert len(prop.address) == 500

    def test_address_over_max_length_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="A" * 501,
                asset_class="Class C",
                rentable_sf=5_000,
                floors=2,
                year_built=1990,
                asking_rent_psf=15.0,
                property_vacancy_pct=50.0,
                submarket_vacancy_pct=40.0,
            )

    def test_zero_sf_rejected(self):
        with pytest.raises(ValidationError):
            PropertyData(
                address="100 Test Ave",
                asset_class="Class A",
                rentable_sf=0,  # must be > 0
                floors=5,
                year_built=2000,
                asking_rent_psf=30.0,
                property_vacancy_pct=10.0,
                submarket_vacancy_pct=12.0,
            )

    def test_no_renovation_field_optional(self):
        prop = PropertyData(
            address="100 Test Ave",
            asset_class="Class B",
            rentable_sf=20_000,
            floors=5,
            year_built=1985,
            asking_rent_psf=25.0,
            property_vacancy_pct=20.0,
            submarket_vacancy_pct=22.0,
        )
        assert prop.year_renovated is None


class TestTenantProfile:

    def test_valid_ig_tenant_defaults(self):
        t = TenantProfile(
            company_name="Corp Inc",
            industry="Finance",
            tenant_size_sf=25_000,
            lease_term_years=7.0,
            credit_quality="Investment Grade",
            move_in_timeline="3-6 months",
            competing_spaces=3,
        )
        assert t.expansion_contraction == "Flat"
        assert t.headquarters_relocation is False

    def test_invalid_credit_quality_rejected(self):
        with pytest.raises(ValidationError):
            TenantProfile(
                company_name="Corp",
                industry="Finance",
                tenant_size_sf=25_000,
                lease_term_years=7.0,
                credit_quality="Triple A",  # not in Literal
                move_in_timeline="3-6 months",
                competing_spaces=3,
            )

    def test_zero_lease_term_rejected(self):
        with pytest.raises(ValidationError):
            TenantProfile(
                company_name="Corp",
                industry="Finance",
                tenant_size_sf=25_000,
                lease_term_years=0.0,  # gt=0 constraint
                credit_quality="Investment Grade",
                move_in_timeline="3-6 months",
                competing_spaces=3,
            )

    def test_negative_competing_spaces_rejected(self):
        with pytest.raises(ValidationError):
            TenantProfile(
                company_name="Corp",
                industry="Finance",
                tenant_size_sf=10_000,
                lease_term_years=5.0,
                credit_quality="Near-Investment Grade",
                move_in_timeline="6-12 months",
                competing_spaces=-1,  # ge=0 constraint
            )

    def test_empty_company_name_rejected(self):
        with pytest.raises(ValidationError):
            TenantProfile(
                company_name="",  # min_length=1
                industry="Finance",
                tenant_size_sf=10_000,
                lease_term_years=5.0,
                credit_quality="Investment Grade",
                move_in_timeline="3-6 months",
                competing_spaces=2,
            )

    def test_hq_relocation_flag(self):
        t = TenantProfile(
            company_name="BigCo",
            industry="Insurance",
            tenant_size_sf=100_000,
            lease_term_years=15.0,
            credit_quality="Investment Grade",
            move_in_timeline="12+ months",
            competing_spaces=1,
            headquarters_relocation=True,
        )
        assert t.headquarters_relocation is True

    def test_all_credit_qualities_accepted(self):
        valid_cqs = [
            "Investment Grade",
            "Near-Investment Grade",
            "Below Investment Grade",
            "Startup/Unrated",
        ]
        for cq in valid_cqs:
            t = TenantProfile(
                company_name="Corp",
                industry="Tech",
                tenant_size_sf=5_000,
                lease_term_years=3.0,
                credit_quality=cq,
                move_in_timeline="Immediate (<3 months)",
                competing_spaces=5,
            )
            assert t.credit_quality == cq


class TestMarketComps:

    def test_valid_soft_market(self):
        m = MarketComps(
            avg_free_rent_months=12.0,
            avg_ti_allowance_psf=80.0,
            avg_broker_commission_pct=3.5,
            avg_net_effective_rent_psf=32.0,
            market_trend="Deteriorating",
            recent_large_deals=2,
        )
        assert m.market_trend == "Deteriorating"

    def test_negative_free_rent_rejected(self):
        with pytest.raises(ValidationError):
            MarketComps(
                avg_free_rent_months=-1.0,  # ge=0 constraint
                avg_ti_allowance_psf=80.0,
                avg_broker_commission_pct=3.5,
                avg_net_effective_rent_psf=32.0,
                market_trend="Stable",
                recent_large_deals=3,
            )

    def test_commission_over_10_rejected(self):
        with pytest.raises(ValidationError):
            MarketComps(
                avg_free_rent_months=12.0,
                avg_ti_allowance_psf=80.0,
                avg_broker_commission_pct=15.0,  # le=10 constraint
                avg_net_effective_rent_psf=32.0,
                market_trend="Stable",
                recent_large_deals=3,
            )

    def test_invalid_market_trend_rejected(self):
        with pytest.raises(ValidationError):
            MarketComps(
                avg_free_rent_months=12.0,
                avg_ti_allowance_psf=80.0,
                avg_broker_commission_pct=3.5,
                avg_net_effective_rent_psf=32.0,
                market_trend="Crashing",  # not in Literal
                recent_large_deals=3,
            )

    def test_recent_deals_defaults_to_zero(self):
        m = MarketComps(
            avg_free_rent_months=6.0,
            avg_ti_allowance_psf=50.0,
            avg_broker_commission_pct=3.0,
            avg_net_effective_rent_psf=40.0,
            market_trend="Improving",
        )
        assert m.recent_large_deals == 0
