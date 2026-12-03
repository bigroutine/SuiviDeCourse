from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QPushButton
import json
from pathlib import Path
from datetime import date, timedelta

FICHIER = Path("courses.json")

class PageProgression(QWidget):
    def __init__(self):
        super().__init__()
        layout = QVBoxLayout(self)
        self.resume = QLabel()
        self.liste = QListWidget()
        self.bouton_joker = QPushButton("Utiliser le joker pour hier")
        self.bouton_joker.clicked.connect(self.utiliser_joker)

        layout.addWidget(self.resume)
        layout.addWidget(QLabel("Distance et temps par jour :"))
        layout.addWidget(self.liste)
        layout.addWidget(self.bouton_joker)
        self.rafraichir()

    def showEvent(self, event):
        self.rafraichir()

    def charger(self):
        if FICHIER.exists():
            try:
                return json.loads(FICHIER.read_text(encoding="utf-8"))
            except:
                return {"courses": [], "joker": None}
        return {"courses": [], "joker": None}

    def rafraichir(self):
        data = self.charger()
        niveau = len(data.get("courses", []))
        self.resume.setText(f"<h2>Niveau {niveau}</h2><h3>Série : en cours de calcul</h3>")

        # Liste simple des courses
        self.liste.clear()
        for course in reversed(data.get("courses", [])):
            self.liste.addItem(f"{course['date']} : {course['distance']} km en {course['temps']} min")

        self.bouton_joker.setEnabled(data.get("joker") is None)

    def utiliser_joker(self):
        data = self.charger()
        hier = (date.today() - timedelta(days=1)).isoformat()
        data["joker"] = hier
        FICHIER.write_text(json.dumps(data, indent=2), encoding="utf-8")
        self.rafraichir()











