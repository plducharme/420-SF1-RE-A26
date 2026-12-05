# while
valeur = 42

# tant que la condition est vrai
while valeur > 0:
    print(valeur, end=" ")
    valeur -= 1

print()
# boucle for, itération sur des éléments d'une séquence
# for i in range(5):
# Équivalent:
# range(debut, fin non incluse, pas)
for i in range(0, 5, 1):
    print(i)

# Avec une liste
ma_liste = ["Marc", "Armande", "Joseph"]
for nom in ma_liste:
    print(nom)

# Avec un str
ma_str = "Imprimons-en au besoin!"
for c in ma_str:
    print(c, end=" ")


# break sort de la boucle en cours, ne complète pas le reste du code de l'itération

# continue va exécuter la prochaine itération


