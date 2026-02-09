from api import verifier_prix
import json

histoJSON = "historique_prix.json"

nomJeu = input("Entrez l'id du jeu souhaité : ")
prixJeu = verifier_prix(nomJeu)

print(f"Prix le plus bas pour {nomJeu} : {prixJeu}€")

dictioJeu = {
    'nomJeu': nomJeu,
    'prixJeu': prixJeu
}

with open(histoJSON, "r") as f:
    getJSON = json.load(f)

with open(histoJSON, "w") as fichierJSON:
    getJSON.append(dictioJeu)
    json.dump(getJSON, fichierJSON, indent=2)
print("Données bien sauvergardé dans le fichier JSON")
