class JournalTaches:

    def __init__(self, nom_fichier):
        self.nom_fichier = nom_fichier
        self.fichier = None

    # Entrer dans le contexte
    def __enter__(self):
        self.fichier = open(
            self.nom_fichier, "a", encoding="utf-8"
        )
        return self

    # Sortir du contexte
    def __exit__(self, type_erreur, erreur, traceback):
        if self.fichier:
            self.fichier.close()

        return False

    # Ajouter une tâche
    def ajouter_tache(self, tache):
        if self.fichier is None or self.fichier.closed:
            raise RuntimeError("Le journal n'est pas ouvert.")

        self.fichier.write(tache + "\n")
