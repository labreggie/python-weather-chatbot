
# Python Weather Chatbot

## About the Project

This is a chatbot I developed using Python, Google's Gemini API and the OpenWeatherMap API.

I didn't want all my programming progress to be school related so I did a bit of research into small python projects I could make and found this. I thought it was a nice way to show the broader side of python rather than a basic local python script. It seemed like a nice way to experiment with how different APIs could work together to make a bigger program.

The chatbot takes whatever the user types, uses Gemini to figure out what they're asking for and decides how to respond. If it's a weather related question, it retrieves live weather information from OpenWeatherMap. Otherwise, Gemini handles the response.

Just so the user doesn't get bored when using it, the program can also answer general questions, help with calculations and tell jokes. 

## What Can It Do?

- **Weather Requests:** Ask about the weather in a city and receive its current temperature and weather conditions.
- **General Questions:** Ask the chatbot questions about different topics.
- **Calculations:** Enter a maths question and receive an AI generated answer.
- **Jokes:** Ask for a joke and hope it's funny enough to make you laugh.
- **Intent Recognition:** Uses Gemini to identify what the user is trying to do rather than relying entirely on specific keywords.
- **Conversation Loop:** Keep asking questions until you decide to exit the program.

## Tools and Concepts

- **Python** – The language used to build the chatbot and connect the APIs.
- **Google Gemini API** – Identifies user intent and generates responses to non weather related requests.
- **OpenWeatherMap API** – Retrieves current weather information.
- **JSON** – Used to interpret Gemini's intent classifications and weather API responses.
- **python-dotenv** – Loads API keys from a local `.env` file.

## How Does It Work?

1. The user enters a message into the chatbot.
2. Gemini analyses the message and classifies its intent.
3. If the user is asking about the weather, the chatbot extracts the location and requests its current weather information from OpenWeatherMap.
4. If the intent is classified as GENERAL, JOKE or CALCULATOR, Gemini generates a response.
5. If Gemini can not interpret the intent, it is classified as UNKNOWN and the user receives a message I've written to remind them of the program limitations.
6. The chatbot displays the result and waits for the next message.

This continues until the user types "exit", "bye" or "quit".

The chatbot also includes basic error handling for unrecognised locations and Gemini service failures.

## How to Run It

If you'd like to try it yourself, you'll need Python installed and your own API keys for Google Gemini and OpenWeatherMap. (Sorry everyone, security reasons 😔)

### 1. Get the project files

Clone the repository or download its files into a folder on your computer.

### 2. Install the required packages

Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
```

Depending on your Python installation, you might need to use `python3` instead of `python`.

### 3. Set up your API keys

Create a file called `.env` in the same folder as the Python scripts.

Add the following, replacing the placeholders with your own API keys:

```env
GEMINI_API_KEY=your_gemini_api_key
OPENWEATHER_API_KEY=your_openweathermap_api_key
```

You can obtain these keys from Google AI Studio and OpenWeatherMap.

### 4. Run the chatbot

In your terminal, enter:

```bash
python main.py
```

You can now start asking questions!

To end the program, type `bye`, `quit` or `exit`.

## What I Learned

Working on this project gave me more experience with:

- Making HTTP requests and working with API responses.
- Using JSON to process structured data.
- Organising Python code across multiple files.
- Handling user input and deciding how a program should respond.
- Using environment variables to keep API keys separate from source code.
- Troubleshooting errors when different services don't behave as expected.
- Ensuring that my prompts are specific and detailed to get the response i need back.

It also helped me understand how an AI model can be used for a specific task within a larger program, rather than simply acting as a chatbot on its own.

## Final Thoughts

This is one of my first independent Python projects, so there's definitely room for improvement. I built it while learning and honestly figured things out as I went along. I'm proud of what I've worked on and maybe I'll come back to improve it as my skills develop. For now, it does what I originally set out to build. 🙃

Please if anyone has any feedback, I'd love to hear it 🙏. You can reach me through my Linkedin on my profile readme.

THANK YOU!! More projects to come...
