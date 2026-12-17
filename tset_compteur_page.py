from compteur_page import CompteurPage

page1 = CompteurPage("Accueil")
page2 = CompteurPage("Contact")

page1.ajouter_visite()
page1.ajouter_visite()
page2.ajouter_visite()

page1.afficher_statistiques()
print("-------------------")
page2.afficher_statistiques()
