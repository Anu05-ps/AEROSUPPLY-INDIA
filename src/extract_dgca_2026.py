from pathlib import Path
import pdfplumber
import csv

ROOT = Path(__file__).resolve().parent.parent
PDF = ROOT / "vtaircrafts_source" / "dgca_car145_2026.pdf"
OUT = ROOT / "AEROSUPPLY-INDIA" / "data" / "processed"
OUT.mkdir(parents=True, exist_ok=True)

all_rows = []
all_text = []

with pdfplumber.open(PDF) as pdf:
    print(f"PDF pages: {len(pdf.pages)}")

    for page_no, page in enumerate(pdf.pages, start=1):
        text = page.extract_text() or ""
        all_text.append(f"\n--- PAGE {page_no} ---\n{text}")

        for table in page.extract_tables() or []:
            for row in table:
                if row and any(str(cell or "").strip() for cell in row):
                    all_rows.append([str(cell or "").strip() for cell in row])

text_path = OUT / "dgca_car145_2026_extracted.txt"
text_path.write_text("\n".join(all_text), encoding="utf-8")

csv_path = OUT / "dgca_car145_2026_tables_raw.csv"
with csv_path.open("w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerows(all_rows)

print(f"Extracted table rows: {len(all_rows)}")
print(f"Text saved: {text_path}")
print(f"Raw tables saved: {csv_path}")
print("\nTEXT PREVIEW:")
print("\n".join(all_text)[:5000])
