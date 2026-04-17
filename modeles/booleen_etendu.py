

import math
from indexation.preprocesseur import remove_stopwords


class ModeleEtendu:
    """
    Modèle booléen étendu avec p-norm (p=2).
    Formules du TP4 :
      R(dj, qor)  = (Σ wi^p / m)^(1/p)
      R(dj, qand) = 1 - (Σ (1-wi)^p / m)^(1/p)
    """

    def __init__(self, p=2):
        self.p = p

    def ou(self, poids):
        """Score OU étendu (comme TP4)."""
        if not poids:
            return 0
        return (sum(w ** self.p for w in poids) / len(poids)) ** (1 / self.p)

    def et(self, poids):
        """Score ET étendu (comme TP4)."""
        if not poids:
            return 0
        return 1 - (sum((1 - w) ** self.p for w in poids) / len(poids)) ** (1 / self.p)

    def non(self, w):
        return 1 - w


class ModeleBoolEtendu:
    """Moteur de recherche avec le modèle étendu (comme recherche.py du TP4)."""

    def __init__(self, index):
        self.index = index
        self.modele = ModeleEtendu(p=2)

    def rechercher(self, requete):
        mots = remove_stopwords(requete.lower().split())
        if not mots:
            return []

        resultats = []
        for doc_id in self.index.get_tous_doc_ids():
            poids = [self.index.get_poids(m, doc_id) for m in mots]
            s_ou = self.modele.ou(poids)
            s_et = self.modele.et(poids)
            score = (s_ou + s_et) / 2
            if score > 0:
                resultats.append((doc_id, score))

        resultats.sort(key=lambda x: -x[1])
        return resultats

    def get_termes(self, requete):
        return remove_stopwords(requete.lower().split())

