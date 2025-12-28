from flask import Flask, request, jsonify

app = Flask(__name__)

slang_dict = {
    "kay challay": "What is going on?",
    "jhakaas": "Awesome",
    "bindass": "Carefree or cool",
    "scene aahe": "There is a problem or situation",
    "aata baghu": "Let’s see"
}

@app.route("/translate", methods=["POST"])
def translate():
    data = request.json
    text = data.get("text", "").lower()

    meaning = slang_dict.get(text, "Slang not found in local dictionary")

    return jsonify({
        "slang": text,
        "meaning": meaning
    })

if __name__ == "__main__":
    app.run(debug=True)
