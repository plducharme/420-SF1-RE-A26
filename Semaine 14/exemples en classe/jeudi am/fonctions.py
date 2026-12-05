def ma_fonction(param_obligatoire, param_obli2, param_optionel="bonjour"):
    print(param_obligatoire, param_obli2, param_optionel)


ma_fonction("ob1", "ob2")


# Une fonction peutv ne rien retourner comme ci-haut

# Une fonction peut aussi retourner une ou plusieurs valeurs, si plus qu'une valeur, les valeurs retournées sont dans
# un tuple
def fonction2(a, b):
    return a + b, a * b


val1, val2 = fonction2(2, 3)
tuple_de_retour = fonction2(2, 3)
print(val1, val2)
print(tuple_de_retour)
