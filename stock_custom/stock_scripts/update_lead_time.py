import frappe
from frappe.utils import getdate

def execute():
    # Ambil semua pasangan PO-PR terakhir (maksimal 6) per item
    results = frappe.db.sql("""
        SELECT
            pri.item_code,
            po.transaction_date AS po_date,
            pr.posting_date AS pr_date
        FROM
            `tabPurchase Receipt Item` pri
        INNER JOIN
            `tabPurchase Receipt` pr ON pr.name = pri.parent
        INNER JOIN
            `tabPurchase Order` po ON po.name = pri.purchase_order
        WHERE
            pri.item_code IS NOT NULL
            AND pr.docstatus = 1
            AND po.docstatus = 1
        ORDER BY
            pri.item_code, pr.posting_date DESC
    """, as_dict=True)

    # Kelompokkan per item dan ambil maksimal 6 entry terakhir
    from collections import defaultdict

    lead_time_map = defaultdict(list)

    for row in results:
        key = row.item_code
        if len(lead_time_map[key]) < 6:
            delta = (getdate(row.pr_date) - getdate(row.po_date)).days
            if delta >= 0:
                lead_time_map[key].append(delta)

    # Update ke Item
    for item_code, lead_times in lead_time_map.items():
        if lead_times:
            avg_days = round(sum(lead_times) / len(lead_times))
            frappe.db.set_value("Item", item_code, "lead_time_days", avg_days)
            frappe.logger().info(f"[LEADTIME] {item_code} updated to {avg_days} days from {len(lead_times)} latest transactions")
