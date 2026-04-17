# modeles/flou_lukasiewicz.py
# Modèle flou Lukasiewicz
# Reprend exactement modeles/modele_lukasiewicz.py du TP4

from indexation.preprocesseur import remove_stopwords


class ModeleLukasiewicz:
    """
    Modèle flou de Lukasiewicz (comme TP4) :
      ET : R(d,q1 ∧ q2) = R(d,q1) × R(d,q2)
      OU : R(d,q1 ∨ q2) = R(d,q1) + R(d,q2) - R(d,q1) × R(d,q2)
      NON: R(d,¬q1) = 1 - R(d,q1)
    """

    def et_liste(self, poids):
        """ET flou Lukasiewicz (comme TP4)."""
        if not poids:
            return 0
        r = 1
        for w in poids:
            r *= w
        return r

    def ou_liste(self, poids):
        """OU flou Lukasiewicz (comme TP4)."""
        if not poids:
            return 0
        r = 0
        for w in poids:
            r = r + w - r * w
        return r

    def non(self, w):
        return 1 - w


class MoteurLukasiewicz:
    """Moteur avec le modèle Lukasiewicz (comme recherche.py du TP4)."""

    def __init__(self, index):
        self.index = index
        self.modele = ModeleLukasiewicz()

    def rechercher(self, requete):
        mots = remove_stopwords(requete.lower().split())
        if not mots:
            return []

        resultats = []
        for doc_id in self.index.get_tous_doc_ids():
            poids = [self.index.get_poids(m, doc_id) for m in mots]
            s_et = self.modele.et_liste(poids)
            s_ou = self.modele.ou_liste(poids)
            score = (s_et + s_ou) / 2
            if score > 0:
                resultats.append((doc_id, score))

        resultats.sort(key=lambda x: -x[1])
        return resultats

    def get_termes(self, requete):
        return remove_stopwords(requete.lower().split())

