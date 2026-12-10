# les set (ensembles) sont utiles pour supprimer les doublons
ma_liste = [1, 2, 2, 2, 3, 4, 3, 4, 5, 2, 7]
# On convertit en ensemble pour supprimer les doublons
ensemble = set(ma_liste)
# On reconvertit en liste, attention: les ensembles ne sont pas ordonnés....
liste_sans_doublon = list(ensemble)
print(liste_sans_doublon)

# Les ensembles sont aussi pratiques pour les opérations sur les ensembles
ensemble_a = {1, 2, 3, 4, 5, 6}
ensemble_b = {1, 2, 7, 8}

# a mais pas dans b
print(ensemble_a - ensemble_b)
# a ou b
print(ensemble_a | ensemble_b)
# a et b
print(ensemble_a & ensemble_b)
# a ou b, mais pas dans les 2
print(ensemble_a ^ ensemble_b)