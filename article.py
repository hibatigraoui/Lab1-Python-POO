class Article:

    def __init__(self, reference, designation, prix_ht, stock):
        self.reference = reference
        self.designation = designation
        self.prix_ht = prix_ht
        self.stock = stock

    # Calculer la valeur du stock
    def valeur_stock(self):
        return self.prix_ht * self.stock

    # Ajouter une quantité au stock
    def ajouter_stock(self, quantite):
        if quantite < 0:
            raise ValueError("La quantité doit être positive.")

        self.stock += quantite

    # Représentation de l'article
    def __str__(self):
        return (
            f"Article : {self.designation}\n"
            f"Référence : {self.reference}\n"
            f"Prix HT : {self.prix_ht}\n"
            f"Stock : {self.stock}"
        )
