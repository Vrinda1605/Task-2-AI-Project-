from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Predefined questions and answers
faq_data = {
    "how are you": "I'm doing great! How about you?",
    "what are you doing": "I'm chatting with you right now!",
    "what is your name": "I'm your friendly FAQ Chatbot!"
}

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/get", methods=["POST"])
def chatbot_response():
    user_text = request.json.get("message", "").lower().strip()
    response = faq_data.get(user_text, "Sorry, I don’t understand that question.")
    return jsonify({"answer": response})

if __name__ == "__main__":
    app.run(debug=True)
