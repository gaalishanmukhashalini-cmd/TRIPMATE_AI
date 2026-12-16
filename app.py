"""
TripMate AI - Main Flask Application
------------------------------------
Entry point for the web application. Connects HTML/Bootstrap templates,
the SQLite database, and the central multi-agent coordinator.
"""

from datetime import date, timedelta
from flask import (
    Flask,
    Response,
    flash,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from agent_manager import AgentManager
from database import (
    delete_trip,
    get_all_destinations,
    get_all_trips,
    get_trip_by_id,
    init_db,
    save_trip_plan,
)

app = Flask(__name__)
app.secret_key = "tripmate-ai-college-mini-project-secret-key"

# Initialize central multi-agent coordinator
agent_manager = AgentManager()


def bootstrap_application():
    """Initialize SQLite database and seed one sample trip on first run."""
    freshly_seeded = init_db()
    if freshly_seeded and len(get_all_trips()) == 0:
        sample_date = (date.today() + timedelta(days=14)).strftime("%Y-%m-%d")
        sample_input = {
            "starting_location": "Hyderabad",
            "destination": "Goa",
            "travel_date": sample_date,
            "num_days": 3,
            "num_travellers": 2,
            "budget_inr": 18000,
            "preferences": ["beaches", "relaxation", "food"],
            "accommodation_pref": "mid_range",
        }
        sample_plan = agent_manager.plan_trip(sample_input)
        save_trip_plan(sample_input, sample_plan)


# Ensure DB & seed data exist when app is imported or started
bootstrap_application()


@app.route("/")
def index():
    """Homepage with hero banner, multi-agent robot illustration, and featured destinations."""
    destinations = get_all_destinations()
    featured_destinations = destinations[:6]
    return render_template(
        "index.html",
        featured_destinations=featured_destinations,
        active_page="home",
    )


@app.route("/plan", methods=["GET", "POST"])
def plan_trip():
    """Trip-planning form page with validation and multi-agent execution."""
    destinations = get_all_destinations()
    default_date = (date.today() + timedelta(days=7)).strftime("%Y-%m-%d")
    preselected_destination = request.args.get("destination", "").strip()

    if request.method == "POST":
        starting_location = request.form.get("starting_location", "").strip()
        destination = request.form.get("destination", "").strip()
        travel_date = request.form.get("travel_date", "").strip()
        num_days_raw = request.form.get("num_days", "").strip()
        num_travellers_raw = request.form.get("num_travellers", "").strip()
        budget_raw = request.form.get("budget_inr", "").strip()
        preferences = request.form.getlist("preferences")
        accommodation_pref = request.form.get("accommodation_pref", "mid_range").strip()

        errors = []
        if len(starting_location) < 2:
            errors.append("Please enter a valid starting location (at least 2 characters).")
        if len(destination) < 2:
            errors.append("Please select or enter a destination.")
        if not travel_date:
            errors.append("Please select a travel date.")

        try:
            num_days = int(num_days_raw)
            if not (1 <= num_days <= 15):
                errors.append("Number of days must be between 1 and 15.")
        except ValueError:
            num_days = 3
            errors.append("Number of days must be a valid whole number.")

        try:
            num_travellers = int(num_travellers_raw)
            if not (1 <= num_travellers <= 20):
                errors.append("Number of travellers must be between 1 and 20.")
        except ValueError:
            num_travellers = 2
            errors.append("Number of travellers must be a valid whole number.")

        try:
            budget_inr = float(budget_raw)
            if budget_inr < 500:
                errors.append("Total budget must be at least ₹500.")
        except ValueError:
            budget_inr = 15000
            errors.append("Please enter a valid numeric budget in INR.")

        if accommodation_pref not in {"budget", "mid_range", "luxury"}:
            accommodation_pref = "mid_range"

        if not preferences:
            errors.append("Please select at least one travel preference.")

        if errors:
            for err in errors:
                flash(err, "danger")
            return render_template(
                "plan_trip.html",
                destinations=destinations,
                default_date=travel_date or default_date,
                preselected_destination=destination,
                form_data=request.form,
                selected_prefs=preferences,
                active_page="plan",
            )

        trip_input = {
            "starting_location": starting_location,
            "destination": destination,
            "travel_date": travel_date,
            "num_days": num_days,
            "num_travellers": num_travellers,
            "budget_inr": budget_inr,
            "preferences": preferences,
            "accommodation_pref": accommodation_pref,
        }

        # Run all 5 specialized agents via AgentManager
        plan_result = agent_manager.plan_trip(trip_input)
        trip_id = save_trip_plan(trip_input, plan_result)

        flash(
            f"Your {num_days}-day trip to {plan_result['canonical_destination']} has been generated by TripMate AI's 5 agents!",
            "success",
        )
        return redirect(url_for("results", trip_id=trip_id))

    return render_template(
        "plan_trip.html",
        destinations=destinations,
        default_date=default_date,
        preselected_destination=preselected_destination,
        form_data={},
        selected_prefs=["nature", "relaxation"],
        active_page="plan",
    )


@app.route("/results/<int:trip_id>")
def results(trip_id):
    """Display the multi-agent Results Dashboard for a saved trip."""
    record = get_trip_by_id(trip_id)
    if not record:
        flash("Trip not found. Please generate a new trip or select one from history.", "warning")
        return redirect(url_for("history"))

    return render_template(
        "results.html",
        trip=record["trip"],
        plan=record["plan"],
        active_page="history",
    )


@app.route("/download/<int:trip_id>")
def download_itinerary(trip_id):
    """Generate and download a clean text file of the travel plan."""
    record = get_trip_by_id(trip_id)
    if not record:
        flash("Trip not found for download.", "warning")
        return redirect(url_for("history"))

    trip = record["trip"]
    plan = record["plan"]
    research = plan["research"]
    budget = plan["budget"]
    bd = budget["breakdown"]

    lines = [
        "============================================================",
        f"TRIPMATE AI - PERSONALIZED TRAVEL PLAN ({trip['destination'].upper()})",
        "============================================================",
        f"Route        : {trip['starting_location']} -> {trip['destination']}",
        f"Travel Date  : {trip['travel_date']}",
        f"Duration     : {trip['num_days']} Day(s) | Travellers: {trip['num_travellers']}",
        f"Stay Tier    : {trip['accommodation_pref'].replace('_', ' ').title()}",
        f"Preferences  : {', '.join(p.title() for p in trip['preferences'])}",
        "",
        "--- DESTINATION OVERVIEW ---",
        f"{research.get('tagline', '')}",
        f"{research.get('description', '')}",
        f"Best Time to Visit: {research.get('best_time', '')}",
        "",
        "--- DAY-WISE ITINERARY ---",
    ]

    for day in plan["itinerary"]:
        lines.append(f"\nDay {day['day']}: {day['theme']}")
        lines.append(f"  Morning   ({day['morning']['time']}): {day['morning']['title']}")
        lines.append(f"            {day['morning']['description']}")
        lines.append(f"  Afternoon ({day['afternoon']['time']}): {day['afternoon']['title']}")
        lines.append(f"            {day['afternoon']['description']}")
        lines.append(f"  Evening   ({day['evening']['time']}): {day['evening']['title']}")
        lines.append(f"            {day['evening']['description']}")

    lines.extend(
        [
            "",
            "--- ESTIMATED BUDGET BREAKDOWN (INR - DEMO DATA) ---",
            f"User Target Budget : Rs. {budget['user_budget']:,}",
            f"Transportation     : Rs. {bd['transportation']['amount']:,} ({bd['transportation']['percent']}%)",
            f"Accommodation      : Rs. {bd['accommodation']['amount']:,} ({bd['accommodation']['percent']}%)",
            f"Food               : Rs. {bd['food']['amount']:,} ({bd['food']['percent']}%)",
            f"Activities         : Rs. {bd['activities']['amount']:,} ({bd['activities']['percent']}%)",
            f"Total Estimated    : Rs. {budget['total_estimated']:,} ({budget['status_label']})",
            f"Per Person Cost    : Rs. {budget['per_person_cost']:,}",
            "",
            "--- SUGGESTED HOTELS (SAMPLE / DEMO LISTINGS) ---",
        ]
    )

    for hotel in plan["recommendations"]["suggested_hotels"]:
        lines.append(
            f"  * {hotel['name']} ({hotel['area']}) - Rs. {hotel['price_per_night']:,}/night [Demo]"
        )

    lines.extend(
        [
            "",
            "--- BUDGET & TRAVEL TIPS ---",
        ]
    )
    for tip in budget["alternatives"]:
        lines.append(f"  - {tip}")

    lines.append("\nNote: Hotel, transport, and pricing details are sample demo estimates.")

    filename = f"TripMate_AI_{trip['destination'].replace(' ', '_')}_{trip['num_days']}Days.txt"
    return Response(
        "\n".join(lines),
        mimetype="text/plain",
        headers={"Content-Disposition": f"attachment; filename={filename}"},
    )


@app.route("/destinations")
def destinations():
    """Display all 10 curated Indian destinations with filtering."""
    all_destinations = get_all_destinations()
    return render_template(
        "destinations.html",
        destinations=all_destinations,
        active_page="destinations",
    )


@app.route("/history")
def history():
    """Display previously generated trip plans saved in SQLite."""
    trips = get_all_trips()
    return render_template(
        "history.html",
        trips=trips,
        active_page="history",
    )


@app.route("/delete/<int:trip_id>", methods=["POST"])
def remove_trip(trip_id):
    """Delete a saved trip plan from SQLite."""
    delete_trip(trip_id)
    flash("Trip plan removed from your saved itineraries.", "info")
    return redirect(url_for("history"))


@app.route("/about")
def about():
    """Explain the 5-agent Python architecture, objectives, and viva details."""
    return render_template("about.html", active_page="about")


@app.route("/api/chat", methods=["POST"])
def api_chat():
    """AJAX endpoint for the Travel Support Agent chatbot."""
    payload = request.get_json(silent=True) or {}
    message = payload.get("message", "")
    trip_id = payload.get("trip_id")

    trip_context = None
    if trip_id:
        record = get_trip_by_id(int(trip_id))
        if record:
            trip_context = {
                "destination": record["trip"]["destination"],
                "budget": record["plan"]["budget"],
                "hotels": record["plan"]["recommendations"]["suggested_hotels"],
                "itinerary": record["plan"]["itinerary"],
            }

    response = agent_manager.handle_chat(message, trip_context=trip_context)
    return jsonify(response)


if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)
