"""
Warehouse datasets for major commodity exchanges.

Data sources:
  - INE (Shanghai International Energy Exchange): Official delivery warehouse announcements
  - LME (London Metal Exchange): LME Warehouse & FOT Report
  - SHFE: Official delivery warehouse list

Data verified as of 2025-Q4.  Contributions for updates welcome.
"""

INE_WAREHOUSES = [
    # INE International Copper (BC) Delivery Warehouses
    {"name": "中储吴淞", "en": "CMST Wusong", "city": "上海", "lat": 31.38, "lon": 121.49, "type": "INE"},
    {"name": "中储临港", "en": "CMST Lingang", "city": "上海", "lat": 30.92, "lon": 121.87, "type": "INE"},
    {"name": "上港物流", "en": "SIPG Logistics", "city": "上海", "lat": 31.35, "lon": 121.50, "type": "INE"},
    {"name": "外高桥保税区", "en": "Waigaoqiao FTZ", "city": "上海", "lat": 31.34, "lon": 121.59, "type": "INE"},
    {"name": "中远海运物流", "en": "COSCO SHIPPING Logistics", "city": "上海", "lat": 31.28, "lon": 121.57, "type": "INE"},
    {"name": "国储天威", "en": "Guochu Tianwei", "city": "上海", "lat": 31.24, "lon": 121.44, "type": "INE"},
    {"name": "中外运华东", "en": "Sinotrans East China", "city": "上海", "lat": 31.21, "lon": 121.41, "type": "INE"},
    {"name": "宁波保税区", "en": "Ningbo FTZ", "city": "宁波", "lat": 29.92, "lon": 121.82, "type": "INE"},
    {"name": "江铜物流", "en": "JCC Logistics", "city": "鹰潭", "lat": 28.22, "lon": 116.87, "type": "INE"},
    {"name": "广州南沙", "en": "Guangzhou Nansha", "city": "广州", "lat": 22.76, "lon": 113.57, "type": "INE"},
    {"name": "青岛港", "en": "Qingdao Port", "city": "青岛", "lat": 36.08, "lon": 120.38, "type": "INE"},
]

LME_HK_WAREHOUSES = [
    # LME Hong Kong delivery locations (registered warehouse companies)
    {"name": "GKE Metal Logistics — HK-01", "en": "GKE HK-01", "city": "香港", "lat": 22.28, "lon": 114.16, "type": "LME"},
    {"name": "GKE Metal Logistics — HK-02", "en": "GKE HK-02", "city": "香港", "lat": 22.32, "lon": 114.13, "type": "LME"},
    {"name": "GKE Metal Logistics — HK-03", "en": "GKE HK-03", "city": "香港", "lat": 22.35, "lon": 114.11, "type": "LME"},
    {"name": "Henry Bath — Hong Kong 1", "en": "Henry Bath HK-1", "city": "香港", "lat": 22.37, "lon": 114.12, "type": "LME"},
    {"name": "Henry Bath — Hong Kong 2", "en": "Henry Bath HK-2", "city": "香港", "lat": 22.30, "lon": 114.17, "type": "LME"},
    {"name": "C. Steinweg — Hong Kong A", "en": "Steinweg HK-A", "city": "香港", "lat": 22.33, "lon": 114.09, "type": "LME"},
    {"name": "C. Steinweg — Hong Kong B", "en": "Steinweg HK-B", "city": "香港", "lat": 22.31, "lon": 114.08, "type": "LME"},
    {"name": "Pacorini Metals — Hong Kong 1", "en": "Pacorini HK-1", "city": "香港", "lat": 22.36, "lon": 114.15, "type": "LME"},
    {"name": "Pacorini Metals — Hong Kong 2", "en": "Pacorini HK-2", "city": "香港", "lat": 22.29, "lon": 114.19, "type": "LME"},
    {"name": "Access World — Hong Kong 1", "en": "Access World HK-1", "city": "香港", "lat": 22.38, "lon": 114.06, "type": "LME"},
    {"name": "Access World — Hong Kong 2", "en": "Access World HK-2", "city": "香港", "lat": 22.34, "lon": 114.07, "type": "LME"},
    {"name": "ISTIM — Hong Kong 1", "en": "ISTIM HK-1", "city": "香港", "lat": 22.35, "lon": 114.18, "type": "LME"},
    {"name": "ISTIM — Hong Kong 2", "en": "ISTIM HK-2", "city": "香港", "lat": 22.27, "lon": 114.14, "type": "LME"},
    {"name": "Worldwide Warehouse — HK", "en": "Worldwide HK", "city": "香港", "lat": 22.32, "lon": 114.10, "type": "LME"},
    {"name": "Metro — Hong Kong", "en": "Metro HK", "city": "香港", "lat": 22.31, "lon": 114.16, "type": "LME"},
]

LME_ASIA_WAREHOUSES = [
    {"name": "LME Singapore — PSA", "en": "PSA Singapore", "city": "新加坡", "lat": 1.30, "lon": 103.76, "type": "LME"},
    {"name": "LME Singapore — Jurong", "en": "Jurong Singapore", "city": "新加坡", "lat": 1.33, "lon": 103.72, "type": "LME"},
    {"name": "LME Port Klang — Northport", "en": "Northport Klang", "city": "巴生港", "lat": 3.03, "lon": 101.36, "type": "LME"},
    {"name": "LME Port Klang — Westports", "en": "Westports Klang", "city": "巴生港", "lat": 2.97, "lon": 101.31, "type": "LME"},
    {"name": "LME Johor — PTP", "en": "PTP Johor", "city": "柔佛", "lat": 1.41, "lon": 103.59, "type": "LME"},
    {"name": "LME Johor — Pasir Gudang", "en": "Pasir Gudang", "city": "柔佛", "lat": 1.47, "lon": 103.91, "type": "LME"},
    {"name": "LME Busan — New Port", "en": "Busan New Port", "city": "釜山", "lat": 35.07, "lon": 128.82, "type": "LME"},
    {"name": "LME Busan — North Port", "en": "Busan North Port", "city": "釜山", "lat": 35.10, "lon": 129.04, "type": "LME"},
    {"name": "LME Kaohsiung", "en": "Kaohsiung", "city": "高雄", "lat": 22.62, "lon": 120.28, "type": "LME"},
]

ALL_WAREHOUSES = INE_WAREHOUSES + LME_HK_WAREHOUSES + LME_ASIA_WAREHOUSES
