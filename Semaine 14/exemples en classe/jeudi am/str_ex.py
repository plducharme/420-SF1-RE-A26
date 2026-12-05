bonjour = "bonjour à tous! l'aaddsad \" "

# for lettre in bonjour:
#     print(lettre)

print(bonjour[0])

# le découpage (slicing) [debut:fin non incluse: pas]
print(bonjour[1:4:1])
# Retourne tout
print(bonjour[::])

autre_str = 'l\'abris'
str2 = "l'abris"

print("\u26E3")

print("\U0001F47D")

mon_int = 5
mon_float = 4.2
ma_str = "bonjour"

print(f"{ma_str} le int {mon_int} le float {mon_float}")

citation = ("Les libéraux nous ont conduit au bord du précipice. Votez créditiste et nous vous ferons faire un pas en"
            " avant!")
citation2 = citation.replace("créditiste", "anarchiste")
print(citation2)
print(citation.replace(" ", ""))



