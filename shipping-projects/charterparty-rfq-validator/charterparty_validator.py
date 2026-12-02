"""AI Charterparty & Maritime RFQ Pre-Audit Validator.

Validates structured Charterparty / Freight RFQ payloads (typically extracted via
LLM structured outputs / tool use) against deterministic JSON schema rules,
UN/LOCODE port formats, Incoterms(R) 2020 compliance, laytime/demurrage bounds,
cargo weight-to-volume plausibility, and 2026 EU-ETS clause obligations.
"""

from __future__ import annotations

import re
from typing import Any

INCOTERMS_2020: frozenset[str] = frozenset(
    {"EXW", "FCA", "CPT", "CIP", "DAP", "DPU", "DDP", "FAS", "FOB", "CFR", "CIF"}
)

EU_COUNTRY_PREFIXES: frozenset[str] = frozenset(
    {"BE", "BG", "CY", "DE", "DK", "EE", "ES", "FI", "FR", "GR", "HR", "IE", "IT", "LT", "LV", "MT", "NL", "PL", "PT", "RO", "SE", "SI"}
)

UNLOCODE_RE = re.compile(r"^[A-Z]{2}[A-Z0-9]{3}$")

RFQ_JSON_SCHEMA: dict[str, Any] = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "title": "MaritimeCharterpartyRFQ",
    "type": "object",
    "required": [
        "rfq_id",
        "incoterm",
        "pol_locode",
        "pod_locode",
        "gross_weight_mt",
        "volume_cbm",
        "laytime_hours",
        "demurrage_usd_per_day",
        "freight_eur",
        "eu_ets_clause_included",
    ],
    "properties": {
        "rfq_id": {"type": "string", "minLength": 3},
        "incoterm": {"type": "string", "enum": sorted(INCOTERMS_2020)},
        "pol_locode": {"type": "string", "pattern": "^[A-Z]{2}[A-Z0-9]{3}$"},
        "pod_locode": {"type": "string", "pattern": "^[A-Z]{2}[A-Z0-9]{3}$"},
        "gross_weight_mt": {"type": "number", "exclusiveMinimum": 0},
        "volume_cbm": {"type": "number", "exclusiveMinimum": 0},
        "laytime_hours": {"type": "number", "exclusiveMinimum": 0},
        "demurrage_usd_per_day": {"type": "number", "minimum": 0},
        "freight_eur": {"type": "number", "exclusiveMinimum": 0},
        "eu_ets_clause_included": {"type": "boolean"},
        "insurance_pct_of_value": {"type": "number", "minimum": 0},
    },
}


