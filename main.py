from app.tools.flight_tool import search_flights
from app.tools.hotel_tool import recommend_hotels
from app.tools.places_tool import discover_places
from app.tools.budget_tool import estimate_budget
from app.services.itinerary_service import generate_daywise_itinerary

source = "Delhi"
destination = "Goa"
days = 3
nights = 2

flights = search_flights(source, destination, "cheapest")
hotels = recommend_hotels(destination, max_price=4000, min_rating=4.0)
places = discover_places(destination, limit=6)

selected_flight = flights[0] if flights else {}
selected_hotel = hotels[0] if hotels else {}

budget = estimate_budget(
    flight_price=selected_flight.get("price", 0),
    hotel_price_per_night=selected_hotel.get("price_per_night", 0),
    number_of_days=days,
    number_of_nights=nights,
)

itinerary = generate_daywise_itinerary(places, days)

print("Selected Flight:", selected_flight)
print("Selected Hotel:", selected_hotel)
print("Budget:", budget)
print("Itinerary:", itinerary)