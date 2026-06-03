#!/usr/bin/env python3
"""
CWM — Commodity Warehouse Map CLI

Usage:
  cwm map [--exchange INE|LME|all] [--output PATH] [--no-cluster]

Examples:
  cwm map                          # All warehouses → warehouse_map.html
  cwm map -e INE -o ine_map.html   # INE only
  cwm map -e LME -o lme_map.html   # LME only
  cwm list                         # List all warehouses as text table
"""

import argparse
import sys
from .map import create_map, show_ine, show_lme, show_all
from .warehouses import ALL_WAREHOUSES


def cmd_map(args: argparse.Namespace) -> None:
    exchange = args.exchange.lower() if args.exchange else "all"
    output = args.output or f"{exchange}_warehouse_map.html"

    print(f"🌏 Generating {exchange.upper()} warehouse map → {output}")

    if exchange == "ine":
        show_ine(output=output)
    elif exchange == "lme":
        show_lme(output=output)
    else:
        show_all(output=output)

    print(f"✅ Done! Open {output} in your browser.")


def cmd_list(args: argparse.Namespace) -> None:
    exchange = args.exchange
    warehouses = ALL_WAREHOUSES
    if exchange:
        exchange = exchange.upper()
        warehouses = [w for w in warehouses if w["type"] == exchange]

    print(f"{'Exchange':<6} {'Name':<28} {'City':<10} {'Lat':<9} {'Lon':<9}")
    print("-" * 70)
    for w in warehouses:
        print(f"{w['type']:<6} {w['name']:<28} {w['city']:<10} {w['lat']:<9.4f} {w['lon']:<9.4f}")

    print(f"\nTotal: {len(warehouses)} warehouses")


def main():
    parser = argparse.ArgumentParser(
        prog="cwm",
        description="Commodity Warehouse Map — 大宗商品交割仓库地图可视化",
    )
    sub = parser.add_subparsers(dest="command")

    # cwm map
    p_map = sub.add_parser("map", help="Generate interactive map")
    p_map.add_argument("-e", "--exchange", choices=["INE", "LME", "all"], default="all")
    p_map.add_argument("-o", "--output", help="Output HTML file path")
    p_map.set_defaults(func=cmd_map)

    # cwm list
    p_list = sub.add_parser("list", help="List warehouse data")
    p_list.add_argument("-e", "--exchange", choices=["INE", "LME"])
    p_list.set_defaults(func=cmd_list)

    args = parser.parse_args()
    if not args.command:
        parser.print_help()
        sys.exit(1)
    args.func(args)


if __name__ == "__main__":
    main()
