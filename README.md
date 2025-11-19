# Twitter Sentiment Analysis for Finance

This project analyzes English-language tweets about specific stock tickers. It uses the `TextBlob` library to determine the sentiment (positive, negative, neutral) of the tweets and visualizes the results.

##  Features

-   **Data Cleaning:** Removes URLs, mentions (@), and unnecessary characters from the tweet text.
-   **Sentiment Analysis:** Calculates a "polarity" score (ranging from -1 to +1) for each tweet.
-   **Visualization:** Presents the analysis results through charts, such as tweet count per stock and the overall polarity distribution.
-   **Modular Code Structure:** The project is organized into modules like `data_loader`, `sentiment_analysis`, and `visualizations` for better readability and maintainability.

##  Project Structure

##  Setup and Usage

1.  **Clone the repository:**
    ```bash
    git clone [YOUR-GITHUB-REPO-LINK]
    ```
2.  **Navigate to the project directory:**
    ```bash
    cd project_finance_twitter
    ```
3.  **Create and activate a virtual environment:**
    ```bash
    python -m venv venv
    # For Windows:
    .\venv\Scripts\Activate.ps1
    ```
4.  **Install the required libraries:**
    ```bash
    pip install -r requirements.txt
    ```
5.  **Run the main script:**
    ```bash
    python src/main.py
    ```
    The output charts will be automatically saved in the `reports/images/` directory.

## 📊 Sample Outputs

**Sentiment Polarity Distribution**

![Polarity Distribution](reports/images/polarity_distribution.png)

**Tweet Count Per Stock**

![Tweet Count](reports/images/tweet_count_per_stock.png)