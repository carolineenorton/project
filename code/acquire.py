from pathlib import Path

import pandas as pd
import yfinance as yf


def get_stock_data(ticker: str, start: str, end: str) -> pd.DataFrame:
    """Download historical stock market data from Yahoo Finance."""

    ticker = ticker.strip().upper()

    stock = yf.Ticker(ticker)
    data = stock.history(start=start, end=end, auto_adjust=False)

    if data.empty:
        raise ValueError(f"No data found for {ticker}")

    data = data.reset_index()
    data["Ticker"] = ticker

    return data


def save_stock_data(data: pd.DataFrame, filename: str) -> None:
    """Save stock data to a CSV file in the cache folder."""

    Path("cache").mkdir(exist_ok=True)
    data.to_csv(f"cache/{filename}.csv", index=False)


if __name__ == "__main__":
    stock_df = get_stock_data("AAPL", "2024-01-01", "2025-01-01")
    benchmark_df = get_stock_data("SPY", "2024-01-01", "2025-01-01")

    save_stock_data(stock_df, "stock_data")
    save_stock_data(benchmark_df, "benchmark_data")

    print(stock_df.head())
    print(benchmark_df.head())
    print("Stock data saved successfully!")
    