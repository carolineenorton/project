from datetime import date, timedelta

import streamlit as st

from project import run_pipeline


# Page configuration
st.set_page_config(
    page_title="Stock Market Performance Dashboard",
    page_icon="📈",
    layout="wide",
)

# Dashboard title
st.title("📈 Stock Market Performance Dashboard")

st.write(
    "Analyze historical stock performance, compare returns against "
    "the S&P 500, and explore hypothetical investment growth."
)

# Sidebar inputs
with st.sidebar.form("stock_inputs"):
    st.header("Investment Settings")

    ticker = st.text_input(
        "Stock Ticker",
        value="AAPL",
    ).strip().upper()

    start_date = st.date_input(
        "Start Date",
        value=date(2024, 1, 1),
    )

    end_date = st.date_input(
        "End Date",
        value=date(2024, 12, 31),
        max_value=date.today(),
    )

    investment = st.number_input(
        "Initial Investment ($)",
        min_value=1.0,
        value=1000.0,
        step=100.0,
    )

    submitted = st.form_submit_button("Analyze Stock")


# Run pipeline
if submitted:
    if not ticker:
        st.error("Please enter a stock ticker.")

    elif start_date >= end_date:
        st.error("Start date must be before end date.")

    else:
        try:
            with st.spinner("Loading stock market data..."):
                final_df, monthly_df, volatility = run_pipeline(
                    ticker,
                    str(start_date),
                    str(end_date + timedelta(days=1)),
                    investment,
                )

            # Store results
            st.session_state["results"] = (
                ticker,
                final_df,
                monthly_df,
                volatility,
            )

        except Exception as e:
            st.error(f"Unable to retrieve stock data: {e}")


# Display dashboard results
if "results" in st.session_state:
    ticker, final_df, monthly_df, volatility = st.session_state["results"]

    st.header(f"{ticker} Performance Overview")

    closing_price = final_df["close"].iloc[-1]
    total_return = final_df["cumulative_return"].iloc[-1]
    final_value = final_df["investment_value"].iloc[-1]

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Closing Price", f"${closing_price:,.2f}")

    col2.metric("Total Return", f"{total_return:.2%}")

    col3.metric("Annualized Volatility", f"{volatility:.2%}")

    col4.metric("Investment Value", f"${final_value:,.2f}")

    st.divider()

else:
    st.info("Enter your investment settings and click Analyze Stock.")