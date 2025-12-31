import yfinance as yf
from datetime import datetime, timedelta

# Define the ticker symbol for Bitcoin
ticker_symbol = "BTC-USD"

# Get today's date
today = datetime.today()

# Set the start date to a reasonable time in the past for training data
start_date = "2018-01-01"

# Set the end date to today
end_date = today.strftime('%Y-%m-%d')

# Download the historical data
data = yf.download(ticker_symbol, start=start_date, end=end_date)

# Save the data to a CSV file
data.to_csv("data/one_day_pred.csv")

print(f"Data downloaded successfully to data/one_day_pred.csv")
