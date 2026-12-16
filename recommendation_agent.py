"""
Recommendation Agent Module (Agent 4 of 5)
------------------------------------------
Recommends hotels, attractions, activities, and matching alternative
Indian destinations based on user preferences and budget tier.

Note: Hotel listings and nightly rates are clearly labeled as Sample/Demo Data.
"""


class RecommendationAgent:
    """
    Agent 4: Recommendation Agent
    Personalizes stays, activities, and alternative destination matches
    using user preferences and budget.
    """

    def __init__(self):
        self.name = "Recommendation Agent"

    # Sample/Demo hotel templates per destination & tier
    SAMPLE_HOTELS = {
        "Goa": [
            {"name": "Palm Breeze Hostel & Stay", "tier": "budget", "area": "Anjuna, North Goa", "price_per_night": 1250, "rating": 4.4, "amenities": ["Free Wi-Fi", "Shared Kitchen", "Beach Walk"]},
            {"name": "Azure Bay Boutique Resort", "tier": "mid_range", "area": "Calangute", "price_per_night": 3200, "rating": 4.6, "amenities": ["Pool", "Breakfast Included", "AC Rooms"]},
            {"name": "Palolem Horizon Eco Cottages", "tier": "mid_range", "area": "South Goa", "price_per_night": 2900, "rating": 4.7, "amenities": ["Beachfront", "Yoga Deck", "Wi-Fi"]},
            {"name": "Oceanic Crown Beach Resort", "tier": "luxury", "area": "Candolim", "price_per_night": 7800, "rating": 4.8, "amenities": ["Private Beach Access", "Spa", "Infinity Pool"]},
        ],
        "Hyderabad": [
            {"name": "Pearl City Comfort Inn", "tier": "budget", "area": "Nampally / Abids", "price_per_night": 1350, "rating": 4.3, "amenities": ["Metro Access", "Free Wi-Fi", "24x7 Desk"]},
            {"name": "Jubilee Crest Hotel", "tier": "mid_range", "area": "Jubilee Hills", "price_per_night": 3100, "rating": 4.6, "amenities": ["Breakfast", "City View", "Gym"]},
            {"name": "Nizami Heritage Suites", "tier": "luxury", "area": "Banjara Hills", "price_per_night": 7200, "rating": 4.8, "amenities": ["Fine Dining", "Spa", "Airport Shuttle"]},
        ],
        "Bengaluru": [
            {"name": "Gardenia Backpackers Hub", "tier": "budget", "area": "Indiranagar", "price_per_night": 1300, "rating": 4.5, "amenities": ["Cafe Lounge", "Metro 5 min", "Wi-Fi"]},
            {"name": "Cubbon Park Residency", "tier": "mid_range", "area": "MG Road", "price_per_night": 3300, "rating": 4.6, "amenities": ["Breakfast", "Central Location", "AC"]},
            {"name": "Silicone Canopy Luxury Stay", "tier": "luxury", "area": "Lavelle Road", "price_per_night": 7600, "rating": 4.8, "amenities": ["Rooftop Pool", "Spa", "Concierge"]},
        ],
        "Delhi": [
            {"name": "Capital Transit Hostel", "tier": "budget", "area": "Connaught Place", "price_per_night": 1200, "rating": 4.3, "amenities": ["Metro Access", "Lockers", "Wi-Fi"]},
            {"name": "Kartavya Heritage Hotel", "tier": "mid_range", "area": "Karol Bagh", "price_per_night": 3000, "rating": 4.5, "amenities": ["Breakfast", "Travel Desk", "AC"]},
            {"name": "Imperial Courtyard Suites", "tier": "luxury", "area": "Chanakyapuri", "price_per_night": 7900, "rating": 4.9, "amenities": ["Garden View", "Pool", "Spa"]},
        ],
        "Manali": [
            {"name": "Pinewood Riverside Hostel", "tier": "budget", "area": "Old Manali", "price_per_night": 1150, "rating": 4.6, "amenities": ["Mountain Balcony", "Bonfire", "Wi-Fi"]},
            {"name": "Himalayan Cedar Cottage", "tier": "mid_range", "area": "Log Huts Road", "price_per_night": 3200, "rating": 4.7, "amenities": ["Room Heater", "Valley View", "Breakfast"]},
            {"name": "Snowcrest Alpine Resort", "tier": "luxury", "area": "Prini / Naggar Road", "price_per_night": 7400, "rating": 4.8, "amenities": ["Heated Pool", "Mountain Spa", "Orchard Walk"]},
        ],
        "Jaipur": [
            {"name": "Pink City Haveli Hostel", "tier": "budget", "area": "MI Road", "price_per_night": 1150, "rating": 4.5, "amenities": ["Rooftop Cafe", "Heritage Decor", "Wi-Fi"]},
            {"name": "Rajputana Courtyard Hotel", "tier": "mid_range", "area": "Bani Park", "price_per_night": 2950, "rating": 4.6, "amenities": ["Pool", "Breakfast", "Folk Music"]},
            {"name": "Amber Palace Heritage Retreat", "tier": "luxury", "area": "Amer Road", "price_per_night": 7500, "rating": 4.9, "amenities": ["Royal Suites", "Spa", "Courtyard Dining"]},
        ],
        "Kerala": [
            {"name": "Backwater Homestay Villa", "tier": "budget", "area": "Alleppey / Fort Kochi", "price_per_night": 1400, "rating": 4.6, "amenities": ["Home-cooked Breakfast", "Cycle Rental", "Wi-Fi"]},
            {"name": "Emerald Tea Mist Resort", "tier": "mid_range", "area": "Munnar / Alleppey", "price_per_night": 3400, "rating": 4.7, "amenities": ["Tea Estate View", "Ayurvedic Corner", "Breakfast"]},
            {"name": "Lagoon Pearl Houseboat & Spa", "tier": "luxury", "area": "Kumarakom", "price_per_night": 8200, "rating": 4.9, "amenities": ["Lakefront", "Private Cruise Option", "Spa"]},
        ],
        "Ooty": [
            {"name": "Nilgiri Mist Homestay", "tier": "budget", "area": "Charring Cross", "price_per_night": 1200, "rating": 4.4, "amenities": ["Tea Garden Walk", "Hot Water", "Wi-Fi"]},
            {"name": "Eucalyptus Valley Cottage", "tier": "mid_range", "area": "Lovedale Road", "price_per_night": 2850, "rating": 4.6, "amenities": ["Fireplace", "Breakfast", "Hill View"]},
            {"name": "Savoy Heritage Hill Resort", "tier": "luxury", "area": "Ooty Hills", "price_per_night": 6900, "rating": 4.8, "amenities": ["Colonial Cottages", "Spa", "Lawn Dining"]},
        ],
        "Mysuru": [
            {"name": "Chamundi View Guest House", "tier": "budget", "area": "Lakshmipuram", "price_per_night": 1100, "rating": 4.4, "amenities": ["Near Palace", "Wi-Fi", "Filter Coffee"]},
            {"name": "Wodeyar Boulevard Hotel", "tier": "mid_range", "area": "Sayyaji Rao Road", "price_per_night": 2700, "rating": 4.6, "amenities": ["Breakfast", "Pool", "AC"]},
            {"name": "Royal Orchid Heritage Manor", "tier": "luxury", "area": "Vijayanagar", "price_per_night": 6500, "rating": 4.8, "amenities": ["Palace Theme", "Spa", "Fine Dining"]},
        ],
        "Visakhapatnam": [
            {"name": "Bay Breeze Beach Hostel", "tier": "budget", "area": "RK Beach Road", "price_per_night": 1150, "rating": 4.4, "amenities": ["Sea Breeze Terrace", "Wi-Fi", "24x7 Desk"]},
            {"name": "Kailasagiri Coastal Inn", "tier": "mid_range", "area": "MVP Colony / Beach Road", "price_per_night": 2650, "rating": 4.6, "amenities": ["Ocean View", "Breakfast", "AC"]},
            {"name": "Dolphin Horizon Sea Resort", "tier": "luxury", "area": "Rushikonda Coast", "price_per_night": 6600, "rating": 4.8, "amenities": ["Beachfront", "Infinity Pool", "Spa"]},
        ],
    }

    PREFERENCE_ACTIVITIES = {
        "beaches": [
            "Sunrise beach walks & coastal photography",
            "Water sports (kayaking, paddleboarding, or parasailing)",
            "Beachfront shack dining at sunset",
        ],
        "adventure": [
            "Guided morning trekking or ridge viewpoints",
            "Boating, cable car rides, or outdoor adventure parks",
            "Cycling or scooter exploration along scenic routes",
        ],
        "nature": [
            "Botanical gardens, wildlife sanctuaries, and waterfalls",
            "Misty hill sunrise viewpoints and forest trails",
            "Lakeside picnics and birdwatching",
        ],
        "historical": [
            "Guided heritage walks through centuries-old forts & palaces",
            "UNESCO landmarks, museums, and architectural photography",
            "Exploring traditional craft bazaars in the old city",
        ],
        "relaxation": [
            "Slow lakeside boating and sunset park promenades",
            "Local cafe hopping and regional tea/coffee tasting",
            "Unrushed spa, wellness, or scenic viewpoint evenings",
        ],
        "food": [
            "Iconic street-food trail in the old bazaar",
            "Authentic regional thali or specialty dinner",
            "Local bakery, chai, or filter coffee stops",
        ],
    }

    def generate_recommendations(
        self,
        destination_name,
        user_budget,
        num_days,
        num_travellers,
        preferences,
        accommodation_pref,
        all_destinations_catalog,
    ):
        """
        Return recommended hotels (demo), tailored activities,
        packing tips, and alternative Indian destinations matching preferences.
        """
        pref_list = [p.strip().lower() for p in (preferences or [])]

        # 1. Sample Hotels for chosen destination, prioritizing chosen accommodation tier
        city_hotels = self.SAMPLE_HOTELS.get(
            destination_name,
            [
                {
                    "name": f"{destination_name} Central Hostel (Demo)",
                    "tier": "budget",
                    "area": "City Centre",
                    "price_per_night": 1250,
                    "rating": 4.3,
                    "amenities": ["Free Wi-Fi", "Breakfast Option", "Central Access"],
                },
                {
                    "name": f"{destination_name} Grand Comfort Inn (Demo)",
                    "tier": "mid_range",
                    "area": "Main Boulevard",
                    "price_per_night": 2950,
                    "rating": 4.5,
                    "amenities": ["Breakfast Included", "AC Rooms", "Travel Desk"],
                },
                {
                    "name": f"{destination_name} Royal Heritage Resort (Demo)",
                    "tier": "luxury",
                    "area": "Scenic Zone",
                    "price_per_night": 7200,
                    "rating": 4.8,
                    "amenities": ["Pool", "Spa", "Fine Dining"],
                },
            ],
        )

        # Put hotels matching user's accommodation preference first
        sorted_hotels = sorted(
            city_hotels,
            key=lambda h: 0 if h["tier"] == accommodation_pref else 1,
        )

        # 2. Personalized Activities based on user preferences
        recommended_activities = []
        for pref in pref_list:
            key = "historical" if "historical" in pref else pref
            for act in self.PREFERENCE_ACTIVITIES.get(key, []):
                recommended_activities.append(
                    {"preference": pref.title(), "activity": act}
                )
        if not recommended_activities:
            recommended_activities = [
                {"preference": "General", "activity": act}
                for act in self.PREFERENCE_ACTIVITIES["relaxation"]
            ]

        # 3. Alternative Indian Destinations ranked by preference & budget fit
        per_day_budget = float(user_budget) / max(1, int(num_days) * max(1, int(num_travellers)))
        alt_matches = []
        for name, info in all_destinations_catalog.items():
            if name.lower() == (destination_name or "").lower():
                continue
            tags = [t.lower() for t in info.get("tags", [])]
            pref_overlap = sum(
                1 for p in pref_list if ("historical" in p and "historical" in tags) or p in tags
            )
            cost_diff = abs(info.get("avg_daily_cost", 2700) - per_day_budget)
            score = (pref_overlap * 100) - (cost_diff / 100.0)
            alt_matches.append(
                {
                    "name": info["name"],
                    "state": info["state"],
                    "tagline": info["tagline"],
                    "image": info["image"],
                    "tags": info["tags"],
                    "avg_daily_cost": info["avg_daily_cost"],
                    "match_score": round(score, 1),
                    "matched_tags": [t.title() for t in tags if any(t in p or p in t for p in pref_list)],
                }
            )

        alt_matches.sort(key=lambda x: x["match_score"], reverse=True)

        # 4. Smart Packing Tips
        packing_tips = self._build_packing_tips(destination_name, pref_list)

        return {
            "suggested_hotels": sorted_hotels,
            "recommended_activities": recommended_activities[:6],
            "similar_destinations": alt_matches[:3],
            "packing_tips": packing_tips,
            "demo_note": "Sample hotel names & nightly tariffs shown for educational demo purposes.",
        }

    def _build_packing_tips(self, destination_name, pref_list):
        """Return practical packing tips based on destination terrain and preferences."""
        tips = [
            "Carry original Government Photo ID (Aadhaar/Driving Licence) for hotel check-ins.",
            "Power bank, universal charger, and offline downloaded maps.",
        ]
        dest_lower = (destination_name or "").lower()
        if dest_lower in {"manali", "ooty"}:
            tips.append("Pack layered warm jackets, thermal wear, and comfortable walking shoes.")
        if dest_lower in {"goa", "visakhapatnam", "kerala"} or "beaches" in pref_list:
            tips.append("Bring sunscreen (SPF 50+), sunglasses, cotton clothes, and flip-flops.")
        if "adventure" in pref_list:
            tips.append("Sturdy grip sneakers, a lightweight daypack, and a reusable water bottle.")
        return tips
