import math

# ==========================================
# CULTURAL & DIETARY RECIPE DATABASE
# ==========================================
RECIPES = {
    "indian": {
        "breakfast": [
            {
                "name": "Masala Oats with Egg Whites",
                "diet": ["non_veg", "eggetarian"],
                "calories": 320, "protein": 24, "carbs": 35, "fat": 8,
                "ingredients": ["Oats (50g) - ₹15", "Egg Whites (4 large) - ₹24", "Onion & Tomato (50g) - ₹5", "Spices & Oil (1 tsp) - ₹3"],
                "steps": [
                    "Cook oats in water with turmeric, chili powder, and salt.",
                    "In a separate pan, scramble egg whites with onions, tomatoes, and green chilies.",
                    "Mix the scrambled egg whites into the masala oats and serve warm."
                ],
                "cost": 47
            },
            {
                "name": "Paneer Bhurji with Whole Wheat Roti",
                "diet": ["veg", "non_veg"],
                "calories": 420, "protein": 22, "carbs": 45, "fat": 16,
                "ingredients": ["Paneer (100g) - ₹45", "Whole Wheat Roti (2) - ₹6", "Onion, Tomato, Chilies - ₹5", "Oil (1 tsp) - ₹3"],
                "steps": [
                    "Crumble fresh paneer.",
                    "Sauté chopped onions, tomatoes, and green chilies in 1 tsp oil.",
                    "Add turmeric, scrambled paneer, and salt. Cook for 5 mins.",
                    "Serve with freshly toasted whole wheat rotis."
                ],
                "cost": 59
            },
            {
                "name": "Sprouted Moong Salad",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 290, "protein": 15, "carbs": 48, "fat": 3,
                "ingredients": ["Sprouted Moong (1 cup) - ₹12", "Cucumber & Tomato - ₹5", "Lemon juice & Salt - ₹2"],
                "steps": [
                    "Wash sprouts thoroughly.",
                    "Toss with diced cucumbers, tomatoes (no onions/roots for Jain), lemon juice, and black salt."
                ],
                "cost": 19
            },
            {
                "name": "Tofu Scramble with Toast",
                "diet": ["vegan", "veg", "non_veg"],
                "calories": 350, "protein": 20, "carbs": 38, "fat": 12,
                "ingredients": ["Soya Tofu (150g) - ₹30", "Brown Bread (2 slices) - ₹8", "Veggies - ₹8", "Oil & Spices - ₹4"],
                "steps": [
                    "Mash tofu. Sauté onions and bell peppers in oil.",
                    "Add turmeric, salt, black pepper, and crumbled tofu. Stir-fry for 5 minutes.",
                    "Serve with toasted brown bread slices."
                ],
                "cost": 50
            }
        ],
        "lunch": [
            {
                "name": "Lentil Tadka (Dal) with Jeera Rice & Roasted Papad",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 480, "protein": 18, "carbs": 78, "fat": 10,
                "ingredients": ["Yellow Moong Dal (75g raw) - ₹12", "Basmati Rice (75g raw) - ₹10", "Ghee/Oil (2 tsp) - ₹6", "Tomato & Cumin - ₹4"],
                "steps": [
                    "Pressure cook dal with turmeric and salt.",
                    "Prepare tempering (tadka) using ghee/oil, cumin seeds, hing (asafoetida), and tomatoes.",
                    "Serve cooked jeera rice with hot dal."
                ],
                "cost": 32
            },
            {
                "name": "Chicken Curry (Low Fat) with Brown Rice",
                "diet": ["non_veg"],
                "calories": 540, "protein": 38, "carbs": 58, "fat": 14,
                "ingredients": ["Chicken Breast (150g) - ₹40", "Brown Rice (75g raw) - ₹12", "Onion, Tomato, Ginger-Garlic - ₹10", "Spices & Oil - ₹6"],
                "steps": [
                    "Sauté onions and ginger-garlic paste with minimal oil.",
                    "Add tomato puree, chili, coriander, turmeric, and chicken breast cubes.",
                    "Cook until tender. Serve with cooked brown rice."
                ],
                "cost": 68
            },
            {
                "name": "Soya Chunks Pulao with Cucumber Raita",
                "diet": ["veg", "non_veg"],
                "calories": 510, "protein": 28, "carbs": 72, "fat": 11,
                "ingredients": ["Soya Chunks (50g) - ₹10", "Basmati Rice (75g raw) - ₹10", "Curd (100g) - ₹12", "Veggies & Spices - ₹9"],
                "steps": [
                    "Soak soya chunks in hot water, squeeze dry.",
                    "Sauté onions, spices, and soya chunks, then pressure cook with rice.",
                    "Serve with cold cucumber raita."
                ],
                "cost": 41
            }
        ],
        "dinner": [
            {
                "name": "Egg Bhurji (3 eggs) with Chapati",
                "diet": ["non_veg", "eggetarian"],
                "calories": 440, "protein": 24, "carbs": 38, "fat": 18,
                "ingredients": ["Whole Eggs (3) - ₹18", "Wheat flour (for 2 Roti) - ₹6", "Onion, Tomato, Chili - ₹5", "Oil - ₹3"],
                "steps": [
                    "Scramble 3 whole eggs with chopped onions, tomatoes, and green chilies.",
                    "Serve hot with whole wheat rotis."
                ],
                "cost": 32
            },
            {
                "name": "Black Dal (Urad) with Roti",
                "diet": ["veg", "non_veg"],
                "calories": 460, "protein": 20, "carbs": 62, "fat": 12,
                "ingredients": ["Black Urad & Rajma (75g raw) - ₹12", "Wheat flour (for 2 Roti) - ₹6", "Ginger-Garlic & Tomato - ₹9", "Oil - ₹3"],
                "steps": [
                    "Boil black urad dal and kidney beans.",
                    "Sauté tomatoes and spices, simmer with cooked dal.",
                    "Serve warm with rotis."
                ],
                "cost": 30
            },
            {
                "name": "Jain Kadhi with Khichdi",
                "diet": ["veg", "non_veg", "jain"],
                "calories": 410, "protein": 14, "carbs": 68, "fat": 9,
                "ingredients": ["Sour Curd (100g) - ₹12", "Besan (30g) - ₹5", "Moong Dal & Rice (75g) - ₹10", "Ghee & Spices - ₹6"],
                "steps": [
                    "Simmer whisked curd, besan, water, and turmeric.",
                    "Temper with ghee, cumin seeds, mustard seeds, curry leaves, and hing (no garlic/onion).",
                    "Serve with soft moong dal khichdi."
                ],
                "cost": 33
            }
        ],
        "snack": [
            {
                "name": "Roasted Masala Makhana",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 150, "protein": 3, "carbs": 28, "fat": 3,
                "ingredients": ["Makhana (30g) - ₹20", "Ghee (1 tsp) - ₹3", "Turmeric & Salt - ₹1"],
                "steps": [
                    "Dry roast makhana on low heat until crunchy.",
                    "Add ghee, salt, and turmeric, and toss well."
                ],
                "cost": 24
            },
            {
                "name": "Sattu Drink",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 210, "protein": 11, "carbs": 32, "fat": 4,
                "ingredients": ["Chana Sattu (40g) - ₹8", "Lemon & Mint - ₹3", "Water & Cumin - ₹2"],
                "steps": [
                    "Mix sattu powder in 300ml cold water.",
                    "Stir in lemon juice, black salt, and cumin powder."
                ],
                "cost": 13
            }
        ]
    },
    "western": {
        "breakfast": [
            {
                "name": "Peanut Butter & Banana Oatmeal",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 380, "protein": 12, "carbs": 58, "fat": 12,
                "ingredients": ["Oats (50g) - ₹10", "Peanut Butter (1 tbsp) - ₹8", "Banana (1) - ₹5", "Milk/Water - ₹4"],
                "steps": [
                    "Boil oats in milk or water.",
                    "Stir in peanut butter and top with banana slices."
                ],
                "cost": 27
            },
            {
                "name": "Scrambled Eggs with Toast",
                "diet": ["non_veg", "eggetarian"],
                "calories": 360, "protein": 19, "carbs": 26, "fat": 20,
                "ingredients": ["Whole Eggs (3) - ₹18", "Whole Wheat Bread (2 slices) - ₹8", "Butter (1 tsp) - ₹2"],
                "steps": [
                    "Beat eggs with salt and pepper.",
                    "Cook in a warm pan with butter, stirring gently.",
                    "Serve with toasted bread."
                ],
                "cost": 28
            }
        ],
        "lunch": [
            {
                "name": "Grilled Chicken Salad",
                "diet": ["non_veg"],
                "calories": 420, "protein": 35, "carbs": 12, "fat": 26,
                "ingredients": ["Chicken Breast (150g) - ₹40", "Mixed Greens - ₹15", "Olive Oil & Vinegar - ₹8"],
                "steps": [
                    "Season and grill chicken breast.",
                    "Toss greens with olive oil dressing. Slice chicken on top."
                ],
                "cost": 63
            },
            {
                "name": "Chickpea & Quinoa Salad",
                "diet": ["veg", "non_veg", "vegan"],
                "calories": 460, "protein": 16, "carbs": 68, "fat": 14,
                "ingredients": ["Chickpeas (1 cup) - ₹8", "Quinoa (60g raw) - ₹20", "Cucumber & Olive oil - ₹16"],
                "steps": [
                    "Cook quinoa. Let cool.",
                    "Mix chickpeas, quinoa, and chopped cucumbers. Toss in olive oil and lemon."
                ],
                "cost": 44
            }
        ],
        "dinner": [
            {
                "name": "Baked Fish with Mashed Potatoes",
                "diet": ["non_veg"],
                "calories": 490, "protein": 32, "carbs": 48, "fat": 16,
                "ingredients": ["Fish Fillet (150g) - ₹55", "Potato (150g) - ₹6", "Butter & Herbs - ₹11"],
                "steps": [
                    "Bake fish fillet with herbs and lemon.",
                    "Boil and mash potatoes with a touch of butter."
                ],
                "cost": 72
            },
            {
                "name": "Lentil Shepherd's Pie",
                "diet": ["veg", "non_veg", "vegan"],
                "calories": 440, "protein": 18, "carbs": 64, "fat": 12,
                "ingredients": ["Brown Lentils (75g raw) - ₹10", "Potato topping (150g) - ₹6", "Veggies & Olive oil - ₹14"],
                "steps": [
                    "Cook lentils with mixed veggies.",
                    "Transfer to baking dish, layer mashed potatoes on top, and bake."
                ],
                "cost": 30
            }
        ],
        "snack": [
            {
                "name": "Apple with Peanut Butter",
                "diet": ["veg", "non_veg", "vegan", "jain"],
                "calories": 220, "protein": 5, "carbs": 25, "fat": 12,
                "ingredients": ["Apple (1) - ₹15", "Peanut Butter (1.5 tbsp) - ₹12"],
                "steps": [
                    "Slice apple and serve with peanut butter."
                ],
                "cost": 27
            }
        ]
    }
}

