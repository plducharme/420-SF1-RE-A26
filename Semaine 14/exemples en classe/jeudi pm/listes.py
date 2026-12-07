
# Comme pour les str et les tuples, on peut faire du découpage (slicing)
liste_sciences = ["physique", "info", "maths", "chimie"]
print(liste_sciences[1:3])

# on peut tester l'appartenance
if "info" in liste_sciences:
    print("Vive l'info!")


l1 = [1, 2, 3, 4]
l2 = [5, 6, 7, 8]
l3 = [9, 10]

l1.extend(l2)
print(l1)

l3.append(l2)
print(l3)



