class Carnet:

    def __init__(self):
        self.contacts = []

    # Ajouter un contact
    def ajouter(self, contact):
        self.contacts.append(contact)

    # Chercher un contact par son nom
    def chercher(self, nom):
        resultat = []

        for contact in self.contacts:
            if nom.lower() in contact.nom.lower():
                resultat.append(contact)

        return resultat

    # Retourner le nombre de contacts
    def __len__(self):
        return len(self.contacts)
