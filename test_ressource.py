import gc
from ressource import Ressource

# Création de la ressource
r = Ressource("Fichier")

# Utilisation
r.utiliser()

# Supprimer la référence
del r

# Demander au ramasse-miettes de travailler
gc.collect()

print("Fin du programme.")
