# Week 2: Pretrained Models on My Corpus

## Step 1: Subword Tokenization

I used the `distilbert-base-uncased` tokenizer to analyze three English sentences, including examples from my WikiLarge Cleaned corpus.

The tokenizer has a vocabulary of 30,522 tokens.

### A. Which words were split into pieces, and why?

The word "uncool" was split into three subword tokens: "un", "##co", and "##ol". This happens because the tokenizer uses smaller parts to represent words that are not available as a single token in its vocabulary. In the two sentences taken from my corpus, the words remained whole, but punctuation was separated.

### B. Why is the number of tokens higher than the number of words?

The number of tokens is higher because the tokenizer separates punctuation from words and can split some words into smaller subword units.

### C. Why is the number of tokens different from the number of IDs?

The number of IDs is higher because `tokenizer.encode()` automatically adds two special tokens: `[CLS]` at the beginning and `[SEP]` at the end.

## Step 2:  Testing a Sentiment Analysis Pipeline

I tested the pretrained model `distilbert-base-uncased-finetuned-sst-2-english` using the Hugging Face Transformers pipeline.

The model classifies English sentences as positive or negative.

I tested four sentences, including three examples from my WikiLarge Cleaned corpus.

The sentence "This module is surprisingly useful" was classified as positive with a score of 0.999, which seems appropriate.

However, the model also classified factual sentences about Jane Austen and Geneva as positive, even though they do not clearly express positive or negative opinions.

This shows that a binary sentiment analysis model may produce misleading predictions when the input text is neutral.

### Understanding truncation=True

The `truncation=True` parameter allows the tokenizer to shorten texts that exceed the model's maximum input length.

It is useful because Transformer models have input length limits, and truncation can prevent errors when processing long texts.

However, truncation can remove important information from the end of a text, which may affect the model's prediction.

For my project, I should use truncation carefully, especially when analyzing long documents.

## Step 3 – Enriching My Corpus with Zero-Shot Classification

I used the `valhalla/distilbart-mnli-12-1` model to classify 20 sentences from my WikiLarge Cleaned corpus into five categories: science, history, literature, technology, and geography.

The model correctly classified some sentences, such as the text about Hawaiian Independence Day as history and the sentence about sea surface temperature as science.

However, it made several mistakes: a sentence about lemon meringue pie was classified as literature instead of food or cooking, and a sentence about lung diseases was classified as history instead of science or medicine.

These errors show that zero-shot classification depends on the candidate labels and that the model may produce incorrect predictions when the available categories do not match the content of a sentence.

## Step 4 – Model Card Analysis

**Model:** `valhalla/distilbart-mnli-12-1`
**Task:** Zero-shot classification

### 1. Who uploaded the model, and what base model was it built from?

The model was uploaded by the Hugging Face user valhalla. It is a distilled version of BART-large-MNLI, designed to be smaller while maintaining good performance.

### 2. What data was it fine-tuned on? Is that data similar to my corpus?

The model was fine-tuned on the MNLI dataset, which contains sentence pairs used for natural language inference.

This dataset is different from WikiLarge Cleaned, which contains original and simplified English sentences.

### 3. What is its license? Could it be used commercially?

The model card does not clearly specify a license.

The original BART-large-MNLI model is distributed under the MIT license, which allows commercial use.

### 4. What limitations are mentioned in the model card?

The model card does not provide a detailed section about limitations or biases.

However, it reports slightly lower accuracy than the original BART-large-MNLI model on the MNLI benchmark.

It also does not document how well the model performs on short Wikipedia sentences like those in my corpus.

During my experiments, I noticed that some sentences were assigned inappropriate categories, especially when the candidate labels did not match their content.
