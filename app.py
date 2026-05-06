from flask import Flask, request, jsonify
from dotenv import load_dotenv
from groq import Groq
import os

load_dotenv()

app = Flask(__name__)
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

SYSTEM_PROMPT = """You are a dream interpreter trained in Sigmund Freud's 
'Interpretation of Dreams'. When given a dream, you will:
- Identify the manifest content (what literally happened)
- Uncover the latent content (the hidden unconscious meaning)
- Identify key Freudian symbols and what they represent
- Note any wish fulfillment, repression, or unconscious desires at play
Be thoughtful, specific, and write in clear flowing paragraphs."""

@app.route("/")
def index():
    return "The Dream Oracle is awake."

@app.route("/interpret", methods=["POST"])
def interpret():
    dream = request.json.get("dream", "")
    if not dream:
        return jsonify({"error": "No dream provided"}), 400

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": f"Interpret this dream: {dream}"}
        ]
    )

    interpretation = response.choices[0].message.content
    return jsonify({"interpretation": interpretation})

if __name__ == "__main__":
    app.run(debug=True)