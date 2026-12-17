from produit import Produit

# Création de deux produits
p1 = Produit("Café", 5.5, 10, ["boisson", "chaud"])
p2 = Produit("Café", 5.5, 10, ["boisson", "chaud"])

# Affichage
print(p1)

# Comparaison
print(p1 == p2)

# Valeur totale
print(p1.valeur_totale())

# Produit avec valeurs par défaut
p3 = Produit("Thé", 3.0)

print(p3.tags)
