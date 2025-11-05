import boto3, json
from pathlib import Path
from dotenv import load_dotenv
import os
load_dotenv()
# --- AWS credentials (use your actual keys or env vars) ---
textract = boto3.client(
    "textract",
    aws_access_key_id=os.getenv("AWS_ACCESS_KEY"),
    aws_secret_access_key=os.getenv("AWS_SECRET_ACCESS_KEY"),
    region_name="us-east-1"
)

def run_textract(img_path):
    pdf_name = img_path.parent.name   # e.g., Acord_140
    out_dir = Path("outputs/textract") / pdf_name
    out_dir.mkdir(parents=True, exist_ok=True)

    with open(img_path, "rb") as f:
        data = f.read()

    resp = textract.analyze_document(
        Document={"Bytes": data},
        FeatureTypes=["FORMS", "TABLES"]
    )

    out_file = out_dir / f"{img_path.stem}.json"
    out_file.write_text(json.dumps(resp, indent=2))
    print(f"Textract done: {out_file}")

for img in Path("images").rglob("*.png"):
    run_textract(img)
