# Real-Time Stock Market Dashboard

An interactive stock market dashboard built with Python, Streamlit, Pandas, and Plotly to track live stock prices, candlestick trends, and moving averages.

Built during my Python Developer Internship at Codec Technologies.

## What it does

- Fetches live and historical stock data using `yfinance` for US stocks (`AAPL`, `NVDA`, `TSLA`) and Indian NSE stocks (`RELIANCE.NS`, `TCS.NS`, `INFY.NS`), plus custom ticker search
- Plots interactive candlestick and trading volume charts with `Plotly`
- Shows toggleable 20-day and 50-day Simple Moving Averages (SMA)
- Displays key stats like latest price, daily % change, period high/low, and volume
- Lets you view recent historical records and download them as a `.csv` file

## Built with

- Python, Streamlit
- Pandas, yfinance
- Plotly

## Project files

```text
Real-Time-Stock-Market-Dashboard/
├── app.py              # Streamlit UI, data fetching, and Plotly charts
├── requirements.txt    # Required Python packages
├── LICENSE             # MIT License
└── README.md
```

## How to run it locally

1. Clone the repo and open the folder:
   ```bash
   git clone [https://github.com/suhanapadhi8081/Real-Time-Stock-Market-Dashboard.git](https://github.com/suhanapadhi8081/Real-Time-Stock-Market-Dashboard.git)
   cd Real-Time-Stock-Market-Dashboard
   ```

2. Create a virtual environment and install packages:
   ```bash
   python -m venv venv
   venv\Scripts\activate
   pip install -r requirements.txt
   ```

3. Run the app:
   ```bash
   streamlit run app.py
   ```
   Open `http://localhost:8501` in your browser.

## Author

**Suhana Padhi**  
B.Tech in Computer Science and Engineering (Artificial Intelligence), 2024–2028  
Rungta College of Engineering and Technology (CSVTU), Bhilai  
Python Developer Intern — Codec Technologies  
GitHub: [@suhanapadhi8081](https://github.com/suhanapadhi8081)

## License

This project is released under the MIT License. See [LICENSE](LICENSE).