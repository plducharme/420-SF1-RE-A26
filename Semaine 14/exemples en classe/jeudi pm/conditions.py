
choix = int(input("Entrez un nombre: "))

if choix == 2:
    print(" = 2")
if choix % 2 == 0:
    print("divisible par 2")

print("*" * 15)
# Ceci ne donne pas le même résultat qu'en haut
if choix == 2:
    print(" = 2")
elif choix % 2 == 0:
    print("divisible par 2")



