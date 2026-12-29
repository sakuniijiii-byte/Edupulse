#!/usr/bin/env python3
"""Generate Plant Kingdom (NCERT Class XI Ch.3) PPTX deck.
Content: NCERT points from /tmp/pk-scenes.json (scene points + narration chunks as notes).
Images: images/plant-kingdom/ (real NCERT figures 3.1, 3.2, 3.3, 3.5 + textbook plates).
Run: /tmp/pptenv/bin/python scripts/make-plant-kingdom-ppt.py  (needs python-pptx)
"""
import json, os
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "images", "plant-kingdom")
OUT = os.path.join(ROOT, "ppt", "Plant-Kingdom-NCERT.pptx")
SCENES = json.load(open("/tmp/pk-scenes.json", encoding="utf-8"))

BLUE = RGBColor(0x1D, 0x4E, 0x89)
DARK = RGBColor(0x1F, 0x29, 0x37)
GRAY = RGBColor(0x6B, 0x72, 0x80)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LIGHT = RGBColor(0xDB, 0xEA, 0xFE)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]
SLIDE_N = [0]


def clean(t, limit=125):
    t = t.replace("**", "").strip()
    if len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0] + "…"
    return t


def bullets_of(scene_idx, count=7):
    return [clean(p) for p in SCENES[scene_idx]["points"][:count]]


def notes_of(scene_idx):
    return " ".join(c.strip() for c in SCENES[scene_idx]["chunks"])


def add_slide(title, bullets=None, images=None, notes=None, title_size=28):
    SLIDE_N[0] += 1
    s = prs.slides.add_slide(BLANK)
    # title bar
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(1.05))
    bar.fill.solid(); bar.fill.fore_color.rgb = BLUE; bar.line.fill.background()
    bar.shadow.inherit = False
    tf = bar.text_frame; tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.text = title
    p.font.size = Pt(title_size); p.font.bold = True; p.font.color.rgb = WHITE; p.font.name = "Calibri"
    p.alignment = PP_ALIGN.LEFT
    tf.margin_left = Inches(0.55)
    # bullets
    if bullets:
        w = Inches(7.3) if images else Inches(12.2)
        tx = s.shapes.add_textbox(Inches(0.55), Inches(1.35), w, Inches(5.55))
        tf = tx.text_frame; tf.word_wrap = True
        for i, b in enumerate(bullets):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = b
            p.font.size = Pt(16); p.font.color.rgb = DARK; p.font.name = "Calibri"
            p.space_after = Pt(9); p.line_spacing = 1.12
            p.level = 0
    # images right side (fit into box, never overflow slide)
    if images:
        from PIL import Image as _PILImage
        def _fit(path, max_w, max_h):
            with _PILImage.open(path) as _im:
                iw, ih = _im.size
            sc = min(max_w / iw, max_h / ih)
            return iw * sc, ih * sc
        if len(images) == 1:
            _w, _h = _fit(images[0], 4.55, 5.5)
            s.shapes.add_picture(images[0], Inches(8.35 + (4.55 - _w) / 2), Inches(1.3 + (5.5 - _h) / 2), width=Inches(_w), height=Inches(_h))
        else:
            _w1, _h1 = _fit(images[0], 4.55, 2.95)
            s.shapes.add_picture(images[0], Inches(8.35 + (4.55 - _w1) / 2), Inches(1.25), width=Inches(_w1), height=Inches(_h1))
            _w2, _h2 = _fit(images[1], 4.55, 2.55)
            s.shapes.add_picture(images[1], Inches(8.35 + (4.55 - _w2) / 2), Inches(4.35), width=Inches(_w2), height=Inches(_h2))
    # footer
    ft = s.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(9), Inches(0.3))
    fp = ft.text_frame.paragraphs[0]
    fp.text = f"EduPulse · Plant Kingdom · NCERT Class XI Biology Ch.3 · Slide {SLIDE_N[0]}"
    fp.font.size = Pt(10); fp.font.color.rgb = GRAY; fp.font.name = "Calibri"
    if notes:
        s.notes_slide.placeholders[1].text = notes
    return s


