from contact import Contact
from carnet import Carnet

# Création du carnet
carnet = Carnet()

# Création des contacts
c1 = Contact("Hiba", "0600000000", "hiba@gmail.com")
c2 = Contact("Sara", "0611111111", "sara@gmail.com")
c3 = Contact("Hamza", "0622222222", "hamza@gmail.com")

# Ajouter les contacts
carnet.ajouter(c1)
carnet.ajouter(c2)
carnet.ajouter(c3)

# Afficher tous les contacts
print("Tous les contacts :")
for contact in carnet.contacts:
    print(contact)

# Afficher l'initiale
print("Initiale :", c1.initiale)

# Chercher un contact
print("Recherche de Ha :")
for contact in carnet.chercher("Ha"):
    print(contact)

# Nombre de contacts
print("Nombre de contacts :", len(carnet))