# ==========================================
# WORKOUT DATABASE
# ==========================================
WORKOUT_EXERCISES = {
    "bodyweight": {
        "push": [
            {"name": "Standard Push-ups", "reps": "3 sets x 12-15 reps", "rest": "60s", "tip": "Brace core, elbows at 45 degrees."},
            {"name": "Chair Dips", "reps": "3 sets x 12 reps", "rest": "60s", "tip": "Use a stable seat, keep back close to edge."}
        ],
        "pull": [
            {"name": "Doorframe Pull-ins", "reps": "3 sets x 15 reps", "rest": "60s", "tip": "Hold frame firmly, squeeze lats."},
            {"name": "Supermans", "reps": "3 sets x 15 reps", "rest": "45s", "tip": "Lift chest/legs, contract glutes."}
        ],
        "legs": [
            {"name": "Bodyweight Squats", "reps": "4 sets x 20 reps", "rest": "60s", "tip": "Drive weight through heels."},
            {"name": "Reverse Lunges", "reps": "3 sets x 12 reps/leg", "rest": "60s", "tip": "Drop back knee close to floor."}
        ],
        "core": [
            {"name": "Plank", "reps": "3 sets x 60s hold", "rest": "45s", "tip": "Maintain flat back, contract abs."},
            {"name": "Bicycle Crunches", "reps": "3 sets x 20 reps", "rest": "45s", "tip": "Touch opposite elbow to knee."}
        ]
    },
    "bands": {
        "push": [
            {"name": "Banded Chest Press", "reps": "3 sets x 15 reps", "rest": "60s", "tip": "Anchor behind back, press forward."},
            {"name": "Banded Lateral Raises", "reps": "3 sets x 15 reps", "rest": "45s", "tip": "Raise arms wide, control return."}
        ],
        "pull": [
            {"name": "Banded Bent-Over Rows", "reps": "4 sets x 12 reps", "rest": "60s", "tip": "Pull band towards hips."},
            {"name": "Banded Bicep Curls", "reps": "3 sets x 15 reps", "rest": "45s", "tip": "Stand on band, curl upwards."}
        ],
        "legs": [
            {"name": "Banded Squats", "reps": "4 sets x 15 reps", "rest": "60s", "tip": "Place band above knees, push outwards."},
            {"name": "Banded Glute Kickbacks", "reps": "3 sets x 15 reps/leg", "rest": "45s", "tip": "Kick back slowly, squeeze glutes."}
        ],
        "core": [
            {"name": "Banded Woodchoppers", "reps": "3 sets x 12 reps/side", "rest": "45s", "tip": "Anchor band, twist diagonally."}
        ]
    },
    "home_gym": {
        "push": [
            {"name": "Dumbbell Floor Press", "reps": "4 sets x 10-12 reps", "rest": "90s", "tip": "Lie flat, press dumbbells upwards."},
            {"name": "Dumbbell Shoulder Press", "reps": "3 sets x 10 reps", "rest": "90s", "tip": "Press dumbbells overhead from shoulders."}
        ],
        "pull": [
            {"name": "Dumbbell Rows", "reps": "4 sets x 10-12 reps", "rest": "90s", "tip": "Keep back flat, pull dumbbell to hip."},
            {"name": "Dumbbell Romanian Deadlift", "reps": "3 sets x 12 reps", "rest": "90s", "tip": "Hinge at hips, keep weight close to legs."}
        ],
        "legs": [
            {"name": "Dumbbell Goblet Squats", "reps": "4 sets x 12 reps", "rest": "90s", "tip": "Hold one dumbbell at chest, squat low."},
            {"name": "Dumbbell Walking Lunges", "reps": "3 sets x 10 steps/leg", "rest": "60s", "tip": "Control torso upright."}
        ],
        "core": [
            {"name": "Dumbbell Russian Twists", "reps": "3 sets x 20 reps", "rest": "45s", "tip": "Twist torso holding dumbbell."}
        ]
    },
    "full_gym": {
        "push": [
            {"name": "Barbell Bench Press", "reps": "4 sets x 8 reps", "rest": "120s", "tip": "Touch bar to chest, press firmly."},
            {"name": "Overhead Press", "reps": "3 sets x 8 reps", "rest": "90s", "tip": "Press bar straight up, brace core."}
        ],
        "pull": [
            {"name": "Lat Pulldowns", "reps": "4 sets x 10 reps", "rest": "90s", "tip": "Pull bar to upper chest."},
            {"name": "Seated Cable Rows", "reps": "3 sets x 10 reps", "rest": "90s", "tip": "Squeeze lats at peak contraction."}
        ],
        "legs": [
            {"name": "Barbell Squats", "reps": "4 sets x 8 reps", "rest": "120s", "tip": "Keep weight centered over midfoot."},
            {"name": "Lying Leg Curls", "reps": "3 sets x 12 reps", "rest": "60s", "tip": "Squeeze hamstrings at top."}
        ],
        "core": [
            {"name": "Hanging Knee Raises", "reps": "3 sets x 12-15 reps", "rest": "60s", "tip": "Avoid swinging body."}
        ]
    }
}

