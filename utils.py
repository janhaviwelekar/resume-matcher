import PyPDF2
import docx
import io


def read_file(uploaded_file) -> str:
    """Extract text from PDF, DOCX, or TXT uploaded via Streamlit."""
    name = uploaded_file.name.lower()

    if name.endswith(".pdf"):
        reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
        return "\n".join(page.extract_text() or "" for page in reader.pages)

    elif name.endswith(".docx"):
        doc = docx.Document(io.BytesIO(uploaded_file.read()))
        return "\n".join(para.text for para in doc.paragraphs)

    else:  # plain text
        return uploaded_file.read().decode("utf-8", errors="ignore")