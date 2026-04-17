# interface/app.py
# Interface graphique Tkinter (comme interface.py du TP4, enrichie pour le TP5)
# Permet : saisir une requête, choisir le modèle, lancer la recherche,
#          afficher résultats ordonnés par score, afficher snippet, ouvrir le doc.

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox
import os
import sys
import subprocess

from modeles.booleen_classique import BooleanClassique
from modeles.booleen_etendu import ModeleBoolEtendu
from modeles.flou_lukasiewicz import MoteurLukasiewicz
from modeles.flou_kraft import MoteurKraft
from modeles.vectoriel import MoteurVectoriel


class Interface:
    def __init__(self, index):
        self.index = index

        # Instanciation des moteurs (comme recherche.py du TP4)
        self.moteurs = {
            "Booléen classique":  BooleanClassique(index),
            "Booléen étendu":     ModeleBoolEtendu(index),
            "Flou - Lukasiewicz": MoteurLukasiewicz(index),
            "Flou - Kraft":       MoteurKraft(index),
            "Vectoriel - Cosinus":          MoteurVectoriel(index, "cosinus"),
            "Vectoriel - Dice":             MoteurVectoriel(index, "dice"),
            "Vectoriel - Jaccard":          MoteurVectoriel(index, "jaccard"),
            "Vectoriel - Overlap":          MoteurVectoriel(index, "overlap"),
            "Vectoriel - Euclidienne":      MoteurVectoriel(index, "euclidienne"),
            "Vectoriel - Produit scalaire": MoteurVectoriel(index, "produit_scalaire"),
        }

        # ── Fenêtre principale ────────────────────────────────────────────────
        self.fenetre = tk.Tk()
        self.fenetre.title("TP5 - Système de Recherche d'Information")
        self.fenetre.geometry("900x650")
        self.fenetre.configure(bg="#f0f0f0")
        self._construire_interface()

    # ── Construction de l'interface ───────────────────────────────────────────

    def _construire_interface(self):
        # Titre
        tk.Label(
            self.fenetre,
            text="SRI - Système de Recherche d'Information",
            font=("Arial", 16, "bold"),
            bg="#f0f0f0"
        ).pack(pady=8)

        # ── Sélection du modèle (comme TP4) ──────────────────────────────────
        frame_modele = tk.Frame(self.fenetre, bg="#f0f0f0")
        frame_modele.pack(pady=4)
        tk.Label(frame_modele, text="Modèle :", bg="#f0f0f0", font=("Arial", 11)).pack(side=tk.LEFT)
        self.cb_modele = ttk.Combobox(
            frame_modele,
            values=list(self.moteurs.keys()),
            state="readonly",
            width=35,
            font=("Arial", 11)
        )
        self.cb_modele.pack(side=tk.LEFT, padx=6)
        self.cb_modele.set("Vectoriel - Cosinus")

        # ── Saisie de la requête ──────────────────────────────────────────────
        frame_req = tk.Frame(self.fenetre, bg="#f0f0f0")
        frame_req.pack(fill=tk.X, padx=20, pady=4)
        tk.Label(frame_req, text="Requête :", bg="#f0f0f0", font=("Arial", 11)).pack(anchor=tk.W)
        self.entry = tk.Entry(frame_req, width=70, font=("Arial", 12))
        self.entry.pack(side=tk.LEFT, pady=4, fill=tk.X, expand=True)
        self.entry.bind("<Return>", lambda e: self.chercher())

        # ── Boutons opérateurs (amélioration demandée dans TP3/TP4) ──────────
        frame_ops = tk.Frame(self.fenetre, bg="#f0f0f0")
        frame_ops.pack(pady=2)
        for label, valeur in [("ET", " ET "), ("OU", " OU "), ("NON", " NON "), ("( )", "()")]:
            tk.Button(
                frame_ops, text=label,
                command=lambda v=valeur: self._inserer_operateur(v),
                width=5, bg="#dde", font=("Arial", 10)
            ).pack(side=tk.LEFT, padx=3)

        # ── Bouton Chercher ───────────────────────────────────────────────────
        tk.Button(
            self.fenetre, text="Chercher",
            command=self.chercher,
            bg="#4CAF50", fg="white",
            font=("Arial", 12, "bold"), width=14
        ).pack(pady=6)

        # ── Zone de résultats (comme TP4) ─────────────────────────────────────
        self.txt = scrolledtext.ScrolledText(
            self.fenetre,
            height=22,
            font=("Courier", 10),
            wrap=tk.WORD
        )
        self.txt.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)

        # Tags de mise en forme
        self.txt.tag_config("titre", foreground="#2244aa", font=("Courier", 10, "bold"))
        self.txt.tag_config("score", foreground="#007700")
        self.txt.tag_config("snippet", foreground="#555555", font=("Courier", 9, "italic"))
        self.txt.tag_config("type_pdf",  foreground="#cc0000")
        self.txt.tag_config("type_txt",  foreground="#007799")
        self.txt.tag_config("type_html", foreground="#cc6600")
        self.txt.tag_config("type_docx", foreground="#006600")
        self.txt.tag_config("erreur", foreground="red")

        # ── Barre de statut ───────────────────────────────────────────────────
        self.statut = tk.Label(
            self.fenetre,
            text=f"Prêt — {len(self.index.docs)} documents indexés",
            relief=tk.SUNKEN, anchor=tk.W,
            font=("Arial", 9), bg="#e0e0e0"
        )
        self.statut.pack(side=tk.BOTTOM, fill=tk.X)

    # ── Actions ───────────────────────────────────────────────────────────────

    def _inserer_operateur(self, valeur):
        """Insère un opérateur dans le champ de requête."""
        pos = self.entry.index(tk.INSERT)
        self.entry.insert(pos, valeur)
        self.entry.focus()

    def chercher(self):
        """Lance la recherche et affiche les résultats (comme TP4)."""
        requete = self.entry.get().strip()
        if not requete:
            messagebox.showwarning("Attention", "Veuillez entrer une requête.")
            return

        nom_modele = self.cb_modele.get()
        moteur = self.moteurs.get(nom_modele)
        if not moteur:
            return

        self.txt.delete(1.0, tk.END)

        # En-tête
        self.txt.insert(tk.END, f"Requête : {requete}\n")
        self.txt.insert(tk.END, f"Modèle  : {nom_modele}\n")
        self.txt.insert(tk.END, "=" * 60 + "\n\n")

        # Recherche
        try:
            resultats = moteur.rechercher(requete)
            termes = moteur.get_termes(requete)
        except Exception as e:
            self.txt.insert(tk.END, f"Erreur : {e}\n", "erreur")
            return

        if not resultats:
            self.txt.insert(tk.END, "Aucun résultat trouvé.\n")
            self.statut.config(text="0 résultat")
            return

        self.statut.config(text=f"{len(resultats)} résultat(s) — Modèle : {nom_modele}")

        # Affichage des résultats
        for i, (doc_id, score) in enumerate(resultats, 1):
            doc = self.index.docs.get(doc_id, {})
            nom   = doc.get("nom", "?")
            dtype = doc.get("type", "?")
            chemin = doc.get("chemin", "")

            # Numéro + nom du document
            self.txt.insert(tk.END, f"{i:3d}. ", "titre")
            tag_type = f"type_{dtype.lower()}"
            self.txt.insert(tk.END, f"[{dtype}] ", tag_type)
            self.txt.insert(tk.END, f"{nom}\n", "titre")

            # Score de pertinence (comme TP4)
            self.txt.insert(tk.END, f"       Score : {score:.4f}\n", "score")

            # Extrait du contenu (amélioration demandée dans TP3/TP4)
            snippet = self.index.extraire_snippet(doc_id, termes)
            if snippet:
                self.txt.insert(tk.END, f"       ↳ {snippet}\n", "snippet")

            # Lien cliquable pour ouvrir le document
            lien = tk.Label(
                self.txt,
                text=f"  📂 Ouvrir : {nom}",
                fg="#0055cc",
                cursor="hand2",
                font=("Arial", 9, "underline"),
                bg="white"
            )
            lien.bind("<Button-1>", lambda e, p=chemin: self._ouvrir(p))
            self.txt.window_create(tk.END, window=lien)
            self.txt.insert(tk.END, "\n\n")

    def _ouvrir(self, chemin):
        """Ouvre le document avec l'application par défaut."""
        try:
            if sys.platform == "darwin":
                subprocess.Popen(["open", chemin])
            elif sys.platform == "win32":
                os.startfile(chemin)
            else:
                subprocess.Popen(["xdg-open", chemin])
        except Exception as e:
            messagebox.showerror("Erreur", f"Impossible d'ouvrir : {e}")

    def lancer(self):
        self.fenetre.mainloop()