# ==========================================
# HELPER FORMULAS & COMPILER
# ==========================================

def calculate_macros(weight, height, age, gender, activity, goal):
    try:
        w = float(weight)
        h = float(height)
        a = float(age)
    except ValueError:
        w, h, a = 70.0, 170.0, 20.0

    if gender.lower() == "female":
        bmr = 447.593 + (9.247 * w) + (3.098 * h) - (4.330 * a)
    else:
        bmr = 88.362 + (13.397 * w) + (4.799 * h) - (5.677 * a)

    activity_map = {
        "sedentary": 1.2,
        "light": 1.375,
        "moderate": 1.55,
        "active": 1.725
    }
    multiplier = activity_map.get(activity.lower(), 1.2)
    tdee = bmr * multiplier

    g = goal.lower()
    if "lose" in g or "fat" in g:
        target_calories = tdee - 500
        carb_p, prot_p, fat_p = 0.40, 0.30, 0.30
    elif "gain" in g or "bulk" in g:
        target_calories = tdee + 300
        carb_p, prot_p, fat_p = 0.50, 0.25, 0.25
    else:
        target_calories = tdee
        carb_p, prot_p, fat_p = 0.45, 0.25, 0.30

    target_calories = max(int(target_calories), 1200)
    
    carbs = int((target_calories * carb_p) / 4)
    protein = int((target_calories * prot_p) / 4)
    fat = int((target_calories * fat_p) / 9)

    return {
        "bmr": round(bmr),
        "tdee": round(tdee),
        "calories": target_calories,
        "protein": protein,
        "carbs": carbs,
        "fat": fat
    }

