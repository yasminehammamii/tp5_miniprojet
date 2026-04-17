# TP5 — Mini-projet SRI : Système complet de Recherche d'Information

## Structure du projet (exactement comme demandé dans le TP5)

```
TP5_MINI_PROJET/
├── indexation/
│   ├── extracteur.py     # Extraction texte PDF, TXT, HTML, DOCX
│   ├── preprocesseur.py  # Stopwords (TP2), stemming (TP2)
│   └── indexeur.py       # TF (TP2), IDF (TP2), TF-IDF (TP2), index
│
├── modeles/
│   ├── booleen_classique.py    # ET, OU, NON (TP3)
│   ├── booleen_etendu.py       # p-norm p=2 (TP4)
│   ├── flou_lukasiewicz.py     # Lukasiewicz (TP4)
│   ├── flou_kraft.py           # Kraft min-max (TP4)
│   └── vectoriel.py            # Cosinus, Dice, Jaccard, Overlap, Euclidienne, Produit scalaire
│
├── interface/
│   └── app.py            # Interface Tkinter
│
├── collections/
│   ├── txt/   (10 documents)
│   ├── html/  (10 documents)
│   ├── pdf/   (10 documents)
│   └── docx/  (10 documents)
│
├── main.py
└── README.md
```

## Installation

```bash
pip install PyPDF2 python-docx nltk
```

## Lancement

```bash
python main.py
```

## Modèles implémentés

| Catégorie | Modèle | Formule |
|-----------|--------|---------|
| Booléen classique (TP3) | ET, OU, NON | Ensembliste |
| Booléen étendu (TP4) | p-norm p=2 | R(OU)=(Σwᵢ²/m)^½, R(ET)=1-(Σ(1-wᵢ)²/m)^½ |
| Flou Lukasiewicz (TP4) | ET=∏wᵢ, OU=Σwᵢ-∏wᵢ | Probabiliste flou |
| Flou Kraft (TP4) | ET=min, OU=max | Min-max |
| Vectoriel | Cosinus | cos(q,d)=q·d/(‖q‖‖d‖) |
| Vectoriel | Dice | 2‖q∩d‖/(‖q‖²+‖d‖²) |
| Vectoriel | Jaccard | ‖q∩d‖/‖q∪d‖ |
| Vectoriel | Overlap | ‖q∩d‖/min(‖q‖,‖d‖) |
| Vectoriel | Euclidienne | 1/(1+dist(q,d)) |
| Vectoriel | Produit scalaire | q·d |

## Fonctions réutilisées des TP précédents

- **TP2** : `compute_tf`, `compute_idf`, `compute_tfidf`, `remove_stopwords`, `stem_words`
- **TP3** : Opérateurs booléens `et`, `ou`, `non`, parser de requêtes
- **TP4** : `ModeleEtendu` (p-norm), `ModeleLukasiewicz`, `ModeleKraft`
