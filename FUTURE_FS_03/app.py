from flask import Flask, render_template, jsonify
import random

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/api/nike")
def nike_data():
    themes = [
        {"name": "Stealth Black", "bg": "#000000", "text": "#ffffff"},
        {"name": "Minimal White", "bg": "#ffffff", "text": "#000000"},
        {"name": "Urban Dark", "bg": "#1a1a1a", "text": "#e5e5e5"}
    ]

    products = [
        "Air Max 270",
        "Air Force 1",
        "React Infinity Run"
    ]

    theme = random.choice(themes)
    featured_product = random.choice(products)

    return jsonify({
        "brand": "NIKE",
        "theme": theme["name"],
        "bg": theme["bg"],
        "text": theme["text"],
        "featured": featured_product,
        "purpose": "AI-inspired personalization for modern branding"
    })

if __name__ == "__main__":
    app.run(debug=True)
