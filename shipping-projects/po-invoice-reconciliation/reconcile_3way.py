"""Three-Way PO, B/L Receipt & Commercial Invoice Reconciliation Engine.

Compares Purchase Order (PO) lines against Bill of Lading / Packing List receipt
quantities and Commercial Invoice billed amounts, flagging quantity mismatches,
price variances above tolerance, missing receipts, and unbilled deliveries.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class PurchaseOrderLine:
    """Authorized purchase order line item."""

    sku: str
    description: str
    hs_code: str
    ordered_qty: int
    unit_price_eur: float


@dataclass(frozen=True)
class ReceiptLine:
    """Verified port/warehouse receipt quantities from B/L or Packing List."""

    sku: str
    received_qty: int
    bl_or_packing_ref: str


@dataclass(frozen=True)
class InvoiceLine:
    """Supplier commercial invoice line item submitted for payment."""

    sku: str
    billed_qty: int
    billed_unit_price_eur: float
    invoice_ref: str


def _validate_inputs(
    po_lines: list[PurchaseOrderLine],
    receipt_lines: list[ReceiptLine],
    invoice_lines: list[InvoiceLine],
    price_tolerance_pct: float,
    qty_tolerance_pct: float,
) -> None:
    if price_tolerance_pct < 0 or qty_tolerance_pct < 0:
        raise ValueError("price_tolerance_pct and qty_tolerance_pct must be non-negative")
    for line in po_lines:
        if line.ordered_qty < 0 or line.unit_price_eur < 0:
            raise ValueError(f"Negative quantity or price on PO line {line.sku}")
    for line in receipt_lines:
        if line.received_qty < 0:
            raise ValueError(f"Negative received_qty on receipt line {line.sku}")
    for line in invoice_lines:
        if line.billed_qty < 0 or line.billed_unit_price_eur < 0:
            raise ValueError(f"Negative quantity or price on invoice line {line.sku}")


def _aggregate_lines(
    po_lines: list[PurchaseOrderLine],
    receipt_lines: list[ReceiptLine],
    invoice_lines: list[InvoiceLine],
) -> tuple[
    dict[str, PurchaseOrderLine],
    dict[str, tuple[int, list[str]]],
    dict[str, tuple[int, float, list[str]]],
    list[str],
]:
    po_by_sku: dict[str, PurchaseOrderLine] = {}
    ordered_skus: list[str] = []
    for line in po_lines:
        if line.sku in po_by_sku:
            prev = po_by_sku[line.sku]
            total_qty = prev.ordered_qty + line.ordered_qty
            weighted_price = (
                (prev.ordered_qty * prev.unit_price_eur + line.ordered_qty * line.unit_price_eur) / total_qty
                if total_qty > 0
                else prev.unit_price_eur
            )
            po_by_sku[line.sku] = PurchaseOrderLine(
                sku=line.sku,
                description=prev.description,
                hs_code=prev.hs_code,
                ordered_qty=total_qty,
                unit_price_eur=weighted_price,
            )
        else:
            po_by_sku[line.sku] = line
            ordered_skus.append(line.sku)

    rec_by_sku: dict[str, tuple[int, list[str]]] = {}
    for line in receipt_lines:
        qty, refs = rec_by_sku.get(line.sku, (0, []))
        rec_by_sku[line.sku] = (qty + line.received_qty, refs + [line.bl_or_packing_ref])
        if line.sku not in ordered_skus:
            ordered_skus.append(line.sku)

    inv_by_sku: dict[str, tuple[int, float, list[str]]] = {}
    for line in invoice_lines:
        if line.sku in inv_by_sku:
            prev_qty, prev_price, refs = inv_by_sku[line.sku]
            new_qty = prev_qty + line.billed_qty
            weighted = (
                (prev_qty * prev_price + line.billed_qty * line.billed_unit_price_eur) / new_qty
                if new_qty > 0
                else line.billed_unit_price_eur
            )
            inv_by_sku[line.sku] = (new_qty, weighted, refs + [line.invoice_ref])
        else:
            inv_by_sku[line.sku] = (line.billed_qty, line.billed_unit_price_eur, [line.invoice_ref])
            if line.sku not in ordered_skus:
                ordered_skus.append(line.sku)

    return po_by_sku, rec_by_sku, inv_by_sku, ordered_skus


def reconcile_three_way(
    po_lines: list[PurchaseOrderLine],
    receipt_lines: list[ReceiptLine],
    invoice_lines: list[InvoiceLine],
    price_tolerance_pct: float = 1.0,
    qty_tolerance_pct: float = 0.0,
) -> dict[str, object]:
    """Reconcile PO, B/L receipt, and supplier invoice lines and return audit decision."""
    _validate_inputs(po_lines, receipt_lines, invoice_lines, price_tolerance_pct, qty_tolerance_pct)
    po_by_sku, rec_by_sku, inv_by_sku, all_skus = _aggregate_lines(po_lines, receipt_lines, invoice_lines)

    audit_lines: list[dict[str, object]] = []
    total_po_eur = 0.0
    total_received_eur = 0.0
    total_invoiced_eur = 0.0
    flagged_count = 0

    for sku in all_skus:
        po = po_by_sku.get(sku)
        rec_qty, _ = rec_by_sku.get(sku, (0, []))
        has_receipt = sku in rec_by_sku
        inv_qty, inv_price, _ = inv_by_sku.get(sku, (0, 0.0, []))
        has_invoice = sku in inv_by_sku

        ordered_qty = po.ordered_qty if po else 0
        ordered_price = po.unit_price_eur if po else 0.0

        po_val = ordered_qty * ordered_price
        rec_val = rec_qty * ordered_price
        inv_val = inv_qty * inv_price
        total_po_eur += po_val
        total_received_eur += rec_val
        total_invoiced_eur += inv_val

        status, requires_hold = _classify_line(
            po=po,
            has_receipt=has_receipt,
            has_invoice=has_invoice,
            rec_qty=rec_qty,
            inv_qty=inv_qty,
            ordered_price=ordered_price,
            inv_price=inv_price,
            price_tolerance_pct=price_tolerance_pct,
            qty_tolerance_pct=qty_tolerance_pct,
        )
        if requires_hold:
            flagged_count += 1

        audit_lines.append(
            {
                "sku": sku,
                "description": po.description if po else "(Not on PO)",
                "hs_code": po.hs_code if po else "-",
                "ordered_qty": ordered_qty,
                "received_qty": rec_qty,
                "billed_qty": inv_qty,
                "ordered_unit_price_eur": round(ordered_price, 4),
                "billed_unit_price_eur": round(inv_price, 4),
                "variance_eur": round(inv_val - rec_val, 2),
                "status": status,
                "requires_hold": requires_hold,
            }
        )

    decision = "APPROVE_PAYMENT" if flagged_count == 0 else "HOLD_FOR_AUDIT"
    return {
        "decision": decision,
        "total_po_eur": round(total_po_eur, 2),
        "total_received_eur": round(total_received_eur, 2),
        "total_invoiced_eur": round(total_invoiced_eur, 2),
        "net_variance_eur": round(total_invoiced_eur - total_received_eur, 2),
        "flagged_count": flagged_count,
        "lines": audit_lines,
    }


def _classify_line(
    po: PurchaseOrderLine | None,
    has_receipt: bool,
    has_invoice: bool,
    rec_qty: int,
    inv_qty: int,
    ordered_price: float,
    inv_price: float,
    price_tolerance_pct: float,
    qty_tolerance_pct: float,
) -> tuple[str, bool]:
    if po is None and has_invoice:
        return "UNEXPECTED_INVOICE_LINE", True
    if not has_receipt:
        return "MISSING_RECEIPT", True
    if not has_invoice:
        return "UNBILLED_RECEIPT", False

    if rec_qty == 0:
        qty_out = inv_qty > 0
    else:
        qty_diff_pct = abs(inv_qty - rec_qty) / rec_qty * 100.0
        qty_out = inv_qty != rec_qty and qty_diff_pct > qty_tolerance_pct

    if ordered_price == 0:
        price_diff_pct = 0.0 if inv_price == 0 else 100.0
    else:
        price_diff_pct = abs(inv_price - ordered_price) / ordered_price * 100.0
    price_out = price_diff_pct > price_tolerance_pct

    if qty_out and price_out:
        return "QTY_AND_PRICE_VARIANCE", True
    if qty_out:
        return "QTY_MISMATCH", True
    if price_out:
        return "PRICE_VARIANCE", True
    if inv_price != ordered_price or inv_qty != rec_qty:
        return "WITHIN_TOLERANCE", False
    return "MATCHED", False


def main() -> None:
    po_lines = [
        PurchaseOrderLine("VLV-316L-DN80", "Marine Butterfly Valve DN80", "8481.80", 40, 185.00),
        PurchaseOrderLine("GSK-EPDM-080", "EPDM Flange Gasket Kit", "4016.93", 120, 14.50),
        PurchaseOrderLine("SNS-PT100-EX", "ATEX Exhaust Temp Sensor", "9025.19", 25, 210.00),
        PurchaseOrderLine("LSH-RATCH-5T", "Container Lashing Ratchet 5T", "7326.90", 60, 32.00),
    ]
    receipt_lines = [
        ReceiptLine("VLV-316L-DN80", 40, "BL-ESBCN-261130A"),
        ReceiptLine("GSK-EPDM-080", 120, "BL-ESBCN-261130A"),
        ReceiptLine("SNS-PT100-EX", 22, "BL-ESBCN-261130A"),
        ReceiptLine("LSH-RATCH-5T", 60, "BL-ESBCN-261130A"),
    ]
    invoice_lines = [
        InvoiceLine("VLV-316L-DN80", 40, 185.00, "INV-2026-8841"),
        InvoiceLine("GSK-EPDM-080", 120, 14.60, "INV-2026-8841"),
        InvoiceLine("SNS-PT100-EX", 25, 210.00, "INV-2026-8841"),
        InvoiceLine("LSH-RATCH-5T", 60, 34.50, "INV-2026-8841"),
    ]

    report = reconcile_three_way(po_lines, receipt_lines, invoice_lines, price_tolerance_pct=1.0)
    print(f"3-Way Procurement & B/L Reconciliation Decision: {report['decision']}")
    print("-" * 92)
    for row in report["lines"]:  # type: ignore[union-attr]
        print(
            f"{row['sku']:<14} | PO:{row['ordered_qty']:>3} | Rec:{row['received_qty']:>3} | "
            f"Inv:{row['billed_qty']:>3} | EUR {row['ordered_unit_price_eur']:>6.2f} -> "
            f"{row['billed_unit_price_eur']:>6.2f} | Var: EUR {row['variance_eur']:>7.2f} | {row['status']}"
        )
    print("-" * 92)
    print(
        f"PO: EUR {report['total_po_eur']:.2f} | Received: EUR {report['total_received_eur']:.2f} | "
        f"Invoiced: EUR {report['total_invoiced_eur']:.2f} | Net Overbill: EUR {report['net_variance_eur']:.2f}"
    )


if __name__ == "__main__":
    main()
