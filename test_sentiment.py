from sentiment import analyze_sentiment


text = input("Enter a review: ")

result = analyze_sentiment(text)

print("\nSentiment:", result["sentiment"])
print("Confidence:", result["confidence"], "%")