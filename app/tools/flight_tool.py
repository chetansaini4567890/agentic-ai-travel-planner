from app.config import FLIGHTS_FILE
from app.services.data_loader import load_json_file


def search_flights(source: str, destination: str, sort_by="cheapest"):

    flights = load_json_file(FLIGHTS_FILE)

    matching_flights = []

    for flight in flights:

        flight_source = flight.get("from", "").strip().lower()
        flight_destination = flight.get("to", "").strip().lower()

        if (
            flight_source == source.strip().lower()
            and flight_destination == destination.strip().lower()
        ):
            matching_flights.append(flight)

    matching_flights.sort(
        key=lambda x: x.get("price", float("inf"))
    )

    return matching_flights[:5]


def get_available_routes():

    flights = load_json_file(FLIGHTS_FILE)

    routes = []

    for flight in flights:

        route = f"{flight.get('from')} → {flight.get('to')}"

        if route not in routes:
            routes.append(route)

    return routes