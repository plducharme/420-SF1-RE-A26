import csv


def importer_data() -> list:

    with open("termes_officialises_2026-01-14.csv", mode="r", encoding="utf8") as fichier_csv:

        dict_termes_list = csv.DictReader(fichier_csv)

        termes = []
        for t in dict_termes_list:
            termes.append(t)

        return termes


termes_dicts = importer_data()


