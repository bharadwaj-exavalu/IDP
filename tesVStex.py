import pytesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

import fitz  # PyMuPDF
from pathlib import Path

def pdf_to_images(pdf_path):
    doc = fitz.open(pdf_path)
    out_dir = Path("images") / Path(pdf_path).stem
    out_dir.mkdir(parents=True, exist_ok=True)

    for i, page in enumerate(doc):
        pix = page.get_pixmap(dpi=300)
        out = out_dir / f"page_{i+1}.png"
        pix.save(out)
        print(f"Saved {out}")

for pdf in ["Acord_130.pdf", "Acord_140.pdf", "Acord_196.pdf"]:
    pdf_to_images(pdf)

