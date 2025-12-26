import yfinance as yf
import pandas as pd

# Define the ticker symbol for Bitcoin
ticker = "BTC-USD"

# Download the latest data
data = yf.download(ticker, period="max", interval="1d")

# Reorder columns and drop 'Adj Close'
data = data[['Open', 'High', 'Low', 'Close', 'Volume']]

# Save the data to a CSV file
data.to_csv("data/one_day_pred.csv")

print("Successfully downloaded the latest BTC-USD data and saved it to data/one_day_pred.csv")
