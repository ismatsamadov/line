# SPDX-FileCopyrightText: 2026 Ismat Samadov
# SPDX-License-Identifier: PolyForm-Noncommercial-1.0.0

"""Draw the route frequency tradeoff and the walking-access gap in the README, as still
pictures. Run python3 animations/service_decisions.py. Uses only the committed Baku inputs.
"""

import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(ROOT))

from busnet.geo import PROJ, haversine_m
from busnet.graph import StopIndex
from busnet.inputs import load_inputs
from busnet.walking import load_walk_network
from draw import Canvas, text_width
from impact_charts import BLUE, GREEN, INK, MUTED, PAPER, RULE, rows
from station_access import AREA_M, STOP_M

W = 900
RUST, GREY = "#a84d2f", "#89938d"


def departure_clock():
    routes = {r["route"]: r for r in rows(ROOT / "output/redesign/routes.csv")}
    c = Canvas(W, 425, PAPER)
    c.text(30, 35, "BAKU   /   TWO HOURS OF SERVICE", 14, GREEN)
    c.text(30, 85, "More buses on 595, fewer on 54", 31, INK)
    c.text(30, 116, "Each mark is a bus leaving. Both timetables start at minute zero.", 15, MUTED)
    left, right, minutes = 352, 770, 120
    for route, top in [("595", 165), ("54", 270)]:
        c.text(30, top, "Route " + route, 22, INK)
        for offset, label, field, colour in [(4, "Today", "headway_min_before", BLUE),
                                             (43, "Redesign", "headway_min_after", RUST)]:
            y = top + offset
            interval = float(routes[route][field])
            c.text(left - 18, y + 3, label, 14, MUTED, align="right")
            c.line([(left, y), (right, y)], 1, RULE)
            departures = math.ceil(minutes / interval)             # from minute 0 up to, not including, 120
            for k in range(departures):
                x = left + (right - left) * k * interval / minutes
                c.line([(x, y - 9), (x, y + 9)], 4, colour)
            c.text(right + 16, y + 5, f"{departures} buses", 14, INK)
        c.text(30, top + 32, f"every {float(routes[route]['headway_min_before']):.0f} → "
               f"{float(routes[route]['headway_min_after']):.0f} min", 15, MUTED)
    for t in range(0, minutes + 1, 30):
        c.text(left + (right - left)*t/minutes, 355, f"{t} min", 13, MUTED, align="center")
    c.text(30, 400, "Buses evenly spaced  /  Route 595 has passenger counts, route 54 has none", 14, MUTED)
    return c.write_png(HERE / "departure-clock.png")


def walking_maps():
    station = next(r for r in rows(ROOT / "data/metro/stations.csv") if r["station"] == "Gənclik")
    centre = float(station["lat"]), float(station["lon"])
    cx, cy = PROJ.to_xy(*centre)
    inputs = load_inputs(ROOT, ROOT / "busnet.toml", split=True)
    stops = [inputs.network.stops[k] for k in inputs.network.served_stop_ids()]
    zones = [z for z in inputs.zones if haversine_m(*centre, *z[:2]) <= AREA_M]
    points = [(lat, lon) for lat, lon, _ in zones]
    index = StopIndex(stops)
    line = [hit[0] if (hit := index.nearest(*pt, max_m=STOP_M)) else math.inf for pt in points]
    graph, _ = load_walk_network(inputs.data["walk_network"])
    walks = graph.walk_distances(points, [(s.lat, s.lon) for s in stops], cutoff=STOP_M)
    population = sum(z[2] for z in zones)
    c = Canvas(W, 555, PAPER)
    c.text(28, 35, "BAKU   /   NEIGHBOURHOOD ACCESS", 14, GREEN)
    c.text(871, 35, f"Within {STOP_M} m", 16, INK, align="right")
    c.text(28, 86, "The same homes, two different maps", 28, INK)
    c.text(28, 118, "Homes within 1 km of Ganjlik metro, and their distance to the nearest bus stop", 14, MUTED)
    scale = 0.127
    mid_y = 313
    # Clip at a square slightly outside the 1 km study circle. The map depicts
    # the walkable network only.
    def offset(x, y):
        return (x-cx)*scale, (cy-y)*scale

    centers = [221, 679]
    for x in centers:
        c.rect(x-172, mid_y-133, x+172, mid_y+133, "#e5ebe2")
    streets = c.mask()
    for u, v in zip(graph.eu, graph.ev):
        dx, dy = offset(graph.xs[u], graph.ys[u])
        ex, ey = offset(graph.xs[v], graph.ys[v])
        if max(abs(dx), abs(ex)) <= 170 and max(abs(dy), abs(ey)) <= 131:
            for x in centers:
                streets.segment(x+dx, mid_y+dy, x+ex, mid_y+ey, 0.48)
    c.paint(streets, "#bccac2")
    for x, title in zip(centers, ["STRAIGHT LINE", "WALKING ON STREETS"]):
        c.text(x, 161, title, 17, INK, align="center")
        ring = [(x+AREA_M*scale*math.cos(a*math.pi/90), mid_y+AREA_M*scale*math.sin(a*math.pi/90))
                for a in range(181)]
        c.line(ring, 1, MUTED)
    coords = [offset(*PROJ.to_xy(*p)) for p in points]
    for x, distances, colour in zip(centers, (line, walks), (BLUE, GREEN)):
        covered = 0
        for (dx, dy), (_, _, people), distance in zip(coords, zones, distances):
            reached = distance <= STOP_M
            if reached:
                covered += people
            c.disc(x+dx, mid_y+dy, 4.1, colour if reached else GREY)
        c.text(x, 475, f"{covered/population:.0%} of residents", 22, INK, align="center")
    x = 28
    for colours, label in [((BLUE, GREEN), f"a bus stop within {STOP_M} m"), ((GREY,), f"farther than {STOP_M} m")]:
        for colour in colours:
            c.disc(x + 4, 506, 4.1, colour)
            x += 12
        c.text(x + 2, 511, label, 13, INK)
        x += 2 + text_width(label, 13) + 28
    c.text(28, 535, "Each dot is a sample of where people live  /  Kontur, AYNA, (c) OpenStreetMap contributors", 13, MUTED)
    return c.write_png(HERE / "ganjlik-walk.png")


if __name__ == "__main__":
    for name, draw_picture in [("departure-clock.png", departure_clock), ("ganjlik-walk.png", walking_maps)]:
        print(f"{name}: {draw_picture() / 1e3:.0f} kB")
