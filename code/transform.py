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


if __name__ == "__main__":
    stock_df = pd.read_csv("cache/stock_data.csv")
    benchmark_df = pd.read_csv("cache/benchmark_data.csv")

    stock_df = clean_stock_data(stock_df)
    benchmark_df = clean_stock_data(benchmark_df)

    merged_df = merge_stock_data(stock_df, benchmark_df)

    print(merged_df.head())
    print(merged_df.columns)
    print(merged_df.shape)
    print(merged_df.isna().sum())
