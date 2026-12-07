# Les arguments obligatoires sont au début, les optionnels ensuite (y compris infinité d'arguments
def somme_plus(premier, deuxieme, plus=4, *args):
    base = 0
    for i in args:
        base += i
    return premier + deuxieme + plus + base


print(somme_plus(1, 2, 3))
# plus vaudra 4
print(somme_plus(1, 2))

print(somme_plus(1, 2, 3, 5, 6, 7, 8, 9))


# Une fonction peut retourner 0, 1 ou plusieurs valeurs
def repete(phrase):
    print(phrase)
    print(phrase)


repete("Bonjour")


# retourner une valeur
def somme(a, b):
    return a + b


somme_a_b = somme(3, 4)
print(somme_a_b)


# on peut retourner plusieurs valeurs, un tuple sera retourner contenant les valeurs
def somme_mult(x, y):
    return x + y, x * y


tuple_retour = somme_mult(5, 6)
print(tuple_retour)

somme_x_y, mult_x_y = somme_mult(5, 6)
print(somme_x_y, mult_x_y)
