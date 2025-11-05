import os, json
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv
load_dotenv()

# Initialize client (set your API key)
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# --- config ---
forms = ["Acord_130", "Acord_140", "Acord_196"]
base_dir = Path("outputs/tesseract")  # or outputs/textract

def combine_texts(form_name):
    """Combine all pages’ text for a given form."""
    form_dir = base_dir / form_name
    all_text = ""
    for page_file in sorted(form_dir.glob("*.txt")):
        text = page_file.read_text(encoding="utf-8")
        all_text += f"\n--- PAGE {page_file.stem.split('_')[-1]} ---\n{text}\n"
    return all_text.strip()

def extract_to_json(form_name, text):
    """Ask GPT to extract JSON fields."""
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

    raw_output = response.output_text
    try:
        json_obj = json.loads(raw_output)
    except Exception:
        # if model returns text + json, try fallback cleanup
        start = raw_output.find("{")
        end = raw_output.rfind("}") + 1
        json_obj = json.loads(raw_output[start:end])
    return json_obj

if __name__ == "__main__":
    out_dir = Path("outputs/json")
    out_dir.mkdir(parents=True, exist_ok=True)

    for form in forms:
        text = combine_texts(form)
        result = extract_to_json(form, text)
        out_path = out_dir / f"{form}.json"
        out_path.write_text(json.dumps(result, indent=2))
        print(f"✅ Saved structured JSON for {form} → {out_path}")
