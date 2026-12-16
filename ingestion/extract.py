"""Ticket 7 
"""

from pathlib import Path

from pypdf import PdfReader

PDF_DIR = Path(__file__).resolve().parent.parent / "data" / "pdfs"


def extract_pages(pdf_path):
    """Returns list of (page number, text)"""
    reader = PdfReader(pdf_path)
    pages = []
    for number, page in enumerate(reader.pages, start=1):
        try:
            text = page.extract_text() or ""
        except Exception as error:  # So that it doesnt crash nbecause of 1 page
            print(f"  ! Page {number} not readable : {error}")
            text = ""
        pages.append((number, text))
    return pages


def main():
    pdf_files = sorted(PDF_DIR.glob("*.pdf"))
    if not pdf_files:
        print(f"No PDF found in {PDF_DIR}")
        return

    for pdf_path in pdf_files:
        print(f"\n=== {pdf_path.name} ===")
        try:
            pages = extract_pages(pdf_path)
        except Exception as error:  # fichier corrompu, protégé par mot de passe...
            print(f"  ! Can't read PDF : {error}")
            continue

        for number, text in pages:
            preview = " ".join(text.split())[:100]  # espaces et sauts de ligne nettoyés
            if not preview:
                preview = "(No texts, empty page or scanned)"
            print(f"Page {number} : {preview}")


if __name__ == "__main__":
    main()
