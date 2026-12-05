# The Readability Coach

A Natural Language Processing project designed to help
users find English texts adapted to their reading level.

## Corpus

- Source: WikiLarge Cleaned
- URL: https://huggingface.co/datasets/eilamc14/wikilarge-clean
- Corpus size: 20,000 sentence pairs
- Why I chose it: This corpus contains original and
  simplified English sentences, making it useful for
  studying text readability.

## Setup

This project uses Python, scikit-learn, pandas,
and Hugging Face Datasets.

## Week 1 Progress

During the first week, I created my Git repository and set up a Python virtual environment with the required libraries.

I selected the WikiLarge Cleaned dataset because it contains original English sentences and their simplified versions, which are useful for my readability project.

I successfully loaded 20,000 documents and built a TF-IDF search baseline using scikit-learn and cosine similarity.

I also installed Ollama and tested the Qwen 2.5 (1.5B) language model, both in the terminal and through a Python script.

One issue I noticed was that some simplified sentences in the dataset did not correctly match their original versions, which could affect the quality of my project.
