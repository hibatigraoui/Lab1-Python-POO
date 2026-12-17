class Convertisseur:

    # Taux de conversion
    taux_eur_dh = 10.9

    # Méthode statique
    @staticmethod
    def vers_dh(montant_eur):
        return montant_eur * Convertisseur.taux_eur_dh

    # Modifier le taux
    @classmethod
    def changer_taux(cls, nouveau_taux):
        if nouveau_taux <= 0:
            raise ValueError("Le taux doit être positif.")

        cls.taux_eur_dh = nouveau_taux

    # Créer un convertisseur avec un nouveau taux
    @classmethod
    def depuis_dh(cls, montant_dh):
        return montant_dh / cls.taux_eur_dh
