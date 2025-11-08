from flask import Flask, request, jsonify
import pandas as pd
import random
import google.generativeai as genai
import os
from dotenv import load_dotenv


load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

app = Flask(__name__)


if GEMINI_API_KEY:
    genai.configure(api_key=GEMINI_API_KEY)
else:
    print("⚠️ GEMINI_API_KEY not found in .env file. Using mock data fallback.")



def generate_mock_data(topic):
    print(f"🎯 Generating mock data for topic: {topic}")
    keywords = [
        f"{topic} near me",
        f"best {topic} offers",
        f"{topic} online",
        f"cheap {topic} nearby",
        f"top rated {topic}",
        f"affordable {topic} services",
        f"{topic} reviews",
        f"{topic} in my area",
        f"local {topic} shop",
        f"popular {topic}"
    ]

    data = []
    for kw in keywords:
        prev = random.randint(1, 15)
        curr = prev + random.randint(-3, 6)
        change = curr - prev
        data.append({
            "keyword": kw,
            "previous_rank": max(prev, 1),
            "current_rank": max(curr, 1),
            "change": change
        })
    return pd.DataFrame(data)


def generate_suggestion(keyword, previous_rank, current_rank):
    change = current_rank - previous_rank

    prompt = f"""
    You are an SEO assistant helping small business owners who are not technical.
    Analyze this ranking change and explain what they can do in simple language.

    Keyword: {keyword}
    Previous rank: {previous_rank}
    Current rank: {current_rank}

    Respond with one short, clear suggestion (1 sentence) that’s easy to understand.
    Examples:
    - "Add your keyword naturally to your homepage title."
    - "Write a short blog post answering common questions about your service."
    - "Share customer photos or reviews to make your page more trustworthy."
    - "Update your product description to include your main keyword."
    """

    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(prompt)
        suggestion = response.text.strip()
        return suggestion

    except Exception as e:
        print(f"⚠️ Gemini suggestion error for '{keyword}': {e}")

       
        drop_suggestions = [
            "Your ranking dropped — try adding this keyword to your homepage title.",
            "Ranking went down — update your main page text with this keyword.",
            "You lost some visibility — post new photos or content with this keyword.",
            "Drop noticed — refresh your product or service page and mention this keyword.",
            "Ranking slipped — check that this keyword appears early in your page content."
        ]

        improve_suggestions = [
            "Nice! Your ranking improved — keep your content updated weekly.",
            "Good job! Try sharing your page on social media to grow traffic.",
            "Great progress — make sure your site loads fast and stays mobile-friendly.",
            "Rank improved — reply to customer reviews with this keyword naturally.",
            "Performance up — keep publishing fresh posts with similar keywords."
        ]

        if change > 0:
            return random.choice(drop_suggestions)
        else:
            return random.choice(improve_suggestions)


@app.route('/generate', methods=['POST'])
def generate_keywords():
    topic = request.form.get("business_name")
    if not topic:
        return jsonify({"error": "Missing business name"}), 400

    try:
        df = generate_mock_data(topic)
        return jsonify({"topic": topic, "data": df.to_dict(orient="records")})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@app.route('/suggest', methods=['POST'])
def suggest_keywords():
    """Generate Gemini AI suggestions for provided keyword data."""
    try:
        data = request.get_json()
        df = pd.DataFrame(data)
    except Exception as e:
        return jsonify({"error": f"Invalid JSON format: {e}"}), 400

    if not {'keyword', 'previous_rank', 'current_rank', 'change'}.issubset(df.columns):
        return jsonify({"error": "Missing required columns"}), 400

    results = []
    for _, row in df.iterrows():
        suggestion = generate_suggestion(row["keyword"], row["previous_rank"], row["current_rank"])
        results.append({
            "keyword": row["keyword"],
            "previous_rank": int(row["previous_rank"]),
            "current_rank": int(row["current_rank"]),
            "change": int(row["change"]),
            "suggestion": suggestion
        })

    return jsonify(results)


if __name__ == '__main__':
    print("🚀 Flask SEO Agent Backend running at http://127.0.0.1:5000")
    app.run(debug=True)
