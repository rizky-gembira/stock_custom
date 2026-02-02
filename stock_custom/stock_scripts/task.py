# # file: stock_custom/tasks.py

# import frappe
# from frappe.utils import today

# def generate_total_sku_snapshot():
#     """
#     Hitung total SKU aktif per site/warehouse hari ini
#     lalu simpan ke Doctype Total SKU Snapshot
#     """
#     snapshot_date = today()

   
#     query = """
#         SELECT
#             CASE
#                 WHEN bin.warehouse IN ('DC IPILO GUDANG 1 - PTGGS', 'DC IPILO GUDANG 2 - PTGGS', 'DC IPILO GUDANG 3 - PTGGS', 'DC IPILO GUDANG 4 - PTGGS') THEN 'DC_Gto'
#                 WHEN bin.warehouse IN ('STOCK GGS - PTGGS', 'TRANSIT GGS - PTGGS') THEN 'GGS'
#                 WHEN bin.warehouse IN ('STOCK GRA - PTGGS', 'TRANSIT GRA - PTGGS') THEN 'GRA'
#                 WHEN bin.warehouse IN ('STOCK GHW - PTGGS', 'TRANSIT GHW - PTGGS') THEN 'GHW'
#                 WHEN bin.warehouse IN ('STOCK GHL - PTGGS', 'TRANSIT GHL - PTGGS') THEN 'GHL'
#                 WHEN bin.warehouse IN ('STOCK GHM - PTGGS', 'TRANSIT GHM - PTGGS') THEN 'GHM'
#                 WHEN bin.warehouse IN ('STOCK GHTM - PTGGS', 'TRANSIT GHTM - PTGGS') THEN 'GHTM'
#                 WHEN bin.warehouse IN ('STOCK GHTI - PTGGS', 'TRANSIT GHTI - PTGGS') THEN 'GHTI'
#                 WHEN bin.warehouse IN ('STOCK GHI - PTGGS', 'TRANSIT GHI - PTGGS') THEN 'GHI'
#                 WHEN bin.warehouse IN ('STOCK GHDS - PTGGS', 'TRANSIT GHDS - PTGGS') THEN 'GHDS'
#                 WHEN bin.warehouse = 'DC MANADO GUDANG 1 - PTGGS' THEN 'DC_Mdo'
#                 WHEN bin.warehouse IN ('STOCK GHPD - PTGGS', 'TRANSIT GHPD - PTGGS') THEN 'GHPD'
#                 WHEN bin.warehouse IN ('STOCK GHKR - PTGGS', 'TRANSIT GHKR - PTGGS') THEN 'GHKR'
#                 WHEN bin.warehouse IN ('STOCK GHTU - PTGGS', 'TRANSIT GHTU - PTGGS') THEN 'GHTU'
#                 WHEN bin.warehouse IN ('STOCK GHSR - PTGGS', 'TRANSIT GHSR - PTGGS') THEN 'GHSR'
#                 WHEN bin.warehouse IN ('STOCK GHGI - PTGGS', 'TRANSIT GHGI - PTGGS') THEN 'GHGI'
#                 WHEN bin.warehouse = 'DC MAKASSAR GUDANG 1 - PTGGS' THEN 'DC_Mks'
#                 WHEN bin.warehouse IN ('STOCK GHAN - PTGGS', 'TRANSIT GHAN - PTGGS') THEN 'GHAN'
#             END AS site,
#             SUM(CASE WHEN bin.actual_qty > 0 THEN 1 ELSE 0 END) AS current_sku
#         FROM `tabBin` bin
#         WHERE bin.actual_qty > 0
#         GROUP BY site
#     """

#     data = frappe.db.sql(query, as_dict=True)

#     for row in data:
#         ideal_sku = _get_ideal_sku(row.site)
#         achievement = round(row.current_sku * 100.0 / ideal_sku, 2) if ideal_sku else 0
#         status = "Hijau" if achievement >= 95 else "Kuning" if achievement >= 70 else "Merah"

#         # insert snapshot
#         doc = frappe.get_doc({
#             "doctype": "Total SKU Snapshot",
#             "tanggal": snapshot_date,
#             "site": row.site,
#             "area": _get_area(row.site),
#             "current_sku": row.current_sku,
#             "ideal_sku": ideal_sku,
#             "achievement": achievement,
#             "status": status
#         })
#         doc.insert(ignore_permissions=True)
#     frappe.db.commit()

# def _get_ideal_sku(site):
#     if site in ("DC_Gto", "DC_Mdo", "DC_Mks"):
#         return 3300
#     elif site in ("GGS", "GRA", "GHTI"):
#         return 4000
#     elif site in ("GHI", "GHDS"):
#         return 1000
#     else:
#         return 3300

# def _get_area(site):
#     if site in ("DC_Mdo", "GHPD", "GHKR", "GHTU", "GHSR", "GHGI"):
#         return "North Sulawesi"
#     elif site in ("DC_Mks", "GHAN"):
#         return "South Sulawesi"
#     else:
#         return "Gorontalo"

import frappe
from frappe.utils import today

