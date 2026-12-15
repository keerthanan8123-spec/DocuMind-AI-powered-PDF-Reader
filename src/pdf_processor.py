import pymupdf as fitz


def extract_text_from_pdf(pdf_file):
    """
    Extract text from an uploaded PDF file.
    Returns text along with page numbers.
    """

    extracted_pages = []

    try:
        pdf_document = fitz.open(stream=pdf_file.read(), filetype="pdf")

        for page_number, page in enumerate(pdf_document, start=1):
            page_text = page.get_text()

            if page_text.strip():
                extracted_pages.append({
                    "page": page_number,
                    "text": page_text
                })

        pdf_document.close()

        return extracted_pages

    except Exception as e:
        raise ValueError(f"Error extracting PDF text: {e}")


def get_full_text(extracted_pages):
    """
    Combine extracted text from all pages.
    """

    full_text = ""

    for page in extracted_pages:
        full_text += f"\nPage {page['page']}:\n"
        full_text += page["text"]

    return full_text