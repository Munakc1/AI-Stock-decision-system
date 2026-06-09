import sys
sys.path.insert(0, "src")

from data_loader import download_stock_data

# Run
df = download_stock_data(ticker="AAPL", period="5y")