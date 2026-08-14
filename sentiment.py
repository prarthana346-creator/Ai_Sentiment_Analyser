from transformers import pipeline

print("Loading sentiment model...")

sentiment_model = pipeline(
    "text-classification",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest"
)

print("Sentiment model loaded successfully!")


def analyze_sentiment(text):

    result = sentiment_model(text)[0]

    label = result["label"].lower()
    confidence = result["score"]

    # Convert model labels to our application labels
    if label == "positive":
        sentiment = "POSITIVE"

    elif label == "negative":
        sentiment = "NEGATIVE"

    elif label == "neutral":
        sentiment = "NEUTRAL"

    else:
        sentiment = label.upper()

    return {
        "sentiment": sentiment,
        "confidence": round(confidence * 100, 2)
    }