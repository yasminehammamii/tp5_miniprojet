# main.py
# Point d'entrée du système SRI (comme main.py du TP4)

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

from indexation.indexeur import Indexeur
from interface.app import Interface


def main():
    print("TP5 - Démarrage du SRI...")

    # 1. Construction de l'index
    dossier = os.path.join(BASE_DIR, "collections")
    index = Indexeur(dossier)
    index.construire()

    if not index.docs:
        print("Aucun document indexé !")
        return

    # 2. Lancement de l'interface
    Interface(index).lancer()


if __name__ == "__main__":
    main()


