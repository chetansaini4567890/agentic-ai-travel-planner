import streamlit as st
import pandas as pd

from app.tools.flight_tool import search_flights
from app.tools.hotel_tool import recommend_hotels
from app.tools.places_tool import discover_places
from app.tools.budget_tool import estimate_budget
from app.services.itinerary_service import generate_daywise_itinerary

# ---------------- PAGE CONFIG ---------------- #

st.set_page_config(
    page_title="AI Travel Planner",
    page_icon="✈️",
    layout="wide"
)

# ---------------- CUSTOM CSS ---------------- #

st.markdown("""
<style>
.main {
    background-color: #0E1117;
}

h1, h2, h3 {
    color: white;
}

.stButton>button {
    width: 100%;
    border-radius: 10px;
    height: 3em;
    background-color: #ff4b4b;
    color: white;
    font-size: 18px;
    font-weight: bold;
}

.stButton>button:hover {
    background-color: #ff2b2b;
    color: white;
}

.css-1d391kg {
    background-color: #161A23;
}

.card {
    background-color: #1E2530;
    padding: 20px;
    border-radius: 15px;
    margin-bottom: 20px;
    box-shadow: 0px 0px 10px rgba(255,255,255,0.1);
}

.metric-card {
    background-color: #1E2530;
    padding: 15px;
    border-radius: 12px;
    text-align: center;
}

</style>
""", unsafe_allow_html=True)

# ---------------- HEADER ---------------- #

st.markdown(
    """
    <h1 style='text-align: center;'>🌍 Agentic AI Travel Planning Assistant</h1>
    <p style='text-align: center; color: lightgray; font-size:18px;'>
        Plan Flights ✈️ | Hotels 🏨 | Budget 💰 | Itinerary 🗺️
    </p>
    <hr>
    """,
    unsafe_allow_html=True
)

# ---------------- SIDEBAR ---------------- #

st.sidebar.header("🧳 Trip Preferences")

source = st.sidebar.text_input("Source City", "Delhi")
destination = st.sidebar.text_input("Destination City", "Goa")

days = st.sidebar.slider(
    "Trip Duration (Days)",
    min_value=1,
    max_value=10,
    value=3
)

max_hotel_price = st.sidebar.number_input(
    "Max Hotel Price Per Night",
    min_value=1000,
    value=4000
)

min_rating = st.sidebar.slider(
    "Minimum Hotel Rating",
    min_value=0.0,
    max_value=5.0,
    value=4.0,
    step=0.1
)

# ---------------- BUTTON ---------------- #

if st.sidebar.button("🚀 Plan My Trip"):

    # ---------------- LOAD DATA ---------------- #

    flights = search_flights(source, destination, "cheapest")
    hotels = recommend_hotels(
        destination,
        max_price=max_hotel_price,
        min_rating=min_rating
    )
    places = discover_places(destination, limit=days * 2)

    selected_flight = flights[0] if flights else {}
    selected_hotel = hotels[0] if hotels else {}

    # ---------------- BUDGET ---------------- #

    budget = estimate_budget(
        flight_price=selected_flight.get("price", 0),
        hotel_price_per_night=selected_hotel.get("price_per_night", 0),
        number_of_days=days,
        number_of_nights=max(days - 1, 1),
    )

    # ---------------- ITINERARY ---------------- #

    itinerary = generate_daywise_itinerary(places, days)

    # ---------------- SUCCESS MESSAGE ---------------- #

    st.success("✅ Your AI Travel Plan is Ready!")

    # ---------------- TOP METRICS ---------------- #

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("📍 Destination", destination)

    with col2:
        st.metric("🗓️ Days", days)

    with col3:
        st.metric("💰 Estimated Budget", f"₹{budget['total_cost']}")

    st.divider()

    # ---------------- FLIGHT SECTION ---------------- #

    st.subheader("✈️ Selected Flight")

    if selected_flight:

        flight_df = pd.DataFrame([selected_flight])
        st.dataframe(flight_df, use_container_width=True)

    else:
        st.warning("No flights found.")

    # ---------------- HOTEL SECTION ---------------- #

    st.subheader("🏨 Recommended Hotel")

    if selected_hotel:

        hotel_df = pd.DataFrame([selected_hotel])
        st.dataframe(hotel_df, use_container_width=True)

    else:
        st.warning("No hotels found.")

    # ---------------- PLACES SECTION ---------------- #

    st.subheader("📍 Top Tourist Places")

    if places:

        places_df = pd.DataFrame(places)
        st.dataframe(places_df, use_container_width=True)

    else:
        st.warning("No places found.")

    # ---------------- BUDGET SECTION ---------------- #

    st.subheader("💸 Budget Breakdown")

    budget_col1, budget_col2 = st.columns(2)

    with budget_col1:
        st.info(f"✈️ Flight Cost: ₹{budget['flight_cost']}")

        st.info(f"🏨 Hotel Cost: ₹{budget['hotel_cost']}")

        st.info(f"🍽️ Food Cost: ₹{budget['food_cost']}")

    with budget_col2:
        st.info(f"🚕 Local Travel: ₹{budget['local_travel_cost']}")

        st.info(f"🎉 Misc Cost: ₹{budget['misc_cost']}")

        st.success(f"💰 Total Cost: ₹{budget['total_cost']}")

    # ---------------- ITINERARY SECTION ---------------- #

    st.subheader("🗺️ Day-wise Itinerary")

    if itinerary:

        for day_plan in itinerary:

            with st.expander(f"📅 Day {day_plan['day']}"):

                for place in day_plan["places"]:
                    st.write(f"✅ {place}")

    else:
        st.warning("No itinerary generated.")

# ---------------- FOOTER ---------------- #

st.markdown("""
<hr>
<center>
    <p style='color:gray'>
        Built with ❤️ using Streamlit + LangChain + OpenAI
    </p>
</center>
""", unsafe_allow_html=True)