import yfinance as yf
from datetime import datetime
import pandas as pd
import os

def get_data():
    """
    Downloads the latest BTC-USD data from Yahoo Finance and saves it to data/one_day_pred.csv.
    """
    try:
        # Get today's date
        today = datetime.today().strftime('%Y-%m-%d')

        # Download the data.
        data = yf.download("BTC-USD", start="2014-09-17", end=today)

        # yfinance can return multi-index columns. We flatten them.
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.droplevel(1)

        # Ensure 'Adj Close' exists, if not, use 'Close'
        if 'Adj Close' not in data.columns:
            data['Adj Close'] = data['Close']

        # Reset index to make 'Date' a column
        data.reset_index(inplace=True)

        # Select and order the columns
        data = data[['Date', 'Open', 'High', 'Low', 'Close', 'Adj Close', 'Volume']]

        # Format the date
        data['Date'] = pd.to_datetime(data['Date']).dt.strftime('%Y-%m-%d')

        # Save the data
        filepath = os.path.join(os.path.dirname(__file__), '..', 'data', 'one_day_pred.csv')
        data.to_csv(filepath, index=False)

        print("Successfully downloaded and formatted the latest BTC-USD data.")

    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    get_data()