def validate_charterparty_rfq(payload: dict[str, Any]) -> dict[str, object]:
    """Validate an extracted RFQ / Charterparty fixture and return structured audit verdict."""
    if not isinstance(payload, dict):
        raise ValueError("payload must be a dictionary")

    errors: list[str] = []
    warnings: list[str] = []

    for field in RFQ_JSON_SCHEMA["required"]:
        if field not in payload or payload[field] is None or payload[field] == "":
            errors.append(f"Missing required field: {field}")

    incoterm = str(payload.get("incoterm", "")).upper().strip()
    if incoterm and incoterm not in INCOTERMS_2020:
        errors.append(f"Invalid Incoterms 2020 code: {incoterm}")

    pol = str(payload.get("pol_locode", "")).upper().strip()
    pod = str(payload.get("pod_locode", "")).upper().strip()
    if pol and not UNLOCODE_RE.match(pol):
        errors.append(f"Invalid POL UN/LOCODE format (expected 5 chars like ESBCN): {pol}")
    if pod and not UNLOCODE_RE.match(pod):
        errors.append(f"Invalid POD UN/LOCODE format (expected 5 chars like LBBEY): {pod}")
    if pol and pod and pol == pod:
        errors.append(f"POL and POD cannot be identical ({pol})")

    for num_field in ("gross_weight_mt", "volume_cbm", "laytime_hours", "freight_eur"):
        val = payload.get(num_field)
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            if val <= 0:
                errors.append(f"{num_field} must be strictly positive (got {val})")
        elif num_field in payload and payload[num_field] is not None:
            errors.append(f"{num_field} must be numeric")

    demurrage = payload.get("demurrage_usd_per_day")
    if isinstance(demurrage, (int, float)) and not isinstance(demurrage, bool):
        if demurrage <= 0:
            warnings.append("Zero or missing demurrage rate — confirm Laytime/Demurrage waiver")
    elif "demurrage_usd_per_day" in payload and demurrage is not None:
        errors.append("demurrage_usd_per_day must be numeric")

    # Plausibility check: cargo stowage factor (mt vs cbm)
    wt = payload.get("gross_weight_mt")
    cbm = payload.get("volume_cbm")
    if (
        isinstance(wt, (int, float))
        and isinstance(cbm, (int, float))
        and wt > 0
        and cbm > 0
    ):
        density_mt_per_cbm = wt / cbm
        if density_mt_per_cbm > 8.0 or density_mt_per_cbm < 0.05:
            warnings.append(
                f"Unusual cargo stowage density ({density_mt_per_cbm:.2f} MT/CBM) — verify units"
            )

    # CIP / CIF minimum 110% cargo insurance rule per Incoterms 2020
    if incoterm in {"CIP", "CIF"}:
        ins_pct = payload.get("insurance_pct_of_value")
        if ins_pct is None:
            warnings.append(f"{incoterm} shipment should specify >=110% cargo insurance coverage")
        elif isinstance(ins_pct, (int, float)) and ins_pct < 110.0:
            errors.append(f"{incoterm} minimum insurance is 110% of invoice value (got {ins_pct}%)")

    # EU-ETS maritime surcharge compliance check when calling an EU port
    touches_eu = (pol[:2] in EU_COUNTRY_PREFIXES) or (pod[:2] in EU_COUNTRY_PREFIXES)
    ets_included = payload.get("eu_ets_clause_included")
    if touches_eu and ets_included is False:
        errors.append("EU port call requires explicit EU-ETS carbon surcharge clause")

    status = "PASS" if not errors else "REVIEW_REQUIRED"
    return {
        "schema_version": "1.0",
        "rfq_id": str(payload.get("rfq_id", "UNKNOWN")),
        "status": status,
        "errors": errors,
        "warnings": warnings,
        "touches_eu_ets": touches_eu,
    }


def main() -> None:
    fixtures = [
        {
            "rfq_id": "RFQ-ESBCN-2026-01",
            "incoterm": "CIP",
            "pol_locode": "ESBCN",
            "pod_locode": "LBBEY",
            "gross_weight_mt": 18.4,
            "volume_cbm": 33.2,
            "laytime_hours": 72,
            "demurrage_usd_per_day": 14500.0,
            "freight_eur": 2480.0,
            "eu_ets_clause_included": True,
            "insurance_pct_of_value": 110.0,
        },
        {
            "rfq_id": "RFQ-ITCVV-2026-02",
            "incoterm": "CIF",
            "pol_locode": "ITCVV",
            "pod_locode": "EGALY",
            "gross_weight_mt": 24.0,
            "volume_cbm": 28.0,
            "laytime_hours": 48,
            "demurrage_usd_per_day": 0.0,
            "freight_eur": 1950.0,
            "eu_ets_clause_included": False,
            "insurance_pct_of_value": 100.0,
        },
    ]

    print("Charterparty / Maritime RFQ Pre-Audit Validator (Schema v1.0)")
    print("-" * 88)
    for fx in fixtures:
        res = validate_charterparty_rfq(fx)
        print(
            f"{res['rfq_id']:<20} | Status: {res['status']:<15} | "
            f"Errors: {len(res['errors'])} | Warnings: {len(res['warnings'])}"
        )


if __name__ == "__main__":
    main()
