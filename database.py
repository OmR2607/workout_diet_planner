import sqlite3
import json
import os
from datetime import date

DB_FILE = "pulse_planner.db"

def get_db_connection(db_path=DB_FILE):
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    return conn

def init_db(db_path=DB_FILE):
    """
    Initializes tables for user metrics, meals, workouts, water logs, and grocery lists.
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    # User Profile table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS user_profile (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        age INTEGER,
        weight REAL,
        height REAL,
        gender TEXT,
        activity TEXT,
        goal TEXT,
        diet_type TEXT,
        cuisine TEXT,
        budget TEXT,
        food_resources TEXT,
        equipment_resources TEXT,
        cal_target INTEGER,
        prot_target INTEGER,
        carb_target INTEGER,
        fat_target INTEGER,
        weekly_cost INTEGER
    )
    """)
    
    # Meals table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS meals (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        day_name TEXT,
        meal_type TEXT,
        name TEXT,
        calories INTEGER,
        protein INTEGER,
        carbs INTEGER,
        fat INTEGER,
        ingredients TEXT, -- JSON string
        steps TEXT,       -- JSON string
        cost INTEGER
    )
    """)
    
    # Workouts table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS workouts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        day_name TEXT,
        split_type TEXT,
        exercise_name TEXT,
        reps TEXT,
        rest TEXT,
        tip TEXT,
        is_completed INTEGER DEFAULT 0
    )
    """)
    
    # Grocery list table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS grocery_list (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        category TEXT,
        display_name TEXT,
        cost INTEGER,
        is_checked INTEGER DEFAULT 0
    )
    """)
    
    # Water logs table
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS water_log (
        log_date TEXT PRIMARY KEY,
        amount INTEGER DEFAULT 0
    )
    """)
    
    conn.commit()
    conn.close()

