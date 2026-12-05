valeur = int(input("Entrez un nombre: "))

if valeur == 2:
    print("2")
if valeur % 2 == 0:
    print("divisible par 2")

print("*" * 8)
# Ceci donne un résultat différent si on entre 2 comme valeur
if valeur == 2:
    print("2")
elif valeur % 2 == 0:
    print("divisible par 2")


if valeur == 2:
    print("2")
elif valeur % 2 == 0:
    print("divisible par 2")
elif valeur % 3 == 0:
    print("divisble par 3")
else:
    print("else")
