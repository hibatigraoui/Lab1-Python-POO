from convertisseur import Convertisseur

# Conversion de 100 euros en dirhams
print("100 euros =", Convertisseur.vers_dh(100), "DH")

# Modifier le taux
Convertisseur.changer_taux(11)

print("Nouveau taux :", Convertisseur.taux_eur_dh)

# Conversion avec le nouveau taux
print("100 euros =", Convertisseur.vers_dh(100), "DH")

# Conversion de dirhams en euros
print("110 DH =", Convertisseur.depuis_dh(110), "euros")

# Tester un taux négatif
try:
    Convertisseur.changer_taux(-5)
except ValueError as e:
    print(e)
