# SPDX-FileCopyrightText: 2026 Ismat Samadov
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Build the two README charts from the published Baku result tables, as still pictures.

Run python3 animations/impact_charts.py from the repository root. The fuel value uses
250 equivalent weekdays at 1.10 AZN per diesel-equivalent litre (Azerbaijan Tariff
Council retail benchmark effective 1 January 2026, linked in README).
"""

import csv
from pathlib import Path

from draw import Canvas, mix, text_width

HERE = Path(__file__).resolve().parent
OUTPUT = HERE.parent / "output"
W = 900
PAPER, INK, MUTED = "#f5f2e9", "#123932", "#49665e"
RULE, GREEN, BLUE, GOLD = "#c4d1c5", "#007857", "#2a78d6", "#e7ad43"
DAYS, PRICE = 250, 1.10


def rows(path):
    with path.open(encoding="utf-8-sig", newline="") as src:
        return list(csv.DictReader(src))


def page(height, section, title, source):
    canvas = Canvas(W, height, PAPER)
    canvas.rect(0, 0, W, 6, GREEN)
    canvas.text(34, 39, "LINE   /   BAKU", 14, GREEN)
    canvas.text(W - 34, 39, section, 14, MUTED, align="right")
    canvas.text(34, 95, title, 32, INK)
    canvas.line([(34, height - 45), (W - 34, height - 45)], 1, RULE)
    canvas.text(34, height - 20, source, 12, MUTED)
    return canvas


def bar(canvas, x0, x1, y0, y1, colour, r=4):
    """A bar from x0, square there, to x1, where its corners are rounded."""
    x1 = round(x1)
    mask = canvas.mask().rect(x0, y0, x1 - r, y1).rect(x1 - r, y0 + r, x1, y1 - r)
    canvas.paint(mask.disc(x1 - r, y0 + r, r).disc(x1 - r, y1 - r, r), colour)


def fuel_value():
    data = rows(OUTPUT / "redesign" / "impact.csv")
    savings = {row["measure"]: -float(row["fewer_buses_change"]) for row in data}
    litres, tonnes = savings["Fuel a day"], savings["CO2 a day"]
    c = page(410, f"SAME TRIP TIMES, {savings['Buses in service']:.0f} FEWER BUSES", "What is the fuel saving worth?",
             "Model estimate, before any costs  /  Baku results table  /  diesel at its January 2026 retail price")
    c.text(34, 133, f"{litres:,.0f} litres a weekday  ×  {PRICE:.2f} AZN a litre  ×  {DAYS} weekdays", 18, MUTED)
    for x, label, year, day in [
            (34, "FUEL MONEY SAVED IN A YEAR", f"{litres * PRICE * DAYS:,.0f} AZN", f"{litres * PRICE:,.0f} AZN a weekday"),
            (470, "CO2 KEPT OUT OF THE AIR IN A YEAR", f"{tonnes * DAYS:,.0f} tonnes", f"{tonnes:,.0f} tonnes a weekday")]:
        c.text(x, 200, label, 14, GREEN)
        c.text(x, 262, year, 38, INK)
        c.text(x, 320, day, 17, MUTED)
    c.line([(34, 288), (W - 34, 288)], 1, RULE)
    return c.write_png(HERE / "fuel-value.png")


def walking_access():
    data = rows(OUTPUT / "robustness" / "coverage_walk.csv")
    people = float(data[0]["population_within_line"]) / float(data[0]["share_line"])
    c = page(540, "WALKING TO THE BUS", "How far is the walk to a bus stop?",
             f"{people / 1e6:.2f} million residents  /  Kontur Population  /  (c) OpenStreetMap contributors  /  AYNA")
    c.text(34, 128, "Share of residents who live this close to a stop, measured two ways", 16, MUTED)
    x = 34
    for colour, label in [(BLUE, "Straight line (a circle on the map)"), (GREEN, "Walking on real streets and paths")]:
        bar(c, x, x + 16, 153, 167, colour)
        c.text(x + 24, 166, label, 15, INK)
        x += 24 + text_width(label, 15) + 40
    left, right, top, pitch = 150, 790, 192, 50
    for k, row in enumerate(data):
        y = top + k * pitch
        radius = int(row["radius_m"])
        if radius == 400:
            c.rect(24, y - 8, W - 24, y + 40, mix(PAPER, GOLD, 0.16))
        c.text(34, y + 24, f"{radius:,} m", 18, INK, 1.8 if radius == 400 else 1.3)
        for y0, field, colour in [(y, "share_line", BLUE), (y + 18, "share_walk", GREEN)]:
            share = float(row[field])
            end = left + (right - left) * share
            bar(c, left, end, y0, y0 + 14, colour)
            c.text(end + 10, y0 + 12, f"{share:.0%}", 14, INK)
    c.line([(left, top - 10), (left, top + len(data) * pitch - 12)], 1, MUTED)
    gap = next(float(r["population_within_line_not_walk"]) for r in data if r["radius_m"] == "400")
    c.text(34, 472, f"At 400 m, {gap:,.0f} people look close to a stop on a map but have a longer walk", 14, INK)
    return c.write_png(HERE / "walking-access.png")


if __name__ == "__main__":
    for name, draw_chart in [("fuel-value.png", fuel_value), ("walking-access.png", walking_access)]:
        print(f"{name}: {draw_chart() / 1e3:.0f} kB")
