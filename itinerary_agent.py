"""
Itinerary Agent Module (Agent 2 of 5)
-------------------------------------
Generates a personalized day-wise itinerary split into Morning,
Afternoon, and Evening slots, adapting to the number of travel
days and user preferences.
"""


class ItineraryAgent:
    """
    Agent 2: Itinerary Agent
    Builds structured day-by-day plans based on destination attractions,
    trip duration, and user travel preferences.
    """

    def __init__(self):
        self.name = "Itinerary Agent"

    def _prioritize_attractions(self, attractions, preferences):
        """Sort attractions so items matching user preferences come first."""
        pref_set = {p.strip().lower() for p in (preferences or [])}

        def score_attraction(item):
            cat = item.get("category", "").lower()
            # Higher score = shown earlier in the itinerary
            if cat in pref_set:
                return 2
            # Map "historical places" -> "historical"
            if "historical places" in pref_set and cat == "historical":
                return 2
            return 1

        return sorted(attractions, key=score_attraction, reverse=True)

    def _build_supplementary_activities(self, destination_name, local_foods, interesting_places):
        """
        Provide varied morning/afternoon/evening filler activities
        so longer trips (e.g., 5 to 10 days) remain engaging without duplicates.
        """
        food_1 = local_foods[0] if local_foods else "Local Speciality Thali"
        food_2 = local_foods[1] if len(local_foods) > 1 else "Traditional Street Snacks"
        spot_1 = interesting_places[0] if interesting_places else f"{destination_name} Heritage Walk"
        spot_2 = interesting_places[1] if len(interesting_places) > 1 else f"{destination_name} Local Market"
        spot_3 = interesting_places[2] if len(interesting_places) > 2 else "Scenic Sunset Viewpoint"

        return [
            {
                "name": f"Leisure Walk & {spot_1}",
                "category": "relaxation",
                "description": f"Enjoy an unhurried morning exploring {spot_1} and local cafes.",
            },
            {
                "name": f"Culinary Trail: {food_1}",
                "category": "food",
                "description": f"Sample authentic {food_1} and {food_2} at well-loved local eateries.",
            },
            {
                "name": f"Local Craft Shopping at {spot_2}",
                "category": "relaxation",
                "description": f"Browse regional handicrafts, souvenirs, and spices around {spot_2}.",
            },
            {
                "name": f"Hidden Gem Visit: {spot_3}",
                "category": "nature",
                "description": f"Spend golden hour relaxing and taking photographs at {spot_3}.",
            },
            {
                "name": f"Cultural Show & Evening Promenade",
                "category": "historical",
                "description": f"Experience regional music, folk art, or an evening stroll in {destination_name}.",
            },
            {
                "name": "Wellness & Slow Travel Morning",
                "category": "relaxation",
                "description": "Sleep in, enjoy a relaxed breakfast, and journal your travel memories.",
            },
        ]

    def generate_itinerary(self, research_data, num_days, preferences=None, num_travellers=1):
        """
        Generate a list of day plans (Day 1 to Day N), each containing
        Morning, Afternoon, and Evening activities.
        """
        num_days = max(1, min(int(num_days), 15))
        destination_name = research_data.get("name", "Destination")
        attractions = research_data.get("popular_attractions", [])
        local_foods = research_data.get("local_food", [])
        interesting_places = research_data.get("interesting_places", [])

        # Prioritize attractions that match user preferences
        prioritized = self._prioritize_attractions(attractions, preferences)
        supplementary = self._build_supplementary_activities(
            destination_name, local_foods, interesting_places
        )

        # Combine main attractions and supplementary activities into a clean queue
        activity_pool = list(prioritized) + list(supplementary)

        itinerary_days = []
        pool_index = 0

        def next_activity():
            nonlocal pool_index
            item = activity_pool[pool_index % len(activity_pool)]
            pool_index += 1
            return item

        for day_num in range(1, num_days + 1):
            # Pick three activities for Morning, Afternoon, Evening
            if day_num == 1:
                morning_item = next_activity()
                morning = {
                    "time": "09:00 AM – 12:00 PM",
                    "title": f"Arrival & {morning_item['name']}",
                    "description": (
                        f"Check in, freshen up, and kick off your {destination_name} trip at "
                        f"{morning_item['name']}. {morning_item['description']}"
                    ),
                    "category": morning_item.get("category", "explore").title(),
                    "tip": "Keep digital copies of IDs and travel tickets handy.",
                }
            else:
                morning_item = next_activity()
                morning = {
                    "time": "08:30 AM – 12:00 PM",
                    "title": morning_item["name"],
                    "description": morning_item["description"],
                    "category": morning_item.get("category", "explore").title(),
                    "tip": "Starting early helps beat crowds and midday heat.",
                }

            afternoon_item = next_activity()
            food_hint = local_foods[(day_num - 1) % len(local_foods)] if local_foods else "local cuisine"
            afternoon = {
                "time": "01:00 PM – 04:30 PM",
                "title": f"{afternoon_item['name']} & Lunch",
                "description": (
                    f"Try {food_hint} for lunch, then explore {afternoon_item['name']}. "
                    f"{afternoon_item['description']}"
                ),
                "category": afternoon_item.get("category", "sightseeing").title(),
                "tip": "Carry a reusable water bottle and stay hydrated.",
            }

            if day_num == num_days:
                evening_item = next_activity()
                evening = {
                    "time": "05:00 PM – 08:30 PM",
                    "title": f"Sunset at {evening_item['name']} & Departure Prep",
                    "description": (
                        f"Wrap up your journey with a memorable evening at {evening_item['name']}, "
                        f"pick up local souvenirs, and prepare for your return trip."
                    ),
                    "category": "Wrap-Up",
                    "tip": f"Double-check bags and return tickets for {num_travellers} traveller(s).",
                }
            else:
                evening_item = next_activity()
                evening = {
                    "time": "05:00 PM – 08:30 PM",
                    "title": evening_item["name"],
                    "description": evening_item["description"],
                    "category": evening_item.get("category", "evening").title(),
                    "tip": "Enjoy local evening snacks and check local transport timings back to stay.",
                }

            day_theme = self._get_day_theme(day_num, num_days, destination_name)
            itinerary_days.append(
                {
                    "day": day_num,
                    "theme": day_theme,
                    "morning": morning,
                    "afternoon": afternoon,
                    "evening": evening,
                }
            )

        return itinerary_days

    def _get_day_theme(self, day_num, total_days, destination_name):
        """Create a readable theme title for each day."""
        if day_num == 1:
            return f"Welcome to {destination_name} & Iconic Highlights"
        if day_num == total_days:
            return "Local Gems, Souvenirs & Fond Farewell"
        themes = [
            "Culture, Scenic Views & Local Flavours",
            "Nature Trails & Hidden Treasures",
            "Adventure & Leisure Exploration",
            "Heritage Immersion & Relaxation",
        ]
        return themes[(day_num - 2) % len(themes)]
