from app.config import (
    DEFAULT_DAILY_FOOD_COST,
    DEFAULT_DAILY_LOCAL_TRAVEL_COST,
    DEFAULT_DAILY_MISC_COST,
)


def estimate_budget(
    flight_price: float,
    hotel_price_per_night: float,
    number_of_days: int,
    number_of_nights: int,
) -> dict:
    """
    Estimate total trip budget.
    """
    hotel_cost = hotel_price_per_night * number_of_nights
    food_cost = DEFAULT_DAILY_FOOD_COST * number_of_days
    local_travel_cost = DEFAULT_DAILY_LOCAL_TRAVEL_COST * number_of_days
    misc_cost = DEFAULT_DAILY_MISC_COST * number_of_days

    total_cost = flight_price + hotel_cost + food_cost + local_travel_cost + misc_cost

    return {
        "flight_cost": flight_price,
        "hotel_cost": hotel_cost,
        "food_cost": food_cost,
        "local_travel_cost": local_travel_cost,
        "misc_cost": misc_cost,
        "total_cost": total_cost,
    }
