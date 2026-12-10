# une fonction peut prendre en paramètres 0 ou plusieurs arguments
def bonjour(nom: str, salutation: str):
    print(f"{nom} dit {salutation}")


# Une fonction peut avoir des arguments obligatoires, ensuite des optionnels, ensuite illimités
def ma_fonction(param1, param2, opt1="defaut1", opt2="defaut2", *args):
    print(f"{param1} {param2} {opt1} {opt2} {args}")


ma_fonction(1, 2)
ma_fonction(1, 2, "test1", "test2", "patate", "poire")


# Une fonction peut retourner 0 ou plusieurs valeurs
# Si retourne 0 valeur, techniquement elle retourne None
def retourne_rien():
    print("rien")


x = retourne_rien()
print(x)


# Si elle retourne une valeur, on peut l'assigner directement
def retourne_une_valeur(a, b):
    return a + b


y = retourne_une_valeur(3, 4)
print(y)


# Si elle en retourne plus que une, les valeurs sont dans un tuple que peut déballer (unpacking)
def somme_mult(a, b):
    return a + b, a * b


tuple_retour = somme_mult(3, 4)
print(tuple_retour)

somme, mult = somme_mult(3, 4)
print(somme, mult)
