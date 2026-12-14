import pandas as pd
import yfinance as yf


def get_stock_data(ticker: str, start: str, end: str) -> pd.DataFrame:
    """Download historical stock market data from Yahoo Finance."""

    stock = yf.Ticker(ticker)
    data = stock.history(start=start, end=end, auto_adjust=False)

    data = data.reset_index()

    return data


if __name__ == "__main__":
    df = get_stock_data("AAPL", "2024-01-01", "2025-01-01")
    print(df.head())
    print(df.shape)