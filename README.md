# Analyzing Emotions In YouTube Comments Using Deep Learning
This project performs sentiment analysis on YouTube comments using deep learning models. It classifies comments into positive, negative, or neutral sentiments.

## Overview

The system:

Collects YouTube comments from a dataset.

Preprocesses text to clean and prepare it for analysis.

Extracts sentiment features using deep learning models:

- RNN
- LSTM
- GRU-
- Bi-LSTM

Evaluates the models using accuracy, precision, recall, and F1-score.

Selects the best-performing model to classify real-time YouTube comments using the YouTube API.
## Dataset

Source: Kaggle

Total comments: 18,410

Labels: Positive, Negative, Neutral
## Preprocessing Steps

Cleaning (remove links, symbols, special characters)

Stemming

Word Segmentation

Stop Word Removal

Tokenization

Normalization (e.g., lowercase conversion)

## Model Training

Models used: RNN, LSTM, GRU, Bi-LSTM

Each model is trained and evaluated on the dataset.

Performance metrics: Accuracy, Precision, Recall, F1-score

## Sentiment Classification

Input: YouTube video code

The system fetches comments using the YouTube API

Preprocesses and classifies comments using the best-performing model

