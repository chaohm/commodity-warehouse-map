"""
CWM — Commodity Warehouse Map
大宗商品交割仓库地图可视化库

Supports: SHFE, INE (BC), LME warehouse networks
Maps: Interactive Leaflet.js via folium
CLI:  cwm map [exchange]
"""

__version__ = "0.1.0"
__author__ = "HM Chao"
__license__ = "MIT"

from .warehouses import INE_WAREHOUSES, LME_ASIA_WAREHOUSES, LME_HK_WAREHOUSES, ALL_WAREHOUSES
from .map import create_map, show_ine, show_lme, show_all
