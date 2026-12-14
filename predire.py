"""Affiche la valeur d'un billet FCFA à partir d'une photo.

Utilisation (depuis la racine du projet) : python predire.py photo.jpg
Formats acceptés : JPEG, PNG, WEBP, BMP, HEIC.
"""
import sys
from pathlib import Path

import keras
import numpy as np
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()  # permet à Pillow de lire les photos HEIC (iPhone)

MODELE = Path(__file__).parent / "models" / "mobilenet_model.keras"
CLASSES = ["500", "1000", "2000", "5000", "10000"]  # même ordre qu'à l'entraînement
SEUIL = 0.70  # en dessous de cette probabilité, on demande une nouvelle photo


def pretraiter(chemin):
    """Mêmes étapes que dans preparer_donnees.py."""
    image = Image.open(chemin)
    image = ImageOps.exif_transpose(image).convert("RGB")
    image.thumbnail((640, 640), Image.Resampling.LANCZOS)
    image = ImageOps.contain(image, (200, 200), Image.Resampling.LANCZOS)

    fond = Image.new("RGB", (224, 224))
    fond.paste(image, ((224 - image.width) // 2, (224 - image.height) // 2))

    tableau = np.array(fond, dtype="float32")
    return np.expand_dims(tableau, axis=0)  # un lot d'une seule image


if len(sys.argv) != 2:
    sys.exit("Utilisation : python predire.py photo.jpg")

try:
    photo = pretraiter(sys.argv[1])
except OSError:
    sys.exit("Impossible de lire cette image.")

modele = keras.models.load_model(MODELE)
probabilites = modele.predict(photo, verbose=0)[0]
meilleure = np.argmax(probabilites)

if probabilites[meilleure] < SEUIL:
    print("Reprends la photo")
else:
    print(CLASSES[meilleure], "FCFA")
