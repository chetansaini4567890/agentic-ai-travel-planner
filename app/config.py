from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = BASE_DIR / "data"

FLIGHTS_FILE = DATA_DIR / "flights.json"
HOTELS_FILE = DATA_DIR / "hotels.json"
PLACES_FILE = DATA_DIR / "places.json"

DEFAULT_DAILY_FOOD_COST = 800
DEFAULT_DAILY_LOCAL_TRAVEL_COST = 500
DEFAULT_DAILY_MISC_COST = 400