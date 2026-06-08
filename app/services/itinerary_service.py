def generate_daywise_itinerary(places: list, number_of_days: int) -> list:
    """
    Distribute places across the given number of days.
    """
    itinerary = []
    if number_of_days <= 0:
        return itinerary

    places_per_day = max(1, len(places) // number_of_days)

    start_index = 0
    for day in range(1, number_of_days + 1):
        end_index = start_index + places_per_day
        if day == number_of_days:
            day_places = places[start_index:]
        else:
            day_places = places[start_index:end_index]

        itinerary.append({
            "day": day,
            "places": [place.get("name", "Unknown Place") for place in day_places]
        })
        start_index = end_index

    return itinerary