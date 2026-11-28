import streamlit as st
import pandas as pd
import yfinance as yf
import plotly.graph_objects as go
from plotly.subplots import make_subplots

st.set_page_config(page_title="Real-Time Stock Market Dashboard", layout="wide")

st.title("Real-Time Stock Market Dashboard")
st.caption("Live equity price tracking, technical indicators, and volume analytics.")

POPULAR_TICKERS = {
    "Apple (AAPL)": "AAPL",
    "Microsoft (MSFT)": "MSFT",
    "NVIDIA (NVDA)": "NVDA",
    "Tesla (TSLA)": "TSLA",
    "Reliance Industries (RELIANCE.NS)": "RELIANCE.NS",
    "TCS (TCS.NS)": "TCS.NS",
    "Infosys (INFY.NS)": "INFY.NS",
}

with st.sidebar:
    st.header("Market Controls")
    selected_label = st.selectbox("Select Stock", list(POPULAR_TICKERS.keys()))
    custom_ticker = st.text_input("Or enter custom ticker (e.g., GOOGL, HDFCBANK.NS)", "")
    ticker = custom_ticker.strip().upper() if custom_ticker.strip() else POPULAR_TICKERS[selected_label]

    period = st.selectbox("Time Period", ["1mo", "3mo", "6mo", "1y", "2y"], index=2)
    interval = st.selectbox("Interval", ["1d", "1h", "15m"], index=0)
    show_sma = st.checkbox("Show 20-Day & 50-Day SMA", value=True)
    if st.button("Refresh Live Data"):
        st.cache_data.clear()


@st.cache_data(ttl=60)
def fetch_stock_data(symbol, period, interval):
    df = yf.download(symbol, period=period, interval=interval, progress=False)
    if isinstance(df.columns, pd.MultiIndex):
        df.columns = df.columns.get_level_values(0)
    df.reset_index(inplace=True)
    if "Datetime" in df.columns:
        df.rename(columns={"Datetime": "Date"}, inplace=True)
    return df


df = fetch_stock_data(ticker, period, interval)

if df.empty or len(df) < 2:
    st.error(f"No data found for ticker '{ticker}'. Check the symbol or interval.")
    st.stop()

df["SMA_20"] = df["Close"].rolling(window=20).mean()
df["SMA_50"] = df["Close"].rolling(window=50).mean()

latest_close = float(df["Close"].iloc[-1])
prev_close = float(df["Close"].iloc[-2])
price_change = latest_close - prev_close
pct_change = (price_change / prev_close) * 100
period_high = float(df["High"].max())
period_low = float(df["Low"].min())
latest_volume = int(df["Volume"].iloc[-1])

col1, col2, col3, col4 = st.columns(4)
col1.metric(f"{ticker} Last Price", f"{latest_close:,.2f}", f"{price_change:+.2f} ({pct_change:+.2f}%)")
col2.metric("Period High", f"{period_high:,.2f}")
col3.metric("Period Low", f"{period_low:,.2f}")
col4.metric("Latest Volume", f"{latest_volume:,}")

fig = make_subplots(
    rows=2, cols=1, shared_xaxes=True,
    vertical_spacing=0.06, row_heights=[0.72, 0.28]
)

fig.add_trace(
    go.Candlestick(
        x=df["Date"], open=df["Open"], high=df["High"],
        low=df["Low"], close=df["Close"], name="Price"
    ),
    row=1, col=1
)

if show_sma:
    fig.add_trace(
        go.Scatter(x=df["Date"], y=df["SMA_20"], mode="lines", name="SMA 20", line=dict(width=1.5)),
        row=1, col=1
    )
    fig.add_trace(
        go.Scatter(x=df["Date"], y=df["SMA_50"], mode="lines", name="SMA 50", line=dict(width=1.5)),
        row=1, col=1
    )

fig.add_trace(
    go.Bar(x=df["Date"], y=df["Volume"], name="Volume", marker_color="rgba(100, 149, 237, 0.5)"),
    row=2, col=1
)

fig.update_layout(
    height=560,
    xaxis_rangeslider_visible=False,
    template="plotly_dark",
    margin=dict(l=20, r=20, t=30, b=20),
    legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
)
fig.update_yaxes(title_text="Price", row=1, col=1)
fig.update_yaxes(title_text="Volume", row=2, col=1)

st.plotly_chart(fig, use_container_width=True)

with st.expander("View Historical Data & Export CSV"):
    st.dataframe(df.tail(25), use_container_width=True)
    csv_data = df.to_csv(index=False).encode("utf-8")
    st.download_button("Download CSV", data=csv_data, file_name=f"{ticker}_market_data.csv", mime="text/csv")