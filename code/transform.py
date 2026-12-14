import pandas as pd


def clean_stock_data(df: pd.DataFrame) -> pd.DataFrame:
    """Clean and standardize historical stock data."""

    df = df.copy()

    df.columns = df.columns.str.lower().str.replace(" ", "_")

    df["date"] = pd.to_datetime(df["date"].astype(str).str[:10])

    df = df.drop_duplicates(subset=["date", "ticker"])

    df = df.dropna(subset=["date", "adj_close", "volume"])

    df = df.sort_values("date").reset_index(drop=True)

    return df

def merge_stock_data(
    stock_df: pd.DataFrame, benchmark_df: pd.DataFrame
) -> pd.DataFrame:
    """Merge stock and benchmark data by trading date."""

    benchmark_df = benchmark_df[["date", "adj_close"]].copy()

    benchmark_df = benchmark_df.rename(
        columns={"adj_close": "benchmark_adj_close"}
    )

    merged_df = pd.merge(
        stock_df,
        benchmark_df,
        on="date",
        how="inner",
        validate="one_to_one"
    )

    return merged_df

def calculate_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate daily and cumulative returns for stock and benchmark."""

    df = df.copy()

    df["daily_return"] = df["adj_close"].pct_change(fill_method=None)

    df["benchmark_daily_return"] = df["benchmark_adj_close"].pct_change(
        fill_method=None
    )

    df["cumulative_return"] = (
        df["adj_close"] / df["adj_close"].iloc[0]
    ) - 1

    df["benchmark_cumulative_return"] = (
        df["benchmark_adj_close"] / df["benchmark_adj_close"].iloc[0]
    ) - 1

    df["excess_return"] = (
        df["cumulative_return"] - df["benchmark_cumulative_return"]
    )

    return df

def calculate_investment(
    df: pd.DataFrame, initial_investment: float
) -> pd.DataFrame:
    """Calculate investment growth for the stock and benchmark."""

    df = df.copy()

    if initial_investment <= 0:
        raise ValueError("Initial investment must be positive")

    df["investment_value"] = initial_investment * (
        1 + df["cumulative_return"]
    )

    df["benchmark_value"] = initial_investment * (
        1 + df["benchmark_cumulative_return"]
    )

    return df

def calculate_volatility(df: pd.DataFrame) -> float:
    """Calculate annualized stock volatility using daily returns."""

    volatility = df["daily_return"].std() * (252 ** 0.5)

    return volatility

def calculate_monthly_returns(df: pd.DataFrame) -> pd.DataFrame:
    """Calculate monthly returns for the stock and benchmark."""

    df = df.copy()

    df["month"] = df["date"].dt.to_period("M")

    monthly_df = df.groupby("month")[
        ["daily_return", "benchmark_daily_return"]
    ].agg(lambda x: (1 + x).prod() - 1)

    monthly_df = monthly_df.reset_index()

    monthly_df = monthly_df.rename(
        columns={
            "daily_return": "monthly_return",
            "benchmark_daily_return": "benchmark_monthly_return",
        }
    )

    monthly_df["month"] = monthly_df["month"].astype(str)

    return monthly_df

if __name__ == "__main__":
    stock_df = pd.read_csv("cache/stock_data.csv")
    benchmark_df = pd.read_csv("cache/benchmark_data.csv")

    stock_df = clean_stock_data(stock_df)
    benchmark_df = clean_stock_data(benchmark_df)

    merged_df = merge_stock_data(stock_df, benchmark_df)

    returns_df = calculate_returns(merged_df)

    investment_df = calculate_investment(returns_df, 1000)

    volatility = calculate_volatility(investment_df)

    print(investment_df.tail())
    print(investment_df.shape)

    print("Final Investment Value:")
    print(investment_df["investment_value"].iloc[-1])

    print("Final Benchmark Value:")
    print(investment_df["benchmark_value"].iloc[-1])

    print("Annualized Volatility:")
    print(f"{volatility:.2%}")

    monthly_df = calculate_monthly_returns(investment_df)

    print("Monthly Returns:")
    print(monthly_df)
    print(monthly_df.shape)
