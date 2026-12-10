from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# चॅटबॉटचे ठराविक प्रश्न आणि उत्तरे (Predefined Patterns)
def get_bot_response(user_msg):
    msg = user_msg.lower().strip()

    if any(word in msg for word in ["hi", "hello", "namaskar", "hey"]):
        return "नमस्कार! मी आकाश तुमचा Cloud AI Assistant आहे. मी तुम्हाला कशी मदत करू शकतो?"
    elif "internship" in msg or "codealpha" in msg:
        return "CodeAlpha Cloud Computing इंटर्नशिपमध्ये तुम्हाला AWS, Azure, Cloud Security आणि Deployment शिकायला मिळते."
    elif "services" in msg or "help" in msg:
        return "आम्ही Cloud Hosting, Web Development, Data Security आणि AI Chatbot सोल्यूशन्स देतो."
    elif "contact" in msg or "email" in msg:
        return "तुम्ही आम्हाला akashsudrik1@gmail.com वर ईमेल करू शकता किंवा +91 7821097957 वर संपर्क साधू शकता."
    elif "bye" in msg or "thank" in msg:
        return "धन्यवाद! तुमचा दिवस शुभ जावो."
    else:
        return "माफ करा, मला हा प्रश्न नीट समजला नाही. कृपया 'services', 'internship' किंवा 'contact' बद्दल विचारा."

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json.get("message", "")
    reply = get_bot_response(user_message)
    return jsonify({"reply": reply})

if __name__ == "__main__":
    app.run(debug=True)