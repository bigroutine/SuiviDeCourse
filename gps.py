import math
import requests

PRECISION_MAX_M = 20
PAS_MIN_KM = 0.0075
RAYON_TERRE_KM = 6371

class GPSTelephone:
    def __init__(self, adresse):
        if not adresse.startswith("http"):
            adresse = "http://" + adresse
        self.adresse = adresse
        self.dernier = None
        self.etat = "connexion..."
        self.commande("clear")
        self.commande("start")

    def commande(self, cmd):
        try:
            requests.get(self.adresse + "/control?cmd=" + cmd, timeout=1)
        except requests.RequestException:
            self.etat = "téléphone introuvable"

    def lire_position(self):
        try:
            reponse = requests.get(self.adresse + "/get?lat&lon&accuracy", timeout=0.5)
            mesures = reponse.json()["buffer"]
            lat = mesures["lat"]["buffer"][-1]
            lon = mesures["lon"]["buffer"][-1]
            precision = mesures["accuracy"]["buffer"][-1]
            return (lat, lon, precision)
        except:
            return None

    def avancer(self):
        mesure = self.lire_position()
        if mesure is None:
            self.etat = "téléphone introuvable"
            return 0
        lat, lon, precision = mesure
        if precision is None or precision > PRECISION_MAX_M:
            self.etat = "recherche du signal GPS... (va dehors)"
            return 0
        self.etat = f"OK, précision {precision:.0f} m"
        point = (lat, lon)
        if self.dernier is None:
            self.dernier = point
            return 0
        km = distance_km(self.dernier, point)
        if km < PAS_MIN_KM:
            return 0
        self.dernier = point
        return km

    def arreter(self):
        self.commande("stop")

def distance_km(a, b):
    lat1 = math.radians(a[0])
    lon1 = math.radians(a[1])
    lat2 = math.radians(b[0])
    lon2 = math.radians(b[1])
    h = math.sin((lat2 - lat1) / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin((lon2 - lon1) / 2) ** 2
    return 2 * RAYON_TERRE_KM * math.asin(math.sqrt(h))














