# src/main.py
import os
import sys

# Add project root to Python path
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(PROJECT_ROOT)

from src.data_loader import load_data
from src.sentiment_analysis import analyze_sentiment
from src.visualizations import (
    plot_tweet_count_per_stock,
    plot_polarity_distribution
)
# from src.model_training import train_and_evaluate_model   # Uncomment when price data is added


def main():
    """Main pipeline to load data, analyze sentiment, generate plots, and run models."""

    print("Pipeline started...")

    # Dynamic paths based on project root
    data_path = os.path.join(PROJECT_ROOT, "data", "stock_tweets.csv")
    images_dir = os.path.join(PROJECT_ROOT, "reports", "images")

    # Create reports directory if missing
    os.makedirs(images_dir, exist_ok=True)

    # Load dataset
    try:
        df = load_data(data_path)
    except FileNotFoundError as e:
        print(f"Error: {e}")
        return

    # Sentiment analysis
    df = analyze_sentiment(df)

    # Visualizations
    plot_tweet_count_per_stock(df, os.path.join(images_dir, "tweet_count_per_stock.png"))
    plot_polarity_distribution(df, os.path.join(images_dir, "polarity_distribution.png"))

    # Model training (optional)
    # train_and_evaluate_model(df)

    print("Pipeline finished successfully!")


if __name__ == "__main__":
    main()
