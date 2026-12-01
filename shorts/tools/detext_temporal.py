#!/usr/bin/env python3
"""Mittige Wort-Untertitel fast unsichtbar entfernen.
Fuellt die Schrift mit ECHTEM Hintergrund aus Nachbarbildern derselben Szene, die per Bewegungsschaetzung
(ECC, affin, ausserhalb des Untertitel-Bands) auf das aktuelle Bild ausgerichtet werden. Pro Bild wird der
Kandidat genommen, dessen Rand um die Schrift am besten passt (keine Geister). Was nicht sauber zu fuellen ist,
kommt aus einer Fallback-Datei (z.B. weichgezeichnete Version).
Aufruf: python3 detext_temporal.py src.mp4 fallback.mp4 out.mp4 y0 y1 "cut1,cut2,..."
"""
import subprocess, sys
import cv2, numpy as np

sys.path.insert(0, __import__("os").path.dirname(__file__))
from detext_tight import word_span

OFFS = [3, -3, 6, -6, 10, -10, 15, -15, 22, -22, 30, -30]


def text_mask(fr, y0, y1, cx):
    """Wortblock: sehr dunkler Rand direkt neben sehr heller oder stark bunter Fuellung; zentrierte Spannweite."""
    band = fr[y0:y1]
    g = cv2.cvtColor(band, cv2.COLOR_BGR2GRAY); hsv = cv2.cvtColor(band, cv2.COLOR_BGR2HSV)
    dark = (g < 40).astype(np.uint8)
    fill = (((g > 225) & (hsv[..., 1] < 40)) | ((hsv[..., 1] > 170) & (hsv[..., 2] > 170))).astype(np.uint8)
    edge = cv2.dilate(dark, np.ones((3, 3), np.uint8)) & cv2.dilate(fill, np.ones((3, 3), np.uint8))
    m = np.zeros(fr.shape[:2], np.uint8)
    sp = word_span(edge, cx, gap=45)
    if sp:
        m[y0:y1, max(0, sp[0] - 12):sp[1] + 13] = 255
    return m


def align(src_g, dst_g, valid):
    warp = np.eye(2, 3, dtype=np.float32)
    try:
        cv2.findTransformECC(dst_g, src_g, warp, cv2.MOTION_AFFINE,
                             (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 40, 1e-4), valid, 3)
        return warp
    except cv2.error:
        return None


def main(src, fallback, out, y0, y1, cuts=""):
    y0, y1 = int(y0), int(y1)
    cap = cv2.VideoCapture(src); fb = cv2.VideoCapture(fallback)
    W = int(cap.get(3)); H = int(cap.get(4)); fps = cap.get(5); cx = W // 2
    frames, masks = [], []
    while True:
        ok, fr = cap.read()
        if not ok:
            break
        frames.append(fr); masks.append(text_mask(fr, y0, y1, cx))
    n = len(frames)
    shot = np.zeros(n, int)
    for c in [float(x) for x in cuts.split(",") if x]:
        shot[int(round(c * fps)):] += 1
    s = 0.25                                            # Bewegungsschaetzung auf 1/4 Aufloesung
    small = [cv2.GaussianBlur(cv2.cvtColor(cv2.resize(f, None, fx=s, fy=s), cv2.COLOR_BGR2GRAY), (5, 5), 0)
             .astype(np.float32) for f in frames]
    valid = np.full(small[0].shape, 255, np.uint8); valid[int(y0 * s) - 4:int(y1 * s) + 4] = 0
    p = subprocess.Popen(["ffmpeg", "-nostdin", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24",
                          "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-i", src, "-map", "0:v", "-map", "1:a?",
                          "-c:v", "libx264", "-crf", "10", "-preset", "fast", "-pix_fmt", "yuv420p", "-c:a", "copy", out],
                         stdin=subprocess.PIPE)
    used = 0
    for i in range(n):
        ok, fbf = fb.read()
        fr = frames[i].copy(); m = masks[i]
        if m.any():
            mb = m > 0
            ring = (cv2.dilate(m, np.ones((25, 25), np.uint8)) > 0) & ~mb
            best, berr = None, 1e9
            todo = mb.copy(); out_fr = fr.copy()
            for d in OFFS:
                j = i + d
                if not (0 <= j < n and shot[j] == shot[i]):
                    continue
                w = align(small[j], small[i], valid)
                if w is None:
                    continue
                w = w.copy(); w[:, 2] /= s
                wj = cv2.warpAffine(frames[j], w, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
                wm = cv2.warpAffine(masks[j], w, (W, H), flags=cv2.INTER_NEAREST) > 0
                err = np.abs(wj[ring].astype(int) - fr[ring].astype(int)).mean()
                if err > 14:                             # passt nicht (Bewegung/Szene) -> verwerfen
                    continue
                take = todo & ~wm
                out_fr[take] = wj[take]; todo &= ~take
                if not todo.any():
                    break
            if todo.any():                               # Rest: Inpainting nur in der Restflaeche
                tm = todo.astype(np.uint8) * 255
                inp = cv2.inpaint(fr, tm, 7, cv2.INPAINT_TELEA)
                inp = np.where(todo[..., None], cv2.GaussianBlur(inp, (9, 9), 0), inp)
                out_fr[todo] = inp[todo]
            used += int(mb.sum() - todo.sum() > 0)
            feather = cv2.GaussianBlur(m.astype(np.float32) / 255, (17, 17), 0)[..., None]
            feather = np.maximum(feather, mb[..., None] * 1.0)
            fr = (fr * (1 - feather) + out_fr * feather).astype(np.uint8)
        p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    print("fertig:", out, "| Bilder mit echtem Hintergrund:", used, "/", n)


if __name__ == "__main__":
    main(*sys.argv[1:])