def save_plan(plan_data, db_path=DB_FILE):
    """
    Clears old plans and inserts the newly generated workout, diet, and grocery tables.
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    # 1. Clear old plan data (meals, workouts, groceries)
    cursor.execute("DELETE FROM meals")
    cursor.execute("DELETE FROM workouts")
    cursor.execute("DELETE FROM grocery_list")
    cursor.execute("DELETE FROM user_profile")
    
    # 2. Insert User Profile
    profile = plan_data["profile"]
    macros = plan_data["macros"]
    cursor.execute("""
    INSERT INTO user_profile (
        age, weight, height, gender, activity, goal, diet_type, cuisine, budget, 
        food_resources, equipment_resources, cal_target, prot_target, carb_target, fat_target, weekly_cost
    ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        profile.get("age", 20),
        profile.get("weight", 70.0),
        profile.get("height", 170.0),
        profile.get("gender", "Male"),
        profile.get("activity", "moderate"),
        profile.get("goal", "Maintain weight"),
        profile.get("diet_type", "veg"),
        profile.get("cuisine", "indian"),
        profile.get("budget", "budget"),
        profile.get("food_resources", ""),
        profile.get("equipment_resources", ""),
        macros.get("calories", 2000),
        macros.get("protein", 120),
        macros.get("carbs", 220),
        macros.get("fat", 65),
        plan_data.get("weekly_cost", 0)
    ))
    
    # 3. Insert Meals (Diet Plan)
    diet_plan = plan_data["diet_plan"]
    for day, meals in diet_plan.items():
        for meal_type in ["breakfast", "lunch", "dinner", "snack"]:
            meal = meals[meal_type]
            cursor.execute("""
            INSERT INTO meals (day_name, meal_type, name, calories, protein, carbs, fat, ingredients, steps, cost)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                day,
                meal_type,
                meal.get("name", "Standard Meal"),
                meal.get("calories", 0),
                meal.get("protein", 0),
                meal.get("carbs", 0),
                meal.get("fat", 0),
                json.dumps(meal.get("ingredients", [])),
                json.dumps(meal.get("steps", [])),
                meal.get("cost", 30)
            ))
            
    # 4. Insert Workouts
    workout_plan = plan_data["workout_plan"]
    for day, split_data in workout_plan.items():
        split_type = split_data.get("type", "Rest Day")
        routines = split_data.get("routines", [])
        if not routines:
            # Insert a dummy/rest entry to ensure day exists
            cursor.execute("""
            INSERT INTO workouts (day_name, split_type, exercise_name, reps, rest, tip, is_completed)
            VALUES (?, ?, NULL, NULL, NULL, NULL, 0)
            """, (day, split_type))
        else:
            for ex in routines:
                cursor.execute("""
                INSERT INTO workouts (day_name, split_type, exercise_name, reps, rest, tip, is_completed)
                VALUES (?, ?, ?, ?, ?, ?, 0)
                """, (
                    day,
                    split_type,
                    ex.get("name", ""),
                    ex.get("reps", ""),
                    ex.get("rest", ""),
                    ex.get("tip", "")
                ))
                
    # 5. Insert Groceries
    grocery_list = plan_data["grocery_list"]
    for category, items in grocery_list.items():
        for item in items:
            cursor.execute("""
            INSERT INTO grocery_list (category, display_name, cost, is_checked)
            VALUES (?, ?, ?, 0)
            """, (
                category,
                item.get("display", ""),
                item.get("cost", 0)
            ))
            
    conn.commit()
    conn.close()

def get_saved_plan(db_path=DB_FILE):
    """
    Compiles the full plan dictionary from SQLite entries.
    Returns None if no profile exists.
    """
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    # 1. Fetch Profile
    cursor.execute("SELECT * FROM user_profile LIMIT 1")
    profile_row = cursor.fetchone()
    if not profile_row:
        conn.close()
        return None
        
    profile = {
        "age": profile_row["age"],
        "weight": profile_row["weight"],
        "height": profile_row["height"],
        "gender": profile_row["gender"],
        "activity": profile_row["activity"],
        "goal": profile_row["goal"],
        "diet_type": profile_row["diet_type"],
        "cuisine": profile_row["cuisine"],
        "budget": profile_row["budget"],
        "food_resources": profile_row["food_resources"],
        "equipment_resources": profile_row["equipment_resources"]
    }
    
    macros = {
        "calories": profile_row["cal_target"],
        "protein": profile_row["prot_target"],
        "carbs": profile_row["carb_target"],
        "fat": profile_row["fat_target"]
    }
    
    weekly_cost = profile_row["weekly_cost"]
    
    # 2. Fetch Diet Plan
    cursor.execute("SELECT * FROM meals")
    meal_rows = cursor.fetchall()
    diet_plan = {}
    
    for row in meal_rows:
        day = row["day_name"]
        if day not in diet_plan:
            diet_plan[day] = {
                "day_macros": {"calories": 0, "protein": 0, "carbs": 0, "fat": 0},
                "cost": 0
            }
        
        meal_type = row["meal_type"]
        meal_data = {
            "name": row["name"],
            "calories": row["calories"],
            "protein": row["protein"],
            "carbs": row["carbs"],
            "fat": row["fat"],
            "ingredients": json.loads(row["ingredients"]),
            "steps": json.loads(row["steps"]),
            "cost": row["cost"]
        }
        
        diet_plan[day][meal_type] = meal_data
        
        # Accumulate macros
        diet_plan[day]["day_macros"]["calories"] += row["calories"]
        diet_plan[day]["day_macros"]["protein"] += row["protein"]
        diet_plan[day]["day_macros"]["carbs"] += row["carbs"]
        diet_plan[day]["day_macros"]["fat"] += row["fat"]
        diet_plan[day]["cost"] += row["cost"]
        
    # 3. Fetch Workout Plan
    cursor.execute("SELECT * FROM workouts")
    workout_rows = cursor.fetchall()
    workout_plan = {}
    
    for row in workout_rows:
        day = row["day_name"]
        if day not in workout_plan:
            workout_plan[day] = {
                "type": row["split_type"],
                "routines": []
            }
            
        if row["exercise_name"]: # not a rest day placeholder
            workout_plan[day]["routines"].append({
                "id": row["id"],
                "name": row["exercise_name"],
                "reps": row["reps"],
                "rest": row["rest"],
                "tip": row["tip"],
                "is_completed": bool(row["is_completed"])
            })
            
    # 4. Fetch Grocery List
    cursor.execute("SELECT * FROM grocery_list")
    grocery_rows = cursor.fetchall()
    grocery_list = {}
    
    for row in grocery_rows:
        cat = row["category"]
        if cat not in grocery_list:
            grocery_list[cat] = []
            
        grocery_list[cat].append({
            "id": row["id"],
            "display": row["display_name"],
            "cost": row["cost"],
            "is_checked": bool(row["is_checked"])
        })
        
    conn.close()
    
    return {
        "profile": profile,
        "macros": macros,
        "diet_plan": diet_plan,
        "workout_plan": workout_plan,
        "grocery_list": grocery_list,
        "weekly_cost": weekly_cost
    }

def toggle_workout_item(item_id, is_completed, db_path=DB_FILE):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("UPDATE workouts SET is_completed = ? WHERE id = ?", (1 if is_completed else 0, item_id))
    conn.commit()
    conn.close()

def toggle_grocery_item(item_id, is_checked, db_path=DB_FILE):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("UPDATE grocery_list SET is_checked = ? WHERE id = ?", (1 if is_checked else 0, item_id))
    conn.commit()
    conn.close()

# Hydration log helper functions
def log_water(amount, db_path=DB_FILE):
    today_str = date.today().isoformat()
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    
    # Check if entry for today exists
    cursor.execute("SELECT amount FROM water_log WHERE log_date = ?", (today_str,))
    row = cursor.fetchone()
    
    if row:
        new_amount = max(0, row["amount"] + amount)
        cursor.execute("UPDATE water_log SET amount = ? WHERE log_date = ?", (new_amount, today_str))
    else:
        new_amount = max(0, amount)
        cursor.execute("INSERT INTO water_log (log_date, amount) VALUES (?, ?)", (today_str, new_amount))
        
    conn.commit()
    conn.close()
    return new_amount

def get_water_logged(db_path=DB_FILE):
    today_str = date.today().isoformat()
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("SELECT amount FROM water_log WHERE log_date = ?", (today_str,))
    row = cursor.fetchone()
    conn.close()
    return row["amount"] if row else 0

def clear_all_data(db_path=DB_FILE):
    conn = get_db_connection(db_path)
    cursor = conn.cursor()
    cursor.execute("DROP TABLE IF EXISTS user_profile")
    cursor.execute("DROP TABLE IF EXISTS meals")
    cursor.execute("DROP TABLE IF EXISTS workouts")
    cursor.execute("DROP TABLE IF EXISTS grocery_list")
    cursor.execute("DROP TABLE IF EXISTS water_log")
    conn.commit()
    conn.close()
    init_db(db_path)
