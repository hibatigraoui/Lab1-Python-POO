from cercle import Cercle

c1 = Cercle(5)

print(c1)
print("Aire :", c1.aire())
print("Périmètre :", c1.perimetre())

# Modifier le rayon
c1.rayon = 3
print("Nouveau rayon :", c1.rayon)

# Tester un rayon négatif
try:
    c1.rayon = -2
except ValueError as e:
    print(e)
