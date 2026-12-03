
from PyQt5.QtWidgets import QLabel
from PyQt5.QtCore import Qt

class PageAccueil(QLabel):
    def __init__(self):
        super().__init__("<h1>Mon suivi de course</h1><p>Bienvenue ! "
                         "Lancer une course pour gagner des niveaux et "
                         "voir votre progression</p>")
        self.setAlignment(Qt.AlignCenter)