def add_table_slide(title, headers, rows, notes=None, col_w=None):
    SLIDE_N[0] += 1
    s = prs.slides.add_slide(BLANK)
    bar = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, Inches(1.05))
    bar.fill.solid(); bar.fill.fore_color.rgb = BLUE; bar.line.fill.background(); bar.shadow.inherit = False
    tf = bar.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.55)
    p = tf.paragraphs[0]; p.text = title
    p.font.size = Pt(28); p.font.bold = True; p.font.color.rgb = WHITE; p.font.name = "Calibri"
    gt = s.shapes.add_table(len(rows) + 1, len(headers), Inches(0.5), Inches(1.45), Inches(12.33), Inches(4.6))
    table = gt.table
    if col_w:
        for i, w in enumerate(col_w):
            table.columns[i].width = Inches(w)
    for j, htxt in enumerate(headers):
        c = table.cell(0, j); c.text = htxt
        for par in c.text_frame.paragraphs:
            par.font.size = Pt(14); par.font.bold = True; par.font.color.rgb = WHITE; par.font.name = "Calibri"
        c.fill.solid(); c.fill.fore_color.rgb = BLUE
    for i, row in enumerate(rows):
        for j, val in enumerate(row):
            c = table.cell(i + 1, j); c.text = val
            for par in c.text_frame.paragraphs:
                par.font.size = Pt(13.5); par.font.color.rgb = DARK; par.font.name = "Calibri"
                if j == 0: par.font.bold = True
            if i % 2 == 1:
                c.fill.solid(); c.fill.fore_color.rgb = RGBColor(0xEF, 0xF6, 0xFF)
    ft = s.shapes.add_textbox(Inches(0.55), Inches(7.08), Inches(9), Inches(0.3))
    fp = ft.text_frame.paragraphs[0]
    fp.text = f"EduPulse · Plant Kingdom · NCERT Class XI Biology Ch.3 · Slide {SLIDE_N[0]}"
    fp.font.size = Pt(10); fp.font.color.rgb = GRAY; fp.font.name = "Calibri"
    if notes:
        s.notes_slide.placeholders[1].text = notes
    return s


# ---- 1. Title slide -------------------------------------------------------
SLIDE_N[0] += 1
s = prs.slides.add_slide(BLANK)
bg = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), prs.slide_width, prs.slide_height)
bg.fill.solid(); bg.fill.fore_color.rgb = BLUE; bg.line.fill.background(); bg.shadow.inherit = False
tx = s.shapes.add_textbox(Inches(0.8), Inches(2.15), Inches(11.7), Inches(3.2))
tf = tx.text_frame; tf.word_wrap = True
p = tf.paragraphs[0]; p.text = "Plant Kingdom"; p.font.size = Pt(54); p.font.bold = True
p.font.color.rgb = WHITE; p.font.name = "Calibri"; p.alignment = PP_ALIGN.CENTER
p = tf.add_paragraph(); p.text = "NCERT Class XI Biology · Chapter 3"
p.font.size = Pt(26); p.font.color.rgb = LIGHT; p.font.name = "Calibri"; p.alignment = PP_ALIGN.CENTER
p.space_before = Pt(14)
p = tf.add_paragraph(); p.text = "Algae → Bryophytes → Pteridophytes → Gymnosperms → Angiosperms"
p.font.size = Pt(20); p.font.color.rgb = WHITE; p.font.name = "Calibri"; p.alignment = PP_ALIGN.CENTER
p.space_before = Pt(22)
p = tf.add_paragraph(); p.text = "EduPulse Lectures · Based fully on NCERT (kebo103) · Figures 3.1–3.5"
p.font.size = Pt(15); p.font.color.rgb = LIGHT; p.font.name = "Calibri"; p.alignment = PP_ALIGN.CENTER
s.notes_slide.placeholders[1].text = notes_of(0)

# ---- 2.. NCERT section slides (bullets from scene points) ------------------
add_slide("Introduction — Classification Systems", bullets_of(0, 8), notes=notes_of(0))
add_slide("Algae — General Characters", bullets_of(1, 7),
          images=[os.path.join(IMG, "fig-3-1.png")], notes=notes_of(1))
