# modeles/flou_kraft.py
# Modèle flou Kraft et al. (min-max)
# Reprend exactement modeles/modele_kraft.py du TP4

from indexation.preprocesseur import remove_stopwords


class ModeleKraft:
    """
    Modèle flou de Kraft et al. (min-max) (comme TP4) :
      ET : R(d,q1 ∧ q2) = min(R(d,q1), R(d,q2))
      OU : R(d,q1 ∨ q2) = max(R(d,q1), R(d,q2))
      NON: R(d,¬q1) = 1 - R(d,q1)
    """

    def et_liste(self, poids):
        """ET flou Kraft (comme TP4)."""
        return min(poids) if poids else 0

    def ou_liste(self, poids):
        """OU flou Kraft (comme TP4)."""
        return max(poids) if poids else 0

    def non(self, w):
        return 1 - w


class MoteurKraft:
    """Moteur avec le modèle Kraft (comme recherche.py du TP4)."""

    def __init__(self, index):
        self.index = index
        self.modele = ModeleKraft()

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

