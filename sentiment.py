from transformers import pipeline

# Load pre-trained model
sentiment_pipeline = pipeline("sentiment-analysis")

# Test
texts = [
    "I love this product! It's amazing.",
    "This is the worst service ever.",
    "It's okay, not too great."
]

for text in texts:
    result = sentiment_pipeline(text)[0]
    print(f"Text: {text}")
    print(f"Label: {result['label']}, Score: {result['score']:.2f}")
    print("-" * 30)
