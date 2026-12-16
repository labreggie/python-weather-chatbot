from gemini_api import ask_gemini, classify_intent
from weather import get_weather

print("-" * 50)
print("Welcome to Rejoice's weather chatbot!!")
print("Feel free to input whatever you like.")
print("Entering 'bye', 'quit' or 'exit' will end the program.")
print("-" * 50)
print("")

print("--- START THE CONVERSATION ---")
print("")



while True:
    userInput = input("You: ")
    print("")

    if "quit" in userInput.lower() or "exit" in userInput.lower() or "bye" in userInput.lower():
        print("")
        print("-" * 50)
        print("THANK YOU FOR USING THE CHATBOT!!!!")
        print("Be back soon.")
        print("-" * 50)
        print("")
        exit()

    else:
        intent = classify_intent(userInput)
        if intent["intent"].lower() == "weather":
            weather_output = get_weather(intent["location"])
            if weather_output == None:
                print("Chatbot: The location entered is not recognised.")
                print("")

            else:
                print(f"Chatbot: {weather_output}")
                print("")
        
        elif intent["intent"].lower() == "unknown":
            print("Chatbot: Sorry, I didn't understand that. Try asking about the weather, a calculation or a general question")
            print("")

        
        else:
            response = ask_gemini(userInput)
            print(f"Chatbot: {response}")
            print("")



