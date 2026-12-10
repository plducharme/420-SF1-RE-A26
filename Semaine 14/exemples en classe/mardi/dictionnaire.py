mon_dict = {"Alice": 12, "Bob": 23, "Charlie": 34}

# accéder à une valeur par la clé
print(mon_dict["Alice"])

# Ajouter au dictionnaire
mon_dict["Dave"] = 32

# remplacer une paire clé/valeur
mon_dict["Alice"] = 21

print(mon_dict)

# .keys() renvoie le tuple des clés
for cle in mon_dict.keys():
    print(cle)

# .values() renvoie la liste des valeurs
for val in mon_dict.values():
    print(val)


# .items() renvoie une liste de tuples contenant les paire de clé/valeurs
for cle, valeur in mon_dict.items():
    print(f"{cle} -> {valeur}")

