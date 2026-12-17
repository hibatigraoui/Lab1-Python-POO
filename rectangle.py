from validateurs import valider_positif


class Rectangle:

    # Vérifier la largeur et la hauteur
    @valider_positif(1, 2)
    def __init__(self, largeur: float, hauteur: float):
        self.largeur = largeur
        self.hauteur = hauteur

    # Calculer l'aire
    @valider_positif(1)
    def aire(self, facteur: float = 1.0) -> float:
        return self.largeur * self.hauteur * facteur
