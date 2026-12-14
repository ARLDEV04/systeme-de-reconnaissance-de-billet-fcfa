"""Petite page web : prendre ou importer la photo d'un billet et voir sa valeur.

Utilisation (depuis la racine du projet) : python app.py
"""
from pathlib import Path

import gradio as gr
import keras
import numpy as np
from PIL import Image, ImageOps
from pillow_heif import register_heif_opener

register_heif_opener()  # permet de lire les photos HEIC (iPhone)

MODELE = Path(__file__).parent / "models" / "mobilenet_model.keras"
CLASSES = ["500", "1000", "2000", "5000", "10000"]  # même ordre qu'à l'entraînement
SEUIL = 0.70  # même seuil de prediction

modele = keras.models.load_model(MODELE)  # chargé une seule fois, au démarrage


def pretraiter(image):
    """Mêmes étapes que dans predire.py."""
    image = ImageOps.exif_transpose(image).convert("RGB")
    image.thumbnail((640, 640), Image.Resampling.LANCZOS)
    image = ImageOps.contain(image, (200, 200), Image.Resampling.LANCZOS)

    fond = Image.new("RGB", (224, 224))
    fond.paste(image, ((224 - image.width) // 2, (224 - image.height) // 2))

    tableau = np.array(fond, dtype="float32")
    return np.expand_dims(tableau, axis=0)


def predire(image):
    if image is None:
        return "Ajoute d'abord une photo."

    probabilites = modele.predict(pretraiter(image), verbose=0)[0]
    meilleure = np.argmax(probabilites)

    if probabilites[meilleure] < SEUIL:
        return "Reprends la photo"
    return CLASSES[meilleure] + " FCFA"


page = gr.Interface(
    fn=predire,
    inputs=gr.Image(
        label="Photo du billet",
        type="pil",
        format="png",
        sources=["upload", "webcam"],
        # Sans cette option, l'image de la webcam serait inversée comme dans un miroir
        webcam_options=gr.WebcamOptions(mirror=False),
    ),
    outputs=gr.Textbox(label="Réponse"),
    title="Système de reconnaissance de billets FCFA",
    description="Prototype : il peut se tromper et ne vérifie pas l'authenticité d'un billet.",
    flagging_mode="never",
)

if __name__ == "__main__":
    page.launch()
