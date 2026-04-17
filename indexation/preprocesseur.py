# indexation/preprocesseur.py
# Suppression des stopwords et stemming
# Reprend exactement etape2_stopwords.py et etape3_stemming.py du TP2

# ── Stopwords (comme etape2_stopwords.py du TP2) ──────────────────────────────
STOPWORDS = {
    "a", "an", "and", "are", "as", "at", "be", "by", "for", "from",
    "has", "he", "in", "is", "it", "of", "on", "that", "the", "to",
    "was", "were", "with", "this", "but", "or", "not", "they", "we",
    "which", "have", "had", "his", "her", "their", "its", "our",
    "been", "being", "do", "did", "does", "will", "would", "could",
    "should", "may", "might", "can", "also", "more", "than", "so",
    "if", "about", "up", "out", "into", "then", "there", "when",
    "where", "who", "how", "all", "any", "such", "each", "only",
    # Stopwords français
    "le", "la", "les", "un", "une", "des", "du", "de", "et", "en",
    "est", "sont", "au", "aux", "ce", "se", "sa", "son", "ses",
    "je", "tu", "il", "elle", "nous", "vous", "ils", "elles",
    "me", "te", "lui", "leur", "leurs", "mon", "ton", "notre",
    "votre", "qui", "que", "qu", "dont", "ou", "ni", "car", "si",
    "ne", "pas", "plus", "très", "bien", "aussi", "même", "tout",
    "tous", "toute", "par", "sur", "sous", "dans", "avec", "sans",
    "entre", "vers", "chez", "mais", "donc", "puis", "quand",
    "cela", "ceci", "ici", "là", "non", "oui", "on", "y",
    "peu", "trop", "encore", "après", "avant", "comme", "lors",
}


def remove_stopwords(words):
    """Supprime les stopwords (comme etape2_stopwords.py du TP2)."""
    return [w for w in words if w not in STOPWORDS and len(w) > 1]


# ── Stemming (comme etape3_stemming.py du TP2) ────────────────────────────────
def stem_words(words):
    """Stemming avec PorterStemmer de nltk (comme etape3_stemming.py du TP2)."""
    try:
        from nltk.stem import PorterStemmer
        stemmer = PorterStemmer()
        return [stemmer.stem(w) for w in words]
    except Exception:
        # Fallback si nltk pas disponible
        return words

