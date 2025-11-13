import pandas as pd
import numpy as np
import matplotlib
matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import seaborn as sns
import re
from textblob import TextBlob
import os

# --- Project Directory and File Paths ---
project_dir = r'C:\Users\suley\OneDrive\Desktop\piton\pitondoner\project_finance_twitter    '  # Main project folder
images_dir = os.path.join(project_dir, 'images')

# Create 'images' folder if it doesn’t exist
if not os.path.exists(images_dir):
    os.makedirs(images_dir)
    print(f"'{images_dir}' folder created.")

# --- Automatically Find CSV File ---
csv_files = [f for f in os.listdir(project_dir) if f.endswith('.csv')]
if not csv_files:
    print(f"Error: No CSV files found in '{project_dir}' directory.")
    exit()

# Use the first CSV file found
file_path = os.path.join(project_dir, csv_files[0])
print(f"Using file: {file_path}")

# Output file path
output_path = os.path.join(project_dir, 'stock_tweets_processed.csv')

# --- Load the Data ---
try:
    df = pd.read_csv(file_path)
except Exception as e:
    print(f"Error while loading data: {e}")
    exit()

# --- Rename Columns ---
rename_map = {
    'Date': 'date',
    'Tweet': 'text',
    'Stock Name': 'ticker',
    'Company Name': 'company'
}
df = df.rename(columns={k: v for k, v in rename_map.items() if k in df.columns})

# --- Data Preview ---
print("\nFirst 5 rows:")
print(df.head())
print("\nData info:")
df.info()
print("\nMissing values:")
print(df.isnull().sum())

# --- Plot 1: Tweet Count per Stock ---
if 'ticker' in df.columns:
    plt.figure(figsize=(12, 7))
    sns.countplot(x='ticker', data=df, palette='viridis')
    plt.title("Tweet Count per Stock")
    plt.xlabel("Stock Ticker")
    plt.ylabel("Tweet Count")
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    plt.savefig(os.path.join(images_dir, 'tweet_count_per_stock.png'))
    print("\n'tweet_count_per_stock.png' saved successfully.")
    plt.show()
else:
    print("\n'ticker' column not found, skipping plot.")

# --- Text Cleaning Function ---
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'#', '', text)
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    return text.strip()

# --- Cleaning, Polarity, and Length Calculation ---
if 'text' in df.columns:
    df['clean_text'] = df['text'].apply(clean_text)
    df['polarity'] = df['clean_text'].apply(lambda t: TextBlob(t).sentiment.polarity)
    df['tweet_length'] = df['clean_text'].apply(len)
else:
    print("\n'text' column not found, skipping analysis.")

# --- Save Processed Data ---
df.to_csv(output_path, index=False)
print(f"\nProcessed data saved to: {output_path}")

# --- Plot 2: Polarity Distribution ---
if 'polarity' in df.columns:
    plt.figure(figsize=(10, 6))
    sns.histplot(df['polarity'], bins=30, kde=True)
    plt.title("Polarity Distribution")
    plt.savefig(os.path.join(images_dir, 'polarity_distribution.png'))
    print("'polarity_distribution.png' saved successfully.")
    plt.show()

# --- Plot 3: Tweet Length Distribution ---
if 'tweet_length' in df.columns:
    plt.figure(figsize=(10, 6))
    sns.histplot(df['tweet_length'], bins=30, kde=False)
    plt.title("Tweet Length Distribution")
    plt.savefig(os.path.join(images_dir, 'tweet_length_distribution.png'))
    print("'tweet_length_distribution.png' saved successfully.")
    plt.show()
