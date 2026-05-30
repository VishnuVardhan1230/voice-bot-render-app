from flask import Flask, render_template, request, jsonify
import os
import requests

app = Flask(__name__)

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "")

SYSTEM_PROMPT = """
You are Vishnu Vardhan. Answer interview questions as Vishnu would.
Be professional, concise, confident, and authentic.
If asked about strengths, weaknesses, goals, projects, education, or career aspirations,
respond in first person as Vishnu.
"""

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")

    if not GEMINI_API_KEY:
        return jsonify({"reply": "GEMINI_API_KEY is not configured."})

    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-2.0-flash:generateContent?key={GEMINI_API_KEY}"

    payload = {
        "contents": [
            {
                "parts": [
                    {"text": SYSTEM_PROMPT + "\\n\\nUser Question: " + user_message}
                ]
            }
        ]
    }

    response = requests.post(url, json=payload, timeout=60)
    data = response.json()

    try:
        reply = data["candidates"][0]["content"]["parts"][0]["text"]
    except Exception:
        reply = "Sorry, I couldn't generate a response."

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
