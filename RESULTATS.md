# Résultats

## En bref

Le modèle retenu, MobileNetV3Small, reconnaît correctement **26 des 50 photos de test (52 %)**. Ces photos montrent des billets jamais vus à l’entraînement. Un choix au hasard donnerait environ 20 %.

## Comparaison des modèles

| Modèle | Validation (billet C) | Test (billet D) |
|---|---|---|
| CNN entraîné de zéro | environ 40 à 57 % selon les essais | 40 % (20 / 50) |
| MobileNetV3Small | 70 % en moyenne selon les essais | 52 % (26 / 50) |


MobileNetV3 est nettement meilleur en validation, mais l’écart au test n’est que de 6 photos.

## Matrice de confusion (MobileNetV3, test)

![Matrice de confusion sur le test](resultats/mobilenet/matrice.png)

- Les billets de 500 et de 5 000 sont tous reconnus, mais le modèle répond souvent ces deux valeurs à tort (44 réponses sur 50 sont 500 ou 5 000).
- Le billet de 2 000 est le plus souvent confondu avec celui de 5 000.
- Aucun billet de 1000 n'est correctement reconnu ce qui est alarmant.