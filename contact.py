class Contact:

    def __init__(self, nom, telephone, email):
        self.nom = nom
        self.telephone = telephone
        self.email = email

    # Retourner la première lettre du nom
    @property
    def initiale(self):
        return self.nom[0].upper() if self.nom else ""

    # Représentation du contact
    def __repr__(self):
        return (
            f"Contact(nom='{self.nom}', "
            f"telephone='{self.telephone}', "
            f"email='{self.email}')"
        )
