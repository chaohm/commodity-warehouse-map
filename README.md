
<h1 align="center">
  🏭 Commodity Warehouse Map
</h1>

<p align="center">
  <strong>大宗商品交割仓库地图可视化</strong><br>
  Interactive warehouse delivery maps for SHFE, INE, and LME commodity exchanges
</p>

<p align="center">
  <img src="https://img.shields.io/pypi/v/commodity-warehouse-map" alt="PyPI">
  <img src="https://img.shields.io/pypi/pyversions/commodity-warehouse-map" alt="Python">
  <img src="https://img.shields.io/github/license/hm-chao/commodity-warehouse-map" alt="License">
</p>

---

## Why this exists

Physical delivery is the backbone of commodity futures markets. When trading copper, aluminum, zinc, or nickel on SHFE, INE, or LME, knowing **where the warehouses are** is as important as knowing the price.

But warehouse data is scattered across exchange websites, PDF announcements, and industry reports — there's no single tool to visualize them on a map.

**CWM solves this**: one `pip install` gives you an interactive map of every delivery warehouse across INE (Shanghai) and LME Asia, with clean popups, clustering, and filtering.

## Quick Start

```bash
pip install commodity-warehouse-map
cwm map                    # → all_warehouse_map.html
cwm map -e LME -o lme.html
cwm list                   # text table of all 35 warehouses
```

Or from Python:

```python
from cwm import show_all
show_all(output="map.html")
```

## Features

- **35 warehouses** across INE International Copper (BC) and LME Asia
- **Interactive Leaflet map** with zoom, pan, and full-screen
- **Marker clustering** — dense areas auto-group at low zoom
- **Color-coded** — 🔴 INE (red) / 🔵 LME (blue)
- **Rich popups** — warehouse name, operator, coordinates per marker
- **CLI + Python API** — use as a library or a command-line tool
- **pip installable** — zero config, works everywhere

## Exchanges Covered

| Exchange | Product | Warehouses | Region |
|----------|---------|------------|--------|
| INE (Shanghai International Energy Exchange) | International Copper BC | 11 | Shanghai, Ningbo, Yingtan, Guangzhou, Qingdao |
| LME (London Metal Exchange) | Copper, Aluminum, Zinc, Nickel, etc. | 24 | Hong Kong (15), Singapore, Malaysia, South Korea, Taiwan |

## Screenshot

<!-- TODO: add screenshot -->

## Installation

Requires Python 3.10+.

```bash
pip install commodity-warehouse-map
```

## Usage

### CLI

```bash
# Generate all-exchange map
cwm map

# INE only
cwm map -e INE -o ine_copper.html

# LME Asia only
cwm map -e LME -o lme_asia.html

# List warehouse data as text table
cwm list
cwm list -e LME
```

### Python API

```python
from cwm import create_map, show_ine, show_lme, show_all

# Full control
create_map(exchanges=["INE", "LME"], center=(28, 118), zoom=5, output="custom.html")

# Convenience
show_ine("ine_map.html")
show_lme("lme_map.html")
show_all("all_map.html")
```

### Jupyter Notebook

```python
from cwm import create_map
m = create_map()
m  # renders inline
```

## Data Sources

Warehouse data is sourced from official exchange announcements:

- **INE BC delivery warehouses**: [Shanghai International Energy Exchange — Delivery](https://www.ine.cn/en/services/delivery/)
- **LME warehouse network**: [LME — Approved Warehouses](https://www.lme.com/en/market-data/warehousing)

Data verified as of 2025-Q4. All warehouse locations are approximate (district/city level); exact addresses are available in the official lists.

## Project Structure

```
commodity-warehouse-map/
├── cwm/
│   ├── __init__.py       # Package entry
│   ├── warehouses.py     # Warehouse datasets
│   ├── map.py            # folium map generation
│   └── cli.py            # CLI (cwm map / cwm list)
├── examples/
│   └── basic_map.py
├── tests/
│   └── test_basic.py
├── pyproject.toml
├── LICENSE (MIT)
└── README.md
```

## Contributing

Contributions welcome! Areas where help is especially needed:

- **SHFE warehouse data** — adding SHFE copper/aluminum/lead/zinc delivery warehouses
- **LME Europe & Americas** — expanding beyond Asia
- **Warehouse stock data integration** — pulling live LME warehouse reports
- **Chinese translation** — full zh-CN documentation

Open an issue or PR on [GitHub](https://github.com/hm-chao/commodity-warehouse-map).

## License

MIT — see [LICENSE](LICENSE) for details.

## Author

**HM Chao** — commodities market analyst and developer.

---

<p align="center">
  <sub>Built with ❤️ for the commodities trading community.</sub>
</p>
