from google import genai
from google.genai import types
import datetime

# Client Setup
client = genai.Client(api_key="AIzaSyCHlmKrpR1pC6TY8cPudEAMq1PJNR5jj5Y")

def get_assistant_response(user_input):
    # System Instruction to act like a Personal Assistant
    current_time = datetime.datetime.now().strftime("%I:%M %p")
    
    sys_config = types.GenerateContentConfig(
        system_instruction=f"You are a Virtual Assistant like Alexa. Current time is {current_time}. "
                           "You help users with scheduling, reminders, and queries. Keep it helpful and conversational."
    )
    
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=user_input,
        config=sys_config
    )
    return response.text

print("--- AI Virtual Assistant (Hex Softwares) ---")
print("I can help you with schedules, info, and more.")

while True:
    user_query = input("You (or Voice): ")
    if user_query.lower() in ['exit', 'quit']: break
    
    try:
        # Action Logic: Agar user reminder ka kahe
        if "remind" in user_query.lower():
            print("Assistant: [Action] I've noted down your reminder.")
        
        bot_res = get_assistant_response(user_query)
        print(f"Assistant: {bot_res}\n")
    except Exception as e:
        print(f"Update: {e}")