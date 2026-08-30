"""Build PWA icons + manifest from existing site imagery.

Uses images/community/call-home.webp (the warm-gold map of Australia made
of glowing roots — already the sidebar logo, recognizable at small sizes)
as the source. Center-crops to square, exports at 192/512 PNG for the
manifest plus 180/152 for Apple. Writes manifest.json next to index.html.
"""
import json
from pathlib import Path
from PIL import Image, ImageOps

WEBSITE = Path(__file__).resolve().parent.parent
SRC = WEBSITE / 'images' / 'community' / 'call-home.webp'
ICON_DIR = WEBSITE / 'icons'
ICON_DIR.mkdir(exist_ok=True)
MANIFEST = WEBSITE / 'manifest.json'

if not SRC.exists():
    raise SystemExit(f'Source missing: {SRC}')

src = Image.open(SRC).convert('RGB')
# Center-crop to square first. call-home.webp is 1024x1536 — take a
# 1024x1024 crop from the top-center area where the glowing roots
# concentration is most visible.
w, h = src.size
side = min(w, h)
# Crop from top-center: x centered, y starting at ~10% from top
top = max(0, int(h * 0.10))
left = (w - side) // 2
square = src.crop((left, top, left + side, top + side))

# Sizes to export. 192 and 512 are required by PWA, 180 is Apple touch icon,
# 152 is iPad. Add a 16/32 favicon at the end.
sizes = [(192, 'icon-192.png'), (512, 'icon-512.png'),
         (180, 'apple-touch-icon.png'), (152, 'icon-152.png'),
         (32, 'favicon-32.png'), (16, 'favicon-16.png')]

for px, name in sizes:
    resized = square.resize((px, px), Image.LANCZOS)
    out = ICON_DIR / name
    # Save with optimized PNG
    resized.save(out, 'PNG', optimize=True)
    print(f'  {name:24s}  {out.stat().st_size:,} bytes')

# Write the manifest
manifest = {
    "name": "Roots Grow in the Dark",
    "short_name": "Roots",
    "description": "Plain-language guides to Australian civic systems. 296 docs, free, cross-referenced.",
    "start_url": "/",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#0a0908",
    "theme_color": "#0a0908",
    "categories": ["education", "government", "lifestyle"],
    "lang": "en-AU",
    "icons": [
        {"src": "icons/icon-192.png", "sizes": "192x192", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "any"},
        {"src": "icons/icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}
    ]
}
MANIFEST.write_text(json.dumps(manifest, indent=2), encoding='utf-8')
print(f'\nWrote {MANIFEST}')
