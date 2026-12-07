# on peut importer des modules builtin
import random
# on peut utiliser un alias
import math as m
# on peut importer des modules externes
import numpy as np
# on peut choisir quoi importer
from PySide6.QtWidgets import QApplication, QPushButton
# on peut importer nos propres modules
import mon_module

print(random.randint(5, 6))
print(m.sqrt(9))
print(np.arange(1.0, 5.0, 0.5))
mon_module.toto()





