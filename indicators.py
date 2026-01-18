# import pandas as pd

# def heikin_ashi(df):
#     ha = df.copy()

#     ha['ha_close'] = (df['open'] + df['high'] + df['low'] + df['close']) / 4

#     ha_open = []
#     for i in range(len(df)):
#         if i == 0:
#             ha_open.append((df['open'][0] + df['close'][0]) / 2)
#         else:
#             ha_open.append((ha_open[i-1] + ha['ha_close'][i-1]) / 2)

#     ha['ha_open'] = ha_open
#     ha['ha_high'] = ha[['ha_open', 'ha_close', 'high']].max(axis=1)
#     ha['ha_low']  = ha[['ha_open', 'ha_close', 'low']].min(axis=1)

#     return ha

# def ema(series, length=100):
#     return series.ewm(span=length, adjust=False).mean()


# prices = []

# def update_indicators(bar):
#     prices.append(bar.close)

#     # Keep memory bounded
#     if len(prices) > 500:
#         prices.pop(0)

# def calculate_ema(prices, period):
#     if len(prices) < period:
#         return None

#     k = 2 / (period + 1)
#     ema = sum(prices[:period]) / period

#     for price in prices[period:]:
#         ema = price * k + ema * (1 - k)

#     return ema

# def get_ema(period=20):
#     return calculate_ema(prices, period)

# def check_entry(bar):
#     ema_value = get_ema(20)

#     print(f"   EMA20: {ema_value}")

#     if ema_value is None:
#         return False

#     return bar.close > bar.open and bar.close > ema_value

# def check_exit(bar):
#     ema_value = get_ema(20)

#     if ema_value is None:
#         return False

#     return bar.close < ema_value


# indicators.py

prices = []

def update_indicators(bar):
    """
    Call this once per new bar
    """
    prices.append(bar.close)

    if len(prices) > 500:
        prices.pop(0)

def calculate_ema(prices, period):
    if len(prices) < period:
        return None

    k = 2 / (period + 1)
    ema = sum(prices[:period]) / period

    for price in prices[period:]:
        ema = price * k + ema * (1 - k)

    return ema

def get_ema(period=20):
    return calculate_ema(prices, period)
