l1 = [1, 2, 3, 4]
l2 = [5, 6, 7, 8]

# l1.extend(l2) ajoute les éléments de l2 à la fin de l1
l1.extend(l2)
print(l1)

# append() ajoute à la fin
l2.append(42)
print(l2)

# si on append() une liste à une liste, ceci va ajouter la liste à l'intérieur de la liste
l2.append(l1)
print(l2)

# pop(index) supprime et retourne l'élément à index, dernier par défaut
print(l1.pop())
print(l1)

autre_liste = [1, 2, 2, 4, 5, 6, 2, 7, 2]
print(autre_liste.count(2))  # retourne 4
