import pandas as pd
from pathlib import Path

# Define structured comparison table data
data = [
    ["Plain Text Extraction", "General readability", "High clarity; captures all lines, punctuation accurate", "Slightly rougher text; sometimes skips fine print", "Tesseract"],
    ["Plain Text Extraction", "Context awareness", "Flat text only, no structure", "Captures key-value intent", "Textract"],
    ["Plain Text Extraction", "Confidence info", "Not available", "Provides confidence per block", "Textract"],
    ["Structure Understanding", "Key-Value recognition", "None (LLM inferred)", "Built-in via KEY_VALUE_SET blocks", "Textract"],
    ["Structure Understanding", "Form field grouping", "Mixed lines, merged zones", "Detects grouped form regions accurately", "Textract"],
    ["Checkbox / Boolean Fields", "Agency Bill / Direct Bill", "Ignored", "Partially captured (SelectionStatus)", "Textract"],
    ["Checkbox / Boolean Fields", "Boolean labels", "Needs LLM inference", "Captured if checkbox clear", "Textract"],
    ["Tables / Grids", "Subject of Insurance", "Flattened text, no columns", "Proper rows/columns (TABLE blocks)", "Textract"],
    ["Tables / Grids", "Premises / Address / County", "Sometimes merges rows", "Keeps rows separate", "Textract"],
    ["Tables / Grids", "Additional Coverages", "Values drift from headers", "Maintains correct alignment", "Textract"],
    ["Field Accuracy", "Applicant Name", "Correct (JOHN DOE)", "Correct (JOHN DOE)", "Tie"],
    ["Field Accuracy", "Address", "Full with punctuation", "Full", "Tie"],
    ["Field Accuracy", "Agency ID / Codes", "Accurate", "Accurate", "Tie"],
    ["Field Accuracy", "Effective & Expiration Dates", "Correct ISO format", "Correct, with slashes", "Tie"],
    ["Field Accuracy", "Roof Type", "FLAT/LOW PITCH ROOF captured cleanly", "Same", "Tie"],
    ["Field Accuracy", "Numeric values", "Numeric but sometimes truncated", "Numeric with confidence", "Textract"],
    ["Field Accuracy", "Remarks (fine print)", "Captured fully", "Often skipped or truncated", "Tesseract"],
    ["Failure Zones", "Fine print / disclaimers", "Clear", "Dropped (small font)", "Tesseract"],
    ["Failure Zones", "Multi-column text", "Mixed column bleed", "Some confusion but partial grouping", "Textract"],
    ["Failure Zones", "Checkbox clusters", "Missed completely", "Inconsistent detection", "Textract"],
    ["Failure Zones", "Handwritten signatures", "Not detected", "Not detected", "Tie"],
    ["Overall Section Accuracy", "Applicant / Insured", "100%", "100%", "Tie"],
    ["Overall Section Accuracy", "Agent / Agency", "90% (flat text)", "95% (structured)", "Textract"],
    ["Overall Section Accuracy", "Policy / Coverage", "85%", "95%", "Textract"],
    ["Overall Section Accuracy", "Premises / Property tables", "70%", "95%", "Textract"],
    ["Overall Section Accuracy", "Additional Coverages", "80%", "95%", "Textract"],
    ["Overall Section Accuracy", "Remarks / Disclaimers", "95%", "60%", "Tesseract"],
    ["Overall Section Accuracy", "Signatures / Dates", "50%", "55%", "Textract"],
    ["Quality Ratings", "Raw text clarity", "★★★★★", "★★★★☆", "Tesseract"],
    ["Quality Ratings", "Field structure (key–value)", "★★☆☆☆", "★★★★★", "Textract"],
    ["Quality Ratings", "Table reconstruction", "★★☆☆☆", "★★★★★", "Textract"],
    ["Quality Ratings", "Checkbox detection", "☆☆☆☆☆", "★★☆☆☆", "Textract"],
    ["Quality Ratings", "Legal / paragraph text", "★★★★★", "★★☆☆☆", "Tesseract"],
    ["Quality Ratings", "Overall structured data extraction", "★★★★☆ (after LLM)", "★★★★☆ (after flatten + LLM)", "Depends"],
    ["Recommended Use", "Free text / remarks", "Excellent", "Weak", "Tesseract"],
    ["Recommended Use", "Structured fields / numeric / tabular", "Poor", "Excellent", "Textract"],
    ["Recommended Use", "Hybrid strategy", "Merge Tesseract text zones with Textract structure before LLM", "Merge both → best JSON quality", "Hybrid Approach"]
]

# Create DataFrame
df = pd.DataFrame(data, columns=["Category", "Aspect / Section", "Observation (Tesseract)", "Observation (Textract)", "Winner / Notes"])

# Save to Excel
out_path = Path("Acord140_Tesseract_vs_Textract_Report.xlsx")
df.to_excel(out_path, index=False)

out_path
