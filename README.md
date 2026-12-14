# Présentation

Ce projet reconnaît la valeur d’un billet en francs CFA à partir d’une photo, parmi cinq dénominations : 500, 1 000, 2 000, 5 000 et 10 000 FCFA.

Il s’agit d’un **prototype** encore améliorable qui a été entrainé sur une quantité réduite de données.

## Données

Quatre billets physiques différents par dénomination (A, B, C et D), séparés pour qu’un même billet n’apparaisse jamais dans deux ensembles d’évaluation.

| Ensemble | Billets | Photos par dénomination | Total |
|---|---|---|---|
| Entraînement | A et B | 14 | 70 |
| Validation | C | 6 | 30 |
| Test | D | 10 | 50 |

Chaque photo est orientée selon ses métadonnées EXIF, convertie en RGB et placée sans déformation sur un fond noir de 224 × 224 pixels. L’augmentation (rotation, décalage, zoom, luminosité, contraste) ne s’applique qu’à l’entraînement.

## Modèles

- **MobileNetV3Small** pré-entraîné sur ImageNet : 70 époques avec la base figée, puis 20 époques d’ajustement fin sur les 20 dernières couches. C’est le modèle utilisé par `predire.py`.
- **CNN entraîné de zéro**, conçu pour réaliser une comparaison et pour mieux comprendre les CNN.

Les réglages ont été choisis sur la validation, puis chaque modèle final a été réentraîné sur A, B et C avant le test.

## Limites

- Très peu de billets physiques différents, ce qui limite la généralisation.
- Les 10 photos de test d’une dénomination montrent le même billet : elles ne sont pas indépendantes.
- Le modèle choisit toujours parmi les cinq dénominations, même devant une image sans billet. Le seuil de confiance n’écarte qu’une partie de ces cas.

## NB
Les scores, la matrice de confusion et l’analyse des erreurs sont dans [la page de résultats](RESULTATS.md).

# Installation

Python 3.12 

```bash
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # Linux ou macOS
pip install -r requirements.txt
```

# Utilisation

## Reconnaître un billet

```bash
python predire.py photo.jpg
```
ou

## Page web

```bash
python app.py
```
Ouvrez l’adresse affichée, puis importez ou prenez une photo du billet.

Le script affiche la valeur du billet, par exemple `5000 FCFA`, ou `Reprends la photo` si la probabilité la plus élevée est inférieure à 70 %. Il accepte les formats JPEG, PNG, WEBP, BMP et HEIC.

Pour de meilleurs résultats, photographiez un billet net, bien éclairé et occupant la plus grande partie de l’image.

## Refaire les entraînements

Ouvrez les notebooks du dossier `notebook/` avec l’environnement `.venv` et exécutez les cellules dans l’ordre. Le premier lancement de MobileNetV3 télécharge les poids ImageNet.

