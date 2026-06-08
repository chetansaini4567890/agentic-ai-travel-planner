import os
from dotenv import load_dotenv

from langchain.tools import tool
from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.tools.flight_tool import search_flights
from app.tools.hotel_tool import recommend_hotels
from app.tools.places_tool import discover_places

load_dotenv()


@tool
def flight_search_tool(query: str) -> str:
    """Search flights between Delhi and Goa and return the cheapest options."""
    results = search_flights("Delhi", "Goa", "cheapest")
    return str(results)


@tool
def hotel_recommendation_tool(query: str) -> str:
    """Recommend hotels in Goa filtered by price and rating."""
    results = recommend_hotels("Goa", max_price=5000, min_rating=4.0)
    return str(results)


@tool
def places_discovery_tool(query: str) -> str:
    """Discover tourist places in Goa."""
    results = discover_places("Goa", limit=6)
    return str(results)


def build_travel_agent():
    model = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0,
        api_key=os.getenv("OPENAI_API_KEY")
    )

    tools = [
        flight_search_tool,
        hotel_recommendation_tool,
        places_discovery_tool,
    ]

    agent = create_agent(
        model=model,
        tools=tools,
        system_prompt="You are a travel planning assistant. Use the available tools to help plan trips."
    )

    return agent