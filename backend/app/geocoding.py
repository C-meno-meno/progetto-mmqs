"""Geocoding testuale con OpenStreetMap Nominatim, condiviso dai router.

[C11] Prima la stessa funzione era copiata in routers/amministrazione.py e
routers/restrizioni.py: ora c'e' una sola implementazione.
"""
import json
import logging
import urllib.parse
import urllib.request

logger = logging.getLogger(__name__)

_NOMINATIM_URL = "https://nominatim.openstreetmap.org/search?"


def geocode_first(address: str) -> tuple[float, float] | None:
    """Restituisce (lat, lng) del primo risultato di Nominatim, o None.

    Se la chiamata fallisce (rete, timeout, JSON o campi mancanti) restituisce
    None e registra l'errore nei log, invece di ignorarlo.
    """
    url = _NOMINATIM_URL + urllib.parse.urlencode({"q": address, "format": "json", "limit": 1})
    req = urllib.request.Request(url, headers={"User-Agent": "SmartMobilityApp/1.0"})
    try:
        with urllib.request.urlopen(req, timeout=5) as resp:
            results = json.loads(resp.read())
        if results:
            return float(results[0]["lat"]), float(results[0]["lon"])
    except Exception as exc:  # rete, timeout, JSON o campi mancanti
        logger.warning("Geocoding Nominatim non riuscito: %s", exc)
    return None
