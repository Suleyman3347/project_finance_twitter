#  Twitter Sentiment Analysis on Stock Tweets

This project analyzes stock-related tweets to determine their sentiment (positive, negative, neutral) using **TextBlob** and visualizes the results.

##  Features
- Clean and explore the tweet dataset
- Perform sentiment analysis with TextBlob
- Visualize:
  - Tweet count per stock
  - Sentiment distribution
  - Word frequency

##  Tools
- Python (pandas, matplotlib, seaborn, textblob)
- Jupyter / VS Code

##  Sample Output
![sentiment_plot](images/polarity_distribution.png)
![sentiment_plot](images/tweet_count_per_stock.png)
![sentiment_plot](images/tweet_length_distribution.png)


##  Run the project
```bash
pip install -r requirements.txt
python sentimenttwitter.py
