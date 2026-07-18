# PRODIGY_DS_04

**Task 04** – Analyze and visualize sentiment patterns in social media data to understand public opinion and attitudes towards specific topics or brands.

## Dataset

**Twitter Entity Sentiment Analysis** (Kaggle) — contains Twitter data with entity-level sentiment labels, including:

### Columns
- `ID` — Unique identifier for each tweet (numeric)
- `Entity` — The brand or topic the tweet is about (categorical: Google, Microsoft, Apple, etc.)
- `Sentiment` — Sentiment label for the tweet (categorical: Positive, Negative, Neutral, Irrelevant)
- `Text` — The content of the tweet (text)

## Steps Performed

1. **Data Import** — Loaded dataset from GitHub repository
2. **Data Inspection** — Checked shape, columns, missing values
3. **Data Cleaning** — Removed duplicates and null values
4. **Data Analysis** — Explored sentiment distribution and top entities
5. **Visualization** — Created 4 charts to analyze sentiment patterns

## Visualizations

![Visualizations](visualizations.png)

1. **Sentiment Distribution (Pie Chart)** — Overall breakdown of Positive, Negative, Neutral, and Irrelevant sentiments
2. **Sentiment by Top 10 Entities (Stacked Bar)** — How sentiment varies across the most discussed brands
3. **Sentiment Count by Entity (Count Plot)** — Detailed count of each sentiment type per entity
4. **Sentiment % by Entity (Horizontal Bar)** — Proportional sentiment comparison across entities

## Key Findings

- Dataset contains thousands of tweets across multiple brands and topics
- Most common sentiment varies across entities
- Some brands receive more negative sentiment than others
- Neutral and Irrelevant sentiments make up a significant portion of the data

## How to Run

```bash
pip install pandas matplotlib seaborn
python PRODIGY_DS_04.py
```

## Tech Stack

- Python 3
- pandas
- matplotlib
- seaborn
