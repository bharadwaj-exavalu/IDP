from PIL import Image
import pytesseract
from pathlib import Path

def run_tesseract(img_path):
    # Create a subfolder per PDF name
    pdf_name = img_path.parent.name   # e.g., Acord_130
    out_dir = Path("outputs/tesseract") / pdf_name
    out_dir.mkdir(parents=True, exist_ok=True)

    # Save unique filename
    text = pytesseract.image_to_string(Image.open(img_path))
    out_file = out_dir / f"{img_path.stem}.txt"
    out_file.write_text(text, encoding="utf-8")
    print(f"Tesseract done: {out_file}")

for img in Path("images").rglob("*.png"):
    run_tesseract(img)
