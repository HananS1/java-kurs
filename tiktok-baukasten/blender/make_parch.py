import os
HERE=os.path.dirname(os.path.abspath(__file__))
def parchment_texture():
    from PIL import Image, ImageDraw, ImageFont, ImageFilter
    import numpy as np
    W_, H_ = 1024, 1400
    rng = np.random.default_rng(4)
    base = np.zeros((H_, W_, 3)); base[...] = (196, 172, 128)
    nz = rng.normal(0, 1, (H_ // 8, W_ // 8)); nz = np.array(Image.fromarray(((nz - nz.min()) / (nz.max() - nz.min()) * 255).astype('uint8')).resize((W_, H_), Image.BICUBIC)) / 255.
    base *= (0.75 + 0.35 * nz)[..., None]
    im = Image.fromarray(np.clip(base, 0, 255).astype('uint8')); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(os.path.join(HERE, '..', 'job', 'fonts', 'Cinzel-Bold.ttf'), 50) if os.path.exists(os.path.join(HERE, '..', 'job', 'fonts', 'Cinzel-Bold.ttf')) else ImageFont.truetype(os.path.join(HERE, 'Montserrat-ExtraBold.ttf'), 44)
    d.text((80, 60), 'MORTI  ·  ROMA 1656', font=f, fill=(40, 22, 10))
    names = ['Giovanni Rossi', 'Maria Conti', 'Pietro Galli', 'Lucia Bianchi', 'Marco Ferri', 'Anna Greco',
             'Paolo Russo', 'Elena Marino', 'Luca Villa', 'Chiara Costa', 'Matteo Fontana', 'Sofia Rinaldi', 'Tommaso Leone']
    g = ImageFont.truetype(os.path.join(HERE, 'Montserrat-ExtraBold.ttf'), 40)
    for k, nm in enumerate(names):
        y = 170 + k * 88
        d.text((90, y), '%d.  %s' % (k + 1, nm), font=g, fill=(35, 18, 8))
        d.line((90 + rng.integers(-10, 10), y + 30, 820 + rng.integers(-30, 30), y + 24), fill=(60, 15, 8), width=4)
    im = im.filter(ImageFilter.GaussianBlur(0.8))
    p = os.path.join(HERE, 'parchment.png'); im.save(p); return p, 170 + len(names) * 88


print(parchment_texture())
