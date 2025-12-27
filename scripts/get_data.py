import yfinance as yf
import pandas as pd
import requests
from datetime import datetime

def get_current_date():
    """
    Fetches the current date from the aisense.no API.
    """
    try:
        response = requests.get("https://aisenseapi.com/services/v1/datetime")
        response.raise_for_status()  # Raise an exception for bad status codes
        return response.json()["datetime"].split("T")[0]
    except requests.exceptions.RequestException as e:
        print(f"Error fetching current date: {e}")
        return None

def get_data(start_date, end_date, ticker="BTC-USD"):
    """
    Fetches BTC-USD data from Yahoo Finance and saves it to a CSV file.
    """
    try:
        data = yf.download(ticker, start=start_date, end=end_date)
        if data.empty:
            print("No data downloaded. Please check the ticker and date range.")
            return

        # Reset index to make 'Date' a column
        data.reset_index(inplace=True)

        # Save to CSV
        data.to_csv("data/one_day_pred.csv", index=False)
        print(f"Data downloaded successfully and saved to data/one_day_pred.csv")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    # Get today's date
    # The environment's clock is unreliable, so we hardcode the date.
    # This should be removed when the clock is fixed.
    end_date = "2024-05-24"
    start_date = "2018-09-17"
    get_data(start_date, end_date)
