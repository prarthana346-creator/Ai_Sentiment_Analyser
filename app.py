from flask import Flask, render_template, request
from sentiment import analyze_sentiment
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)


# ==============================
# MongoDB Connection
# ==============================

try:
    client = MongoClient(
        "mongodb://127.0.0.1:27017/",
        serverSelectionTimeoutMS=5000
    )

    db = client["SentimentDB"]
    reviews_collection = db["reviews"]

    # Test connection
    client.server_info()

    print("MongoDB Connected Successfully!")

except Exception as e:

    print("MongoDB connection failed:", e)

    reviews_collection = None


# ==============================
# Home Page
# ==============================

@app.route("/")
def home():

    return render_template(
        "index.html"
    )


# ==============================
# Analyze Sentiment
# ==============================

@app.route("/analyze", methods=["POST"])
def analyze():

    text = request.form.get("text", "").strip()

    if not text:

        return render_template(
            "index.html",
            error="Please enter some text."
        )

    try:

        # Send text to AI model
        result = analyze_sentiment(text)

        sentiment = result["sentiment"]
        confidence = result["confidence"]

        # Save result to MongoDB
        if reviews_collection is not None:

            reviews_collection.insert_one({
                "text": text,
                "sentiment": sentiment,
                "confidence": confidence,
                "created_at": datetime.now()
            })

        return render_template(
            "index.html",
            result=result,
            text=text
        )

    except Exception as e:

        print("Analysis Error:", e)

        return render_template(
            "index.html",
            error="Something went wrong while analyzing the text."
        )


# ==============================
# Dashboard
# ==============================

@app.route("/dashboard")
def dashboard():

    total_reviews = 0
    positive = 0
    negative = 0
    neutral = 0
    reviews = []

    if reviews_collection is not None:

        total_reviews = reviews_collection.count_documents({})

        positive = reviews_collection.count_documents({
            "sentiment": "POSITIVE"
        })

        negative = reviews_collection.count_documents({
            "sentiment": "NEGATIVE"
        })

        neutral = reviews_collection.count_documents({
            "sentiment": "NEUTRAL"
        })

        reviews = list(
            reviews_collection
            .find()
            .sort("created_at", -1)
            .limit(20)
        )

        # Remove MongoDB ObjectId because
        # the template doesn't need it
        for review in reviews:
            review.pop("_id", None)

            if "created_at" in review:
                review["created_at"] = review[
                    "created_at"
                ].strftime("%Y-%m-%d %H:%M")

    return render_template(
        "dashboard.html",
        total_reviews=total_reviews,
        positive=positive,
        negative=negative,
        neutral=neutral,
        reviews=reviews
    )


# ==============================
# Run Flask
# ==============================

if __name__ == "__main__":

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )