import json
import datetime

print("=== BOT BOUTIQUE PRO V3 ===")
FICHIER = "commandes.json"

# Charger ou créer la base
try:
    with open(FICHIER, "r") as f:
        data = json.load(f)
except:
    data = {"produits": {}, "commandes": []}

produits = data.get("produits", {
    "1": {"nom": "Chaussure Nike", "prix": 50, "stock": 10},
    "2": {"nom": "Sac à main", "prix": 30, "stock": 15},
    "3": {"nom": "Vêtement complet", "prix": 40, "stock": 8}
})
commandes = data.get("commandes", [])
panier = []

def sauvegarder():
    with open(FICHIER, "w") as f:
        json.dump({"produits": produits, "commandes": commandes}, f)

while True:
    print("\nCommandes: catalogue, admin, panier, commander, quitter")
    msg = input("Client: ").lower()

    if msg == "admin": # PANEL POUR LE PATRON
        print("\n--- PANEL ADMIN ---")
        print(f"Total commandes: {len(commandes)}")
        for c in commandes:
            print(c)
        print("-------------------")

    elif msg == "catalogue":
        print("\nBot: 📦 NOS ARTICLES")
        for key, p in produits.items():
            print(f" {key}. {p['nom']} - {p['prix']}$ - Stock: {p['stock']}")
        print("Tape le numéro pour ajouter au panier")

    elif msg in produits:
        if produits[msg]["stock"] > 0:
            panier.append(produits[msg])
            print(f"\nBot: ✅ {produits[msg]['nom']} ajouté au panier")
        else:
            print("\nBot: ❌ Rupture de stock")

    elif msg == "panier":
        if not panier:
            print("\nBot: Panier vide")
        else:
            total = sum(p['prix'] for p in panier)
            print(f"\nBot: 🛒 Total: {total}$")

    elif msg == "commander":
        if not panier:
            print("\nBot: Ajoutez des articles d'abord")
        else:
            nom = input("Bot: Votre nom: ")
            adresse = input("Bot: Votre adresse: ")
            commande = {
                "date": str(datetime.datetime.now()),
                "client": nom,
                "adresse": adresse,
                "articles": panier,
                "total": sum(p['prix'] for p in panier),
                "statut": "Nouvelle"
            }
            commandes.append(commande)
            sauvegarder()
            print("Bot: ✅ Commande enregistrée! On vous contacte.")
            panier = []

    elif msg == "quitter":
        print("Bot: Merci, à bientôt!")
        break

    else:
        print("Bot: Commande non reconnue")