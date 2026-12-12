from transformers import AutoTokenizer

# Load the pretrained DistilBERT tokenizer
tokenizer = AutoTokenizer.from_pretrained(
    "distilbert-base-uncased"
)

# Sentences to analyze
sentences = [
    "This is uncool.",
    "There is manuscript evidence that Austen continued to work.",
    "Molecular evolution emerged as a scientific field."
]

# Analyze each sentence
for sentence in sentences:

    # Count words
    words = sentence.split()

    # Tokenize the sentence
    tokens = tokenizer.tokenize(sentence)

    # Convert tokens into numerical IDs
    token_ids = tokenizer.encode(sentence)

    # Display results
    print("\nSentence:", sentence)
    print(f"{len(words)} words -> {len(tokens)} tokens")
    print("Tokens:", tokens)
    print("IDs:", token_ids)

# Display tokenizer vocabulary size
print("\nVocabulary size:", tokenizer.vocab_size)
