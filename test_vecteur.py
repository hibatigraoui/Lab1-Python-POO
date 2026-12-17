from vecteur import Vecteur2D

v1 = Vecteur2D(1, 2)
v2 = Vecteur2D(3, 4)

# Addition
v3 = v1 + v2
print(v3)

# Soustraction
v4 = v2 - v1
print(v4)

# Multiplication
v5 = v1 * 2
print(v5)

# Comparaison
print(v1 == Vecteur2D(1, 2))
