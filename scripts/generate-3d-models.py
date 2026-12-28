#!/usr/bin/env python3
"""Generate the real 3D models used by the NCERT Library's 3D viewer.

Writes lightweight Wavefront OBJ files (models/*.obj) built from spheres
and cylinders — no external assets:
  - dna-helix.obj        DNA double helix with base-pair rungs
  - water-molecule.obj   H2O ball-and-stick model (104.5 degree bond angle)
  - cell.obj             stylised plant cell: membrane, nucleus, vacuole,
                         chloroplasts and mitochondria

Each part is its own OBJ group (``o name``) so the in-page viewer can
colour parts individually. Regenerate with:  python3 scripts/generate-3d-models.py
"""
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "models"


def sphere(center, radius, scale=(1.0, 1.0, 1.0), lat=12, lon=16):
    verts, faces = [], []
    for i in range(lat + 1):
        theta = math.pi * i / lat
        for j in range(lon):
            phi = 2 * math.pi * j / lon
            x = radius * scale[0] * math.sin(theta) * math.cos(phi) + center[0]
            y = radius * scale[1] * math.cos(theta) + center[1]
            z = radius * scale[2] * math.sin(theta) * math.sin(phi) + center[2]
            verts.append((x, y, z))
    for i in range(lat):
        for j in range(lon):
            a = i * lon + j + 1
            b = i * lon + (j + 1) % lon + 1
            c = (i + 1) * lon + (j + 1) % lon + 1
            d = (i + 1) * lon + j + 1
            faces.append((a, d, c))
            faces.append((a, c, b))
    return verts, faces


def cylinder(p1, p2, radius, sides=10):
    axis = (p2[0] - p1[0], p2[1] - p1[1], p2[2] - p1[2])
    length = math.sqrt(sum(v * v for v in axis)) or 1.0
    axis = tuple(v / length for v in axis)
    ref = (0.0, 1.0, 0.0) if abs(axis[1]) < 0.9 else (1.0, 0.0, 0.0)
    u = (axis[1] * ref[2] - axis[2] * ref[1],
         axis[2] * ref[0] - axis[0] * ref[2],
         axis[0] * ref[1] - axis[1] * ref[0])
    ul = math.sqrt(sum(v * v for v in u)) or 1.0
    u = tuple(v / ul for v in u)
    v = (axis[1] * u[2] - axis[2] * u[1],
         axis[2] * u[0] - axis[0] * u[2],
         axis[0] * u[1] - axis[1] * u[0])
    verts, faces = [], []
    for end in (p1, p2):
        for j in range(sides):
            a = 2 * math.pi * j / sides
            verts.append(tuple(end[k] + radius * (math.cos(a) * u[k] + math.sin(a) * v[k])
                               for k in range(3)))
    for j in range(sides):
        a = j + 1
        b = (j + 1) % sides + 1
        c = sides + (j + 1) % sides + 1
        d = sides + j + 1
        faces.append((a, b, c))
        faces.append((a, c, d))
    return verts, faces


class Obj:
    def __init__(self):
        self.lines = []
        self.offset = 0

    def add(self, group, verts, faces):
        self.lines.append(f"o {group}")
        for v in verts:
            self.lines.append(f"v {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}")
        for f in faces:
            self.lines.append("f " + " ".join(str(self.offset + i) for i in f))
        self.offset += len(verts)


def build_dna():
    obj = Obj()
    steps, radius, height = 22, 1.15, 5.0
    pts_a, pts_b = [], []
    for i in range(steps):
        y = -height + (2 * height) * i / (steps - 1)
        a = y * 0.62
        pts_a.append((math.cos(a) * radius, y, math.sin(a) * radius))
        pts_b.append((math.cos(a + math.pi) * radius, y, math.sin(a + math.pi) * radius))
    for p in pts_a:
        obj.add("strandA", *sphere(p, 0.34))
    for p in pts_b:
        obj.add("strandB", *sphere(p, 0.34))
    for pa, pb in zip(pts_a, pts_b):
        obj.add("rungs", *cylinder(pa, pb, 0.1, sides=8))
    return obj


def build_water():
    obj = Obj()
    origin = (0.0, 0.0, 0.0)
    half = math.radians(104.5 / 2)
    h1 = (math.sin(half) * 1.15, math.cos(half) * 1.15, 0.0)
    h2 = (-math.sin(half) * 1.15, math.cos(half) * 1.15, 0.0)
    obj.add("bond", *cylinder(origin, h1, 0.14))
    obj.add("bond", *cylinder(origin, h2, 0.14))
    obj.add("oxygen", *sphere(origin, 0.62, lat=16, lon=20))
    obj.add("hydrogen", *sphere(h1, 0.36, lat=14, lon=18))
    obj.add("hydrogen", *sphere(h2, 0.36, lat=14, lon=18))
    return obj


def build_cell():
    obj = Obj()
    obj.add("membrane", *sphere((0, 0, 0), 2.4, scale=(1.15, 0.78, 1.0), lat=18, lon=24))
    obj.add("vacuole", *sphere((-0.75, -0.1, -0.2), 0.95, scale=(1.35, 0.8, 1.0)))
    obj.add("nucleus", *sphere((1.15, 0.4, 0.3), 0.8))
    obj.add("nucleolus", *sphere((1.35, 0.5, 0.45), 0.36))
    for pos in ((1.9, -0.9, 0.8), (-1.8, 1.0, 0.6), (-1.4, -1.2, -0.5), (0.4, 1.35, -0.7)):
        obj.add("chloroplast", *sphere(pos, 0.42, scale=(1.5, 0.55, 0.85)))
    for pos in ((1.2, -1.35, -0.4), (-2.0, -0.3, 0.9), (0.1, -0.9, 1.3)):
        obj.add("mitochondrion", *sphere(pos, 0.4, scale=(1.8, 0.7, 0.7)))
    return obj


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for name, builder in (("dna-helix", build_dna), ("water-molecule", build_water), ("cell", build_cell)):
        obj = builder()
        path = OUT / f"{name}.obj"
        path.write_text("# EduPulse NCERT 3D model — generated by scripts/generate-3d-models.py\n"
                        + "\n".join(obj.lines) + "\n", encoding="utf-8")
        print(f"{path}: {len(obj.lines)} lines, {obj.offset} vertices")


if __name__ == "__main__":
    main()
