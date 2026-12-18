"""Tickets 7 and 8: read every PDF in data/pdfs/, print a preview of each page,
then save the pages as JSON (format 3), one file per PDF, in data/extracted/.

Format 3: a list of {"document": "file.pdf", "page": 3, "text": "..."}

Run from the root of the repo:
    python ingestion/extract.py
"""

import json
from pathlib import Path

from pypdf import PdfReader

# Folders computed from this script's location,
# so it works whatever folder you run the command from
ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "data" / "pdfs"
OUTPUT_DIR = ROOT / "data" / "extracted"


def extract_pages(pdf_path):
    """Return a list of (page number, text), with pages numbered from 1."""
    reader = PdfReader(pdf_path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as error:  # one broken page should not stop everything
            print(f"  ! Page {number} could not be read: {error}")
            text = ""
        pages.append((number, text))
    return pages


def save_json(pdf_path, pages):
    """Save the pages in format 3 to data/extracted/<name>.json."""
    records = [
        {"document": pdf_path.name, "page": number, "text": text}
        for number, text in pages
    ]
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    output_path = OUTPUT_DIR / f"{pdf_path.stem}.json"
    # utf-8 + ensure_ascii=False keep accented and special characters readable
    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(records, f, ensure_ascii=False, indent=2)
    return output_path


def main():
    pdf_files = sorted(PDF_DIR.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF found in {PDF_DIR}")
        return

    for pdf_path in pdf_files:
        print(f"\n=== {pdf_path.name} ===")
        try:
            pages = extract_pages(pdf_path)
        except Exception as error:  # corrupted or password-protected file
            print(f"  ! Could not read this PDF: {error}")
            continue

        for number, text in pages:
            preview = " ".join(text.split())[:100]  # clean up spaces and line breaks
            if not preview:
                preview = "(no text: empty or scanned page)"
            print(f"Page {number}: {preview}")

        output_path = save_json(pdf_path, pages)
        print(f"-> {len(pages)} pages saved to {output_path.relative_to(ROOT)}")


if __name__ == "__main__":
    main()