def get_diet_plan(diet_type, cuisine_preference, budget, target_macros):
    cuisine = cuisine_preference.lower()
    if cuisine not in RECIPES:
        cuisine = "indian"

    menu = RECIPES[cuisine]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    plan = {}

    def filter_meals(meal_list):
        matches = []
        for meal in meal_list:
            fit = False
            for d in meal["diet"]:
                if d == diet_type.lower():
                    fit = True
                    break
                if diet_type.lower() == "veg" and d in ["vegan", "jain"]:
                    fit = True
                if diet_type.lower() == "jain" and d == "jain":
                    fit = True
                if diet_type.lower() == "non_veg":
                    fit = True
                if diet_type.lower() == "eggetarian" and d in ["veg", "vegan", "eggetarian"]:
                    fit = True
            if fit:
                matches.append(meal)
        return matches if matches else meal_list

    bfast_list = filter_meals(menu.get("breakfast", []))
    lunch_list = filter_meals(menu.get("lunch", []))
    dinner_list = filter_meals(menu.get("dinner", []))
    snack_list = filter_meals(menu.get("snack", []))

    total_budget_est = 0

    for idx, day in enumerate(days):
        b = bfast_list[idx % len(bfast_list)]
        l = lunch_list[idx % len(lunch_list)]
        d = dinner_list[idx % len(dinner_list)]
        s = snack_list[idx % len(snack_list)]

        day_cals = b["calories"] + l["calories"] + d["calories"] + s["calories"]
        day_prot = b["protein"] + l["protein"] + d["protein"] + s["protein"]
        day_carbs = b["carbs"] + l["carbs"] + d["carbs"] + s["carbs"]
        day_fat = b["fat"] + l["fat"] + d["fat"] + s["fat"]

        day_cost = b.get("cost", 30) + l.get("cost", 40) + d.get("cost", 30) + s.get("cost", 15)
        total_budget_est += day_cost

        plan[day] = {
            "breakfast": b,
            "lunch": l,
            "dinner": d,
            "snack": s,
            "day_macros": {
                "calories": day_cals,
                "protein": day_prot,
                "carbs": day_carbs,
                "fat": day_fat
            },
            "cost": day_cost
        }

    return plan, total_budget_est

