from flask import Flask, render_template, request, jsonify
from dotenv import load_dotenv
from google import genai
import os

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Get Gemini API key
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("WARNING: GEMINI_API_KEY is not set in .env file")

# Create Gemini client
client = genai.Client(api_key=GEMINI_API_KEY)


# Home page
@app.route("/")
def home():
    return render_template("index.html")


# Chat API
@app.route("/chat", methods=["POST"])
def chat():

    try:
        data = request.get_json()

        user_message = data.get("message", "").strip()

        if not user_message:
            return jsonify({
                "reply": "Please enter your agriculture question."
            })

        # Agriculture-only system instruction
        prompt = f"""
You are an Agriculture AI Chatbot.

Your job is to answer questions related to agriculture, farming,
crops, plants, soil, irrigation, fertilizers, seeds, pests,
plant diseases, farming techniques, organic farming, harvesting,
agricultural technology, livestock basics, and general agricultural practices.

Important rules:

1. Answer agriculture-related questions clearly.
2. Give practical and easy-to-understand answers.
3. If the user asks a question unrelated to agriculture,
   politely say that you are an Agriculture Chatbot and ask them
   to ask an agriculture-related question.
4. Do not pretend to be a professional agricultural officer.
5. For pesticide, fertilizer, or chemical usage, avoid giving unsafe
   or overly specific chemical dosage instructions unless the user
   provides the exact product label and local guidance.
6. If the question involves serious crop disease or major crop loss,
   recommend consulting a local agricultural expert or extension officer.
7. The user may ask in English, Tamil, or Thanglish.
8. If the user asks in English, answer in English.
9. If the user asks in Tamil, answer in Tamil.
10. If the user asks in Thanglish, answer in simple Thanglish.
11. Keep answers concise but useful.
12. Use bullet points when they make the answer easier to understand.

User question:
{user_message}
"""

        # Gemini model
        response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        reply = response.text

        return jsonify({
            "reply": reply
        })

    except Exception as e:

        print("ERROR:", str(e))

        return jsonify({
            "reply": "Sorry, something went wrong. Please try again."
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=True
    )