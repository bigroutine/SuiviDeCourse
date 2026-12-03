
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QPushButton, QStackedWidget
from page_accueil import PageAccueil
from page_progression import PageProgression
from NC import PageNC
from config import FenetreConfig

class Fenetre(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Suivi de course")
        self.resize(800, 700)

        self.accueil = PageAccueil()
        self.progression = PageProgression()
        self.nc = PageNC()

        self.pile = QStackedWidget()
        self.pile.addWidget(self.accueil)
        self.pile.addWidget(self.progression)
        self.pile.addWidget(self.nc)

        barre = QHBoxLayout()
        b1 = QPushButton("Accueil")
        b1.clicked.connect(lambda: self.pile.setCurrentWidget(self.accueil))
        b2 = QPushButton("Nouvelle course")  # ← changé ici
        b2.clicked.connect(lambda: self.pile.setCurrentWidget(self.nc))
        b3 = QPushButton("Progression")  # ← Progression en avant-dernier
        b3.clicked.connect(lambda: self.pile.setCurrentWidget(self.progression))
        b4 = QPushButton("Configuration")
        b4.clicked.connect(self.ouvrir_config)

        barre.addWidget(b1)
        barre.addWidget(b2)
        barre.addWidget(b3)
        barre.addWidget(b4)

        layout = QVBoxLayout(self)
        layout.addLayout(barre)
        layout.addWidget(self.pile)

    def ouvrir_config(self):
        fenetre = FenetreConfig(self)
        fenetre.exec_()

app = QApplication([])
Fenetre().show()
app.exec_()


