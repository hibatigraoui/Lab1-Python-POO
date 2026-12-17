from rectangle import Rectangle

# Création d'un rectangle
rect = Rectangle(5, 10)

# Calcul de l'aire
print(rect.aire())

# Calcul avec un facteur
print(rect.aire(2))

# Tester un facteur négatif
try:
    rect.aire(-1)
except ValueError as e:
    print(e)

# Tester une largeur négative
try:
    rect2 = Rectangle(-5, 10)
except ValueError as e:
    print(e)
