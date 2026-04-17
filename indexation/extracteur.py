# indexation/extracteur.py
# Extraction du texte brut depuis PDF, TXT, HTML, DOCX
# Basé sur TP2 (etape1_pdf.py) et TP1 (parties 3,4,5)

import os
import re


def extract_words_pdf(pdf_path):
    """Extrait les mots d'un fichier PDF (comme etape1_pdf.py du TP2)."""
    from PyPDF2 import PdfReader
    text = ""
    try:
        reader = PdfReader(pdf_path)
        for page in reader.pages:
            if page.extract_text():
                text += page.extract_text()
    except Exception as e:
        print(f"Erreur PDF {pdf_path}: {e}")
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()


def extract_words_txt(txt_path):
    """Extrait les mots d'un fichier TXT (comme TP1 partie 2)."""
    try:
        with open(txt_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    except Exception as e:
        print(f"Erreur TXT {txt_path}: {e}")
        return []
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()


def extract_words_html(html_path):
    """Extrait les mots d'un fichier HTML (comme TP1 partie 5)."""
    try:
        with open(html_path, "r", encoding="utf-8", errors="ignore") as f:
            text = f.read()
    except Exception as e:
        print(f"Erreur HTML {html_path}: {e}")
        return []
    # Supprime les balises
    text = re.sub(r"<[^>]+>", " ", text)
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()


def extract_words_docx(docx_path):
    """Extrait les mots d'un fichier DOCX (comme TP1 partie 4)."""
    try:
        from docx import Document
        doc = Document(docx_path)
        text = "\n".join([p.text for p in doc.paragraphs])
    except Exception as e:
        print(f"Erreur DOCX {docx_path}: {e}")
        return []
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()


def extract_words(file_path):
    """Dispatch selon l'extension du fichier."""
    ext = os.path.splitext(file_path)[1].lower()
    if ext == ".pdf":
        return extract_words_pdf(file_path)
    elif ext == ".txt":
        return extract_words_txt(file_path)
    elif ext in (".html", ".htm"):
        return extract_words_html(file_path)
    elif ext == ".docx":
        return extract_words_docx(file_path)
    return []


def get_type(file_path):
    ext = os.path.splitext(file_path)[1].lower()
    return {".pdf": "PDF", ".txt": "TXT", ".html": "HTML",
            ".htm": "HTML", ".docx": "DOCX"}.get(ext, "?")

