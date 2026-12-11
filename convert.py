from pathlib import Path
from PIL import Image

root = Path(r"")

for file in root.rglob("*.webp"):
    cel = file.with_suffix(".png")
    if cel.exists():
        print(f"Skipped (png already exists): {cel.name}")
        continue
    try:
        with Image.open(file) as img:
            img.save(cel, "PNG")
        print(f"OK: {file.name}")
    except Exception as e:
        print(f"ERROR: {file} -> {e}")