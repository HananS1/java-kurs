#!/usr/bin/env python3
"""Animierte Kreise und Pfeile als PNG-Sequenz (mit Transparenz) fuer ffmpeg-Overlays.

Stile:
  Kreise: circle_red (wird gezeichnet + pulsiert), circle_yellow (handgemalt, wackelt),
          circle_glow (weisser Leuchtring, ploppt rein + pulsiert)
  Pfeile: arrow_red (gerade, fliegt rein + federt), arrow_yellow (gebogen, wird gezeichnet + federt),
          arrow_white (handgemalt, wird gezeichnet + wackelt)
Position: Kreis -> Mittelpunkt (x,y); Pfeil -> Spitze (x,y). angle = Richtung, in die der Pfeil zeigt
(0 = rechts, 90 = unten, 180 = links, 270 = oben).
"""
import math, os, random
from PIL import Image, ImageDraw, ImageFilter

FPS = 30
COLORS = {"red": (255, 40, 40, 255), "yellow": (255, 214, 0, 255), "white": (255, 255, 255, 255), "cyan": (0, 210, 255, 255), "green": (60, 230, 90, 255)}
BLACK = (0, 0, 0, 255)

def ease_out(p):
    return 1 - (1 - min(max(p, 0), 1)) ** 3

def _ring_points(cx, cy, r, p, wobble=0.0, seed=1, loops=1.0):
    rnd = random.Random(seed)
    n = 120
    noise = [rnd.uniform(-1, 1) for _ in range(8)]
    pts = []
    total = int(n * loops * p) + 1
    for i in range(total):
        a = -math.pi / 2 + 2 * math.pi * i / n
        w = sum(noise[k] * math.sin((k + 1) * a + k) for k in range(8)) / 8
        rr = r * (1 + wobble * w + (0.04 * i / n if loops > 1 else 0))
        pts.append((cx + rr * math.cos(a) * 1.08, cy + rr * math.sin(a)))
    return pts

