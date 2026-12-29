# Are places reported flooded closer to mapped channels than neighbourhoods in general?
# Written by Claude (AI). Run it in the same folder as the three data files it reads.
import json, csv
import numpy as np

def load(name):
    with open(name, encoding="utf-8") as f:
        return json.load(f)["features"]

# Turn degrees into metres (a good approximation across one city)
KX, KY = 111320 * np.cos(np.radians(24.9)), 110700

# Every mapped channel, cut into short straight pieces
CHANNELS = {"stream", "drain", "river", "canal", "ditch", "tidal_channel"}
pieces = []
for f in load("drains_roads_2026-12-30.geojson"):
    if f["properties"].get("waterway") in CHANNELS:
        g = f["geometry"]
        lines = [g["coordinates"]] if g["type"] == "LineString" else g["coordinates"]
        for line in lines:
            for a, b in zip(line, line[1:]):
                pieces.append((a[0] * KX, a[1] * KY, b[0] * KX, b[1] * KY))
ax, ay, bx, by = np.array(pieces).T

def metres_to_channel(lat, lon):
    px, py = lon * KX, lat * KY
    dx, dy = bx - ax, by - ay
    t = np.clip(((px - ax) * dx + (py - ay) * dy) / np.maximum(dx * dx + dy * dy, 1e-9), 0, 1)
    return np.sqrt((px - ax - t * dx) ** 2 + (py - ay - t * dy) ** 2).min()

# Flood places that were matched to one point
with open("place_locations.csv", encoding="utf-8") as f:
    flood = np.array([metres_to_channel(float(r["lat"]), float(r["lon"]))
                      for r in csv.DictReader(f) if r["status"] == "matched"])

# Baseline: all named suburbs and neighbourhoods in the urban box
base = []
for f in load("places_2026-12-30.geojson"):
    p = f["properties"]
    lon, lat = f["geometry"]["coordinates"][:2]
    if p.get("place") in ("suburb", "neighbourhood") and p.get("name"):
        if 24.75 <= lat <= 25.10 and 66.85 <= lon <= 67.35:
            base.append(metres_to_channel(lat, lon))
base = np.array(base)

# Random test: how often are randomly picked neighbourhoods just as close?
rng = np.random.default_rng(1)
random_medians = np.array([np.median(rng.choice(base, len(flood), replace=False))
                           for _ in range(20000)])

print("Flood places:", len(flood), "| median metres:", round(np.median(flood)))
print("Baseline places:", len(base), "| median metres:", round(np.median(base)))
print("Random picks at least as close:", f"{np.mean(random_medians <= np.median(flood)):.0%}")
