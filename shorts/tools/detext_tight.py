#!/usr/bin/env python3
"""Mittige Wort-Untertitel (bunt/weiss mit schwarzem Rand) MOEGLICHST UNSICHTBAR entfernen.
Statt eines ganzen Balkens wird pro Bild nur die Schrift selbst (Buchstaben + Rand) maskiert,
und zwar nur im zusammenhaengenden Wortblock um die Bildmitte. Fuellung: Navier-Stokes-Inpainting,
danach nur innerhalb der Maske leicht weichgezeichnet -> keine sichtbaren Balken.
Aufruf: python3 detext_tight.py src.mp4 out.mp4 y0 y1 [t_end]
"""
import subprocess, sys
import cv2, numpy as np


def word_span(txt, cx, gap=34):
    cols = txt.sum(0) > 3
    if not cols[max(0, cx - 150):cx + 150].any():
        return None
    def edge(step):
        x = cx; last = cx; miss = 0
        while 0 <= x < len(cols):
            if cols[x]: last = x; miss = 0
            else:
                miss += 1
                if miss > gap: break
            x += step
        return last
    l, r = edge(-1), edge(1)
    half = min(cx - l, r - cx) + 30          # Untertitel sind zentriert -> symmetrisch kappen
    return max(0, cx - half), min(len(cols) - 1, cx + half)


def main(src, out, y0, y1, t_end=None):
    y0, y1 = int(y0), int(y1); t_end = float(t_end) if t_end else 1e9
    cap = cv2.VideoCapture(src)
    W = int(cap.get(3)); H = int(cap.get(4)); fps = cap.get(5); cx = W // 2
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?",
                          "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", out],
                         stdin=subprocess.PIPE)
    f = 0
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        if f / fps <= t_end:
            band = fr[y0:y1]
            g = cv2.cvtColor(band, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(band, cv2.COLOR_BGR2HSV)
            dark = (g < 50).astype(np.uint8)
            fill = ((g > 205) | ((hsv[..., 1] > 130) & (hsv[..., 2] > 130))).astype(np.uint8)
            txt = cv2.dilate(dark, np.ones((5, 5), np.uint8)) & cv2.dilate(fill, np.ones((5, 5), np.uint8))
            sp = word_span(txt, cx)
            if sp:
                l, r = sp
                m = np.zeros(g.shape, np.uint8)
                # Buchstaben = helle/bunte Fuellung, die von schwarzem Rand umschlossen ist, + der Rand selbst
                core = cv2.morphologyEx(txt, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8))
                letters = (fill | dark) & cv2.dilate(core, np.ones((15, 15), np.uint8))
                m[:, l:r + 1] = letters[:, l:r + 1]
                m = cv2.dilate(m, np.ones((7, 7), np.uint8)) * 255
                full = np.zeros(fr.shape[:2], np.uint8); full[y0:y1] = m
                fr = cv2.inpaint(fr, full, 6, cv2.INPAINT_NS)
                soft = cv2.GaussianBlur(full, (15, 15), 0)[..., None] / 255.0
                fr = (fr * (1 - soft) + cv2.GaussianBlur(fr, (21, 21), 0) * soft).astype(np.uint8)
        p.stdin.write(fr.tobytes()); f += 1
    p.stdin.close(); p.wait()
    print("fertig:", out)


if __name__ == "__main__":
    main(*sys.argv[1:])
