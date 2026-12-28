#!/usr/bin/env python3
"""Generate per-chapter assets for ALL catalogue chapters:

  1. images/chapter-maps/<id>.svg  — a chapter-map diagram (title, topics,
     practice count, weightage) drawn from catalogue metadata.
  2. models/chapters/<id>.obj      — a procedural 3D model per chapter:
     Biology = stylised cell with seeded organelles, Chemistry = seeded
     ball-and-stick molecule, Physics = seeded atom with orbiting electrons.
  3. models/manifest.json          — chapter id -> {model, modelTitle},
     consumed by scripts/generate-ncert-catalogue.mjs.

Deterministic (seeded by chapter id). Flagship chapters keep their
AI-generated 3D-style images; every other chapter gets its map + model.
Run: python3 scripts/generate-chapter-assets.py
     node scripts/generate-ncert-catalogue.mjs
"""
import json
import math
import random
import textwrap
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
MAPS_DIR = ROOT / "images" / "chapter-maps"
MODELS_DIR = ROOT / "models" / "chapters"

SUBJECT_STYLE = {
    "Biology": ("#064e3b", "#10b981", "#059669"),
    "Chemistry": ("#4c1d95", "#8b5cf6", "#7c3aed"),
    "Physics": ("#1e3a8a", "#3b82f6", "#2563eb"),
}


