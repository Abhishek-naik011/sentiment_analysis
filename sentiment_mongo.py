from transformers import pipeline
import pymongo

# Connect MongoDB
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["sentimentDB"]
collection = db["reviews"]

# Sentiment model
sentiment_pipeline = pipeline("sentiment-analysis")

texts = [
    "The movie was fantastic!",
    "I did not enjoy the food.",
    "It was an average experience."
]

for text in texts:
    result = sentiment_pipeline(text)[0]
    data = {
        "text": text,
        "label": result['label'],
        "score": float(result['score'])
    }
    collection.insert_one(data)
    print("Saved:", data)
