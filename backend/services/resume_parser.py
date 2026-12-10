
from pypdf import PdfReader
from docx import Document
import os


def extract_resume_text(file_path):

    extension = os.path.splitext(file_path)[1].lower()

    # Extract text from PDF
    if extension == ".pdf":

        reader = PdfReader(file_path)
        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    # Extract text from DOCX
    elif extension == ".docx":

        document = Document(file_path)
        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    else:
        raise ValueError("Unsupported file format")