def get_workout_plan(equipment, days_per_week, goal):
    eq = equipment.lower()
    if eq not in WORKOUT_EXERCISES:
        eq = "bodyweight"

    exercises = WORKOUT_EXERCISES[eq]
    days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    plan = {}

    days_count = int(days_per_week)
    if days_count <= 3:
        splits = {
            "Monday": {"type": "Full Body Training", "routines": [exercises["push"][0], exercises["pull"][0], exercises["legs"][0], exercises["core"][0]]},
            "Tuesday": {"type": "Rest Day", "routines": []},
            "Wednesday": {"type": "Full Body Conditioning", "routines": [exercises["push"][1], exercises["pull"][1], exercises["legs"][1], exercises["core"][0]]},
            "Thursday": {"type": "Rest Day", "routines": []},
            "Friday": {"type": "Full Body Strength", "routines": [exercises["push"][0], exercises["pull"][1], exercises["legs"][0], exercises["core"][0]]},
            "Saturday": {"type": "Rest Day", "routines": []},
            "Sunday": {"type": "Rest Day", "routines": []}
        }
    elif days_count == 4:
        splits = {
            "Monday": {"type": "Upper Body Split", "routines": [exercises["push"][0], exercises["pull"][0], exercises["push"][1], exercises["pull"][1]]},
            "Tuesday": {"type": "Lower Body & Core", "routines": [exercises["legs"][0], exercises["legs"][1], exercises["core"][0]]},
            "Wednesday": {"type": "Rest Day", "routines": []},
            "Thursday": {"type": "Upper Body Power", "routines": [exercises["push"][1], exercises["pull"][1], exercises["push"][0]]},
            "Friday": {"type": "Lower Body Power", "routines": [exercises["legs"][1], exercises["legs"][0], exercises["core"][0]]},
            "Saturday": {"type": "Rest Day", "routines": []},
            "Sunday": {"type": "Rest Day", "routines": []}
        }
    else:
        splits = {
            "Monday": {"type": "Push split (Chest, Shoulders)", "routines": exercises["push"]},
            "Tuesday": {"type": "Pull split (Back, Biceps)", "routines": exercises["pull"]},
            "Wednesday": {"type": "Legs split (Quads, Hamstrings)", "routines": exercises["legs"]},
            "Thursday": {"type": "Push Conditioning", "routines": [exercises["push"][0], exercises["core"][0]]},
            "Friday": {"type": "Pull Conditioning", "routines": [exercises["pull"][0], exercises["core"][0]]},
            "Saturday": {"type": "Legs & Core Volume", "routines": [exercises["legs"][0], exercises["legs"][1]]},
            "Sunday": {"type": "Rest Day", "routines": []}
        }

    for d in days:
        plan[d] = splits.get(d, {"type": "Rest Day", "routines": []})

    return plan

