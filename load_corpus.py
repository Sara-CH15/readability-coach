from datasets import load_dataset

# Load the dataset
ds = load_dataset("eilamc14/wikilarge-clean", split="train[:20000]")

# Extract the original English sentences
documents = ds["source"]

# Count the number of documents
num_documents = len(documents)

# Count the total number of tokens
num_tokens = sum(len(doc.split()) for doc in documents)

# Calculate the average document length
average_length = num_tokens / num_documents

# Print the corpus statistics
print(f"Loaded {num_documents} documents")

print(f"{num_documents} documents, {num_tokens} tokens, "
      f"{average_length:.2f} tokens/doc on average")
