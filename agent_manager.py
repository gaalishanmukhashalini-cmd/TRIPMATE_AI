"""
Central Agent Manager Module
----------------------------
Coordinates all five specialized TripMate AI agents in a clear,
rule-based multi-agent Python pipeline (no external LLM APIs):
  1. Research Agent
  2. Itinerary Agent
  3. Budget Agent
  4. Recommendation Agent
  5. Travel Support Agent
"""

from research_agent import ResearchAgent, DESTINATIONS_CATALOG
from itinerary_agent import ItineraryAgent
from budget_agent import BudgetAgent
from recommendation_agent import RecommendationAgent
from travel_support_agent import TravelSupportAgent


class AgentManager:
    """
    Central coordinator that orchestrates the five specialized agents
    and combines their outputs into a unified travel plan.
    """

    def __init__(self):
        self.research_agent = ResearchAgent(DESTINATIONS_CATALOG)
        self.itinerary_agent = ItineraryAgent()
        self.budget_agent = BudgetAgent()
        self.recommendation_agent = RecommendationAgent()
        self.support_agent = TravelSupportAgent()

    def plan_trip(self, trip_input):
        """
        Execute all 5 agents step by step and return the combined travel plan.

        Expected trip_input keys:
          - starting_location (str)
          - destination (str)
          - travel_date (str)
          - num_days (int)
          - num_travellers (int)
          - budget_inr (float/int)
          - preferences (list[str])
          - accommodation_pref (str: 'budget' | 'mid_range' | 'luxury')
        """
        origin = trip_input.get("starting_location", "Hyderabad")
        destination = trip_input.get("destination", "Goa")
        num_days = int(trip_input.get("num_days", 3))
        num_travellers = int(trip_input.get("num_travellers", 2))
        budget_inr = float(trip_input.get("budget_inr", 18000))
        preferences = trip_input.get("preferences", ["relaxation"])
        accommodation_pref = trip_input.get("accommodation_pref", "mid_range")

        agent_logs = []

        # Step 1: Research Agent gathers destination overview & attractions
        research_data = self.research_agent.research_destination(destination)
        canonical_dest = research_data.get("name", destination)
        agent_logs.append(
            {
                "agent": "1. Research Agent",
                "role": "Destination Intelligence",
                "status": "Completed",
                "summary": (
                    f"Analysed {canonical_dest} ({research_data.get('state', 'India')}): "
                    f"loaded {len(research_data.get('popular_attractions', []))} top attractions "
                    f"and {len(research_data.get('local_food', []))} local food highlights."
                ),
            }
        )

        # Step 2: Itinerary Agent generates day-wise Morning/Afternoon/Evening plan
        itinerary_data = self.itinerary_agent.generate_itinerary(
            research_data=research_data,
            num_days=num_days,
            preferences=preferences,
            num_travellers=num_travellers,
        )
        agent_logs.append(
            {
                "agent": "2. Itinerary Agent",
                "role": "Day-Wise Schedule Planner",
                "status": "Completed",
                "summary": (
                    f"Built a {len(itinerary_data)}-day Morning/Afternoon/Evening schedule "
                    f"prioritizing {', '.join(preferences) if preferences else 'balanced'} activities."
                ),
            }
        )

        # Step 3: Budget Agent computes category-wise INR breakdown & alternatives
        budget_data = self.budget_agent.calculate_budget(
            starting_location=origin,
            destination=canonical_dest,
            num_days=num_days,
            num_travellers=num_travellers,
            user_budget=budget_inr,
            accommodation_pref=accommodation_pref,
            research_data=research_data,
        )
        agent_logs.append(
            {
                "agent": "3. Budget Agent",
                "role": "INR Cost Estimator",
                "status": "Completed",
                "summary": (
                    f"Estimated ₹{budget_data['total_estimated']:,} total "
                    f"(₹{budget_data['per_person_cost']:,}/person) — "
                    f"Status: {budget_data['status_label']}."
                ),
            }
        )

        # Step 4: Recommendation Agent suggests hotels, activities & matching cities
        recommendations_data = self.recommendation_agent.generate_recommendations(
            destination_name=canonical_dest,
            user_budget=budget_inr,
            num_days=num_days,
            num_travellers=num_travellers,
            preferences=preferences,
            accommodation_pref=accommodation_pref,
            all_destinations_catalog=DESTINATIONS_CATALOG,
        )
        agent_logs.append(
            {
                "agent": "4. Recommendation Agent",
                "role": "Stay & Activity Matcher",
                "status": "Completed",
                "summary": (
                    f"Selected {len(recommendations_data['suggested_hotels'])} sample stays "
                    f"and {len(recommendations_data['similar_destinations'])} alternative Indian destinations."
                ),
            }
        )

        # Step 5: Travel Support Agent prepares initial personalized assistant greeting
        support_greeting = self.support_agent.get_welcome_tip(
            trip_input={**trip_input, "destination": canonical_dest},
            budget_data=budget_data,
        )
        agent_logs.append(
            {
                "agent": "5. Travel Support Agent",
                "role": "24x7 Query Assistant",
                "status": "Ready",
                "summary": "Initialized context-aware keyword chatbot for budget, hotel & packing Q&A.",
            }
        )

        return {
            "canonical_destination": canonical_dest,
            "research": research_data,
            "itinerary": itinerary_data,
            "budget": budget_data,
            "recommendations": recommendations_data,
            "support_greeting": support_greeting,
            "agent_logs": agent_logs,
        }

    def handle_chat(self, user_message, trip_context=None):
        """Route chatbot queries to the Travel Support Agent."""
        return self.support_agent.answer_query(user_message, trip_context=trip_context)
