import yfinance as yf
import pandas as pd

def load_data(symbol, timeframe="5m", period="60d"):
    df = yf.download(
        tickers=symbol,
        interval=timeframe,
        period=period,
        auto_adjust=True,
        progress=False
    )

    df = df.rename(columns=str.lower)
    df = df.dropna()
    return df