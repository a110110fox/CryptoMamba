import yfinance as yf
from datetime import datetime

def download_data():
    """
    Downloads the latest BTC-USD data from Yahoo Finance and saves it to a CSV file.
    """
    ticker = "BTC-USD"
    end_date = datetime.now().strftime('%Y-%m-%d')
    data = yf.download(ticker, start="2014-01-01", end=end_date)

    if data.empty:
        print(f"No data found for ticker {ticker}. Please check the ticker symbol and date range.")
        return

    # Ensure the columns are in the correct order and format
    data.reset_index(inplace=True)
    data = data[['Date', 'Open', 'High', 'Low', 'Close', 'Volume']]
    data['Date'] = data['Date'].dt.strftime('%Y-%m-%d')

    # Save to CSV
    output_path = "data/one_day_pred.csv"
    data.to_csv(output_path, index=False)
    print(f"Data downloaded successfully and saved to {output_path}")

if __name__ == "__main__":
    download_data()
