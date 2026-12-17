import math


class Cercle:

    def __init__(self, rayon):
        self.rayon = rayon

    # Getter
    @property
    def rayon(self):
        return self._rayon

    # Setter avec validation
    @rayon.setter
    def rayon(self, valeur):
        if valeur <= 0:
            raise ValueError("Le rayon doit être strictement positif.")

        self._rayon = valeur

    # Calculer l'aire
    def aire(self):
        return math.pi * self.rayon ** 2

    # Calculer le périmètre
    def perimetre(self):
        return 2 * math.pi * self.rayon

    # Afficher le cercle
    def __str__(self):
        return f"Cercle de rayon {self.rayon}"