# ---------------- SVG chapter maps ----------------
def chapter_map(ch):
    c1, c2, accent = SUBJECT_STYLE.get(ch["subject"], ("#0f172a", "#334155", "#475569"))
    title_lines = textwrap.wrap(ch["title"], width=30)[:2] or [ch["title"]]
    topics = ch.get("topics", [])[:6]
    pills = []
    col_w, row_h = 432, 62
    for i, t in enumerate(topics):
        x = 48 + (i % 2) * (col_w + 24)
        y = 252 + (i // 2) * (row_h + 16)
        label = t if len(t) <= 38 else t[:37] + "…"
        pills.append(
            f'<rect x="{x}" y="{y}" width="{col_w}" height="{row_h}" rx="16" fill="rgba(255,255,255,0.14)"/>'
            f'<circle cx="{x+34}" cy="{y+31}" r="9" fill="{accent}"/>'
            f'<text x="{x+58}" y="{y+38}" font-family="system-ui,sans-serif" font-size="21" font-weight="600" fill="#ffffff">{escape(label)}</text>'
        )
    title_svg = "".join(
        f'<text x="48" y="{108+i*52}" font-family="system-ui,sans-serif" font-size="46" font-weight="900" fill="#ffffff">{escape(line)}</text>'
        for i, line in enumerate(title_lines)
    )
    ch_label = f"Chapter {ch['chapterNo']}" if ch.get("chapterNo") else "Legacy chapter"
    q_text = f"{ch['practiceQuestions']:,} practice questions" if ch.get("practiceQuestions") else "Reader extracts chapter"
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 540" width="960" height="540">
<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs>
<rect width="960" height="540" fill="url(#g)"/>
<circle cx="880" cy="70" r="190" fill="rgba(255,255,255,0.08)"/>
<circle cx="90" cy="500" r="150" fill="rgba(255,255,255,0.06)"/>
<rect x="48" y="36" width="300" height="38" rx="19" fill="rgba(255,255,255,0.18)"/>
<text x="68" y="62" font-family="system-ui,sans-serif" font-size="19" font-weight="800" letter-spacing="2" fill="#ffffff">{escape((ch['subject'] + ' · Class ' + str(ch['classLevel'])).upper())}</text>
<text x="900" y="150" text-anchor="end" font-family="system-ui,sans-serif" font-size="130" font-weight="900" fill="rgba(255,255,255,0.16)">{escape(str(ch.get('chapterNo') or '•'))}</text>
<text x="48" y="196" font-family="system-ui,sans-serif" font-size="20" font-weight="700" letter-spacing="3" fill="rgba(255,255,255,0.8)">{escape(ch_label.upper())}</text>
{title_svg}
{''.join(pills)}
<text x="48" y="502" font-family="system-ui,sans-serif" font-size="19" font-weight="700" fill="rgba(255,255,255,0.85)">EduPulse chapter map · {escape(q_text)} · NEET weightage: {escape(str(ch.get('weightage','')))}</text>
</svg>
'''


# ---------------- OBJ helpers (compact copy) ----------------
def sphere(center, radius, scale=(1.0, 1.0, 1.0), lat=10, lon=14):
    verts, faces = [], []
    for i in range(lat + 1):
        theta = math.pi * i / lat
        for j in range(lon):
            phi = 2 * math.pi * j / lon
            verts.append((
                radius * scale[0] * math.sin(theta) * math.cos(phi) + center[0],
                radius * scale[1] * math.cos(theta) + center[1],
                radius * scale[2] * math.sin(theta) * math.sin(phi) + center[2],
            ))
    for i in range(lat):
        for j in range(lon):
            a = i * lon + j + 1
            b = i * lon + (j + 1) % lon + 1
            c = (i + 1) * lon + (j + 1) % lon + 1
            d = (i + 1) * lon + j + 1
            faces.append((a, d, c)); faces.append((a, c, b))
    return verts, faces


def cylinder(p1, p2, radius, sides=8):
    axis = tuple(p2[k] - p1[k] for k in range(3))
    length = math.sqrt(sum(v * v for v in axis)) or 1.0
    axis = tuple(v / length for v in axis)
    ref = (0.0, 1.0, 0.0) if abs(axis[1]) < 0.9 else (1.0, 0.0, 0.0)
    u = (axis[1] * ref[2] - axis[2] * ref[1], axis[2] * ref[0] - axis[0] * ref[2], axis[0] * ref[1] - axis[1] * ref[0])
    ul = math.sqrt(sum(v * v for v in u)) or 1.0
    u = tuple(v / ul for v in u)
    v = (axis[1] * u[2] - axis[2] * u[1], axis[2] * u[0] - axis[0] * u[2], axis[0] * u[1] - axis[1] * u[0])
    verts, faces = [], []
    for end in (p1, p2):
        for j in range(sides):
            a = 2 * math.pi * j / sides
            verts.append(tuple(end[k] + radius * (math.cos(a) * u[k] + math.sin(a) * v[k]) for k in range(3)))
    for j in range(sides):
        a, b = j + 1, (j + 1) % sides + 1
        c, d = sides + (j + 1) % sides + 1, sides + j + 1
        faces.append((a, b, c)); faces.append((a, c, d))
    return verts, faces


class Obj:
    def __init__(self):
        self.lines, self.offset = [], 0

    def add(self, group, verts, faces):
        self.lines.append(f"o {group}")
        for v in verts:
            self.lines.append(f"v {v[0]:.4f} {v[1]:.4f} {v[2]:.4f}")
        for f in faces:
            self.lines.append("f " + " ".join(str(self.offset + i) for i in f))
        self.offset += len(verts)


def seeded_rng(ch_id):
    seed = sum((i + 1) * ord(c) for i, c in enumerate(ch_id))
    return random.Random(seed)


def build_biology(rng):
    obj = Obj()
    obj.add("membrane", *sphere((0, 0, 0), 2.3, scale=(rng.uniform(1.05, 1.25), 0.8, 1.0), lat=14, lon=18))
    obj.add("vacuole", *sphere((rng.uniform(-1, -0.3), rng.uniform(-0.4, 0.2), 0), 0.85, scale=(1.3, 0.8, 1.0)))
    obj.add("nucleus", *sphere((rng.uniform(0.7, 1.2), rng.uniform(0.2, 0.6), rng.uniform(-0.3, 0.3)), 0.72))
    for _ in range(5 + rng.randrange(4)):
        while True:
            p = (rng.uniform(-1.7, 1.7), rng.uniform(-1.3, 1.3), rng.uniform(-1.2, 1.2))
            if sum(v * v for v in p) < 3.4:
                break
        obj.add("organelle", *sphere(p, rng.uniform(0.28, 0.45), scale=(rng.uniform(1.0, 1.6), 0.7, 0.8)))
    return obj



def build_chemistry_full(rng):
    obj = Obj()
    origin = (0.0, 0.0, 0.0)
    n = 3 + rng.randrange(4)
    points = []
    for i in range(n):
        theta = rng.uniform(0, 2 * math.pi)
        z = rng.uniform(-0.7, 0.7)
        r = math.sqrt(max(0.0, 1 - z * z))
        points.append((1.25 * r * math.cos(theta), 1.25 * r * math.sin(theta), 1.25 * z))
    obj.add("atomA", *sphere(origin, 0.58, lat=14, lon=18))
    for i, p in enumerate(points):
        obj.add("bond", *cylinder(origin, p, 0.13))
        obj.add("atomB" if i % 2 == 0 else "atomC", *sphere(p, rng.uniform(0.3, 0.42)))
    return obj


def build_physics(rng):
    obj = Obj()
    obj.add("nucleus", *sphere((0, 0, 0), 0.52, lat=14, lon=18))
    for ring, (radius, tilt) in enumerate(((1.45, 0.0), (2.05, 0.9))):
        steps = 16 if ring == 0 else 20
        pts = []
        for i in range(steps):
            a = 2 * math.pi * i / steps
            x, y = radius * math.cos(a), radius * math.sin(a)
            z = y * math.sin(tilt)
            y2 = y * math.cos(tilt)
            pts.append((x, y2, z))
        for p in pts[::4]:
            obj.add("electron", *sphere(p, 0.17, lat=8, lon=10))
        for p in pts:
            obj.add("orbit", *sphere(p, 0.045, lat=6, lon=8))
    return obj


def main():
    catalogue = json.loads((ROOT / "ncert" / "ncert-catalogue.json").read_text(encoding="utf-8"))
    MAPS_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    manifest = {}
    for ch in catalogue["chapters"]:
        cid = ch["id"]
        (MAPS_DIR / f"{cid}.svg").write_text(chapter_map(ch), encoding="utf-8")
        rng = seeded_rng(cid)
        if ch["subject"] == "Biology":
            obj = build_biology(rng)
        elif ch["subject"] == "Chemistry":
            obj = build_chemistry_full(rng)
        else:
            obj = build_physics(rng)
        path = MODELS_DIR / f"{cid}.obj"
        path.write_text("# EduPulse NCERT 3D model — generated by scripts/generate-chapter-assets.py\n"
                        + "\n".join(obj.lines) + "\n", encoding="utf-8")
        manifest[cid] = {
            "model": f"models/chapters/{cid}.obj",
            "modelTitle": f"{ch['title']} — 3D model",
        }
    (ROOT / "models" / "manifest.json").write_text(
        json.dumps(manifest, indent=1, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"{len(manifest)} chapter maps + {len(manifest)} 3D models generated; manifest written.")


if __name__ == "__main__":
    main()
