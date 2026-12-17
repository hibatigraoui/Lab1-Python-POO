from journal import JournalTaches

# Utilisation du gestionnaire de contexte
with JournalTaches("taches.txt") as journal:
    journal.ajouter_tache("Faire les exercices Python")
    journal.ajouter_tache("Réviser la programmation orientée objet")
    journal.ajouter_tache("Préparer le dépôt GitHub")

print("Les tâches ont été enregistrées.")

# Tester l'utilisation hors du contexte
try:
    journal.ajouter_tache("Nouvelle tâche")
except RuntimeError as e:
    print(e)
