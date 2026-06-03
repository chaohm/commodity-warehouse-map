"""
Interactive map generation using folium (Python-Leaflet bridge).

Generates HTML maps with:
  - Color-coded markers: INE (red), LME (blue)
  - Marker clustering at low zoom levels
  - Legend overlay
  - Rich popups per warehouse
  - Full-screen + layer control
"""

import folium
from folium import plugins
from .warehouses import ALL_WAREHOUSES, INE_WAREHOUSES, LME_HK_WAREHOUSES, LME_ASIA_WAREHOUSES

_COLORS = {
    "INE": "red",  # folium built-in
    "LME": "blue",  # folium built-in
}


def create_map(
    exchanges: list[str] | None = None,
    center: tuple[float, float] = (28, 118),
    zoom: int = 5,
    cluster: bool = True,
    output: str | None = None,
) -> folium.Map:
    """
    Create an interactive warehouse map.

    Args:
        exchanges:  Filter by exchange: ["INE"], ["LME"], or None for all.
        center:     (lat, lon) map center.  Default: over eastern China / SE Asia.
        zoom:       Initial zoom level (default 5).
        cluster:    Enable marker clustering (recommended for >20 markers).
        output:     If a path is given, save HTML to disk.  Otherwise return the Map object.

    Returns:
        folium.Map object (can be displayed in Jupyter or saved to HTML).
    """
    # Filter warehouses
    if exchanges:
        wh_list = [w for w in ALL_WAREHOUSES if w["type"] in exchanges]
    else:
        wh_list = ALL_WAREHOUSES

    m = folium.Map(location=list(center), zoom_start=zoom, tiles="OpenStreetMap")

    # Full-screen button (no plugins dependency needed; uses JS injection)
    plugins.Fullscreen(position="topright").add_to(m)

    # Marker cluster group (optional)
    if cluster:
        marker_group = plugins.MarkerCluster(name="Warehouses").add_to(m)
    else:
        marker_group = folium.FeatureGroup(name="Warehouses").add_to(m)

    # Add markers
    for w in wh_list:
        color = _COLORS.get(w["type"], "#333")
        kw = {"prefix": "fa", "icon": "warehouse", "color": color}
        folium.Marker(
            location=[w["lat"], w["lon"]],
            popup=_popup_html(w),
            icon=folium.Icon(**kw),
        ).add_to(marker_group)

    # Legend
    _add_legend(m)

    # Layer control
    folium.LayerControl().add_to(m)

    # Fit bounds slightly after adding markers
    if wh_list:
        lats = [w["lat"] for w in wh_list]
        lons = [w["lon"] for w in wh_list]
        m.fit_bounds([[min(lats), min(lons)], [max(lats), max(lons)]], padding=[30, 30])

    if output:
        m.save(output)
        return m

    return m


def _popup_html(w: dict) -> str:
    tag = f'<span class="tag">{w["type"]}</span>'
    color = _COLORS.get(w["type"], "#333")
    return f"""
    <div style="font-family:sans-serif;min-width:200px">
      <h3 style="margin:0 0 4px;color:{color}">{w['name']}</h3>
      <div style="font-size:12px;color:#666">{w.get('en', '')}</div>
      <div style="margin-top:4px">📍 {w['city']}</div>
      <div style="margin-top:2px;font-size:11px;color:#888">({w['lat']:.4f}, {w['lon']:.4f})</div>
    </div>
    """


def _add_legend(m: folium.Map) -> None:
    """Inject a color legend into the map."""
    legend_html = """
    <div style="
      position:fixed;bottom:30px;right:12px;z-index:1000;
      background:white;padding:10px 14px;border-radius:8px;
      box-shadow:0 2px 10px rgba(0,0,0,0.25);font-size:12px;
      font-family:sans-serif;line-height:1.8;
    ">
      <div style="font-weight:600;margin-bottom:4px">Legend</div>
      <div>🔴 INE (International Copper BC)</div>
      <div>🔵 LME (London Metal Exchange)</div>
      <div style="margin-top:4px;font-size:10px;color:#888">
        Data: Official exchange lists
      </div>
    </div>
    """
    m.get_root().html.add_child(folium.Element(legend_html))


# ---- Convenience functions ----

def show_ine(output: str | None = None) -> folium.Map:
    """Map of INE International Copper (BC) delivery warehouses."""
    return create_map(exchanges=["INE"], center=(31, 119), zoom=6, output=output)


def show_lme(output: str | None = None) -> folium.Map:
    """Map of LME Asian warehouse network."""
    return create_map(exchanges=["LME"], center=(23, 115), zoom=5, output=output)


def show_all(output: str | None = None) -> folium.Map:
    """Map combining INE + LME warehouses."""
    return create_map(output=output)
