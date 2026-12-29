#!/usr/bin/env python3
"""Plant Kingdom lecture VIDEO from PPT slides (16:9, 720p MP4).
Renders each scene's PPT slide (same layout/content as scripts/make-plant-kingdom-ppt.py),
then draws PPT-first highlight states (dim inactive points, marker on spoken words,
length-weighted pacing like the player) at every word-change event, and encodes
with the voice-05 narration mp3s via ffmpeg (imageio-ffmpeg static binary).
Run: /tmp/pptenv/bin/python scripts/make-pk-video.py
Needs: pillow, imageio-ffmpeg (pip), /tmp/pk-scenes.json, /tmp/pk-dur.json, images/plant-kingdom/.
Output: ppt/Plant-Kingdom-NCERT-Lecture.mp4
"""
import json, os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
import imageio_ffmpeg

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "images", "plant-kingdom")
OUT = os.path.join(ROOT, "ppt", "Plant-Kingdom-NCERT-Lecture.mp4")
WORK = "/tmp/pkvid"
SCENES = json.load(open("/tmp/pk-scenes.json", encoding="utf-8"))
DUR = json.load(open("/tmp/pk-dur.json"))

FF = imageio_ffmpeg.get_ffmpeg_exe()
W, H = 1280, 720
BLUE = (29, 78, 137)
DARK = (31, 41, 55)
GRAY = (107, 114, 128)
WHITE = (255, 255, 255)
F_TITLE = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 33)
F_BULLET = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 21)
F_BULLET_B = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 21)
F_FOOT = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
F_BIG = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 56)
F_SUB = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 27)
F_SMALL = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 19)

# scene idx -> (ppt title, bullet count, [images])
PLAN = [
    ("Introduction — Classification Systems", 8, []),
    ("Algae — General Characters", 7, ["fig-3-1.png"]),
    ("Algae — Economic Importance & Classification Basis", 8, []),
    ("Chlorophyceae — Green Algae", 8, []),
    ("Phaeophyceae — Brown Algae", 8, []),
    ("Rhodophyceae — Red Algae", 8, []),
    ("Bryophytes — Liverworts: Marchantia", 7, ["fig-3-2.jpg"]),
    ("Bryophytes — Mosses: Funaria & Sphagnum", 8, []),
    ("Pteridophytes — First Vascular Plants", 8, ["fig-3-3.jpg"]),
    ("Heterospory — Seed Habit ki Neenv", 7, []),
    ("Gymnosperms — Naked Seeds", 7, ["fig-3-4-habit.jpg", "fig-3-4-cone.png"]),
    ("Angiosperms — Dicots vs Monocots", 6, ["fig-3-5-chart.jpg"]),
]


def clean(t, limit=125):
    t = t.replace("**", "").strip()
    if len(t) > limit:
        t = t[:limit].rsplit(" ", 1)[0] + "…"
    return t


def parse_runs(text):
    """Split point text into (word, bold) tokens honouring ** segments."""
    import re
    segs = re.split(r"(\*\*[^*]+\*\*)", text)
    toks = []
    for seg in segs:
        if not seg:
            continue
        bold = seg.startswith("**")
        inner = seg[2:-2] if bold else seg
        for w in inner.split():
            toks.append([w, bold])
    return toks


def wrap_point(toks, x0, width):
    """Return visual lines: list of list of (word, x0, x1, bold)."""
    lines, cur, x = [], [], x0
    space_w = F_BULLET.getlength(" ")
    for w, bold in toks:
        f = F_BULLET_B if bold else F_BULLET
        ww = f.getlength(w)
        if cur and x + ww > x0 + width:
            lines.append(cur); cur = []; x = x0
        cur.append((w, x, x + ww, bold))
        x += ww + space_w
    if cur:
        lines.append(cur)
    return lines


