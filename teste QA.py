print("=== TESTEUR QA AUTOMATIQUE V2 ===")

def calculer_total(panier):
    return sum(p['prix'] for p in panier)

def verifier_stock(produit):
    return produit["stock"] > 0

# LES TESTS
def lancer_tests():
    print("\nLancement des tests...")

    # Test 1: Calcul total
    panier_test = [{"nom":"Test", "prix":100}, {"nom":"Test2", "prix":50}]
    total = calculer_total(panier_test)
    assert total == 150, "Erreur calcul total"
    print("✅ Test 1: Calcul total OK")

    # Test 2: Vérifier stock
    prod_stock = {"nom":"Nike", "prix":50, "stock":5}
    assert verifier_stock(prod_stock) == True
    print("✅ Test 2: Stock disponible OK")

    # Test 3: Produit en rupture
    prod_rupture = {"nom":"Sac", "prix":30, "stock":0}
    assert verifier_stock(prod_rupture) == False
    print("✅ Test 3: Stock rupture OK")

    print("\n🎉 TOUS LES TESTS SONT PASSÉS! LE BOT EST PRÊT")

lancer_tests()