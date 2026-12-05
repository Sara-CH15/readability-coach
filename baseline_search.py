import sys

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from load_corpus import documents, ds


# Step 1: Create the TF-IDF vectorizer
vectorizer = TfidfVectorizer(stop_words="english")

# Step 2: Transform documents into TF-IDF vectors
tfidf_matrix = vectorizer.fit_transform(documents)


# Step 3: Get the user's query
if len(sys.argv) < 2:
    print('Usage: python baseline_search.py "your query"')
    sys.exit(1)

query = " ".join(sys.argv[1:])

print(f"\nQuery: {query}\n")


# Step 4: Vectorize the query
query_vector = vectorizer.transform([query])


# Step 5: Calculate cosine similarity
similarities = cosine_similarity(
    query_vector,
    tfidf_matrix
).flatten()


# Step 6: Find the five best matches
top_indices = similarities.argsort()[::-1][:5]


# Step 7: Display the results
for rank, index in enumerate(top_indices, start=1):

    score = similarities[index]

    original = ds[int(index)]["source"]
    simplified = ds[int(index)]["target"]

    print(f"{rank}. Similarity score: {score:.3f}")

    print(f"Original: {original}")

    print(f"Simplified: {simplified}")

    print("-" * 60)
