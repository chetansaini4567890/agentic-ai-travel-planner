# 🌍 Agentic AI Travel Planning Assistant

An AI-powered travel planning application that helps users create complete travel plans in seconds.

The system recommends flights, hotels, tourist attractions, estimates travel budgets, and generates personalized day-wise itineraries based on user preferences.

---

## 🚀 Features

- ✈️ Flight Recommendations
- 🏨 Hotel Recommendations
- 📍 Tourist Attraction Discovery
- 💰 Budget Estimation
- 🗺️ Day-wise Itinerary Generation
- 🤖 AI-Powered Travel Planning
- 🎨 Interactive Streamlit Dashboard

---

## 🛠️ Tech Stack

### Frontend
- Streamlit

### Backend
- Python

### AI Frameworks
- LangChain
- OpenAI
- LangGraph

### Data Processing
- Pandas
- NumPy

---

## 📂 Project Structure

project/
│
├── app/
│ ├── tools/
│ │ ├── flight_tool.py
│ │ ├── hotel_tool.py
│ │ ├── places_tool.py
│ │ └── budget_tool.py
│ │
│ └── services/
│ └── itinerary_service.py
│
├── streamlit_app.py
├── main.py
├── requirements.txt
└── README.md

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/agentic-ai-travel-planner.git
cd agentic-ai-travel-planner
```

### Create Virtual Environment

```bash
python -m venv venv
```

### Activate Environment

Windows:

```bash
venv\Scripts\activate
```

Mac/Linux:

```bash
source venv/bin/activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run Application

```bash
streamlit run streamlit_app.py
```

---

## Workflow

1. User enters source city and destination.
2. User selects trip duration.
3. System recommends flights.
4. System recommends hotels.
5. System discovers attractions.
6. Budget is calculated automatically.
7. AI generates a personalized itinerary.

---

## Future Enhancements

- Real-time Flight APIs
- Real-time Hotel APIs
- Weather Forecast Integration
- Google Maps Integration
- AI Chat Travel Assistant
- Multi-City Trip Planning
- Voice-Based Planning

---

## Author

Chetan Saini

Bachelor of Technology (Artificial Intelligence & Data Science)
