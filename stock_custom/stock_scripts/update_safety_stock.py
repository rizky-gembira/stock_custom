import frappe
from frappe.utils import nowdate, add_days, getdate
from collections import defaultdict

def execute():
    today = getdate(nowdate())
    start_date = add_days(today, -30)

    
    sales_data = frappe.db.sql("""
        SELECT
            sii.item_code,
            SUM(sii.qty) AS total_qty
        FROM
            `tabSales Invoice Item` sii
        INNER JOIN
            `tabSales Invoice` si ON sii.parent = si.name
        WHERE
            si.docstatus = 1
            AND si.posting_date BETWEEN %s AND %s
        GROUP BY
            sii.item_code
    """, (start_date, today), as_dict=True)

    
    for row in sales_data:
        item_code = row.item_code
        total_qty = row.total_qty or 0
        sold_per_day = total_qty / 30

        
        lead_time = frappe.db.get_value("Item", item_code, "lead_time_days") or 0

        
        safety_stock = round(sold_per_day * lead_time)

       
        frappe.db.set_value("Item", item_code, "safety_stock", safety_stock)

        
        frappe.logger().info(f"[SAFETY STOCK] {item_code} = {sold_per_day:.2f} x {lead_time} → {safety_stock}")
