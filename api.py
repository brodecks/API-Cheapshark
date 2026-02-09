import requests


def verifier_prix(nom_jeu):
    url = f"https://www.cheapshark.com/api/1.0/games?title={nom_jeu}"
    reponse = requests.get(url)
    donnees = reponse.json()

    prix_actuel = donnees[0]['cheapest']
    return float(prix_actuel)
