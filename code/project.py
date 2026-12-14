import pandas as pd

from acquire import get_stock_data, save_stock_data
from transform import (
    calculate_investment,
    calculate_monthly_returns,
    calculate_returns,
    calculate_volatility,
    clean_stock_data,
    merge_stock_data,
)


def run_pipeline(
    ticker: str,
    start: str,
    end: str,
    initial_investment: float
) -> tuple[pd.DataFrame, pd.DataFrame, float]:
    """Run the complete stock market data pipeline."""

    # Acquire raw data
    stock_df = get_stock_data(ticker, start, end)
    benchmark_df = get_stock_data("SPY", start, end)

    # Save raw data
    save_stock_data(stock_df, "stock_data")
    save_stock_data(benchmark_df, "benchmark_data")

    # Clean data
    stock_df = clean_stock_data(stock_df)
    benchmark_df = clean_stock_data(benchmark_df)

    # Merge datasets
    merged_df = merge_stock_data(stock_df, benchmark_df)

    if len(merged_df) < 3:
        raise ValueError("Select at least three common trading days.")

    # Calculate financial metrics
    returns_df = calculate_returns(merged_df)
    final_df = calculate_investment(returns_df, initial_investment)
    volatility = calculate_volatility(final_df)

    # Calculate monthly returns
    monthly_df = calculate_monthly_returns(final_df)

    # Save processed data
    save_stock_data(final_df, "processed_data")
    save_stock_data(monthly_df, "monthly_returns")

    return final_df, monthly_df, volatility


if __name__ == "__main__":
    final_df, monthly_df, volatility = run_pipeline(
        "AAPL", "2024-01-01", "2025-01-01", 1000
    )

    print("Pipeline completed successfully!")

    print("Processed Data:")
    print(final_df.head())

    print("Monthly Returns:")
    print(monthly_df)

    print(f"Annualized Volatility: {volatility:.2%}")

    print(f"Total Return: {final_df['cumulative_return'].iloc[-1]:.2%}")

    print(f"Final Investment: ${final_df['investment_value'].iloc[-1]:,.2f}")