def circle_frame(style, size, f, n):
    S = int(size * 1.4)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    t = f / FPS
    r0 = size / 2
    if style == "circle_red":
        p = ease_out(f / 8)
        r = r0 * (1 + 0.05 * math.sin(2 * math.pi * 2.2 * t) * (f > 8))
        pts = _ring_points(c, c, r, p)
        if len(pts) > 1:
            d.line(pts, fill=BLACK, width=max(6, size // 16), joint="curve")
            d.line(pts, fill=COLORS["red"], width=max(4, size // 26), joint="curve")
    elif style == "circle_yellow":
        p = ease_out(f / 10)
        jitter = 0.03 * math.sin(2 * math.pi * 6 * t)
        pts = _ring_points(c, c, r0 * (1 + jitter), p, wobble=0.12, seed=7, loops=1.25)
        if len(pts) > 1:
            d.line(pts, fill=BLACK, width=max(6, size // 15), joint="curve")
            d.line(pts, fill=COLORS["yellow"], width=max(4, size // 24), joint="curve")
    else:  # circle_glow
        if f < 6:
            k = [0.3, 0.6, 0.95, 1.12, 1.05, 1.0][f]
        else:
            k = 1 + 0.06 * math.sin(2 * math.pi * 1.8 * t)
        r = r0 * k
        glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glow)
        gd.ellipse((c - r, c - r, c + r, c + r), outline=(255, 255, 255, 200), width=max(10, size // 10))
        glow = glow.filter(ImageFilter.GaussianBlur(size / 25))
        im.alpha_composite(glow)
        d = ImageDraw.Draw(im)
        d.ellipse((c - r, c - r, c + r, c + r), outline=COLORS["white"], width=max(4, size // 30))
    return im

def _arrow_shape(L, W, curved, p):
    """Pfeil zeigt nach rechts, Spitze bei (0,0). Gibt Schaft-Punkte und Spitzen-Polygon zurueck."""
    head = W * 2.6
    if curved:
        # Bezier von hinten-oben zur Spitze
        P0, P1, P2 = (-L, -L * 0.55), (-L * 0.35, -L * 0.6), (-head * 0.6, 0)
        steps = max(2, int(40 * p))
        shaft = []
        for i in range(steps + 1):
            u = i / 40
            x = (1 - u) ** 2 * P0[0] + 2 * (1 - u) * u * P1[0] + u * u * P2[0]
            y = (1 - u) ** 2 * P0[1] + 2 * (1 - u) * u * P1[1] + u * u * P2[1]
            shaft.append((x, y))
    else:
        start = -L
        end = -head * 0.6
        shaft = [(start, 0), (start + (end - start) * max(p, 0.05), 0)]
    tip = [(0, 0), (-head, -head * 0.6), (-head * 0.75, 0), (-head, head * 0.6)] if p >= 0.95 else None
    return shaft, tip

def block_arrow_frame(style, size, angle, f, n):
    """Neuer Stil: dicker, gefuellter Block-Pfeil (cyan/gruen) mit weissem + schwarzem Rand, ploppt rein und wippt."""
    S = int(size * 2.4)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    t = f / FPS
    pop = 0.55 + 0.45 * ease_out(f / 6) + (0.12 * math.sin(math.pi * min(f / 9, 1)) if f < 9 else 0)
    L = size * pop
    W = size * 0.17 * pop
    head = size * 0.42 * pop
    back = abs(math.sin(2 * math.pi * 2.0 * t)) * size * 0.08 * (f >= 9)
    pts = [(0, 0), (-head, -head * 0.75), (-head, -W / 2), (-L, -W / 2), (-L, W / 2), (-head, W / 2), (-head, head * 0.75)]
    pts = [(c + x - back, c + y) for x, y in pts]
    col = COLORS["cyan" if style == "arrow_block" else "green"]
    ring = pts + [pts[0]]
    ow = max(6, int(size * 0.075)); iw = max(3, int(size * 0.035))
    d.line(ring, fill=BLACK, width=ow * 2, joint="curve")
    for q in pts: d.ellipse([q[0] - ow, q[1] - ow, q[0] + ow, q[1] + ow], fill=BLACK)
    d.line(ring, fill=COLORS["white"], width=iw * 2, joint="curve")
    for q in pts: d.ellipse([q[0] - iw, q[1] - iw, q[0] + iw, q[1] + iw], fill=COLORS["white"])
    d.polygon(pts, fill=col)
    return im.rotate(-angle, resample=Image.BICUBIC, center=(c, c))

def swing_frame(o, size, f, n):
    """Wie beim Konkurrenten: roter Block-Pfeil mit schwarzem Rand, schwingt im BOGEN auf das Ziel
    (dreht sich um die Spitze von angle_from nach angle), wippt leicht, faehrt am Ende zurueck und blendet aus."""
    angle = o.get("angle", 90); a0 = o.get("angle_from", angle + 55)
    k = ease_out(min(f / 12, 1)); ang = a0 + (angle - a0) * k
    S = int(size * 2.6); im = Image.new("RGBA", (S, S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = S / 2
    t = f / FPS
    enter = (1 - ease_out(min(f / 8, 1))) * size * 0.9
    exit_p = max(0, (f - (n - 8)) / 8)
    back = enter + abs(math.sin(2 * math.pi * 1.8 * t)) * size * 0.07 * (f >= 12) + exit_p * size * 0.8
    L = size; W = size * 0.2; head = size * 0.45
    pts = [(0, 0), (-head, -head * 0.8), (-head, -W / 2), (-L, -W / 2), (-L, W / 2), (-head, W / 2), (-head, head * 0.8)]
    pts = [(c + x - back, c + y) for x, y in pts]
    ow = max(5, int(size * 0.05))
    d.line(pts + [pts[0]], fill=BLACK, width=ow * 2, joint="curve")
    for q in pts: d.ellipse([q[0] - ow, q[1] - ow, q[0] + ow, q[1] + ow], fill=BLACK)
    d.polygon(pts, fill=COLORS["red"])
    im = im.rotate(-ang, resample=Image.BICUBIC, center=(c, c))
    if exit_p > 0:
        a = im.split()[3].point(lambda v: int(v * (1 - exit_p))); im.putalpha(a)
    return im

def arrow_frame(style, size, angle, f, n):
    if style in ("arrow_block", "arrow_green"):
        return block_arrow_frame(style, size, angle, f, n)
    S = int(size * 2.4)
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    c = S / 2
    t = f / FPS
    L = size
    W = max(8, size // 9)
    curved = style == "arrow_yellow"
    color = COLORS["yellow" if curved else ("white" if style == "arrow_white" else "red")]
    if style == "arrow_red":
        p = 1.0
        back = (1 - ease_out(f / 6)) * size * 0.9 + abs(math.sin(2 * math.pi * 2.5 * t)) * size * 0.12 * (f >= 6)
    else:
        p = ease_out(f / 9)
        back = abs(math.sin(2 * math.pi * 2.2 * t)) * size * 0.10 * (f >= 9)
    shaft, tip = _arrow_shape(L, W, curved, p)
    wig = (math.sin(2 * math.pi * 5 * t) * size * 0.02) if style == "arrow_white" else 0
    def tr(pt):
        return (c + pt[0] - back, c + pt[1] + wig)
    shaft_t = [tr(q) for q in shaft]
    d.line(shaft_t, fill=BLACK, width=W + 10, joint="curve")
    if tip:
        d.polygon([tr(q) for q in tip], fill=BLACK)
        # Kontur der Spitze dicker
        tip_big = [(q[0] * 1.18 + 4, q[1] * 1.18) for q in tip]
        d.polygon([tr(q) for q in tip_big], fill=BLACK)
    d.line(shaft_t, fill=color, width=W, joint="curve")
    if tip:
        d.polygon([tr(q) for q in tip], fill=color)
    return im.rotate(-angle, resample=Image.BICUBIC, center=(c, c))

_EMOJI_FONT = "/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf"

def emoji_frame(char, size, f, n):
    """Emoji-Sticker (Meme-Stil): ploppt mit Ueberschwingen rein, wackelt leicht."""
    from PIL import ImageFont
    font = ImageFont.truetype(_EMOJI_FONT, 109)
    base = Image.new("RGBA", (160, 160), (0, 0, 0, 0))
    ImageDraw.Draw(base).text((80, 80), char, font=font, embedded_color=True, anchor="mm")
    bb = base.getbbox() or (0, 0, 160, 160); base = base.crop(bb)
    p = f / 8.0
    sc = (0.3 + 0.9 * ease_out(p) - 0.2 * max(0, p - 1) * (p < 1.6)) if p < 1.6 else 1.0
    s = max(4, int(size * sc))
    im = base.resize((s, int(s * base.height / base.width)), Image.LANCZOS)
    ang = math.sin(2 * math.pi * 3 * f / FPS) * 8
    S = int(size * 1.6)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    out.alpha_composite(im.rotate(ang, resample=Image.BICUBIC, expand=True) if False else im, ((S - im.width) // 2, (S - im.height) // 2))
    return out.rotate(ang, resample=Image.BICUBIC)

def render(o, out_dir):
    """o: dict mit style, start, end, size, angle. Schreibt out_dir/f0001.png ... und gibt (w,h) zurueck."""
    os.makedirs(out_dir, exist_ok=True)
    n = max(1, round((o["end"] - o["start"]) * FPS))
    size = o.get("size", 380 if o["style"].startswith("circle") else 230)
    for f in range(n):
        if o["style"] == "emoji":
            im = emoji_frame(o["char"], size, f, n)
        elif o["style"].startswith("circle"):
            im = circle_frame(o["style"], size, f, n)
        else:
            im = swing_frame(o, size, f, n) if o["style"] == "arrow_swing" else arrow_frame(o["style"], size, o.get("angle", 45), f, n)
        im.save(os.path.join(out_dir, f"f{f + 1:04d}.png"))
    return im.size


def render_follow(o, path, out_dir, W=1080, H=1920):
    """Kreis/Pfeil folgt einem Pfad (Liste von (cx,cy,scale) pro Bild) – Vollbild-PNGs, Position 0:0."""
    os.makedirs(out_dir, exist_ok=True)
    tx0, ty0, _ = path[0]
    style = o["style"]
    size = o.get("size", 380 if style.startswith("circle") else 230)
    # Pfeil: fester Versatz Spitze -> Ziel (wie beim Start gesetzt)
    off = (o["x"] - tx0, o["y"] - ty0)
    for f, (cx, cy, sc) in enumerate(path):
        canvas = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        if style.startswith("circle"):
            s = int(size * sc)
            sp = circle_frame(style, s, f, len(path))
            px, py = cx, cy
        else:
            sp = swing_frame(o, size, f, len(path)) if style == "arrow_swing" else arrow_frame(style, size, o.get("angle", 45), f, len(path))
            px, py = cx + off[0] * sc, cy + off[1] * sc
        canvas.alpha_composite(sp, (int(px - sp.width / 2), int(py - sp.height / 2)))
        canvas.save(os.path.join(out_dir, f"f{f + 1:04d}.png"), compress_level=1)
