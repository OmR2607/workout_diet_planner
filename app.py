import os
from flask import Flask, render_template, request, jsonify, session
import database
from expert_system import generate_personalized_plan
from gemini_integration import GeminiPlanner

app = Flask(__name__)
app.secret_key = os.urandom(24)

# Initialize SQLite database on boot
database.init_db()

def get_planner():
    # Retrieve key from session, otherwise use environment variable
    key = session.get("gemini_api_key", None)
    return GeminiPlanner(api_key=key)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/status", methods=["GET"])
def status():
    plan = database.get_saved_plan()
    has_plan = plan is not None
    has_key = "gemini_api_key" in session and session["gemini_api_key"] != ""
    
    # Check if key also in environment
    is_active = has_key or os.environ.get("GEMINI_API_KEY") is not None
    mode = "AI (Gemini)" if is_active else "Local Expert"
    
    # Retrieve water for today
    water_intake = database.get_water_logged()
    
    return jsonify({
        "status": "success",
        "has_plan": has_plan,
        "has_key": has_key,
        "mode": mode,
        "water_intake": water_intake,
        "plan": plan
    })

@app.route("/api/save_key", methods=["POST"])
def save_key():
    data = request.json or {}
    key = data.get("api_key", "").strip()
    session["gemini_api_key"] = key
    
    planner = GeminiPlanner(api_key=key)
    return jsonify({
        "status": "success",
        "active": planner.active,
        "mode": "AI (Gemini)" if planner.active else "Local Expert"
    })

@app.route("/api/generate", methods=["POST"])
def generate_plan():
    data = request.json or {}
    
    profile = {
        "age": data.get("age", 20),
        "weight": data.get("weight", 70),
        "height": data.get("height", 170),
        "gender": data.get("gender", "Male"),
        "activity": data.get("activity", "moderate"),
        "goal": data.get("goal", "Maintain weight"),
        "diet_type": data.get("diet_type", "veg"),
        "cuisine": data.get("cuisine", "indian"),
        "budget": data.get("budget", "budget"),
        "food_resources": data.get("food_resources", "").strip(),
        "equipment_resources": data.get("equipment_resources", "").strip(),
        "days_per_week": data.get("days_per_week", 4)
    }
    
    planner = get_planner()
    plan = None
    generation_mode = "Local Fallback"

    # Try calling the dynamic Gemini API first if configured
    if planner.active:
        try:
            plan = planner.generate_full_plan(profile)
            generation_mode = "AI (Gemini)"
        except Exception as e:
            print(f"Gemini API generation failed. Falling back to local expert system: {e}")

    # Fall back to local expert system if Gemini failed or is inactive
    if not plan:
        plan = generate_personalized_plan(profile)

    # Save to SQLite database (solves session size cookie limitations)
    database.save_plan(plan)
    
    return jsonify({
        "status": "success",
        "mode": generation_mode,
        "plan": plan
    })

@app.route("/api/toggle_workout", methods=["POST"])
def toggle_workout():
    data = request.json or {}
    item_id = data.get("id")
    is_completed = data.get("is_completed", False)
    
    if item_id is None:
        return jsonify({"status": "error", "message": "Missing ID"}), 400
        
    database.toggle_workout_item(item_id, is_completed)
    return jsonify({"status": "success"})

@app.route("/api/toggle_grocery", methods=["POST"])
def toggle_grocery():
    data = request.json or {}
    item_id = data.get("id")
    is_checked = data.get("is_checked", False)
    
    if item_id is None:
        return jsonify({"status": "error", "message": "Missing ID"}), 400
        
    database.toggle_grocery_item(item_id, is_checked)
    return jsonify({"status": "success"})

@app.route("/api/water", methods=["POST"])
def water_post():
    data = request.json or {}
    amount = data.get("amount", 0)
    new_total = database.log_water(amount)
    return jsonify({"status": "success", "water_intake": new_total})

@app.route("/api/chat", methods=["POST"])
def chat():
    data = request.json or {}
    message = data.get("message", "").strip()
    history = data.get("history", [])
    
    if not message:
        return jsonify({"status": "error", "message": "Message is empty"}), 400

    # Retrieve profile summary from SQLite
    plan = database.get_saved_plan()
    profile_summary = "No profile generated yet."
    
    if plan:
        profile = plan["profile"]
        macros = plan["macros"]
        profile_summary = (
            f"- Metrics: {profile.get('gender')}, {profile.get('age')} yrs, "
            f"{profile.get('weight')}kg, {profile.get('height')}cm.\n"
            f"- Goal: {profile.get('goal')}\n"
            f"- Available Foods: {profile.get('food_resources')}\n"
            f"- Available Equipment: {profile.get('equipment_resources')}\n"
            f"- Targets: {macros.get('calories')} kcal, "
            f"Protein: {macros.get('protein')}g, Carbs: {macros.get('carbs')}g, Fat: {macros.get('fat')}g."
        )

    planner = get_planner()
    response_text = planner.generate_chat_response(message, history, profile_summary)
    
    return jsonify({
        "status": "success",
        "response": response_text
    })

@app.route("/api/tweak", methods=["POST"])
def tweak_plan():
    data = request.json or {}
    request_text = data.get("request", "").strip()
    
    if not request_text:
        return jsonify({"status": "error", "message": "Request is empty"}), 400

    plan = database.get_saved_plan()
    if not plan:
        return jsonify({"status": "error", "message": "No profile exists to modify. Generate a plan first."}), 400

    diet = plan["diet_plan"]
    workout = plan["workout_plan"]
    
    diet_summary = "\n".join([f"{day}: Breakfast: {meals['breakfast']['name']}, Lunch: {meals['lunch']['name']}, Dinner: {meals['dinner']['name']}" for day, meals in diet.items()])
    workout_summary = "\n".join([f"{day}: {workouts['type']} ({', '.join([r['name'] for r in workouts['routines']]) if workouts['routines'] else 'Rest'})" for day, workouts in workout.items()])
    
    current_plan_summary = (
        f"**Diet Plan:**\n{diet_summary}\n\n"
        f"**Workout Plan:**\n{workout_summary}"
    )

    planner = get_planner()
    tweak_result = planner.generate_plan_tweaks(request_text, current_plan_summary)

    return jsonify({
        "status": "success",
        "tweak": tweak_result
    })

@app.route("/api/reset", methods=["POST"])
def reset_all():
    database.clear_all_data()
    return jsonify({"status": "success"})

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=5000)
