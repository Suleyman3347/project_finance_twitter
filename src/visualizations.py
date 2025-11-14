# src/visualizations.py
import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
import os

def plot_tweet_count_per_stock(df: pd.DataFrame, save_path: str):
    """Plots and saves the tweet count per stock."""
    plt.figure(figsize=(12, 7))
    sns.countplot(x='ticker', data=df, palette='viridis')
    plt.title("Tweet Count per Stock")
    plt.xlabel("Stock Ticker")
    plt.ylabel("Tweet Count")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close() # Grafiği ekranda göstermeden kapatır
    print(f"Tweet count plot saved to {save_path}")

def plot_polarity_distribution(df: pd.DataFrame, save_path: str):
    """Plots and saves the polarity distribution."""
    plt.figure(figsize=(10, 6))
    sns.histplot(df['polarity'], bins=30, kde=True)
    plt.title("Polarity Distribution")
    plt.savefig(save_path)
    plt.close()
    print(f"Polarity distribution plot saved to {save_path}")