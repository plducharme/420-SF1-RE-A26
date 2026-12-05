import matplotlib.pyplot as plt
import numpy as np


# Créer un graphique à partir de données
# Les données peuvent être:
#  - Des séquences: liste, tuple, range, numpy arange
#  - des tableaux: numpy ndarray, pandas Series
#  - un int ou un float (s'il y a seulement un point)
valeurs_x = [1, 2, 3, 4, 5]
valeurs_y = [1, 4, 9, 16, 25]
# plt.plot() créé un graphique avec des points reliés par des lignes (par défaut)
plt.plot(valeurs_x, valeurs_y)
# plt.show() fait apparaître le graphique, tous les graphiques ajoutés depuis le dernier .show() seront affichés
plt.show()

# On peut passer des paramètres pour personnaliser le graphique
# marker : forme des points -> https://matplotlib.org/stable/api/markers_api.html
# color : couleur de la ligne -> https://matplotlib.org/stable/gallery/color/named_colors.html
# linestyle : style de la ligne -> https://matplotlib.org/stable/gallery/lines_bars_and_markers/linestyles.html
plt.plot(valeurs_x, valeurs_y, marker="o", color="red", linestyle="--")
plt.show()

# On peut aussi utiliser la notation MATLAB pour personnaliser le graphique
# ici y: yellow, o : marker en points, - : lignes pleines
plt.plot(valeurs_x, valeurs_y, "yo-")
plt.show()

# On peut "plotter" plusieurs courbes sur le même graphique
coord_x = np.arange(1, 10)
valeurs_y_carre = coord_x ** 2
valeurs_y_x3 = coord_x * 3
# On peut le faire en les mettant tous en arguments:
# x_courbe_1, y_courbe_1, style_courbe_1, x_courbe_2, y_courbe_2, style_courbe_2, etc...
plt.plot(coord_x, coord_x, "r--", coord_x, valeurs_y_carre, "bs-", coord_x, valeurs_y_x3, "g^")
plt.show()
# Ou on peut appeler plot() plusieurs fois avant de faire le .show() pour obtenir le même résultat
plt.plot(coord_x, coord_x, "r--")
plt.plot(coord_x, valeurs_y_carre, "bs-")
plt.plot(coord_x, valeurs_y_x3, color="green", marker="^", linestyle=" ")
plt.show()


# On peut ajouter des labels aux axes, une légende et un titre
plt.plot(coord_x, coord_x, "r--", coord_x, valeurs_y_carre, "bs-", coord_x, valeurs_y_x3, "g^")
plt.legend(["y = x", "y = x^2", "y = 3x"])
plt.title("Courbes de fonctions")
plt.xlabel("axe des x")
plt.ylabel("axes des y")
# changer la limite des axes
plt.xlim(0, 12)
plt.ylim(0, 95)
plt.show()
