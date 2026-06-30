import os
import json
import google.generativeai as genai

class GeminiPlanner:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.environ.get("GEMINI_API_KEY")
        self.client = None
        self.active = False
        
        if self.api_key:
            try:
                genai.configure(api_key=self.api_key)
                self.active = True
            except Exception as e:
                print(f"Error configuring Gemini API: {e}")
                self.active = False

    def generate_full_plan(self, profile):
        """
        Calls Gemini API with the student's metrics and custom resources to generate
        a structured weekly plan in JSON.
        """
        if not self.active:
            raise ValueError("Gemini API key is not configured or active.")

        prompt = f"""
        You are PulseAI, an expert sports nutritionist and personal trainer.
        Generate a fully personalized 7-day Workout and Diet Plan for a student based on the following profile:
        
        - Age: {profile.get('age')} years
        - Weight: {profile.get('weight')} kg
        - Height: {profile.get('height')} cm
        - Gender: {profile.get('gender')}
        - Activity Level: {profile.get('activity')}
        - Goal: {profile.get('goal')}
        - Dietary Constraint: {profile.get('diet_type')}
        - Cuisine Preference: {profile.get('cuisine')}
        - Available Kitchen Resources (use these ingredients primarily): {profile.get('food_resources')}
        - Available Workout Equipment (use these tools only): {profile.get('equipment_resources')}
        - Budget constraint / weekly limit: {profile.get('budget')}

        Calculate appropriate daily calorie and macro (Protein, Carb, Fat) targets.
        Design a 7-day meal plan (Breakfast, Lunch, Dinner, Snack) utilizing their available kitchen foods. Keep recipes budget-friendly.
        Design a 7-day training schedule utilizing only their available equipment.
        Compile a consolidated weekly shopping list.

        You MUST respond in strict, valid JSON format matching this schema:
        {{
            "macros": {{
                "calories": 2100,
                "protein": 130,
                "carbs": 240,
                "fat": 65
            }},
            "diet_plan": {{
                "Monday": {{
                    "breakfast": {{
                        "name": "Meal Name",
                        "calories": 400,
                        "protein": 20,
                        "carbs": 50,
                        "fat": 10,
                        "ingredients": ["Item 1 (Qty) - ₹X", "Item 2 (Qty) - ₹Y"],
                        "steps": ["Step 1", "Step 2"],
                        "cost": 50
                    }},
                    "lunch": {{ ... }},
                    "dinner": {{ ... }},
                    "snack": {{ ... }}
                }},
                "Tuesday": {{ ... }}, ... (all 7 days)
            }},
            "workout_plan": {{
                "Monday": {{
                    "type": "Workout Split Name e.g. Upper Body",
                    "routines": [
                        {{
                            "name": "Exercise Name",
                            "reps": "3 sets x 12 reps",
                            "rest": "60s",
                            "tip": "Keep elbows tucked."
                        }}
                    ]
                }},
                "Tuesday": {{ ... }}, ... (all 7 days)
            }},
            "grocery_list": {{
                "Category Name e.g. Vegetables": [
                    {{
                        "display": "Item Name (Total Qty)",
                        "cost": 120
                    }}
                ]
            }},
            "weekly_cost": 420
        }}

        Do NOT include any markdown formatting like ```json or any explanations. Return only the raw JSON string.
        """

        try:
            # Enforce JSON output mode in Gemini model
            model = genai.GenerativeModel('gemini-2.5-flash')
            response = model.generate_content(
                prompt,
                generation_config={"response_mime_type": "application/json"}
            )
            
            # Parse the JSON safely to verify it is valid
            plan = json.loads(response.text)
            # Inject profile back so it matches the expected expert system format
            plan["profile"] = profile
            return plan
        except Exception as e:
            print(f"Error generating plan via Gemini API: {e}")
            raise e

    def generate_chat_response(self, user_message, conversation_history, profile_summary):
        if not self.active:
            return self._fallback_chat_response(user_message, profile_summary)

        try:
            system_prompt = (
                "You are PulseAI, a minimal, professional AI sports nutritionist and training coach. "
                "You speak directly, offer evidence-based advice, and avoid overly chirpy or bot-like phrasing. "
                "Answer student diet and exercise questions concisely, suggesting cheap food swaps and correct forms. "
                f"Student Profile context:\n{profile_summary}"
            )

            formatted_history = []
            for turn in conversation_history:
                role = "user" if turn["role"] == "user" else "model"
                formatted_history.append({"role": role, "parts": [turn["content"]]})

            model = genai.GenerativeModel(
                model_name='gemini-2.5-flash',
                system_instruction=system_prompt
            )

            chat = model.start_chat(history=formatted_history)
            response = chat.send_message(user_message)
            return response.text
        except Exception as e:
            print(f"Chat generation error: {e}")
            return self._fallback_chat_response(user_message, profile_summary)

    def generate_plan_tweaks(self, modification_request, current_plan_summary):
        if not self.active:
            return self._fallback_tweak_response(modification_request)

        try:
            prompt = (
                "You are PulseAI. Adjust the student's current weekly plan to reflect this request: "
                f"'{modification_request}'\n\n"
                f"Current plan:\n{current_plan_summary}\n\n"
                "Provide a clean, precise markdown response showing only the modified recipes or exercises. "
                "Do not write long introductions. Be direct and structured."
            )
            
            model = genai.GenerativeModel('gemini-2.5-flash')
            response = model.generate_content(prompt)
            return response.text
        except Exception as e:
            print(f"Tweak generation error: {e}")
            return self._fallback_tweak_response(modification_request)

    def _fallback_chat_response(self, message, profile_summary):
        m = message.lower()
        if "hello" in m or "hi" in m:
            return "PulseAI coach active. Enter your Gemini API Key in Settings to enable full dynamic chat intelligence. What can I help you with today?"
        elif "pain" in m or "hurt" in m:
            return "If you experience sharp pain, halt the movement. Substitute exercises to accommodate joint stress (e.g. wall pushups for shoulder strains)."
        else:
            return "Key not set (running offline). Please paste a free Gemini API Key in the settings panel (top right) to chat dynamically with the LLM."

    def _fallback_tweak_response(self, request):
        return (
            "**Note: Running offline.** Please insert a Gemini API Key in settings to dynamically customize plans.\n"
            "- To swap food: substitute protein sources with 100g Paneer, 100g Tofu, or 120g Boiled lentils.\n"
            "- To swap exercise: substitute barbell/dumbbells with bodyweight movements (e.g. standard squats, lunges)."
        )
