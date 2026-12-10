mon_tuple = (1, 2, 3, 4)

# on peut accéder à un élément par son index
print(mon_tuple[0])

# on ne peut pas modifier un tuple, il est immuable
try:
    mon_tuple[1] = 4
except TypeError as e:
    print(e)

# on peut parcourir un tuple
for elem in mon_tuple:
    print(elem)
