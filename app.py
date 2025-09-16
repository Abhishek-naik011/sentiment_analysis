from flask import Flask, render_template, request
from transformers import pipeline
import pymongo

app = Flask(__name__)

# MongoDB setup
client = pymongo.MongoClient("mongodb://localhost:27017/")
db = client["sentimentDB"]
collection = db["reviews"]

# Load model
sentiment_pipeline = pipeline("sentiment-analysis")

@app.route("/", methods=["GET", "POST"])
def index():
    sentiment = None
    if request.method == "POST":
        user_text = request.form["text"]
        result = sentiment_pipeline(user_text)[0]
        sentiment = {"text": user_text, "label": result['label'], "score": round(result['score'], 2)}
        collection.insert_one(sentiment)
    return render_template("index.html", sentiment=sentiment)

if __name__ == "__main__":
    app.run(debug=True)
