from api import verifier_prix
import json


histoJSON = "historique_prix.json"

#procédure pour l'ajout du dictionnaire du jeu dans le fichier JSON
def sauvJeu(lstJeu):
    with open(histoJSON, "w") as fi:
        json.dump(lstJeu, fi, indent=2)


nomJeu = input("Entrez l'id du jeu souhaité : ")
prixJeu = float(verifier_prix(nomJeu))

print(f"Prix le plus bas pour {nomJeu} : {prixJeu}€")

#lecture du fichier JSON et récupération des éléments dans un nouveau dictionnaire
with open(histoJSON, "r") as f:
    getJSON = json.load(f)

#boucle pour parcourir le dictionnaire des jeux et comparer les prix
for jeu in getJSON:
    if jeu['nomJeu'] == nomJeu:
        if jeu['prixJeu'] < prixJeu:
            jeu['prixJeu'] = prixJeu
            sauvJeu(getJSON)
            print("Le prix du jeu a augmenté, actualisation du prix.")
        elif jeu['prixJeu'] > prixJeu:
            jeu['prixJeu'] = prixJeu
            sauvJeu(getJSON)
            print("Le prix du jeu a baissé, actualisation du prix.")
        else:
            print("Le prix du jeu est le même.")
        break
else:
    print("Le jeu n'est pas présent dans la liste, ajout du jeu.")
    with open(histoJSON, "w") as fichierJSON:
        nouvJeu = {
            'nomJeu': nomJeu,
            'prixJeu': prixJeu
        }
        getJSON.append(nouvJeu)
        sauvJeu(getJSON)
