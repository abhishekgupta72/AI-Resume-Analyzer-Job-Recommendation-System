from io import BytesIO
import fitz
from docx import Document

def extract_resume_text(uploaded_file) -> str:
    """Extract text from an uploaded PDF or DOCX Streamlit file object."""
    name = uploaded_file.name.lower()
    raw = uploaded_file.getvalue()
    if name.endswith(".pdf"):
        chunks = []
        with fitz.open(stream=raw, filetype="pdf") as pdf:
            for page in pdf:
                chunks.append(page.get_text("text"))
        return "\n".join(chunks)
    if name.endswith(".docx"):
        document = Document(BytesIO(raw))
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
        for table in document.tables:
            for row in table.rows:
                paragraphs.append(" | ".join(cell.text for cell in row.cells))
        return "\n".join(paragraphs)
    raise ValueError("Unsupported file format. Please upload PDF or DOCX.")
