from pathlib import Path
from urllib.parse import urlparse, unquote
from PIL import Image, ImageOps

source_path = None
target_width = None
output_path = None

def read_path():
    global source_path
    raw = input("Image path: ").strip().strip("'\"")
    if raw.startswith("file://"):
        raw = unquote(urlparse(raw).path)
    source_path = Path(raw).expanduser()
    if not source_path.is_file():
        raise SystemExit(f"File not found: {source_path}")

def read_width():
    global target_width
    while True:
        try:
            target_width = int(input("Target width in pixels: ").strip())
        except ValueError:
            print("Enter a whole number.")
            continue
        if target_width < 1:
            print("Width must be at least 1.")
            continue
        return

def build_output_path():
    global output_path
    output_path = source_path.with_name(f"{source_path.stem}_small{source_path.suffix}")

def resize_image():
    with Image.open(source_path) as img:
        img = ImageOps.exif_transpose(img)
        height = max(1, round(img.height * target_width / img.width))
        resized = img.resize((target_width, height), Image.Resampling.LANCZOS)
        resized.save(output_path)
    print(f"Saved {output_path} ({target_width}x{height})")

def main():
    read_path()
    read_width()
    build_output_path()
    resize_image()

if __name__ == "__main__":
    main()