def generate_total_sku_snapshot():
    """
    Hitung total SKU aktif per site/warehouse hari ini
    lalu simpan ke Doctype Total SKU Snapshot
    """
    snapshot_date = today()

    # 1. Ambil data SKU aktif dari Bin
    query = """
        SELECT
            CASE
                WHEN bin.warehouse IN ('DC IPILO GUDANG 1 - PTGGS', 'DC IPILO GUDANG 2 - PTGGS', 'DC IPILO GUDANG 3 - PTGGS', 'DC IPILO GUDANG 4 - PTGGS') THEN 'DC_Gto'
                WHEN bin.warehouse IN ('STOCK GGS - PTGGS', 'TRANSIT GGS - PTGGS') THEN 'GGS'
                WHEN bin.warehouse IN ('STOCK GRA - PTGGS', 'TRANSIT GRA - PTGGS') THEN 'GRA'
                WHEN bin.warehouse IN ('STOCK GHW - PTGGS', 'TRANSIT GHW - PTGGS') THEN 'GHW'
                WHEN bin.warehouse IN ('STOCK GHL - PTGGS', 'TRANSIT GHL - PTGGS') THEN 'GHL'
                WHEN bin.warehouse IN ('STOCK GHM - PTGGS', 'TRANSIT GHM - PTGGS') THEN 'GHM'
                WHEN bin.warehouse IN ('STOCK GHTM - PTGGS', 'TRANSIT GHTM - PTGGS') THEN 'GHTM'
                WHEN bin.warehouse IN ('STOCK GHTI - PTGGS', 'TRANSIT GHTI - PTGGS') THEN 'GHTI'
                WHEN bin.warehouse IN ('STOCK GHI - PTGGS', 'TRANSIT GHI - PTGGS') THEN 'GHI'
                WHEN bin.warehouse IN ('STOCK GHDS - PTGGS', 'TRANSIT GHDS - PTGGS') THEN 'GHDS'
                WHEN bin.warehouse = 'DC MANADO GUDANG 1 - PTGGS' THEN 'DC_Mdo'
                WHEN bin.warehouse IN ('STOCK GHPD - PTGGS', 'TRANSIT GHPD - PTGGS') THEN 'GHPD'
                WHEN bin.warehouse IN ('STOCK GHKR - PTGGS', 'TRANSIT GHKR - PTGGS') THEN 'GHKR'
                WHEN bin.warehouse IN ('STOCK GHTU - PTGGS', 'TRANSIT GHTU - PTGGS') THEN 'GHTU'
                WHEN bin.warehouse IN ('STOCK GHSR - PTGGS', 'TRANSIT GHSR - PTGGS') THEN 'GHSR'
                WHEN bin.warehouse IN ('STOCK GHGI - PTGGS', 'TRANSIT GHGI - PTGGS') THEN 'GHGI'
                WHEN bin.warehouse = 'DC MAKASSAR GUDANG 1 - PTGGS' THEN 'DC_Mks'
                WHEN bin.warehouse IN ('STOCK GHAN - PTGGS', 'TRANSIT GHAN - PTGGS') THEN 'GHAN'
                WHEN bin.warehouse IN ('STOCK GHPE - PTGGS', 'TRANSIT GHPE - PTGGS') THEN 'GHPE'
            END AS site,
            SUM(CASE WHEN bin.actual_qty > 0 THEN 1 ELSE 0 END) AS current_sku
        FROM `tabBin` bin
        WHERE bin.actual_qty > 0
        GROUP BY site
    """

    data = frappe.db.sql(query, as_dict=True)

    for row in data:
        # 2. Cek apakah snapshot untuk site dan tanggal ini sudah ada
        exists = frappe.db.exists(
            "Total SKU Snapshot",
            {"site": row.site, "tanggal": snapshot_date}
        )
        if exists:
            # sudah ada, lewati
            continue

        ideal_sku = _get_ideal_sku(row.site)
        achievement = round(row.current_sku * 100.0 / ideal_sku, 2) if ideal_sku else 0
        status = "Hijau" if achievement >= 95 else "Kuning" if achievement >= 70 else "Merah"

        # insert snapshot
        doc = frappe.get_doc({
            "doctype": "Total SKU Snapshot",
            "tanggal": snapshot_date,
            "site": row.site,
            "area": _get_area(row.site),
            "current_sku": row.current_sku,
            "ideal_sku": ideal_sku,
            "achievement": achievement,
            "status": status
        })
        doc.insert(ignore_permissions=True)

    frappe.db.commit()

def _get_ideal_sku(site):
    if site in ("DC_Gto", "DC_Mdo", "DC_Mks"):
        return 3300
    elif site in ("GGS", "GRA", "GHTI"):
        return 4000
    elif site in ("GHI", "GHDS"):
        return 1000
    else:
        return 3300

def _get_area(site):
    if site in ("DC_Mdo", "GHPD", "GHKR", "GHTU", "GHSR", "GHGI"):
        return "North Sulawesi"
    elif site in ("DC_Mks", "GHAN", "GHPE"):
        return "South Sulawesi"
    else:
        return "Gorontalo"