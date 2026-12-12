import os
import pandas as pd

from transformers import pipeline
from load_corpus import ds


# Categories used to classify the texts
CATEGORIES = [
    "science",
    "history",
    "literature",
    "technology",
    "geography"
]


# Load the pretrained model
classifier = pipeline(
    "zero-shot-classification",
    model="valhalla/distilbart-mnli-12-1",
    device=-1
)


# Function to classify a text
def classify_text(text):

    result = classifier(
        text,
        candidate_labels=CATEGORIES,
        truncation=True
    )

    return {
        "category": result["labels"][0],
        "score": result["scores"][0]
    }


# Select 20 examples from our corpus
sample = ds.select(range(20))

# Store the classification results
results = []

for index, example in enumerate(sample):

    original = example["source"]
    simplified = example["target"]

    prediction = classify_text(original)

    results.append({
        "id": index,
        "original": original,
        "simplified": simplified,
        "category": prediction["category"],
        "score": prediction["score"]
    })

    print(
        f"Document {index + 1}: "
        f"{prediction['category']} "
        f"({prediction['score']:.3f})"
    )


# Create the results directory
os.makedirs("results", exist_ok=True)

# Save the results to a CSV file
df = pd.DataFrame(results)

df.to_csv(
    "results/enriched_corpus.csv",
    index=False
)

print("\nClassification completed!")
print("Results saved in results/enriched_corpus.csv")
