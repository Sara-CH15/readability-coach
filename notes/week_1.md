# Week 1 : The Readability Coach

## Project

My project is called **The Readability Coach**.

The goal is to help users find English texts that match their reading level. The application will analyze texts, identify difficult words, and help users find easier versions of texts.

## Dataset

I selected the **WikiLarge Cleaned** dataset from Hugging Face.

For this first experiment, I used 20,000 examples. Each example contains an original English sentence and a simplified version.

My corpus contains:
- **20,000 documents**
- **529,816 tokens**
- **26.49 tokens per document on average**

## TF-IDF Baseline

I created a simple search system using TF-IDF and cosine similarity.

The system transforms documents and user queries into numerical vectors. It then calculates similarity scores and returns the five most relevant documents.

The TF-IDF matrix has 20,000 rows and 42,317 features.

### Test 1 : Good Query

**Query:** "Nobel Prize"

The results were relevant because all five documents were related to the Nobel Prize.

The highest similarity score was 0.648.

This shows that TF-IDF works well when the query contains specific keywords that also appear in the documents.

### Test 2 : Bad Query

**Query:** "easy stories for children"

The results were less relevant.

For example, the first result was:

"They would have six children together."

This sentence contains the word "children", but it is not about easy stories for children.

This shows that TF-IDF mainly relies on word matching and does not fully understand the meaning of a query.

## Observations

The TF-IDF search system works correctly, but it has some limitations.

It performs well with specific keywords, but it sometimes returns irrelevant results when the query expresses a more complex idea.

I also noticed that some simplified sentences in the dataset do not correspond correctly to their original versions.

In the next weeks, I will compare this baseline with semantic search and a system using a large language model.

## Time Capsule : LLM Without Retrieval

### Model

Qwen 2.5 (1.5B), running locally with Ollama.

### Question

In my local selection of the first 20,000 examples from the WikiLarge Cleaned dataset, what is the exact simplified version of the source sentence that begins with "There is manuscript evidence that Austen continued to work on these pieces"?

If you do not know the exact answer, say so.

### Model Response

I'm sorry, but as an AI assistant, I do not have the ability to access specific datasets or perform advanced text analysis tasks. Therefore, I do not have the capability to provide the exact simplified version of the source sentence you mentioned. To answer this question, I would need more detailed information about the specific dataset and the exact text of the sentence, which I do not have.

### Correct Answer from the Dataset

There is some proof that Austen continued to work on these pieces later in life . Her nephew and niece , James Edward and Anna Austen , may have made further additions to her work in around 1814 .

### Observation

The language model could not provide the exact simplified sentence because it did not have access to my local dataset.

However, it did not invent an answer. It explained that it lacked the information needed to answer the question.

This experiment shows an important limitation of using a language model without retrieval.

In Week 5, I will ask the same question using a RAG system connected to my corpus. I will compare the results to see whether retrieval helps the model provide a more accurate answer.
