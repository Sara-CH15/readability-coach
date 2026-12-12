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

For more information about the dataset, see the [Dataset Card](DATASET_CARD.md).

## Setup

This project uses Python, scikit-learn, pandas,
and Hugging Face Datasets.

## Week 1 Progress

During the first week, I created my Git repository and set up a Python virtual environment with the required libraries.

I selected the WikiLarge Cleaned dataset because it contains original English sentences and their simplified versions, which are useful for my readability project.

I successfully loaded 20,000 documents and built a TF-IDF search baseline using scikit-learn and cosine similarity.

I also installed Ollama and tested the Qwen 2.5 (1.5B) language model, both in the terminal and through a Python script.

One issue I noticed was that some simplified sentences in the dataset did not correctly match their original versions, which could affect the quality of my project.

## Week 2 Progress

During the second week, I explored pretrained Transformer models and learned how subword tokenization works using the DistilBERT tokenizer.

I tested a sentiment analysis pipeline on English sentences from my WikiLarge Cleaned corpus and noticed that it sometimes classified neutral sentences as positive.

I then used the DistilBART MNLI model for zero-shot classification to categorize 20 sentences into science, history, literature, technology, and geography.

Some classifications were incorrect, such as a sentence about lung diseases being classified as history, which showed me the importance of choosing appropriate candidate labels.

Finally, I documented my dataset, analyzed the model's limitations, and saved the enriched results in a CSV file.
