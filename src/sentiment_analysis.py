# src/sentiment_analysis.py
import re
from textblob import TextBlob
import pandas as pd

def clean_text(text: str) -> str:
    """
    Clean tweet text by removing URLs, mentions, and non-letter characters.
    """
    text = str(text).lower()
    text = re.sub(r"http\S+", "", text)
    text = re.sub(r"@\w+", "", text)
    text = re.sub(r"#", "", text)
    text = re.sub(r"[^a-zA-Z\s]", "", text)
    return text.strip()

def analyze_sentiment(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds clean_text, polarity, and tweet_length columns to the DataFrame.
    """
    if "text" not in df.columns:
        raise KeyError("'text' column is missing in DataFrame.")

    df["clean_text"] = df["text"].apply(clean_text)
    df["polarity"] = df["clean_text"].apply(lambda t: TextBlob(t).sentiment.polarity)
    df["tweet_length"] = df["clean_text"].apply(len)

    print("Sentiment analysis completed.")
    return df