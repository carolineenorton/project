# Stock Market Performance Dashboard

## Project Description

The Stock Market Performance Dashboard is an interactive Streamlit
application designed to help individual investors understand how a
stock has performed over a selected period of time. Users can enter a
stock ticker, select a date range, and choose an initial investment
amount. The application collects historical stock data from Yahoo
Finance, cleans and transforms the data, and compares the selected
stock against SPY, an ETF that tracks the S&P 500. Users can explore
historical prices, investment growth, monthly returns, and volatility
through interactive visualizations.

## Features

- Search for a stock using its ticker symbol.
- Select a custom date range and initial investment amount.
- View closing price, total return, annualized volatility, and investment value.
- Compare stock performance against the S&P 500 benchmark.
- Explore interactive charts and monthly returns.
- Download daily and monthly financial data as CSV files.

## Data Sources

Historical stock market data is collected from Yahoo Finance using
the Python yfinance package.

- Yahoo Finance: https://finance.yahoo.com/
- Benchmark: SPDR S&P 500 ETF (SPY)

## How to Install

Clone the repository and open it in VS Code using the course
development container.

Install the required packages by running:

```bash
python -m pip install -r requirements.txt
```

## How to Run

To run the complete data pipeline:

```bash
python code/project.py
```

To launch the interactive Streamlit dashboard:

```bash
python -m streamlit run code/app.py
```

Enter a stock ticker, select a date range and investment amount,
and click Analyze Stock.

## Data Pipeline

1. Acquire historical stock and benchmark data from Yahoo Finance.
2. Save raw datasets as CSV files.
3. Clean column names, handle missing values, and remove duplicates.
4. Merge stock and benchmark data by trading date.
5. Calculate daily returns, cumulative returns, investment growth,
   and annualized volatility.
6. Group daily returns by month and calculate compounded monthly returns.
7. Save processed datasets as CSV files.
8. Display results through an interactive Streamlit dashboard.

## Project Structure

- code/acquire.py - Downloads and saves historical stock data.
- code/transform.py - Cleans, merges, and calculates financial metrics.
- code/project.py - Runs the complete data pipeline.
- code/app.py - Creates the interactive Streamlit dashboard.
- tests/test_unit.py - Tests individual functions.
- tests/test_smoke.py - Tests the complete pipeline using sample data.
- cache/ - Stores raw and processed CSV files.
- requirements.txt - Lists required Python packages.

## Testing

Run all unit and smoke tests using:

```bash
pytest tests -v
```

## AI Use Statement

I used ChatGPT to brainstorm project ideas, help develop the structure of my code, and troubleshoot errors throughout the project. I ran and tested the code throughout the development process.