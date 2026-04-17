import os
import pandas as pd

from collections.etape1_pdf import extract_words
from etape2_stopwords import remove_stopwords
from etape3_stemming import stem_words
from etape4_tf import compute_tf
from etape5_idf import compute_idf
from etape6_tfidf import compute_tfidf

documents = {}

for file in os.listdir("TP2-Indexation-main/pdfs-main"):
    if file.endswith(".pdf"):
        words = extract_words("pdfs-main/" + file)
        words = remove_stopwords(words)
        words = stem_words(words)
        documents[file] = words

idf = compute_idf(documents)

tfidf_docs = {}
for doc in documents:
    tf = compute_tf(documents[doc])
    tfidf_docs[doc] = compute_tfidf(tf, idf)

matrix = pd.DataFrame(tfidf_docs).fillna(0)

print("Matrice TF-IDF :")

print(matrix)