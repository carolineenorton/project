import pandas as pd
import pytest
from transform import (
    calculate_investment,
    calculate_monthly_returns,
    calculate_returns,
    calculate_volatility,
    clean_stock_data,
    merge_stock_data,
)


def test_clean_stock_data():
    df = pd.DataFrame({
        "Date": ["2024-01-01", "2024-01-01", "2024-01-02"],
        "Adj Close": [100, 100, 110],
        "Volume": [1000, 1000, 1200],
        "Ticker": ["AAPL", "AAPL", "AAPL"],
    })

    result = clean_stock_data(df)

    assert len(result) == 2
    assert "adj_close" in result.columns
    assert "date" in result.columns
    assert result["date"].is_monotonic_increasing


def test_merge_stock_data():
    stock = pd.DataFrame({
        "date": ["2024-01-01", "2024-01-02"],
        "adj_close": [100, 110],
    })

    benchmark = pd.DataFrame({
        "date": ["2024-01-02", "2024-01-03"],
        "adj_close": [200, 220],
    })

    result = merge_stock_data(stock, benchmark)

    assert len(result) == 1
    assert "benchmark_adj_close" in result.columns
    assert result["benchmark_adj_close"].iloc[0] == 200


def test_calculate_returns():
    df = pd.DataFrame({
        "adj_close": [100, 110, 120],
        "benchmark_adj_close": [100, 105, 110],
    })

    result = calculate_returns(df)

    assert result["daily_return"].iloc[1] == pytest.approx(0.10)
    assert result["cumulative_return"].iloc[-1] == pytest.approx(0.20)
    assert result["excess_return"].iloc[-1] == pytest.approx(0.10)


def test_calculate_investment():
    df = pd.DataFrame({
        "cumulative_return": [0, 0.10, 0.20],
        "benchmark_cumulative_return": [0, 0.05, 0.10],
    })

    result = calculate_investment(df, 1000)

    assert result["investment_value"].iloc[-1] == pytest.approx(1200)
    assert result["benchmark_value"].iloc[-1] == pytest.approx(1100)


def test_invalid_investment():
    df = pd.DataFrame({
        "cumulative_return": [0, 0.10],
        "benchmark_cumulative_return": [0, 0.05],
    })

    with pytest.raises(ValueError):
        calculate_investment(df, -100)


def test_calculate_volatility():
    df = pd.DataFrame({
        "daily_return": [0.10, -0.10, 0.0],
    })

    result = calculate_volatility(df)

    assert result == pytest.approx(0.10 * (252 ** 0.5))


def test_calculate_monthly_returns():
    df = pd.DataFrame({
        "date": pd.to_datetime(["2024-01-02", "2024-01-03"]),
        "daily_return": [0.10, -0.10],
        "benchmark_daily_return": [0.05, 0.05],
    })

    result = calculate_monthly_returns(df)

    assert len(result) == 1
    assert result["monthly_return"].iloc[0] == pytest.approx(-0.01)
    assert result["benchmark_monthly_return"].iloc[0] == pytest.approx(0.1025)