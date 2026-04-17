# modeles/vectoriel.py
# Modèle vectoriel : Cosinus, Dice, Jaccard, Overlap, Euclidienne, Produit scalaire

import math
from indexation.preprocesseur import remove_stopwords
from collections import Counter


def _vecteur_requete(mots, index):
    """Construit le vecteur TF-IDF de la requête."""
    compteur = Counter(mots)
    total = len(mots) if mots else 1
    vecteur = {}
    for terme, freq in compteur.items():
        tf = freq / total
        idf = index.idf.get(terme, 0)
        if idf > 0:
            vecteur[terme] = tf * idf
    return vecteur


def _vecteur_doc(doc_id, termes, index):
    """Extrait le vecteur TF-IDF du document pour les termes donnés."""
    return {t: index.get_poids(t, doc_id)
            for t in termes if index.get_poids(t, doc_id) > 0}


def _norme(v):
    return math.sqrt(sum(x ** 2 for x in v.values()))


def cosinus(vq, vd):
    """Similarité cosinus."""
    if not vq or not vd:
        return 0.0
    communs = set(vq) & set(vd)
    produit = sum(vq[t] * vd[t] for t in communs)
    n = _norme(vq) * _norme(vd)
    return produit / n if n else 0.0


def dice(vq, vd):
    """Similarité Dice."""
    if not vq or not vd:
        return 0.0
    communs = set(vq) & set(vd)
    num = 2 * sum(vq[t] * vd[t] for t in communs)
    den = sum(v**2 for v in vq.values()) + sum(v**2 for v in vd.values())
    return num / den if den else 0.0


def jaccard(vq, vd):
    """Similarité Jaccard."""
    if not vq or not vd:
        return 0.0
    tous = set(vq) | set(vd)
    communs = set(vq) & set(vd)
    inter = sum(min(vq.get(t, 0), vd.get(t, 0)) for t in communs)
    union = sum(max(vq.get(t, 0), vd.get(t, 0)) for t in tous)
    return inter / union if union else 0.0


def overlap(vq, vd):
    """Similarité Overlap."""
    if not vq or not vd:
        return 0.0
    communs = set(vq) & set(vd)
    inter = sum(min(vq[t], vd[t]) for t in communs)
    mn = min(sum(abs(v) for v in vq.values()),
             sum(abs(v) for v in vd.values()))
    return inter / mn if mn else 0.0


def euclidienne(vq, vd):
    """Distance euclidienne → score de similarité."""
    tous = set(vq) | set(vd)
    dist = math.sqrt(sum((vq.get(t, 0) - vd.get(t, 0))**2 for t in tous))
    return 1.0 / (1.0 + dist)


def produit_scalaire(vq, vd):
    """Produit scalaire."""
    communs = set(vq) & set(vd)
    return sum(vq[t] * vd[t] for t in communs)


MESURES = {
    "cosinus": cosinus,
    "dice": dice,
    "jaccard": jaccard,
    "overlap": overlap,
    "euclidienne": euclidienne,
    "produit_scalaire": produit_scalaire,
}


class MoteurVectoriel:
    def __init__(self, index, mesure="cosinus"):
        self.index = index
        self.mesure = mesure

    def rechercher(self, requete):
        mots = remove_stopwords(requete.lower().split())
        if not mots:
            return []

        fn = MESURES.get(self.mesure, cosinus)
        vq = _vecteur_requete(mots, self.index)
        if not vq:
            vq = {m: 1.0 for m in mots}  # fallback

        resultats = []
        for doc_id in self.index.get_tous_doc_ids():
            vd = _vecteur_doc(doc_id, list(vq.keys()), self.index)
            score = fn(vq, vd)
            if score > 0:
                resultats.append((doc_id, score))

        # Normalise le produit scalaire
        if self.mesure == "produit_scalaire" and resultats:
            mx = max(s for _, s in resultats)
            if mx > 0:
                resultats = [(d, s / mx) for d, s in resultats]

        resultats.sort(key=lambda x: -x[1])
        return resultats

    def get_termes(self, requete):
        return remove_stopwords(requete.lower().split())

