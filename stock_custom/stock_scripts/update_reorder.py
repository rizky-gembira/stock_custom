import frappe
import math

def execute():
    items = frappe.get_all("Item", filters={"disabled": 0}, fields=["name", "safety_stock"])

    for item in items:
        item_code = item.name
        safety_stock = item.safety_stock or 0

        if 0 < safety_stock < 1:
            safety_stock = 1
        else:
            safety_stock = round(safety_stock)

        if safety_stock == 0:
            continue

        item_defaults = frappe.get_all("Item Default", filters={"parent": item_code}, fields=[
            "company", "default_warehouse"
        ])

        if not item_defaults:
            continue

        item_doc = frappe.get_doc("Item", item_code)

        valid_warehouses = {d.default_warehouse for d in item_defaults if d.default_warehouse}

        # Hapus reorder_levels yang tidak valid
        item_doc.reorder_levels = [
            row for row in item_doc.reorder_levels
            if row.warehouse in valid_warehouses
        ]

        for d in item_defaults:
            warehouse = d.default_warehouse
            if not warehouse:
                continue

            actual_stock = frappe.db.get_value("Bin", {
                "item_code": item_code,
                "warehouse": warehouse
            }, "actual_qty") or 0

            pending_qty = frappe.db.sql("""
                SELECT SUM(poi.qty - IFNULL(poi.received_qty, 0)) AS qty
                FROM `tabPurchase Order Item` poi
                JOIN `tabPurchase Order` po ON po.name = poi.parent
                WHERE poi.item_code = %s
                  AND poi.warehouse = %s
                  AND po.status IN ('To Receive', 'To Receive and Bill')
                  AND po.docstatus = 1
            """, (item_code, warehouse), as_dict=True)[0].qty or 0

            reorder_qty = max((safety_stock * 2) - actual_stock - pending_qty, 0)

            print(f"\n[ITEM] {item_code}")
            print(f"  Safety Stock: {safety_stock}")
            print(f"  Warehouse: {warehouse}")
            print(f"  Actual Qty: {actual_stock}")
            print(f"  Pending Qty: {pending_qty}")
            print(f"  Reorder Qty: {reorder_qty}")

            if reorder_qty <= 0:
                item_doc.reorder_levels = [
                    row for row in item_doc.reorder_levels
                    if row.warehouse != warehouse
                ]
                continue

            updated = False
            for reorder_row in item_doc.reorder_levels:
                if reorder_row.warehouse == warehouse:
                    reorder_row.warehouse_reorder_level = safety_stock
                    reorder_row.warehouse_reorder_qty = reorder_qty
                    reorder_row.material_request_type = "Purchase"
                    updated = True
                    break

            if not updated:
                item_doc.append("reorder_levels", {
                    "warehouse": warehouse,
                    "warehouse_reorder_level": safety_stock,
                    "warehouse_reorder_qty": reorder_qty,
                    "material_request_type": "Purchase"
                })

        item_doc.save(ignore_permissions=True)

    frappe.db.commit()
    frappe.msgprint("Item Reorder Rules berhasil diperbarui.")
