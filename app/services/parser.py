import pdfplumber
from docx import Document
import tempfile
import os

async def parse_resume(file):
    suffix = file.filename.split(".")[-1].lower()

    # ✅ Save file temporarily
    with tempfile.NamedTemporaryFile(delete=False, suffix=f".{suffix}") as tmp:
        content = await file.read()
        tmp.write(content)
        temp_path = tmp.name

    try:
        # ================= PDF =================
        if suffix == "pdf":
            text = extract_pdf(temp_path)

        # ================= DOCX =================
        elif suffix == "docx":
            text = extract_docx(temp_path)

        else:
            raise ValueError("Unsupported file format")

        # ✅ Safety check
        if not text or not text.strip():
            raise ValueError("No readable text found in file")

        return text

    finally:
        # ✅ CLEANUP TEMP FILE
        if os.path.exists(temp_path):
            os.remove(temp_path)


# ================= PDF =================
def extract_pdf(path):
    text = ""

    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text()
            if page_text:
                text += page_text + "\n"

    return text


# ================= DOCX =================
def extract_docx(path):
    doc = Document(path)
    return "\n".join([p.text for p in doc.paragraphs if p.text.strip()])