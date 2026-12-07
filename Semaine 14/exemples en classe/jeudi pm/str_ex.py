# on peut déclarer en utilisant les guillemets ou les apostrophes
ma_str = "Bonjour"
str2 = 'Ceci est une autre str'

# pour échapper les caractères, on utilise le \
citation = 'L\'expression la plus dangereuse de notre langue est : "Nous l\'avons toujours fait ainsi.'


majuscules = ma_str.upper()
print(majuscules)

# caractères unicode
# si on a un code à 4 hexadécimales
print("\u03C0")
# Si on en a plus
print("\U0001F916")

# Le découpage (slicing) [debut:fin non incluse:pas]
print(citation[5:15])
# [::] ou [:], ça retourne la str entière
print(citation[::])

# Ceci est une str avec les caractères 1 2 3 4
str_num = "1234"
# pour le convertir en int, on appelle le constructeur de int()
valeur_num = int(str_num)
print(type(valeur_num))

print("*" * 10)

val_int = 5
val_float = 42.0
val_str = "bonjour"
# fstrings
print(f"{val_str} le int {val_int} le float {val_float:.4f}")

print(citation.replace("dangereuse", "destructrice"))

# pour enlever les "a"
print(citation.replace("a", ""))

# print(str, end_optionnel), end=\n par défaut
for i in range(10):
    print(i, end=" ")

print()
