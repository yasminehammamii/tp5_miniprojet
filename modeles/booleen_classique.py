"""
Modèle Booléen Classique
Basé sur TP3 - Opérateurs ET, OU, NON
"""
import re
from indexation.preprocesseur import stem_words


class BooleanClassique:
    """Modèle booléen classique avec opérateurs ET, OU, NON (TP3)"""

    def __init__(self, indexeur):
        self.idx = indexeur

    def docs_terme(self, terme):
        """Retourne l'ensemble des doc_id contenant le terme"""
        t_stem = stem_word(terme.lower().strip())
        ids = set(self.idx.index_inv.get(t_stem, []))
        if not ids:
            ids = set(self.idx.index_inv.get(terme.lower().strip(), []))
        return ids

    def op_et(self, e1, e2):
        return e1 & e2

    def op_ou(self, e1, e2):
        return e1 | e2

    def op_non(self, e):
        return set(self.idx.documents.keys()) - e

    def parser(self, requete):
        """Parse et évalue une requête booléenne (TP3)"""
        r = requete.strip()
        r = re.sub(r'\bAND\b', 'ET', r, flags=re.IGNORECASE)
        r = re.sub(r'\bOR\b',  'OU', r, flags=re.IGNORECASE)
        r = re.sub(r'\bNOT\b', 'NON', r, flags=re.IGNORECASE)
        return self._eval(r.strip())

    def _eval(self, expr):
        expr = expr.strip()
        if expr.startswith('(') and self._matching_paren(expr) == len(expr) - 1:
            return self._eval(expr[1:-1])
        pos = self._find_op(expr, ' OU ')
        if pos != -1:
            return self.op_ou(self._eval(expr[:pos]), self._eval(expr[pos+4:]))
        pos = self._find_op(expr, ' ET ')
        if pos != -1:
            return self.op_et(self._eval(expr[:pos]), self._eval(expr[pos+4:]))
        if expr.upper().startswith('NON '):
            return self.op_non(self._eval(expr[4:]))
        return self.docs_terme(expr)

    def _find_op(self, expr, op):
        depth = 0
        i = 0
        while i < len(expr):
            if expr[i] == '(':
                depth += 1
            elif expr[i] == ')':
                depth -= 1
            elif depth == 0 and expr[i:i+len(op)] == op:
                return i
            i += 1
        return -1

    def _matching_paren(self, expr):
        depth = 0
        for i, c in enumerate(expr):
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    return i
        return -1

    def rechercher(self, requete):
        """Retourne liste de (doc_id, score=1.0) triés"""
        ids = self.parser(requete)
        results = [(doc_id, 1.0) for doc_id in ids]
        return sorted(results, key=lambda x: -x[1])