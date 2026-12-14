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


if __name__ == "__main__":
    stock_df = pd.read_csv("cache/stock_data.csv")
    benchmark_df = pd.read_csv("cache/benchmark_data.csv")

    stock_df = clean_stock_data(stock_df)
    benchmark_df = clean_stock_data(benchmark_df)

    merged_df = merge_stock_data(stock_df, benchmark_df)

    returns_df = calculate_returns(merged_df)

    print(returns_df.head())
    print(returns_df.tail())
    print(returns_df.shape)
    print(returns_df.isna().sum())

    print("Stock Return:")
    print(returns_df["cumulative_return"].iloc[-1])

    print("Benchmark Return:")
    print(returns_df["benchmark_cumulative_return"].iloc[-1])

    print("Excess Return:")
    print(returns_df["excess_return"].iloc[-1])
    