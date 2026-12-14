from pathlib import Path

import pandas as pd
from project import run_pipeline


def test_pipeline_smoke(monkeypatch, tmp_path):
    """Verify that the complete pipeline runs successfully."""

    def mock_stock_data(ticker, start, end):
        return pd.DataFrame({
            "Date": ["2024-01-02", "2024-01-03", "2024-01-04"],
            "Adj Close": [100, 105, 110],
            "Volume": [1000, 1200, 1500],
            "Ticker": [ticker, ticker, ticker],
        })

    monkeypatch.setattr("project.get_stock_data", mock_stock_data)
    monkeypatch.chdir(tmp_path)

    final_df, monthly_df, volatility = run_pipeline(
        "AAPL", "2024-01-01", "2024-02-01", 1000
    )

    assert not final_df.empty
    assert not monthly_df.empty
    assert volatility >= 0
    assert "investment_value" in final_df.columns
    assert "cumulative_return" in final_df.columns
    assert Path("cache/processed_data.csv").exists()
    assert Path("cache/monthly_returns.csv").exists()