def fit_image(path, box):
    im = Image.open(path).convert("RGB")
    bw, bh = box[2] - box[0], box[3] - box[1]
    sc = min(bw / im.width, bh / im.height)
    nw, nh = max(1, int(im.width * sc)), max(1, int(im.height * sc))
    im = im.resize((nw, nh), Image.LANCZOS)
    canvas = Image.new("RGB", (bw, bh), WHITE)
    canvas.paste(im, ((bw - nw) // 2, (bh - nh) // 2))
    return canvas


def render_base(si):
    title, npts, imgs = PLAN[si]
    base = Image.new("RGB", (W, H), WHITE)
    d = ImageDraw.Draw(base)
    d.rectangle([0, 0, W, 100], fill=BLUE)
    d.text((34, 30), title, font=F_TITLE, fill=WHITE)
    has_img = len(imgs) > 0
    zx0, zy = 36, 124
    zw = 700 if has_img else 1208
    points = []
    y = zy
    for ptxt in SCENES[si]["points"][:npts]:
        toks = parse_runs(clean(ptxt))
        vlines = wrap_point(toks, zx0, zw)
        rects = []
        for vl in vlines:
            for (w, x0, x1, bold) in vl:
                d.text((x0, y), w, font=(F_BULLET_B if bold else F_BULLET), fill=DARK)
                rects.append((x0, y, x1, y + 27, bold))
            y += 30
        points.append({"band": (zx0 - 12, (rects[0][1] - 4) if rects else y, zx0 + zw + 12, y + 2),
                       "words": rects})
        y += 13
    if len(imgs) == 1:
        base.paste(fit_image(os.path.join(IMG, imgs[0]), (770, 125, 1246, 685)), (770, 125))
    elif len(imgs) == 2:
        base.paste(fit_image(os.path.join(IMG, imgs[0]), (770, 125, 1246, 395)), (770, 125))
        base.paste(fit_image(os.path.join(IMG, imgs[1]), (770, 410, 1246, 685)), (770, 410))
    d.text((34, H - 26), f"EduPulse · Plant Kingdom · NCERT Class XI Biology Ch.3 · Scene {si + 1}/12",
           font=F_FOOT, fill=GRAY)
    return base, points


def word_events(si, points):
    """Even point windows (0..0.97*dur), length-weighted word starts inside."""
    dur = DUR[si]
    n = len(points)
    span = dur * 0.97
    events = []  # (time, point_idx, words_on_in_point)
    times = [0.0]
    per_point_starts = []
    for i, pt in enumerate(points):
        w0 = span * i / n
        wlen = span / n
        words = pt["words"]
        weights = [(r[2] - r[0]) + 1 for r in words]
        tot = sum(weights) or 1
        starts, cum = [], 0
        for wt in weights:
            starts.append(w0 + wlen * (cum / tot) * 0.98)
            cum += wt
        per_point_starts.append(starts)
        times.extend(starts[1:])
        times.append(w0)
    times = sorted(set(round(t, 3) for t in times if 0 <= t < dur))
    for t in times:
        ai = min(n - 1, int((t / span) * n)) if span > 0 else 0
        if t >= span:
            ai = n - 1
        on = sum(1 for s0 in per_point_starts[ai] if s0 <= t + 0.001)
        events.append((t, ai, on))
    return events


def render_state(base, points, active, words_on):
    img = base.copy().convert("RGBA")
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    od = ImageDraw.Draw(ov)
    for i, pt in enumerate(points):
        x0, y0, x1, y1 = pt["band"]
        if i != active:
            od.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(255, 255, 255, 168))
    # bold markers in active point (always), then spoken-word markers stronger
    if 0 <= active < len(points):
        for j, r in enumerate(points[active]["words"]):
            x0, y0, x1, y1, bold = r
            if bold:
                od.rounded_rectangle([x0 - 2, y0 + 3, x1 + 2, y1 - 3], radius=4, fill=(250, 204, 21, 110))
            if j < words_on:
                od.rounded_rectangle([x0 - 2, y0 + 3, x1 + 2, y1 - 3], radius=4, fill=(250, 204, 21, 165))
    out = Image.alpha_composite(img, ov).convert("RGB")
    return out


def title_card():
    img = Image.new("RGB", (W, H), BLUE)
    d = ImageDraw.Draw(img)
    def center(text, font, y, fill):
        tw = d.textlength(text, font=font)
        d.text(((W - tw) / 2, y), text, font=font, fill=fill)
    center("Plant Kingdom", F_BIG, 235, WHITE)
    center("NCERT Class XI Biology · Chapter 3", F_SUB, 325, (219, 234, 254))
    center("Algae → Bryophytes → Pteridophytes → Gymnosperms → Angiosperms", F_SMALL, 385, WHITE)
    center("EduPulse Lectures · Video Lecture", F_SMALL, 425, (219, 234, 254))
    return img


def end_card():
    img = Image.new("RGB", (W, H), BLUE)
    d = ImageDraw.Draw(img)
    def center(text, font, y, fill):
        tw = d.textlength(text, font=font)
        d.text(((W - tw) / 2, y), text, font=font, fill=fill)
    center("Dhanyavaad!", F_BIG, 250, WHITE)
    center("NCERT Exercises Q1–Q11 practice karo · Notes panel se points revise karo", F_SMALL, 340, WHITE)
    center("EduPulse · Plant Kingdom · Full Chapter Complete", F_SMALL, 385, (219, 234, 254))
    return img


def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print("FFMPEG FAIL:", " ".join(cmd[:6]), "\n", r.stderr[-600:])
        sys.exit(1)
    return r


def encode_frames(frame_list, audio_args, out_mp4):
    cmd = [FF, "-y", "-f", "concat", "-safe", "0", "-i", frame_list] + audio_args + [
        "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "128k", "-ar", "44100", "-shortest", out_mp4]
    run(cmd)


def main():
    os.makedirs(WORK, exist_ok=True)
    segdir = os.path.join(WORK, "segs"); os.makedirs(segdir, exist_ok=True)
    segments = []

    # intro (silent 2.5s)
    fdir = os.path.join(WORK, "intro"); os.makedirs(fdir, exist_ok=True)
    fp = os.path.join(fdir, "f000.png"); title_card().save(fp)
    lst = os.path.join(WORK, "intro.txt")
    open(lst, "w").write(f"file '{fp}'\nduration 2.5\nfile '{fp}'\n")
    out = os.path.join(segdir, "00-intro.mp4")
    encode_frames(lst, ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"], out)
    segments.append(out); print("intro done", flush=True)

    for si in range(12):
        base, points = render_base(si)
        events = word_events(si, points)
        dur = DUR[si]
        fdir = os.path.join(WORK, f"s{si+1:02d}"); os.makedirs(fdir, exist_ok=True)
        lines = []
        for k, (t, ai, on) in enumerate(events):
            fp = os.path.join(fdir, f"f{k:04d}.png")
            render_state(base, points, ai, on).save(fp)
            nt = events[k + 1][0] if k + 1 < len(events) else dur + 0.5
            lines.append(f"file '{fp}'\nduration {max(0.05, nt - t):.3f}")
        lines.append(f"file '{os.path.join(fdir, f'f{len(events)-1:04d}.png')}'")
        lst = os.path.join(WORK, f"s{si+1:02d}.txt")
        open(lst, "w").write("\n".join(lines) + "\n")
        mp3 = os.path.join(ROOT, "audio", "lectures", f"plant-kingdom-v1-{si+1:02d}.mp3")
        out = os.path.join(segdir, f"{si+1:02d}-scene.mp4")
        encode_frames(lst, ["-i", mp3, "-af", "apad=pad_dur=0.5"], out)
        segments.append(out)
        print(f"scene {si+1}/12 done ({len(events)} frames)", flush=True)

    # end card (silent 2.5s)
    fdir = os.path.join(WORK, "end"); os.makedirs(fdir, exist_ok=True)
    fp = os.path.join(fdir, "f000.png"); end_card().save(fp)
    lst = os.path.join(WORK, "end.txt")
    open(lst, "w").write(f"file '{fp}'\nduration 2.5\nfile '{fp}'\n")
    out = os.path.join(segdir, "99-end.mp4")
    encode_frames(lst, ["-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100"], out)
    segments.append(out); print("end done", flush=True)

    # final concat (re-encode once)
    flst = os.path.join(WORK, "all.txt")
    open(flst, "w").write("".join(f"file '{s}'\n" for s in segments))
    run([FF, "-y", "-f", "concat", "-safe", "0", "-i", flst,
         "-c:v", "libx264", "-preset", "veryfast", "-crf", "21", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "128k", "-ar", "44100", OUT])
    print("VIDEO SAVED", OUT, os.path.getsize(OUT) // (1024 * 1024), "MB")


if __name__ == "__main__":
    main()
