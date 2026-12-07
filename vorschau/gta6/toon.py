# Foto -> Comic-Zeichnung (klassische Bildverarbeitung, keine KI)
import cv2, numpy as np, sys
src, dst = sys.argv[1], sys.argv[2]
im = cv2.imread(src, cv2.IMREAD_UNCHANGED)
if im.shape[2] == 4: a = im[:, :, 3]; bgr = im[:, :, :3].copy()
else: bgr = im; a = np.full(im.shape[:2], 255, np.uint8)
s = 1400 / max(bgr.shape[:2]); bgr = cv2.resize(bgr, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC); a = cv2.resize(a, (bgr.shape[1], bgr.shape[0]))
sm = bgr
for _ in range(5): sm = cv2.bilateralFilter(sm, 9, 40, 9)
# Farben flach machen
Z = sm.reshape(-1, 3).astype(np.float32)
_, lab, cen = cv2.kmeans(Z, 10, None, (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 20, 1), 3, cv2.KMEANS_PP_CENTERS)
flat = cen[lab.flatten()].reshape(sm.shape).astype(np.uint8)
hsv = cv2.cvtColor(flat, cv2.COLOR_BGR2HSV).astype(np.float32); hsv[..., 1] *= 1.25; hsv[..., 2] = np.clip(hsv[..., 2] * 1.05 + 8, 0, 255)
flat = cv2.cvtColor(np.clip(hsv, 0, 255).astype(np.uint8), cv2.COLOR_HSV2BGR)
# Innenlinien
g = cv2.cvtColor(sm, cv2.COLOR_BGR2GRAY)
e = cv2.Canny(cv2.GaussianBlur(g, (5, 5), 0), 30, 90)
e = cv2.dilate(e, np.ones((3, 3), np.uint8))
# dicke Außenkontur
m = (a > 128).astype(np.uint8) * 255
outl = cv2.morphologyEx(m, cv2.MORPH_GRADIENT, np.ones((9, 9), np.uint8))
lines = cv2.bitwise_or(e, outl)
lines = cv2.bitwise_and(lines, cv2.dilate(m, np.ones((9, 9), np.uint8)))
out = flat.copy(); out[lines > 0] = (25, 25, 25)
alpha = cv2.dilate(m, np.ones((7, 7), np.uint8))
cv2.imwrite(dst, np.dstack([out, alpha]))
