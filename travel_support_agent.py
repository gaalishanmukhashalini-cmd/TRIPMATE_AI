"""
Travel Support Agent Module (Agent 5 of 5)
------------------------------------------
A beginner-friendly, keyword-based travel chatbot that answers
questions about destinations, budgets, hotels, itineraries,
packing, transport, and safety without requiring any paid AI APIs.
"""

from research_agent import DESTINATIONS_CATALOG


class TravelSupportAgent:
    """
    Agent 5: Travel Support Agent
    Processes user questions using simple keyword matching and
    optional active trip context.
    """

    def __init__(self):
        self.name = "Travel Support Agent"

    def get_welcome_tip(self, trip_input, budget_data):
        """Generate a personalized initial greeting from the chatbot for the results page."""
        dest = trip_input.get("destination", "your destination")
        days = trip_input.get("num_days", 3)
        status = "within your budget" if budget_data.get("within_budget") else "slightly above your target budget"
        return (
            f"Hi! I'm TripMate Support Bot. Your {days}-day {dest} plan is ready and currently "
            f"{status} (estimated ₹{budget_data.get('total_estimated', 0):,}). "
            "Ask me about hotels, transport, packing tips, food, or how to reduce costs!"
        )

    def answer_query(self, user_message, trip_context=None):
        """
        Analyze user_message using keyword matching and return a helpful response
        along with suggested follow-up prompts.
        """
        msg = (user_message or "").strip().lower()
        if not msg:
            return {
                "reply": "Please type a travel question! For example: 'What should I pack?' or 'How can I save money on this trip?'",
                "suggestions": ["How can I save money?", "Best food to try?", "What should I pack?"],
            }

        # 1. Check if user specifically mentions one of the 10 curated Indian destinations
        mentioned_dest = None
        aliases = {"vizag": "Visakhapatnam", "bangalore": "Bengaluru", "mysore": "Mysuru"}
        for alias, canonical in aliases.items():
            if alias in msg:
                mentioned_dest = DESTINATIONS_CATALOG[canonical]
                break
        if not mentioned_dest:
            for name, info in DESTINATIONS_CATALOG.items():
                if name.lower() in msg:
                    mentioned_dest = info
                    break

        # Active trip context (when chatting on the Results Dashboard)
        ctx_dest = trip_context.get("destination") if trip_context else None
        ctx_budget = trip_context.get("budget") if trip_context else None
        ctx_hotels = trip_context.get("hotels") if trip_context else None
        ctx_itinerary = trip_context.get("itinerary") if trip_context else None

        # 2. Greeting intent
        if any(w in msg for w in ["hi", "hello", "hey", "namaste", "help"]):
            target = ctx_dest or "India"
            return {
                "reply": (
                    f"Hello! I'm TripMate's Travel Support Agent. I can help you with {target} "
                    "travel tips, budget breakdowns, demo hotel suggestions, packing checklists, "
                    "local food, and transport options. What would you like to know?"
                ),
                "suggestions": [
                    "Explain my budget breakdown",
                    "Suggest affordable hotels",
                    "What local food should I try?",
                    "What should I pack?",
                ],
            }

        # 3. Budget / cost / saving questions
        if any(w in msg for w in ["budget", "cost", "price", "cheap", "save", "money", "expensive", "inr", "rupee"]):
            if ctx_budget:
                b = ctx_budget
                bd = b.get("breakdown", {})
                reply = (
                    f"Your estimated total for {ctx_dest} is ₹{b.get('total_estimated', 0):,} "
                    f"(approx. ₹{b.get('per_person_cost', 0):,} per person). Breakdown: "
                    f"Transport ₹{bd.get('transportation', {}).get('amount', 0):,}, "
                    f"Stay ₹{bd.get('accommodation', {}).get('amount', 0):,}, "
                    f"Food ₹{bd.get('food', {}).get('amount', 0):,}, and "
                    f"Activities ₹{bd.get('activities', {}).get('amount', 0):,}. "
                    "Tip: Choosing sleeper/3AC trains, hostels, and local thalis can cut costs by 25–40%! (Demo estimates)"
                )
            else:
                reply = (
                    "For budget-friendly trips in India, aim for ₹2,200–₹3,200 per day per person "
                    "using hostels/homestays, public metro/trains, and local eateries. Use our "
                    "'Plan Your Trip' form to get a personalized INR breakdown!"
                )
            return {
                "reply": reply,
                "suggestions": ["Suggest budget hotels", "Best transport options", "Any packing tips?"],
            }

        # 4. Hotel / stay questions
        if any(w in msg for w in ["hotel", "stay", "resort", "hostel", "room", "accommodation"]):
            if ctx_hotels:
                top = ctx_hotels[0]
                reply = (
                    f"Based on your preferences for {ctx_dest}, we recommend '{top['name']}' in "
                    f"{top['area']} (approx. ₹{top['price_per_night']:,}/night, rated {top['rating']}/5). "
                    f"Amenities: {', '.join(top['amenities'])}. Note: These are sample demo listings, not live inventory."
                )
            else:
                reply = (
                    "For stays, hostels (like Zostel/homestays) cost ~₹1,100–₹1,400/night, "
                    "3-star hotels ~₹2,600–₹3,400/night, and luxury resorts ₹6,500+/night (demo averages). "
                    "Check the Results Dashboard after generating a trip for city-specific picks!"
                )
            return {
                "reply": reply,
                "suggestions": ["How to reach there?", "What places should I visit?", "Packing checklist"],
            }

        # 5. Packing / weather / best time questions
        if any(w in msg for w in ["pack", "weather", "climate", "season", "when", "clothes", "best time", "cold", "hot"]):
            target_info = mentioned_dest or (
                DESTINATIONS_CATALOG.get(ctx_dest) if ctx_dest else None
            )
            if target_info:
                reply = (
                    f"Best time to visit {target_info['name']}: {target_info['best_time']}. "
                    f"Weather note: {target_info['weather_note']} "
                    "Always pack comfortable walking shoes, original ID proof, power bank, and reusable water bottle."
                )
            else:
                reply = (
                    "Generally, October to March is ideal for most Indian destinations, while "
                    "hill stations like Manali and Ooty are also great in summer (April–June). "
                    "Pack layers for hills and breathable cotton + sunscreen for beaches."
                )
            return {
                "reply": reply,
                "suggestions": ["Top attractions to see", "Best local food", "Budget saving tips"],
            }

        # 6. Food questions
        if any(w in msg for w in ["food", "eat", "dish", "restaurant", "biryani", "dosa", "snacks", "cuisine"]):
            target_info = mentioned_dest or (
                DESTINATIONS_CATALOG.get(ctx_dest) if ctx_dest else None
            )
            if target_info and target_info.get("local_food"):
                foods = ", ".join(target_info["local_food"])
                reply = (
                    f"Must-try local dishes in {target_info['name']}: {foods}. "
                    "Tip: Look for busy local spots frequented by residents for fresh, hygienic, and affordable meals!"
                )
            else:
                reply = (
                    "India's regional food is amazing! Try coastal seafood in Goa/Vizag, "
                    "Hyderabadi Dum Biryani, Mysore Masala Dosa, Rajasthani Dal Baati Churma in Jaipur, "
                    "or hot Siddu & momos in Manali."
                )
            return {
                "reply": reply,
                "suggestions": ["What places should I visit?", "Explain my budget", "Safety tips"],
            }

        # 7. Transport / how to reach
        if any(w in msg for w in ["train", "flight", "bus", "transport", "reach", "travel", "cab", "auto", "metro"]):
            reply = (
                "For affordable intercity travel, overnight Sleeper/3AC trains or AC Sleeper buses "
                "offer the best value. Inside cities like Delhi, Bengaluru, and Hyderabad, the Metro "
                "is fast and cheap. In Goa, Mysuru, or Ooty, local scooters or shared cabs work great! (Demo advice)"
            )
            return {
                "reply": reply,
                "suggestions": ["Explain my budget", "Suggest hotels", "Safety tips"],
            }

        # 8. Itinerary / places / attractions
        if any(w in msg for w in ["itinerary", "plan", "day", "place", "visit", "attraction", "see", "things to do"]):
            if mentioned_dest:
                spots = ", ".join(a["name"] for a in mentioned_dest["popular_attractions"][:4])
                reply = (
                    f"Top attractions in {mentioned_dest['name']}: {spots}. "
                    f"Best time: {mentioned_dest['best_time']}. "
                    "Head to 'Plan Your Trip' to build a personalized Morning/Afternoon/Evening schedule!"
                )
            elif ctx_itinerary:
                day1 = ctx_itinerary[0]
                reply = (
                    f"Your {ctx_dest} itinerary spans {len(ctx_itinerary)} day(s). "
                    f"Day 1 starts with '{day1['morning']['title']}' in the morning, "
                    f"'{day1['afternoon']['title']}' in the afternoon, and '{day1['evening']['title']}' in the evening!"
                )
            else:
                reply = (
                    "We create balanced Morning, Afternoon, and Evening plans tailored to your trip days "
                    "and interests (Beaches, Adventure, Nature, Historical Places, Relaxation). "
                    "Visit 'Plan Your Trip' to generate yours!"
                )
            return {
                "reply": reply,
                "suggestions": ["Best local food", "How can I save money?", "What should I pack?"],
            }

        # 9. Safety / tips
        if any(w in msg for w in ["safe", "safety", "tip", "advice", "solo", "family", "emergency"]):
            reply = (
                "Top India travel tips: (1) Keep digital + physical ID copies, (2) Use official prepaid "
                "taxis or app-based cabs at stations/airports, (3) Drink sealed/filtered water, "
                "(4) Save local emergency helpline 112, and (5) Share live location with family on solo trips."
            )
            return {
                "reply": reply,
                "suggestions": ["What should I pack?", "Budget saving tips", "Best transport options"],
            }

        # 10. Specific destination mentioned without another keyword
        if mentioned_dest:
            spots = ", ".join(a["name"] for a in mentioned_dest["popular_attractions"][:3])
            reply = (
                f"{mentioned_dest['name']} ({mentioned_dest['state']}): {mentioned_dest['tagline']}. "
                f"Best time: {mentioned_dest['best_time']}. Top spots include {spots}. "
                f"Average daily estimate: ~₹{mentioned_dest['avg_daily_cost']:,}/person (demo)."
            )
            return {
                "reply": reply,
                "suggestions": [
                    f"What to eat in {mentioned_dest['name']}?",
                    f"Best time for {mentioned_dest['name']}?",
                    "How to plan on a budget?",
                ],
            }

        # Default helpful fallback
        return {
            "reply": (
                "I'm your rule-based Travel Support Agent! I can answer questions about "
                "our 10 Indian destinations (Goa, Hyderabad, Bengaluru, Delhi, Manali, Jaipur, Kerala, Ooty, Mysuru, Visakhapatnam), "
                "budgets, demo hotels, itineraries, local food, transport, and packing tips."
            ),
            "suggestions": [
                "How can I save money?",
                "What should I pack?",
                "Top local food to try",
                "Best transport options",
            ],
        }
