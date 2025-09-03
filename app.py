from flask import Flask, render_template, request, jsonify, session
import openai

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Put your OpenAI API key here
openai.api_key = "YOUR_API_KEY_HERE"

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message")

    if "conversation" not in session:
        session["conversation"] = []

    session["conversation"].append({"role": "user", "content": user_message})

    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=session["conversation"]
    )
    reply = response["choices"][0]["message"]["content"]

    session["conversation"].append({"role": "assistant", "content": reply})

    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)
