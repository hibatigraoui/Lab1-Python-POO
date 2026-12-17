class Ressource:

    def __init__(self, nom):
        self.nom = nom
        print("Création de la ressource :", self.nom)

    # Destructeur
    def __del__(self):
        print("Destruction de la ressource :", self.nom)

    # Utiliser la ressource
    def utiliser(self):
        print("Utilisation de la ressource :", self.nom)
