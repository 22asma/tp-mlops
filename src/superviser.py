"""Supervision de disponibilité : /health toutes les 10 s, alerte si le code n'est pas 200."""
import http.client
import time
import urllib.error
import urllib.request

URL = "http://localhost:8000/health"
INTERVALLE = 10   # secondes
echecs = 0

while True:
    try:
        with urllib.request.urlopen(URL, timeout=3) as reponse:
            code = reponse.status
    except (urllib.error.URLError, TimeoutError, OSError, http.client.HTTPException):
        code = None   # API injoignable (conteneur arrêté, redémarrage, réseau...)
    heure = time.strftime("%H:%M:%S")
    if code == 200:
        if echecs:
            print(heure, f"RÉTABLI après {echecs} échec(s)")
        echecs = 0
        print(heure, "OK")
    else:
        echecs += 1
        print(heure, f"ALERTE : /health a répondu {code} (échec n° {echecs})")
    time.sleep(INTERVALLE)