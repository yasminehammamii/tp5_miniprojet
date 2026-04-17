from PyPDF2 import PdfReader
import re

def extract_words(pdf):
    text = ""
    reader = PdfReader(pdf)
    for page in reader.pages:
        if page.extract_text():
            text += page.extract_text()
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()

if __name__ == "__main__":
    words = extract_words("pdfs-main/cs_document_1.pdf")
    print("Nombre de mots :", len(words))
    print("Exemple :", words)
