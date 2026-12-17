from article import Article

article1 = Article("A001", "Ordinateur", 5000, 10)

print(article1)

print("Valeur du stock :", article1.valeur_stock())

article1.ajouter_stock(5)

print("Nouveau stock :", article1.stock)

# Tester une quantité négative
try:
    article1.ajouter_stock(-3)
except ValueError as e:
    print(e)
