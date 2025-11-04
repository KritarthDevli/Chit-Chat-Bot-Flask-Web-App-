from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple predefined responses
responses = {
    "hi": "Hello! How can I help you today?",
    "hello": "Hi there! What can I do for you?",
    "how are you": "I'm just a bot, but I'm doing great! How about you?",
    "bye": "Goodbye! Have a nice day!",
    "default": "Sorry, I didn't understand that. Can you rephrase?"
}

def get_bot_response(message):
    message = message.lower().strip()
    for key in responses:
        if key in message:
            return responses[key]
    return responses["default"]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.get_json().get("message", "")
    bot_reply = get_bot_response(user_message)
    return jsonify({"reply": bot_reply})

if __name__ == "__main__":
    app.run(debug=True)
