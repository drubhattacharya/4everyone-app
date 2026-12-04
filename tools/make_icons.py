# Regenerates the home-screen icons in icons/ from the magazine cover.
# Usage: python tools/make_icons.py media/img/cover-en.jpg icons
# New cover? Also rename the output files (and their references) so phones and browsers fetch fresh icons.
import sys
from PIL import Image, ImageFilter, ImageDraw
src, out = sys.argv[1], sys.argv[2]
c = Image.open(src).convert('RGB')          # 900x1200
w, h = c.size
sq = c.crop((0, 0, w, w))                    # top square: masthead + couple
# Cover square on a soft blurred bleed of itself, so rounded corners don't clip the "4"
def framed(n, scale):
    bg = sq.resize((n, n), Image.LANCZOS).filter(ImageFilter.GaussianBlur(n/24))
    inner = int(n*scale)
    bg.paste(sq.resize((inner, inner), Image.LANCZOS), ((n-inner)//2, (n-inner)//2))
    return bg
for n, name in [(512,'cover-512'),(192,'cover-192'),(180,'cover-apple-touch-180')]:
    framed(n, 0.92).save(f'{out}/{name}.png', optimize=True)
sq.resize((64, 64), Image.LANCZOS).save(f'{out}/cover-favicon-64.png', optimize=True)
# Maskable: whole square inside the 80% safe zone
for n in (512, 192):
    framed(n, 0.80).save(f'{out}/cover-maskable-{n}.png', optimize=True)
