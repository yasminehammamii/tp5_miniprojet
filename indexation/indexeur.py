# indexation/indexeur.py
# Calcul TF-IDF et index inversé
# Reprend exactement etape4_tf.py, etape5_idf.py, etape6_tfidf.py du TP2

import os
import glob
import math
from collections import Counter

from indexation.extracteur import extract_words, get_type
from indexation.preprocesseur import remove_stopwords, stem_words


# ── TF (comme etape4_tf.py du TP2) ───────────────────────────────────────────
def compute_tf(words):
    tf = {}
    total = len(words)
    if total == 0:
        return tf
    counts = Counter(words)
    for term in counts:
        tf[term] = counts[term] / total
    return tf


# ── IDF (comme etape5_idf.py du TP2) ─────────────────────────────────────────
def compute_idf(documents):
    idf = {}
    N = len(documents)
    if N == 0:
        return idf
    terms = set(term for doc in documents.values() for term in doc)
    for term in terms:
        df = sum(1 for doc in documents.values() if term in doc)
        idf[term] = math.log(N / df) if df > 0 else 0
    return idf


# ── TF-IDF (comme etape6_tfidf.py du TP2) ────────────────────────────────────
def compute_tfidf(tf, idf):
    tfidf = {}
    for term in tf:
        tfidf[term] = tf[term] * idf.get(term, 0)
    return tfidf


# ── Indexeur principal ────────────────────────────────────────────────────────
class Indexeur:
    def __init__(self, dossier_collection):
        self.dossier = dossier_collection
        self.docs = {}        # doc_id -> {"nom", "chemin", "type", "texte_brut"}
        self.tfidf = {}       # doc_id -> {terme: poids}
        self.tf = {}          # doc_id -> {terme: tf}
        self.idf = {}         # terme -> idf
        self.tokens_docs = {} # doc_id -> [mots prétraités]

    def construire(self):
        print("=== Indexation en cours ===")

        # 1. Lire tous les documents (PDF, TXT, HTML, DOCX)
        extensions = ["*.pdf", "*.txt", "*.html", "*.htm", "*.docx"]
        fichiers = []
        for ext in extensions:
            fichiers += glob.glob(
                os.path.join(self.dossier, "**", ext), recursive=True
            )

        if not fichiers:
            print(f"Aucun fichier trouvé dans {self.dossier}")
            return

        docs_mots = {}  # pour compute_idf

        for doc_id, chemin in enumerate(sorted(fichiers)):
            nom = os.path.basename(chemin)
            # Extraction du texte brut
            mots = extract_words(chemin)
            # Suppression des stopwords (comme TP2)
            mots = remove_stopwords(mots)
            # Filtre les nombres seuls
            mots = [m for m in mots if not m.isdigit()]

            if not mots:
                print(f"  [SKIP] {nom}")
                continue

            self.docs[doc_id] = {
                "nom": nom,
                "chemin": chemin,
                "type": get_type(chemin),
                "texte_brut": open(chemin, "r", encoding="utf-8", errors="ignore").read()
                              if chemin.endswith((".txt", ".html", ".htm")) else nom,
            }
            self.tokens_docs[doc_id] = mots
            docs_mots[doc_id] = mots
            self.tf[doc_id] = compute_tf(mots)
            print(f"  ✓ [{doc_id:02d}] {nom} ({len(mots)} mots)")

        # 2. Calcul IDF sur tous les docs
        self.idf = compute_idf(docs_mots)

        # 3. Calcul TF-IDF pour chaque doc
        for doc_id in self.docs:
            self.tfidf[doc_id] = compute_tfidf(self.tf[doc_id], self.idf)

        print(f"=== {len(self.docs)} documents indexés ===\n")

    def get_poids(self, terme, doc_id):
        """Retourne le poids TF-IDF d'un terme dans un document."""
        return self.tfidf.get(doc_id, {}).get(terme, 0)

    def get_docs_avec_terme(self, terme):
        """Retourne l'ensemble des doc_ids contenant ce terme."""
        return {doc_id for doc_id, tfidf in self.tfidf.items()
                if terme in tfidf and tfidf[terme] > 0}

    def get_tous_doc_ids(self):
        return set(self.docs.keys())

    def extraire_snippet(self, doc_id, termes_requete, n=200):
        """Extrait 2 lignes de contexte autour des termes de la requête."""
        texte = self.docs.get(doc_id, {}).get("texte_brut", "")
        if not texte:
            return ""
        texte_lower = texte.lower()
        for terme in termes_requete:
            pos = texte_lower.find(terme.lower())
            if pos != -1:
                start = max(0, pos - 40)
                end = min(len(texte), start + n)
                snippet = texte[start:end].replace("\n", " ").strip()
                return ("..." if start > 0 else "") + snippet + "..."
        return texte[:n].replace("\n", " ") + "..."

