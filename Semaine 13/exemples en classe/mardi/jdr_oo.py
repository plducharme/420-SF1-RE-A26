import random
import time


class Heros:
    def __init__(self, nom: str):
        self.nom = nom
        self.attaque = random.randint(5, 7)
        self.pdv = random.randint(15, 30)
        self.defense = random.randint(1, 5)
        self.inventaire = set()
        self.bourse = 0


class Monstre:
    def __init__(self, type_monstre: str):
        self.type_monstre = type_monstre
        if type_monstre == "gobelin":
            self.pdv = random.randint(2, 8)
            self.attaque = random.randint(1, 2)
            self.defense = random.randint(0, 1)
            self.nom = random.choice(["Gorbo", "Gorba", "Jules", "Grognard"])
        else:
            self.pdv = random.randint(25, 35)
            self.attaque = random.randint(3, 6)
            self.defense = random.randint(3, 4)
            self.nom = random.choice(["Smaug", "Drago", "Rick", "Maldini"])


class JeuDeRole:
    def __init__(self, temps_pause_sec: float):
        self.temps_pause_sec = temps_pause_sec
        nom_heros = input("Quel est le nom du héros: ")
        self.heros = Heros(nom_heros)

    def jouer(self):
        while True:
            print(f"{self.heros.nom} continue sa quête!")

            type_monstre = random.choices(["gobelin", "dragon"], k=1, weights=[9, 1])[0]
            self.combat(Monstre(type_monstre))

            if self.heros.pdv == 0:
                print(f"{self.heros.nom} est mort glorieusement au combat!")
                exit()
            else:
                loot = random.choice(["potion", "or"])
                if loot == "potion":
                    self.heros.pdv += random.randint(5, 10)
                else:
                    self.heros.bourse += random.randint(1, 2)
                    if self.heros.bourse >= 10:
                        print(f"{self.heros.nom} prend sa retraite avec sa montagne de pièces d'or!")
                        exit()
            time.sleep(self.temps_pause_sec)

    def combat(self, monstre: Monstre):

        print(f"{self.heros.nom} rencontre {monstre.nom} le {monstre.type_monstre}")

        while self.heros.pdv > 0 and monstre.pdv > 0:
            # le héros attaque en premier
            attaque_heros = self.heros.attaque * random.randint(1, 2)
            def_monstre = monstre.defense
            degats_heros = max(attaque_heros - def_monstre, 0)
            monstre.pdv -= degats_heros
            monstre.pdv = max(monstre.pdv, 0)
            print(f"{self.heros.nom} attaque le {monstre.type_monstre} pour {degats_heros}")

            # Attaque du monstre
            attaque_monstre = int(monstre.attaque * random.uniform(1.0, 2.0))
            def_heros = self.heros.defense
            degats_monstre = max(attaque_monstre - def_heros, 0)
            self.heros.pdv -= degats_monstre
            self.heros.pdv = max(self.heros.pdv, 0)
            print(f"Le {monstre.type_monstre} attaque pour {degats_monstre}")


jeu = JeuDeRole(1)
jeu.jouer()
