from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QPushButton, QMessageBox
from PyQt5.QtCore import Qt, QTimer
import time
import json
from pathlib import Path
from datetime import date
from gps import GPSTelephone

FICHIER = Path("courses.json")

class PageNC(QWidget):
    def __init__(self):
        super().__init__()
        self.secondes = 0
        self.km = 0.0
        self.gps = None
        self.debut = 0

        layout = QVBoxLayout(self)
        self.label = QLabel("<h1>00:00</h1><h2>0.00 km</h2><p>GPS : prêt</p>")
        self.label.setAlignment(Qt.AlignCenter)
        self.button = QPushButton("Débuter")
        self.button.clicked.connect(self.clic)

        self.minuteur = QTimer()
        self.minuteur.setInterval(1000)
        self.minuteur.timeout.connect(self.tic)

        layout.addWidget(self.label)
        layout.addWidget(self.button)

    def lire_adresse(self):
        if FICHIER.exists():
            try:
                data = json.loads(FICHIER.read_text(encoding="utf-8"))
                return data.get("adresse", "")
            except:
                return ""
        return ""

    def sauvegarder_course(self):
        data = {"courses": [], "joker": None}
        if FICHIER.exists():
            try:
                data = json.loads(FICHIER.read_text(encoding="utf-8"))
            except:
                data = {"courses": [], "joker": None}
        if "courses" not in data:
            data["courses"] = []

        course = {
            "temps": round(self.secondes / 60, 1),
            "distance": round(self.km, 2),
            "date": date.today().isoformat()
        }
        data["courses"].append(course)
        FICHIER.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def clic(self):
        if self.button.text() == "Débuter":
            adresse = self.lire_adresse()
            if not adresse:
                QMessageBox.warning(self, "GPS", "Entre d’abord l’adresse dans Configuration.")
                return
            self.gps = GPSTelephone(adresse)
            self.secondes = 0
            self.km = 0.0
            self.debut = time.monotonic()
            self.minuteur.start()
            self.button.setText("Enregistrer")
        else:
            self.minuteur.stop()
            if self.gps:
                self.gps.arreter()
            if self.km >= 0.01:
                self.sauvegarder_course()
                QMessageBox.information(self, "Bravo !", "Course enregistrée !")
            else:
                QMessageBox.information(self, "Course", "Course trop courte, non enregistrée.")
            self.button.setText("Débuter")
            self.label.setText("<h1>00:00</h1><h2>0.00 km</h2><p>GPS : prêt</p>")

    def tic(self):
        self.secondes = int(time.monotonic() - self.debut)
        if self.gps:
            self.km += self.gps.avancer()
        minutes = self.secondes // 60
        sec = self.secondes % 60
        etat = self.gps.etat if self.gps else ""
        self.label.setText(f"<h1>{minutes:02d}:{sec:02d}</h1><h2>{self.km:.2f} km</h2><p>GPS : {etat}</p>")
