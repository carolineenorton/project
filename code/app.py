from datetime import date, timedelta

import pandas as pd
import plotly.express as px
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

        except (ValueError, OSError) as e:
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

    tab1, tab2, tab3, tab4 = st.tabs([
        "Price History",
        "Market Comparison",
        "Investment Growth",
        "Monthly Returns",
    ])

    # Historical stock price
    with tab1:
        st.subheader(f"{ticker} Historical Closing Price")

        fig1 = px.line(
            final_df,
            x="date",
            y="close",
            labels={
                "date": "Date",
                "close": "Closing Price ($)",
            },
        )

        fig1.update_traces(
            line_color="#2563EB",
            line_width=3,
            fill="tozeroy",
            fillcolor="rgba(37, 99, 235, 0.10)",
        )

        fig1.update_layout(
            hovermode="x unified",
            height=450,
            yaxis_tickprefix="$",
        )

        st.plotly_chart(fig1, use_container_width=True)

    # Market comparison
    with tab2:
        st.subheader(f"{ticker} vs. S&P 500 (SPY)")

        comparison_df = final_df.rename(
            columns={
                "cumulative_return": ticker,
                "benchmark_cumulative_return": "SPY Benchmark",
            }
        )

        fig2 = px.line(
            comparison_df,
            x="date",
            y=[ticker, "SPY Benchmark"],
            color_discrete_sequence=["#2563EB", "#F59E0B"],
            labels={
                "date": "Date",
                "value": "Cumulative Return",
                "variable": "Investment",
            },
        )

        fig2.update_traces(line_width=3)

        fig2.update_layout(
            hovermode="x unified",
            yaxis_tickformat=".1%",
            height=450,
        )

        st.plotly_chart(fig2, use_container_width=True)

    # Investment growth
    with tab3:
        st.subheader("Growth of Initial Investment")

        growth_df = final_df.rename(
            columns={
                "investment_value": ticker,
                "benchmark_value": "SPY Benchmark",
            }
        )

        fig3 = px.line(
            growth_df,
            x="date",
            y=[ticker, "SPY Benchmark"],
            color_discrete_sequence=["#2563EB", "#F59E0B"],
            labels={
                "date": "Date",
                "value": "Investment Value ($)",
                "variable": "Investment",
            },
        )

        fig3.update_traces(line_width=3)

        fig3.update_layout(
            hovermode="x unified",
            yaxis_tickprefix="$",
            height=450,
        )

        st.plotly_chart(fig3, use_container_width=True)

    # Monthly returns
    with tab4:
        st.subheader(f"{ticker} Monthly Returns")

        colors = [
            "#16A34A" if value >= 0 else "#DC2626"
            for value in monthly_df["monthly_return"]
        ]

        fig4 = px.bar(
            monthly_df,
            x="month",
            y="monthly_return",
            labels={
                "month": "Month",
                "monthly_return": "Monthly Return",
            },
        )

        fig4.update_traces(marker_color=colors)

        fig4.update_layout(
            yaxis_tickformat=".1%",
            xaxis_type="category",
            height=450,
        )

        st.plotly_chart(fig4, use_container_width=True)
            # Performance summary
    st.divider()
    st.subheader("Performance Summary")

    initial_value = final_df["investment_value"].iloc[0]
    benchmark_value = final_df["benchmark_value"].iloc[-1]
    benchmark_return = final_df["benchmark_cumulative_return"].iloc[-1]
    excess_return = final_df["excess_return"].iloc[-1]

    summary_df = pd.DataFrame({
        "Metric": [
            "Initial Investment",
            "Ending Value",
            "Total Profit/Loss",
            "Total Return",
        ],
        ticker: [
            f"${initial_value:,.2f}",
            f"${final_value:,.2f}",
            f"${final_value - initial_value:,.2f}",
            f"{total_return:.2%}",
        ],
        "SPY Benchmark": [
            f"${initial_value:,.2f}",
            f"${benchmark_value:,.2f}",
            f"${benchmark_value - initial_value:,.2f}",
            f"{benchmark_return:.2%}",
        ],
    })

    st.dataframe(
        summary_df,
        hide_index=True,
        use_container_width=True,
    )

    if excess_return > 0:
        st.success(
            f"{ticker} outperformed SPY by "
            f"{excess_return * 100:.2f} percentage points."
        )

    elif excess_return < 0:
        st.error(
            f"{ticker} underperformed SPY by "
            f"{abs(excess_return) * 100:.2f} percentage points."
        )

    else:
        st.info(f"{ticker} matched the performance of SPY.")

else:
    st.info("Enter your investment settings and click Analyze Stock.")