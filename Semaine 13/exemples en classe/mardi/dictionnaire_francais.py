import csv
from terme_dictionnaire import TermeDictionnaire


def importer_data() -> list:

    with open("termes_officialises_2026-01-14.csv", mode="r", encoding="utf8") as fichier_csv:

        dict_termes_list = csv.DictReader(fichier_csv)

        termes = []
        for t in dict_termes_list:
            termes.append(t)

        return termes


class DictionnaireFrancais:
    def __init__(self):
        self.dictionnaire_termes = {}

    def creer_dictionnaire_termes(self):
        termes_dicts = importer_data()

        for t in termes_dicts:
            terme_dictionnaire = TermeDictionnaire(t["Termes_Officialises"], t["Domaines"], t["Definition"],
                                                   t["Equivalent_anglais"])

            self.dictionnaire_termes[terme_dictionnaire.terme] = terme_dictionnaire

    def rechercher_termes(self, terme_a_rechercher: str):
        # Solution 1
        for terme in self.dictionnaire_termes.keys():
            if terme_a_rechercher in terme:
                print(self.dictionnaire_termes[terme])
        # Solution 2
        for cle, terme in self.dictionnaire_termes.items():
            if cle.find(terme_a_rechercher) != -1:
                print(terme)

dictionnaire_francais = DictionnaireFrancais()
dictionnaire_francais.creer_dictionnaire_termes()

dictionnaire_francais.rechercher_termes("langouste")
