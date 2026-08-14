from flask import Flask, render_template, request
from sentiment import analyze_sentiment
from pymongo import MongoClient
from datetime import datetime

app = Flask(__name__)


# ==========================================
# MONGODB
# ==========================================

try:
    client = MongoClient(
        "mongodb://127.0.0.1:27017/",
        serverSelectionTimeoutMS=5000
    )

    db = client["SentimentDB"]
    reviews_collection = db["reviews"]

    client.server_info()

    print("MongoDB Connected Successfully!")

except Exception as e:
    print("MongoDB connection failed:", e)
    reviews_collection = None


# ==========================================
# DASHBOARD = FIRST PAGE
# ==========================================

@app.route("/")
def home():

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


# ==========================================
# ANALYZE PAGE
# ==========================================

@app.route("/analyze")
def analyze_page():

    return render_template("index.html")


# ==========================================
# PROCESS SENTIMENT
# ==========================================

@app.route("/predict", methods=["POST"])
def predict():

    text = request.form.get("text", "").strip()

    if not text:

        return render_template(
            "index.html",
            error="Please enter a statement."
        )

    try:

        result = analyze_sentiment(text)

        sentiment = result["sentiment"]
        confidence = result["confidence"]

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
            error="Unable to analyze the statement."
        )


# ==========================================
# RUN FLASK
# ==========================================

if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )