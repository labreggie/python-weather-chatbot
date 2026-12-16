from google import genai
import os
from dotenv import load_dotenv
import json

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

client = genai.Client(api_key=API_KEY)

def ask_gemini(prompt):

    try:
        response = client.models.generate_content(model="gemini-2.5-flash", contents=prompt)
        return response.text
    
    except genai.errors.ServerError:
        print("")
        print("-" * 50)
        print("Server Unavaliable")
        print("Please try again later")
        print("-" * 50)
        print("")
        exit()
    
    except Exception as e:
        print("")
        print("-" * 50)        
        print("The AI Service is currently unavaliable")
        print("Please try again later")
        print("-" * 50)
        print("")
        exit()

def classify_intent(prompt):

    try:
        context = """You are an intent classifier.

        Analyse the user's message.

        Return ONLY valid JSON.

        Don't use Markdown.
        
        Do NOT return any string apart from JSON that will affect the response being converted into a python dictionary.

        For example, do NOT return anything like " ```json``` "

        The JSON must always contain these keys:

        intent
        location

        Possible intents are:

        WEATHER
        GENERAL
        CALCULATOR
        JOKE
        UNKNOWN

        Rules:

        - If the user asks about weather, set intent to WEATHER and extract the location if one exists.
        - If the user asks for a calculation, set intent to CALCULATOR 
        - If the user wants a joke, set intent to JOKE.
        - If the message is a normal conversation or question, set intent to GENERAL.
        - If the message is meaningless, offensive without a request, or cannot be classified, set intent to UNKNOWN.

        If a field is not applicable, set it to null.

        Return ONLY JSON.

        Example 1

        User:
        What's the weather in Paris?

        Output:
        {
        "intent": "WEATHER",
        "location": "Paris"
        }


        Example 2

        User:
        Tell me a joke

        Output:
        {
        "intent": "JOKE",
        "location": null
        }

        User message: """

        full_prompt = context + prompt
        response = client.models.generate_content(model="gemini-2.5-flash", contents=full_prompt)
        return json.loads(response.text)
    
    except genai.errors.ServerError:
        print("")
        print("-" * 50)
        print("Server Unavaliable")
        print("Please try again later")
        print("-" * 50)
        print("")
        exit()
    
    except Exception as e:
        print("")
        print("-" * 50)
        print("The AI Service is currently unavaliable")
        print("Please try again later")
        print("-" * 50)
        print("")
        exit()