add_slide("Algae — Economic Importance & Classification Basis", bullets_of(2, 8), notes=notes_of(2))
add_slide("Chlorophyceae — Green Algae", bullets_of(3, 8), notes=notes_of(3))
add_slide("Phaeophyceae — Brown Algae", bullets_of(4, 8), notes=notes_of(4))
add_slide("Rhodophyceae — Red Algae", bullets_of(5, 8), notes=notes_of(5))

add_table_slide(
    "Table 3.1 — Algae Classes Comparison (NCERT)",
    ["Class", "Pigments", "Stored Food", "Cell Wall", "Flagella"],
    [
        ["Chlorophyceae (Green)", "Chlorophyll a, b", "Starch (in pyrenoids)", "Cellulose + pectose (outer)", "2–8, equal"],
        ["Phaeophyceae (Brown)", "Chl a, c + fucoxanthin", "Laminarin, mannitol", "Cellulosic + algin coating", "2, unequal, lateral"],
        ["Rhodophyceae (Red)", "Chl a, d + r-phycoerythrin", "Floridean starch", "Cellulose + pectin + polysulphate esters", "Absent"],
    ],
    notes=notes_of(5), col_w=[2.5, 2.6, 2.6, 2.7, 1.93])

add_slide("Bryophytes — Liverworts: Marchantia", bullets_of(6, 7),
          images=[os.path.join(IMG, "fig-3-2.jpg")], notes=notes_of(6))
add_slide("Bryophytes — Mosses: Funaria & Sphagnum", bullets_of(7, 8), notes=notes_of(7))
add_slide("Pteridophytes — First Vascular Plants", bullets_of(8, 8),
          images=[os.path.join(IMG, "fig-3-3.jpg")], notes=notes_of(8))
add_slide("Heterospory — Seed Habit ki Neenv", bullets_of(9, 7), notes=notes_of(9))
add_slide("Gymnosperms — Naked Seeds", bullets_of(10, 7),
          images=[os.path.join(IMG, "fig-3-4-habit.jpg"), os.path.join(IMG, "fig-3-4-cone.png")],
          notes=notes_of(10))
add_slide("Angiosperms — Dicots vs Monocots", bullets_of(11, 6),
          images=[os.path.join(IMG, "fig-3-5-chart.jpg")], notes=notes_of(11))

add_table_slide(
    "Life-Cycle Patterns — Ek Nazar Mein",
    ["Pattern", "Dominant Phase", "Meiosis Site", "Examples"],
    [
        ["Haplontic", "Haploid (gametophyte)", "Zygote (zygotic)", "Volvox, Spirogyra + most algae"],
        ["Diplontic", "Diploid (sporophyte)", "Gametangia (gametic)", "Fucus, gymnosperms, angiosperms"],
        ["Haplo-diplontic", "Both multicellular", "Sporangia (sporic)", "Bryophytes, pteridophytes"],
    ],
    notes=notes_of(11), col_w=[2.6, 3.0, 3.1, 3.63])

add_slide("NEET Rapid-Fire — Pakke Facts", [
    "Archegonia wale 3 groups: bryophytes, pteridophytes, gymnosperms (angiosperms mein nahi)",
    "Ploidy: moss protonema n · dicot endosperm 3n · fern prothallus n · meristem 2n",
    "Gemma (Marchantia) n · liverwort ovum n · fern zygote 2n",
    "Brown algae stored food = laminarin / mannitol · Red = floridean starch · Green = starch",
    "Flagella absent sirf red algae mein (Table 3.1)",
    "Heterospory = Selaginella + Salvinia → seed habit ka precursor",
    "Pinus = monoecious (ek ped) · Cycas = dioecious (alag ped) · dono heterospory wale",
    "Agar = Gelidium + Gracilaria · Chlorella = space travellers ka khana",
], notes=notes_of(11))

os.makedirs(os.path.dirname(OUT), exist_ok=True)
prs.save(OUT)
print("saved", OUT, os.path.getsize(OUT), "bytes,", len(prs.slides.__iter__.__self__._sldIdLst), "slides")