def generate_grocery_list(diet_plan):
    grocery_map = {}
    for day, day_plan in diet_plan.items():
        for meal_key in ["breakfast", "lunch", "dinner", "snack"]:
            meal = day_plan[meal_key]
            ingredients = meal.get("ingredients", [])
            for ing_str in ingredients:
                parts = ing_str.split(" - ₹")
                if len(parts) == 2:
                    item = parts[0].strip()
                    try:
                        price = int(parts[1].strip())
                    except ValueError:
                        price = 0
                else:
                    item = ing_str
                    price = 0
                
                if item in grocery_map:
                    grocery_map[item]["occurrences"] += 1
                    grocery_map[item]["total_cost"] += price
                else:
                    grocery_map[item] = {
                        "name": item,
                        "occurrences": 1,
                        "total_cost": price
                    }

    categorized = {
        "Proteins (Tofu, Eggs, Paneer, Meat)": [],
        "Carbs & Grains (Oats, Rice, Bread, Flour, Pasta)": [],
        "Produce & Dairy (Tomatoes, Spinach, Curd, Cucumbers, Fruits)": [],
        "Spices & Oils (Ghee, Peanut Butter, Cooking Oil, Salt)": []
    }

    for item, info in grocery_map.items():
        name_lower = item.lower()
        if any(x in name_lower for x in ["paneer", "tofu", "egg", "chicken", "fish", "breast", "meat"]):
            cat = "Proteins (Tofu, Eggs, Paneer, Meat)"
        elif any(x in name_lower for x in ["oat", "rice", "bread", "roti", "flour", "pasta", "quinoa", "khichdi"]):
            cat = "Carbs & Grains (Oats, Rice, Bread, Flour, Pasta)"
        elif any(x in name_lower for x in ["broccoli", "tomato", "spinach", "cucumber", "carrot", "salad", "yogurt", "curd", "onion", "lemon", "apple", "banana"]):
            cat = "Produce & Dairy (Tomatoes, Spinach, Curd, Cucumbers, Fruits)"
        else:
            cat = "Spices & Oils (Ghee, Peanut Butter, Cooking Oil, Salt)"
        
        qty_str = ""
        if "(" in item and ")" in item:
            start = item.find("(")
            end = item.find(")")
            raw_item = item[:start].strip()
            details = item[start+1:end]
            if "g" in details and "raw" not in details:
                try:
                    grams = int(details.replace("g", "").strip())
                    qty_str = f"{raw_item} ({grams * info['occurrences']}g)"
                except ValueError:
                    qty_str = f"{raw_item} ({details} x {info['occurrences']})"
            else:
                qty_str = f"{raw_item} ({details} x {info['occurrences']})"
        else:
            qty_str = f"{item} x{info['occurrences']}"

        categorized[cat].append({
            "display": qty_str,
            "cost": info["total_cost"]
        })

    return {k: v for k, v in categorized.items() if len(v) > 0}


