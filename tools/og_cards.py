"""Per-post social cards (1200x630) for the blog, matching the .post-cover style:
a 135deg two-colour gradient, a faint 20px grid, the post's cover_text in the pixel
font, plus the post title and the site name. Called from site.py; needs Pillow.
"""
import hashlib, pathlib, re, textwrap
from PIL import Image, ImageDraw, ImageFont

HERE = pathlib.Path(__file__).resolve().parent
PIXEL = HERE / 'fonts' / 'Silkscreen-Regular.ttf'
SANS = HERE / 'fonts' / 'SpaceGrotesk-Variable.ttf'
W, H = 1200, 630


def _colors(css):
    return [tuple(int(h[i:i + 2], 16) for i in (0, 2, 4)) for h in re.findall(r'#([0-9a-fA-F]{6})', css)[:2]]


def _gradient(c1, c2):
    # 135deg: top-left -> bottom-right. Built small, then scaled up (smooth, cheap).
    sw, sh = 120, 63
    small = Image.new('RGB', (sw, sh))
    px = small.load()
    for y in range(sh):
        for x in range(sw):
            t = (x / (sw - 1) + y / (sh - 1)) / 2
            px[x, y] = tuple(round(a + (b - a) * t) for a, b in zip(c1, c2))
    return small.resize((W, H), Image.BILINEAR)


def _sans(size, weight=700):
    f = ImageFont.truetype(str(SANS), size)
    try:
        f.set_variation_by_axes([weight])
    except Exception:
        pass
    return f


def _fit(draw, text, font_path, max_w, start, min_size):
    size = start
    while size > min_size:
        f = ImageFont.truetype(str(font_path), size)
        if draw.textlength(text, font=f) <= max_w:
            return f
        size -= 4
    return ImageFont.truetype(str(font_path), min_size)


def card_path(post, out_dir):
    """Return (file path, version) for a post's card; version changes when the card would."""
    key = '|'.join([post['cover'], post['cover_text'], post['title']]).encode()
    return pathlib.Path(out_dir) / f"{post['slug']}-og.png", hashlib.sha1(key).hexdigest()[:8]


def render(post, out_dir):
    path, ver = card_path(post, out_dir)
    c1, c2 = (_colors(post['cover']) + [(27, 27, 40), (42, 24, 64)])[:2]
    im = _gradient(c1, c2)
    ov = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    for x in range(0, W, 40):
        d.line([(x, 0), (x, H)], fill=(255, 255, 255, 20), width=2)
    for y in range(0, H, 40):
        d.line([(0, y), (W, y)], fill=(255, 255, 255, 20), width=2)
    # dark band behind the title so it reads on every gradient
    d.rectangle([0, 380, W, H], fill=(12, 12, 20, 205))
    im = Image.alpha_composite(im.convert('RGBA'), ov)
    d = ImageDraw.Draw(im)

    big = _fit(d, post['cover_text'], PIXEL, W - 160, 112, 56)
    bw = d.textlength(post['cover_text'], font=big)
    bx, by = (W - bw) / 2, 150
    d.text((bx, by + 6), post['cover_text'], font=big, fill=(0, 0, 0, 110))
    d.text((bx, by), post['cover_text'], font=big, fill=(255, 255, 255))

    tf = _sans(40, 700)
    lines = textwrap.wrap(post['title'], width=52)[:2]
    if len(textwrap.wrap(post['title'], width=52)) > 2:
        lines[-1] = lines[-1].rstrip(' ,.:;') + '…'
    y = 412
    for line in lines:
        d.text((64, y), line, font=tf, fill=(240, 240, 248))
        y += 52
    d.text((64, H - 70), 'QIVALABS.COM', font=ImageFont.truetype(str(PIXEL), 26), fill=(198, 255, 61))

    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert('RGB').save(path)
    return ver
