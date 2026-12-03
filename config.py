from PyQt5.QtWidgets import QDialog, QVBoxLayout, QLabel, QLineEdit, QPushButton
import json
from pathlib import Path

FICHIER = Path("courses.json")

class FenetreConfig(QDialog):
    def __init__(self, parent):
        super().__init__(parent)
        self.setWindowTitle("Configuration")
        self.resize(400, 160)

        # Charge l’adresse déjà sauvegardée si elle existe
        adresse_actuelle = ""
        if FICHIER.exists():
            try:
                data = json.loads(FICHIER.read_text(encoding="utf-8"))
                adresse_actuelle = data.get("adresse", "")
            except:
                pass

        self.adresse = QLineEdit(adresse_actuelle)
        self.adresse.setPlaceholderText("ex : 192.168.1.36:8080")

        bouton = QPushButton("Enregistrer")
        bouton.clicked.connect(self.enregistrer)

        layout = QVBoxLayout(self)
        layout.addWidget(QLabel("Adresse phyphox du téléphone :"))
        layout.addWidget(self.adresse)
        layout.addWidget(QLabel("Le téléphone et le PC doivent être sur le même Wi-Fi."))
        layout.addWidget(bouton)

    def enregistrer(self):
        data = {}
        if FICHIER.exists():
            try:
                data = json.loads(FICHIER.read_text(encoding="utf-8"))
            except:
                data = {}
        data["adresse"] = self.adresse.text().strip()
        FICHIER.write_text(json.dumps(data, indent=2), encoding="utf-8")
        print("Adresse enregistrée :", data["adresse"])
        self.accept()

