
x = 42

while x > 0:
    print(x, end=" ")
    x -= 1

# for parcours les éléments d'une séquence
liste_elements = ["Charles", "Gina", "Armande", "Florida"]
for nom in liste_elements:
    print(nom)

# les str sont aussi des séquences
voyelles = "aeiouy"
for c in voyelles:
    print(c)

# les tuples et les ensembles peuvent être parcourus
coords = (3, 4, 5)
for c in coords:
    print(c)

# break sort de la boucle en cours
for i in range(20):
    if i == 15:
        break
    print(i, end=" ")
print()
# continue va à la prochaine itération sans exécuter le reste du bloc
for i in range(20):
    if i % 2 == 0:
        continue
    print(i, end=" ")
print()


