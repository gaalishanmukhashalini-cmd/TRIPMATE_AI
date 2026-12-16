"""
Budget Agent Module (Agent 3 of 5)
----------------------------------
Estimates total travel expenses in INR across four categories:
Transportation, Accommodation, Food, and Activities.
Compares the estimate against the user's target budget and suggests
affordable alternatives when the budget is exceeded.

Note: All figures are sample/demo estimates for student planning,
not live flight or hotel rates.
"""

import math


class BudgetAgent:
    """
    Agent 3: Budget Agent
    Calculates realistic demo travel budgets in INR and provides
    budget optimization tips.
    """

    def __init__(self):
        self.name = "Budget Agent"

    # Approximate one-way intercity base fare per person in INR (Demo estimates)
    ROUTE_DISTANCES = {
        ("hyderabad", "goa"): 1600,
        ("hyderabad", "bengaluru"): 1200,
        ("hyderabad", "visakhapatnam"): 1100,
        ("hyderabad", "delhi"): 2800,
        ("hyderabad", "manali"): 3800,
        ("hyderabad", "jaipur"): 2500,
        ("hyderabad", "kerala"): 1900,
        ("hyderabad", "ooty"): 1700,
        ("hyderabad", "mysuru"): 1500,
        ("bengaluru", "mysuru"): 550,
        ("bengaluru", "ooty"): 900,
        ("bengaluru", "goa"): 1400,
        ("bengaluru", "kerala"): 1400,
        ("delhi", "manali"): 1800,
        ("delhi", "jaipur"): 950,
        ("delhi", "goa"): 3200,
        ("mumbai", "goa"): 1300,
        ("chennai", "ooty"): 1300,
        ("chennai", "bengaluru"): 850,
    }

    def _estimate_intercity_fare_per_person(self, origin, destination, accommodation_pref):
        """Estimate round-trip intercity + local transport cost per person (demo)."""
        o = (origin or "").strip().lower()
        d = (destination or "").strip().lower()

        if o and o == d:
            one_way = 350
        else:
            one_way = (
                self.ROUTE_DISTANCES.get((o, d))
                or self.ROUTE_DISTANCES.get((d, o))
                or 2100  # Default average intercity rail/bus estimate
            )

        # Luxury preference assumes flight/AC cab premium; Budget assumes Sleeper/3AC/bus
        if accommodation_pref == "luxury":
            intercity_round_trip = int(one_way * 2 * 2.4)
        elif accommodation_pref == "mid_range":
            intercity_round_trip = int(one_way * 2 * 1.4)
        else:
            intercity_round_trip = int(one_way * 2)

        return intercity_round_trip

    def calculate_budget(
        self,
        starting_location,
        destination,
        num_days,
        num_travellers,
        user_budget,
        accommodation_pref,
        research_data,
    ):
        """
        Compute category-wise INR breakdown, compare against user budget,
        and build affordable alternatives if needed.
        """
        days = max(1, int(num_days))
        travellers = max(1, int(num_travellers))
        target_budget = max(500, float(user_budget))
        nights = max(1, days - 1) if days > 1 else 1
        rooms = math.ceil(travellers / 2)

        # Destination cost multiplier (e.g., Goa/Kerala slightly higher than Mysuru/Vizag)
        avg_daily = research_data.get("avg_daily_cost", 2700)
        dest_factor = round(avg_daily / 2700.0, 2)

        # 1. Transportation Cost (Intercity round-trip + local daily travel)
        intercity_per_person = self._estimate_intercity_fare_per_person(
            starting_location, destination, accommodation_pref
        )
        local_per_day_group = {"budget": 450, "mid_range": 950, "luxury": 2200}.get(
            accommodation_pref, 800
        )
        transportation_cost = int(
            (intercity_per_person * travellers) + (local_per_day_group * days)
        )

        # 2. Accommodation Cost (per room per night * nights * rooms)
        nightly_rate = {"budget": 1300, "mid_range": 3100, "luxury": 7200}.get(
            accommodation_pref, 2800
        )
        accommodation_cost = int(nightly_rate * nights * rooms * dest_factor)

        # 3. Food Cost (per person per day)
        daily_food_pp = {"budget": 550, "mid_range": 1000, "luxury": 2100}.get(
            accommodation_pref, 900
        )
        food_cost = int(daily_food_pp * days * travellers * dest_factor)

        # 4. Activities & Entry Fees
        daily_activity_pp = {"budget": 350, "mid_range": 700, "luxury": 1500}.get(
            accommodation_pref, 600
        )
        activities_cost = int(daily_activity_pp * days * travellers)

        total_estimated = (
            transportation_cost + accommodation_cost + food_cost + activities_cost
        )
        per_person_cost = int(round(total_estimated / travellers))
        difference = int(round(target_budget - total_estimated))
        within_budget = difference >= 0

        # Percentages for visual progress bars / chart
        def pct(val):
            return round((val / total_estimated) * 100, 1) if total_estimated > 0 else 0

        breakdown = {
            "transportation": {
                "amount": transportation_cost,
                "percent": pct(transportation_cost),
                "note": "Demo round-trip intercity travel + local autos/cabs",
            },
            "accommodation": {
                "amount": accommodation_cost,
                "percent": pct(accommodation_cost),
                "note": f"{nights} night(s), {rooms} room(s) ({accommodation_pref.replace('_', ' ').title()})",
            },
            "food": {
                "amount": food_cost,
                "percent": pct(food_cost),
                "note": f"Meals & local snacks for {travellers} traveller(s) over {days} day(s)",
            },
            "activities": {
                "amount": activities_cost,
                "percent": pct(activities_cost),
                "note": "Sightseeing entry tickets, boating, & local experiences",
            },
        }

        alternatives = self._generate_alternatives(
            within_budget=within_budget,
            excess_amount=abs(difference),
            accommodation_pref=accommodation_pref,
            destination=research_data.get("name", destination),
        )

        # Sample transport comparison options (clearly demo)
        sample_transport = [
            {
                "mode": "Express Train (Sleeper / 3AC)",
                "demo_fare": f"₹{int(intercity_per_person * 0.65):,} – ₹{intercity_per_person:,} / person",
                "duration": "Overnight / Scenic Rail",
                "tag": "Best Value (Demo)",
            },
            {
                "mode": "AC Sleeper Bus",
                "demo_fare": f"₹{int(intercity_per_person * 0.8):,} – ₹{int(intercity_per_person * 1.15):,} / person",
                "duration": "Direct Highway Route",
                "tag": "Flexible Timings (Demo)",
            },
            {
                "mode": "Domestic Flight (Economy)",
                "demo_fare": f"₹{int(intercity_per_person * 2.1):,} – ₹{int(intercity_per_person * 3.0):,} / person",
                "duration": "1.5 – 2.5 hrs + Airport Transfer",
                "tag": "Fastest Option (Demo)",
            },
        ]

        return {
            "user_budget": int(round(target_budget)),
            "total_estimated": total_estimated,
            "per_person_cost": per_person_cost,
            "difference": difference,
            "within_budget": within_budget,
            "status_label": "Within Budget" if within_budget else "Budget Exceeded",
            "breakdown": breakdown,
            "alternatives": alternatives,
            "sample_transport": sample_transport,
            "demo_disclaimer": (
                "Sample / Demo Estimates Only: Prices shown for transport, hotels, and "
                "activities are educational demo estimates in INR, not live booking availability."
            ),
        }

    def _generate_alternatives(self, within_budget, excess_amount, accommodation_pref, destination):
        """Provide actionable money-saving suggestions, especially when over budget."""
        if within_budget:
            return [
                f"Great planning! Your estimated trip to {destination} stays comfortably within budget.",
                "Keep a 10% buffer aside for souvenirs, emergencies, and spontaneous local treats.",
                "Book train or bus tickets 2–3 weeks early to lock in lower sample fares.",
            ]

        suggestions = [
            f"Your estimate exceeds your target budget by ₹{excess_amount:,}. Here are easy ways to save:",
        ]
        if accommodation_pref != "budget":
            suggestions.append(
                "Switch accommodation from Mid-Range/Luxury to a clean Zostel, hostel, or family homestay to save 40–55% on stay costs."
            )
        suggestions.extend(
            [
                "Choose 3AC/Sleeper trains or overnight AC buses instead of flights or private outstation cabs.",
                f"Rent a scooter or use public metro/city buses inside {destination} instead of full-day private taxis.",
                "Dine at popular local thali joints and street food lanes for lunch, saving restaurants for one special dinner.",
                "Prioritize free beaches, public parks, temples, and heritage walks over paid theme parks.",
            ]
        )
        return suggestions
