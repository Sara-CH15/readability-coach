from transformers import pipeline
from load_corpus import ds

# Load the pretrained sentiment analysis model
clf = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    device=-1
)

# Example sentences
examples = [
    "This module is surprisingly useful.",
    ds[0]["source"],
    ds[1]["source"],
    ds[2]["source"]
]

# Analyze each sentence
for text in examples:

    result = clf(text, truncation=True)

    print(
        f"{result[0]['label']:>8} "
        f"({result[0]['score']:.3f}) "
        f"{text[:80]}"
    )
