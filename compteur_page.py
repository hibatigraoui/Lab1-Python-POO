class CompteurPage:

    # Attribut de classe : nombre total de visites
    total_visites = 0

    def __init__(self, nom_page):
        self.nom_page = nom_page
        self.visites = 0

    # Ajouter une visite
    def ajouter_visite(self):
        self.visites += 1
        CompteurPage.total_visites += 1

    # Afficher les statistiques
    def afficher_statistiques(self):
        print("Nom de la page :", self.nom_page)
        print("Nombre de visites :", self.visites)
        print("Total des visites :", CompteurPage.total_visites)
