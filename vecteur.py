class Vecteur2D:

    def __init__(self, x: float, y: float):
        self.x = x
        self.y = y

    # Addition de deux vecteurs
    def __add__(self, autre):
        return Vecteur2D(self.x + autre.x, self.y + autre.y)

    # Soustraction de deux vecteurs
    def __sub__(self, autre):
        return Vecteur2D(self.x - autre.x, self.y - autre.y)

    # Multiplication par un scalaire
    def __mul__(self, scalaire):
        return Vecteur2D(self.x * scalaire, self.y * scalaire)

    # Comparaison de deux vecteurs
    def __eq__(self, autre):
        if not isinstance(autre, Vecteur2D):
            return False

        return self.x == autre.x and self.y == autre.y

    # Représentation du vecteur
    def __repr__(self):
        return f"Vecteur2D({self.x}, {self.y})"
