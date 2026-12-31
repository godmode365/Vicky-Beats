#!/usr/bin/env python3
"""Generate Vicky Beats launcher icons from the repository-root logo."""
from pathlib import Path
from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[1]
RES = ROOT / "app" / "src" / "main" / "res"
matches = sorted(ROOT.glob("Meta_AI_984174309*.webp"))
if len(matches) != 1:
    raise SystemExit(f"Expected exactly one Meta_AI_984174309*.webp logo, found {len(matches)}")
with Image.open(matches[0]) as source:
    logo = ImageOps.fit(source.convert("RGBA"), (512, 512), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

sizes = {"mipmap-ldpi": 36, "mipmap-mdpi": 48, "mipmap-hdpi": 72,
         "mipmap-xhdpi": 96, "mipmap-xxhdpi": 144, "mipmap-xxxhdpi": 192}
for folder, size in sizes.items():
    target = RES / folder
    target.mkdir(parents=True, exist_ok=True)
    icon = logo.resize((size, size), Image.Resampling.LANCZOS)
    icon.save(target / "ic_launcher.png", optimize=True)
    icon.save(target / "ic_launcher_round.png", optimize=True)
    icon.save(target / "ic_launcher_foreground.png", optimize=True)
    # Monochrome artwork uses a white mask so Android can apply the user's theme tint.
    mono = Image.new("RGBA", icon.size, (255, 255, 255, 255))
    mono.save(target / "ic_launcher_monochrome.png", optimize=True)

# Adaptive icon resources and the in-app About/update icon use the same source artwork.
for path in (RES / "drawable" / "ic_launcher_foreground.png",
             RES / "drawable" / "ic_launcher_nobg.png"):
    path.parent.mkdir(parents=True, exist_ok=True)
    logo.save(path, optimize=True)
mono = Image.new("RGBA", (512, 512), (255, 255, 255, 255))
mono.save(RES / "drawable" / "ic_launcher_monochrome.png", optimize=True)
for folder, size in sizes.items():
    mono.resize((size, size), Image.Resampling.LANCZOS).save(RES / folder / "ic_launcher_monochrome.png", optimize=True)
print(f"Generated Vicky Beats launcher icons from {matches[0].name}")
