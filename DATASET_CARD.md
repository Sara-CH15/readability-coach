# Dataset Card: WikiLarge Cleaned

## Description

WikiLarge Cleaned is an English dataset containing pairs of original and simplified sentences.

The texts come from English Wikipedia and Simple English Wikipedia and cover different subjects, including science, history, literature, and geography.

The dataset is designed for text simplification research. The documentation does not specify a precise time period covering all the source texts.

## Source & Licensing

The dataset is available on Hugging Face:

https://huggingface.co/datasets/eilamc14/wikilarge-clean

It is derived from the original WikiLarge dataset, which contains sentence pairs extracted from English Wikipedia and Simple English Wikipedia.

The dataset is distributed under the **Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0)** license.

This license allows reuse and adaptation under certain conditions, including proper attribution and sharing adaptations under the same license.

I use this dataset for my educational NLP project, The Readability Coach, while respecting the license conditions.

## Structure

The dataset contains two main columns:

- **source:** The original English sentence.
- **target:** The corresponding simplified English sentence.

Each example contains a pair of sentences.

For my project, I use the `source` column as my main collection of documents.

The `target` column contains simplified versions that can be used for future readability and text simplification experiments.

The dataset also provides training, validation, and test splits.

## Size & Statistics

For my project, I selected the first 20,000 examples from the training split.

I calculated the following statistics using my Python script `load_corpus.py`:

- **Number of documents:** 20,000
- **Total number of tokens:** 529,816
- **Average document length:** 26.49 tokens
- **TF-IDF features:** 42,317

The token count was calculated using whitespace splitting.

Each document corresponds to one original English sentence.

## Collection & Processing

The original WikiLarge dataset was created using sentence pairs from English Wikipedia and Simple English Wikipedia.

The cleaned version applies filtering and deduplication methods to improve data quality.

According to the dataset documentation, these methods include length filtering, compression-ratio filtering, lexical similarity filtering, and duplicate removal.

For my project, I loaded the first 20,000 examples from the training split using the Hugging Face Datasets library.

I extracted the original sentences and calculated basic corpus statistics.

In Week 1, I created a TF-IDF search baseline using scikit-learn and cosine similarity.

In Week 2, I applied a zero-shot classification model to a sample of 20 sentences.

I used `valhalla/distilbart-mnli-12-1` to classify these sentences into five categories: science, history, literature, technology, and geography.

The classification results were saved in `results/enriched_corpus.csv`.

## Limitations & Biases

The dataset has several limitations.

First, the texts come from Wikipedia, so they may not represent all types of English, such as informal conversations or everyday spoken language.

Second, some original and simplified sentences are not correctly aligned.

For example, I found a sentence describing the population of Geneva whose simplified version discussed a newspaper instead.

Third, some sentences contain formatting or encoding problems, which may affect text processing.

Finally, my project currently uses only the first 20,000 examples from the training split, so this sample may not represent the complete dataset.

The dataset should not be considered a perfectly reliable collection of simplified sentences without additional quality checks.
