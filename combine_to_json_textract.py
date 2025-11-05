import os, json, re
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# --- Initialize OpenAI client ---
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- Config ---
FORMS = ["Acord_130", "Acord_140", "Acord_196"]
BASE_DIR = Path("outputs/textract")
OUT_DIR = Path("outputs/json_textract")
OUT_DIR.mkdir(parents=True, exist_ok=True)

# ---------- Helper: Flatten Textract JSON ----------
def flatten_textract(json_path: Path) -> str:
    """Convert AWS Textract JSON into readable text for GPT."""
    data = json.loads(json_path.read_text())
    blocks = {b["Id"]: b for b in data["Blocks"]}
    lines, kv_pairs = [], []

    for b in data["Blocks"]:
        if b["BlockType"] == "LINE" and "Text" in b:
            lines.append(b["Text"])
        elif b["BlockType"] == "KEY_VALUE_SET" and "KEY" in b.get("EntityTypes", []):
            key_text, value_text = "", ""
            for rel in b.get("Relationships", []):
                if rel["Type"] == "CHILD":
                    key_text = " ".join(
                        blocks[c]["Text"]
                        for c in rel["Ids"]
                        if blocks[c]["BlockType"] == "WORD"
                    )
                if rel["Type"] == "VALUE":
                    for vid in rel["Ids"]:
                        val = blocks[vid]
                        if "Relationships" in val:
                            for child in val["Relationships"]:
                                if child["Type"] == "CHILD":
                                    value_text = " ".join(
                                        blocks[c]["Text"]
                                        for c in child["Ids"]
                                        if blocks[c]["BlockType"] == "WORD"
                                    )
            if key_text:
                kv_pairs.append(f"{key_text} : {value_text}")

    # Combine KV pairs and free text lines
    text = "\n".join(kv_pairs + [""] + lines)
    text = re.sub(r"\s{2,}", " ", text)
    return text.strip()

# ---------- Helper: Combine pages ----------
def combine_textract_texts(form_name: str) -> str:
    """Flatten and combine all page JSONs for a given form."""
    form_dir = BASE_DIR / form_name
    merged = ""
    for p in sorted(form_dir.glob("*.json")):
        flat = flatten_textract(p)
        merged += f"\n--- PAGE {p.stem.split('_')[-1]} ---\n{flat}\n"
    return merged.strip()

# ---------- Helper: Send to OpenAI ----------
def extract_to_json(form_name, text):
    prompt = f"""
You are a data extraction assistant. Convert this ACORD insurance form text into a clean structured JSON object.
Keep all relevant metadata such as:
- Applicant/Insured info (Name, Address, Date of Birth, SSN, etc.)
- Agent/Agency details
- Policy details (Carrier, Policy Number, Coverage Type, Effective Dates, Limits)
- Loss/Claim history if present
- Signatures or certification dates if visible
Include null for missing fields.
Do NOT add commentary. Output only valid JSON.

TEXT FROM {form_name} FORM:
{text}
"""
    response = client.responses.create(
        model="gpt-4.1",
        input=prompt,
        temperature=0,
        max_output_tokens=2000,
    )

    raw = response.output_text.strip()
    try:
        return json.loads(raw)
    except Exception:
        start, end = raw.find("{"), raw.rfind("}") + 1
        return json.loads(raw[start:end]) if start != -1 and end != 0 else {"raw_output": raw}

# ---------- Main ----------
if __name__ == "__main__":
    for form in FORMS:
        text = combine_textract_texts(form)
        result = extract_to_json(form, text)
        out_path = OUT_DIR / f"{form}.json"
        out_path.write_text(json.dumps(result, indent=2))
        print(f"✅ Saved structured JSON for {form} → {out_path}")
