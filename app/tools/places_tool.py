from app.config import PLACES_FILE
from app.services.data_loader import load_json_file


def discover_places(city: str, category: str = None, limit: int = 10) -> list:
    """
    Discover attractions in a city, optionally filtered by category.
    """
    places = load_json_file(PLACES_FILE)

    filtered_places = []
    for place in places:
        place_city = place.get("city", "").lower()
        place_category = place.get("category", "").lower()
        place_rating = place.get("rating", 0)

        if place_city != city.lower():
            continue
        if category and place_category != category.lower():
            continue

        filtered_places.append(place)

    filtered_places.sort(key=lambda x: x.get("rating", 0), reverse=True)
    return filtered_places[:limit]