# ==========================================
# MASTER PLAN GENERATOR ENTRY POINT
# ==========================================

def generate_personalized_plan(profile):
    """
    Local fallback logic planner. Analyzes typed resource strings
    to determine proper equipment type and protein configuration.
    """
    food_resources = profile.get("food_resources", "").lower()
    equipment_resources = profile.get("equipment_resources", "").lower()
    
    # 1. Deduce equipment configuration based on text input
    equipment = "bodyweight"
    if any(x in equipment_resources for x in ["gym", "barbell", "cable", "machine"]):
        equipment = "full_gym"
    elif any(x in equipment_resources for x in ["dumbbell", "db", "bench", "weight"]):
        equipment = "home_gym"
    elif any(x in equipment_resources for x in ["band", "resistance"]):
        equipment = "bands"
        
    # 2. Deduce diet adjustments
    diet_type = profile.get("diet_type", "veg")
    if any(x in food_resources for x in ["chicken", "fish", "meat"]):
        diet_type = "non_veg"
    elif "egg" in food_resources and diet_type == "veg":
        diet_type = "eggetarian"
    elif "jain" in food_resources or "no onion" in food_resources:
        diet_type = "jain"

    # Compute macros
    macros = calculate_macros(
        weight=profile.get("weight", 70),
        height=profile.get("height", 170),
        age=profile.get("age", 20),
        gender=profile.get("gender", "Male"),
        activity=profile.get("activity", "moderate"),
        goal=profile.get("goal", "Maintain weight")
    )

    # Compile diet
    diet_plan, weekly_cost = get_diet_plan(
        diet_type=diet_type,
        cuisine_preference=profile.get("cuisine", "indian"),
        budget=profile.get("budget", "budget"),
        target_macros=macros
    )

    # Compile workouts
    workout_plan = get_workout_plan(
        equipment=equipment,
        days_per_week=profile.get("days_per_week", 4),
        goal=profile.get("goal", "Maintain weight")
    )

    # Compile groceries
    grocery_list = generate_grocery_list(diet_plan)

    return {
        "profile": profile,
        "macros": macros,
        "diet_plan": diet_plan,
        "workout_plan": workout_plan,
        "grocery_list": grocery_list,
        "weekly_cost": weekly_cost
    }
