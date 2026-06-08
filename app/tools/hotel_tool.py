from app.config import HOTELS_FILE
from app.services.data_loader import load_json_file


def recommend_hotels(city: str, max_price=None, min_rating=0):

    hotels = load_json_file(HOTELS_FILE)

    filtered_hotels = []

    for hotel in hotels:

        hotel_city = hotel.get("city", "").strip().lower()
        hotel_price = hotel.get("price_per_night", 0)
        hotel_rating = hotel.get("stars", 0)

        if hotel_city != city.strip().lower():
            continue

        if max_price is not None and hotel_price > max_price:
            continue

        if hotel_rating < min_rating:
            continue

        filtered_hotels.append(hotel)

    filtered_hotels.sort(
        key=lambda x: (-x.get("stars", 0), x.get("price_per_night", float("inf")))
    )

    return filtered_hotels[:5]