"""
Run this once to create the assets/images/ folder with 10 SVG placeholder files.
You can then replace them with your actual .jpg / .png photos.

Usage:
    python create_placeholders.py
"""

from pathlib import Path

IMAGES_DIR = Path(__file__).parent / "assets" / "images"
IMAGES_DIR.mkdir(parents=True, exist_ok=True)

LABELS = [
    "Memories", "Good Times", "Laughter", "Adventures",
    "Moments", "Together", "Smiles", "Stories",
    "Memories", "Snapshots",
]

for i in range(10):
    svg_path = IMAGES_DIR / f"photo_{i+1}.svg"
    if not svg_path.exists():
        label = LABELS[i]
        svg = f"""<svg width="400" height="300" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="g{i}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%"   stop-color="#F5F3FF"/>
      <stop offset="100%" stop-color="#EEF2FF"/>
    </linearGradient>
  </defs>
  <rect width="400" height="300" fill="url(#g{i})" rx="12"/>
  <text x="200" y="120" font-size="48" text-anchor="middle">📷</text>
  <text x="200" y="170" font-size="18" font-family="Georgia,serif"
        text-anchor="middle" fill="#6B7280">Photo {i+1} — {label}</text>
  <text x="200" y="210" font-size="12" font-family="sans-serif"
        text-anchor="middle" fill="#9CA3AF">Replace with your image</text>
  <text x="200" y="235" font-size="11" font-family="monospace"
        text-anchor="middle" fill="#A78BFA">assets/images/photo_{i+1}.jpg</text>
</svg>"""
        svg_path.write_text(svg)
        print(f"  Created placeholder: {svg_path.name}")
    else:
        print(f"  Skipped (exists): {svg_path.name}")

print("\n✅ Done! Replace SVG placeholders with your .jpg / .png photos.")
print("   The app will automatically pick up any image named photo_1.jpg … photo_10.jpg")
