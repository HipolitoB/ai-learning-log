import sys
from pathlib import Path

import pytest

sys.path.insert(
    0,
    str(Path(__file__).resolve().parents[1] / "shipping-projects" / "po-invoice-reconciliation"),
)

from reconcile_3way import InvoiceLine, PurchaseOrderLine, ReceiptLine, reconcile_three_way


def test_exact_match_approves_payment() -> None:
    po = [PurchaseOrderLine("SKU-1", "Valve", "8481.80", 10, 100.0)]
    rec = [ReceiptLine("SKU-1", 10, "BL-001")]
    inv = [InvoiceLine("SKU-1", 10, 100.0, "INV-001")]

    res = reconcile_three_way(po, rec, inv)
    assert res["decision"] == "APPROVE_PAYMENT"
    assert res["net_variance_eur"] == 0.0
    assert res["flagged_count"] == 0
    assert res["lines"][0]["status"] == "MATCHED"  # type: ignore[index]


def test_price_within_tolerance_approves_payment() -> None:
    po = [PurchaseOrderLine("SKU-2", "Gasket", "4016.93", 100, 10.0)]
    rec = [ReceiptLine("SKU-2", 100, "BL-002")]
    inv = [InvoiceLine("SKU-2", 100, 10.08, "INV-002")]  # +0.8% within 1.0%

    res = reconcile_three_way(po, rec, inv, price_tolerance_pct=1.0)
    assert res["decision"] == "APPROVE_PAYMENT"
    assert res["lines"][0]["status"] == "WITHIN_TOLERANCE"  # type: ignore[index]
    assert res["lines"][0]["requires_hold"] is False  # type: ignore[index]


def test_price_above_tolerance_holds_for_audit() -> None:
    po = [PurchaseOrderLine("SKU-3", "Lashing Ratchet", "7326.90", 50, 20.0)]
    rec = [ReceiptLine("SKU-3", 50, "BL-003")]
    inv = [InvoiceLine("SKU-3", 50, 22.0, "INV-003")]  # +10%

    res = reconcile_three_way(po, rec, inv, price_tolerance_pct=1.0)
    assert res["decision"] == "HOLD_FOR_AUDIT"
    assert res["flagged_count"] == 1
    assert res["net_variance_eur"] == 100.0
    assert res["lines"][0]["status"] == "PRICE_VARIANCE"  # type: ignore[index]


def test_short_shipment_quantity_mismatch_holds_for_audit() -> None:
    po = [PurchaseOrderLine("SKU-4", "Temp Sensor", "9025.19", 20, 150.0)]
    rec = [ReceiptLine("SKU-4", 18, "BL-004")]
    inv = [InvoiceLine("SKU-4", 20, 150.0, "INV-004")]

    res = reconcile_three_way(po, rec, inv)
    assert res["decision"] == "HOLD_FOR_AUDIT"
    assert res["net_variance_eur"] == 300.0
    assert res["lines"][0]["status"] == "QTY_MISMATCH"  # type: ignore[index]


def test_missing_receipt_and_unexpected_invoice_line() -> None:
    po = [PurchaseOrderLine("SKU-5", "Seal", "4016.93", 10, 50.0)]
    rec: list[ReceiptLine] = []
    inv = [
        InvoiceLine("SKU-5", 10, 50.0, "INV-005"),
        InvoiceLine("SKU-EXTRA", 5, 40.0, "INV-005"),
    ]

    res = reconcile_three_way(po, rec, inv)
    assert res["decision"] == "HOLD_FOR_AUDIT"
    assert res["flagged_count"] == 2
    statuses = {row["sku"]: row["status"] for row in res["lines"]}  # type: ignore[attr-defined]
    assert statuses["SKU-5"] == "MISSING_RECEIPT"
    assert statuses["SKU-EXTRA"] == "UNEXPECTED_INVOICE_LINE"


def test_negative_inputs_raise_value_error() -> None:
    with pytest.raises(ValueError):
        reconcile_three_way([], [], [], price_tolerance_pct=-0.5)
    with pytest.raises(ValueError):
        reconcile_three_way([PurchaseOrderLine("BAD", "Item", "0000", 1, -5.0)], [], [])
