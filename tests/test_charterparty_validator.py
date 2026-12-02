import sys
from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "shipping-projects" / "charterparty-rfq-validator"),
)

from charterparty_validator import RFQ_JSON_SCHEMA, validate_charterparty_rfq


def _valid_fixture() -> dict:
    return {
        "rfq_id": "RFQ-TEST-001",
        "incoterm": "FOB",
        "pol_locode": "ESBCN",
        "pod_locode": "NLRTM",
        "gross_weight_mt": 16.0,
        "volume_cbm": 28.0,
        "laytime_hours": 48,
        "demurrage_usd_per_day": 12000.0,
        "freight_eur": 1800.0,
        "eu_ets_clause_included": True,
    }


def test_valid_rfq_passes_cleanly() -> None:
    res = validate_charterparty_rfq(_valid_fixture())
    assert res["status"] == "PASS"
    assert res["errors"] == []
    assert res["touches_eu_ets"] is True
    assert "rfq_id" in RFQ_JSON_SCHEMA["required"]


def test_invalid_locode_and_identical_ports_fail() -> None:
    bad = _valid_fixture()
    bad["pol_locode"] = "BARCELONA"
    res = validate_charterparty_rfq(bad)
    assert res["status"] == "REVIEW_REQUIRED"
    assert any("UN/LOCODE" in e for e in res["errors"])

    same = _valid_fixture()
    same["pod_locode"] = "ESBCN"
    res_same = validate_charterparty_rfq(same)
    assert res_same["status"] == "REVIEW_REQUIRED"


def test_eu_port_without_eu_ets_clause_fails() -> None:
    bad = _valid_fixture()
    bad["eu_ets_clause_included"] = False
    res = validate_charterparty_rfq(bad)
    assert res["status"] == "REVIEW_REQUIRED"
    assert any("EU-ETS" in e for e in res["errors"])


def test_cip_under_110_insurance_fails() -> None:
    bad = _valid_fixture()
    bad["incoterm"] = "CIP"
    bad["insurance_pct_of_value"] = 100.0
    res = validate_charterparty_rfq(bad)
    assert res["status"] == "REVIEW_REQUIRED"
    assert any("110%" in e for e in res["errors"])


def test_unusual_density_and_zero_demurrage_emit_warnings() -> None:
    fx = _valid_fixture()
    fx["demurrage_usd_per_day"] = 0.0
    fx["gross_weight_mt"] = 0.5
    fx["volume_cbm"] = 60.0
    res = validate_charterparty_rfq(fx)
    assert res["status"] == "PASS"
    assert len(res["warnings"]) == 2


def test_non_dict_payload_raises_value_error() -> None:
    with pytest.raises(ValueError):
        validate_charterparty_rfq(["not", "a", "dict"])  # type: ignore[arg-type]
