"""Decode a TopoJSON file (data only) into a compact GeoJSON FeatureCollection."""
import json
import sys

src, dst = sys.argv[1], sys.argv[2]
t = json.load(open(src))
sx, sy = t["transform"]["scale"]
tx, ty = t["transform"]["translate"]

arcs = []
for arc in t["arcs"]:
    x = y = 0
    pts = []
    for dx, dy in arc:
        x += dx
        y += dy
        pts.append([round(x * sx + tx, 2), round(y * sy + ty, 2)])
    arcs.append(pts)

def ring(idx):
    out = []
    for i in idx:
        a = arcs[i] if i >= 0 else arcs[~i][::-1]
        out.extend(a if not out else a[1:])
    return out

feats = []
for g in t["objects"]["countries"]["geometries"]:
    if g["type"] == "Polygon":
        coords = [ring(r) for r in g["arcs"]]
    elif g["type"] == "MultiPolygon":
        coords = [[ring(r) for r in p] for p in g["arcs"]]
    else:
        continue
    feats.append({"type": "Feature",
                  "properties": {"id": g.get("id"), "name": g.get("properties", {}).get("name")},
                  "geometry": {"type": g["type"], "coordinates": coords}})

json.dump({"type": "FeatureCollection", "features": feats}, open(dst, "w"), separators=(",", ":"))
print(len(feats), "features")
