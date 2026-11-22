"""Shrink oversized site images in place (file names unchanged).
Usage: python optimize_images.py <repo_root>"""
import sys, os, glob
from PIL import Image, ImageOps

root = sys.argv[1]
MAX_EDGE, QUALITY, MIN_BYTES = 1920, 76, 150_000
before = after = 0
paths = glob.glob(os.path.join(root, 'static/plast4ce/img/**/*'), recursive=True) + \
        glob.glob(os.path.join(root, 'media/**/*'), recursive=True)
for p in sorted(paths):
    ext = p.lower().rsplit('.', 1)[-1]
    if not os.path.isfile(p) or ext not in ('jpg', 'jpeg', 'png') or os.path.getsize(p) < MIN_BYTES:
        continue
    size0 = os.path.getsize(p)
    im = ImageOps.exif_transpose(Image.open(p))
    im.thumbnail((MAX_EDGE, MAX_EDGE), Image.LANCZOS)
    tmp = p + '.tmp'
    if ext == 'png':
        im.thumbnail((600, 600), Image.LANCZOS)          # team portraits show at ~370px
        im.convert('RGBA').quantize(256, method=Image.FASTOCTREE, dither=Image.FLOYDSTEINBERG).save(tmp, 'PNG', optimize=True)
    else:
        if im.mode in ('RGBA', 'LA', 'P'):               # PNG data saved under a .jpg name
            rgba = im.convert('RGBA')
            bg = Image.new('RGB', rgba.size, 'white'); bg.paste(rgba, mask=rgba.split()[3]); im = bg
        im.convert('RGB').save(tmp, 'JPEG', quality=QUALITY, optimize=True, progressive=True)
    if os.path.getsize(tmp) < size0 * 0.9:
        os.replace(tmp, p)
    else:
        os.remove(tmp)
    before += size0; after += os.path.getsize(p)
    print(f"{size0/1e6:5.2f} -> {os.path.getsize(p)/1e6:5.2f} MB  {os.path.relpath(p, root)}")
print(f"TOTAL {before/1e6:.1f} MB -> {after/1e6:.1f} MB")
