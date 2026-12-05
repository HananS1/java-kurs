"""Assemble final frames: 3D renders + speed blur + grain + transparent text overlays -> job/frames_full/"""
import sys, os, math
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__)); JOB = os.path.join(HERE, '..', 'job')
T0, T1, TARGET = 0.10, 5.25, 21
SP_PX = 1080 * 1.95 / 3.77
def clamp(x, a, b): return max(a, min(b, x))
def ease3(u): u = clamp(u, 0, 1); return 1 - (1 - u) ** 3
def pos(t):
    if t < T0: return 0.0
    u = clamp((t - T0) / (T1 - T0), 0, 1)
    p = TARGET * ease3(u) + 0.42 * math.sin(clamp((u - 0.80) / 0.20, 0, 1) * math.pi)
    if t > T1:
        d = t - T1; p = TARGET + math.sin(d * 22) * math.exp(-d * 9) * 0.05
    return p
def pos_end(t):
    spin = clamp((t - 57.6) / 1.8, 0, 1); return TARGET + ease3(spin) * spin * 6
RANGES = [  # (f0, f1, render dir, overlay dir, pos fn)
    (0, 226, 'hook', 'ov_hook', pos),
    (226, 405, 'world', 'ov_story', None),
    (1011, 1222, 'world', 'ov_story', None),
    (1222, 1376, 'world', 'ov_story', None),
    (1668, 1782, 'end', 'ov_story', pos_end),
]
only = sys.argv[1] if len(sys.argv) > 1 else None
rng = np.random.default_rng(3)
done = 0
for f0, f1, rd, od, pf in RANGES:
    if only and rd != only: continue
    for f in range(f0, f1):
        src = os.path.join(HERE, rd, 'b_%04d.png' % f)
        if not os.path.exists(src): print('missing', src); continue
        t = f / 30
        im = Image.open(src).convert('RGB')
        if im.size != (1080, 1920): im = im.resize((1080, 1920), Image.LANCZOS)
        b = np.asarray(im, dtype=np.float32)
        if pf:
            v = abs(pf(t + 1 / 60) - pf(t - 1 / 60)) * SP_PX * 0.5
            n = int(min(60, v))
            if n >= 2:
                acc = np.zeros_like(b)
                for k in range(n): acc += np.roll(b, k - n // 2, axis=1)
                b = acc / n
        b = b + rng.normal(0, 3.2, b.shape[:2])[..., None]
        base = Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).convert('RGBA')
        ovp = os.path.join(JOB, od, 'f_%04d.png' % f)
        if os.path.exists(ovp): base = Image.alpha_composite(base, Image.open(ovp).convert('RGBA'))
        base.convert('RGB').save(os.path.join(JOB, 'frames_full', 'f_%04d.png' % f))
        done += 1
print('composited', done)
