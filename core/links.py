# Tripus — © 2026 BoduareLabs — Licenza MIT (vedi LICENSE)
"""Link di prenotazione viaggio (solo ricerche GET pubbliche)."""
import urllib.parse

SITES = {
    "voli": ("Voli Google",
             "https://www.google.com/travel/flights?q={q}"),
    "skyscanner": ("Skyscanner",
                   "https://www.skyscanner.it/trasporti/voli-ovunque/?q={q}"),
    "booking": ("Booking hotel",
                "https://www.booking.com/searchresults.it.html?ss={q}"),
    "airbnb": ("Airbnb",
               "https://www.airbnb.it/s/{q}/homes"),
    "tripadvisor": ("TripAdvisor",
                    "https://www.tripadvisor.it/Search?q={q}"),
    "mappe": ("Google Maps",
              "https://www.google.com/maps/search/{q}"),
}


def url(site, destinazione):
    """URL completo per un sito. Solleva KeyError se sito sconosciuto."""
    _, tpl = SITES[site]
    return tpl.format(q=urllib.parse.quote_plus(destinazione or ""))
