
# from indicators import ema


# prices = []

# def calculate_ema(prices, period):
#     if len(prices) < period:
#         return None  # not enough data yet

#     k = 2 / (period + 1)

#     # Start EMA with SMA of first `period`
#     ema = sum(prices[:period]) / period

#     # Continue EMA calculation
#     for price in prices[period:]:
#         ema = price * k + ema * (1 - k)

#     return ema


# def update_indicators(bar):
#     prices.append(bar.close)

# def get_ema(period=20):
#     if len(prices) < period:
#         return None
#     return calculate_ema(prices, period)


# def is_doji(candle, threshold=0.2):
#     body = abs(candle['ha_open'] - candle['ha_close'])
#     range_ = candle['ha_high'] - candle['ha_low']
#     return body <= range_ * threshold


# def clean_candle_buy(candle):
#     return candle['ha_low'] == min(candle['ha_open'], candle['ha_close'])


# def clean_candle_sell(candle):
#     return candle['ha_high'] == max(candle['ha_open'], candle['ha_close'])


# def check_buy_signal(data):
#     c = data.iloc[-1]
#     prev = data.iloc[-4:-1]

#     # Trend filter
#     if c['ha_close'] <= c['ema100']:
#         return False

#     # Pullback: 2 bearish candles
#     if not all(p['ha_close'] < p['ha_open'] for _, p in prev.iterrows()):
#         return False

#     # Doji
#     if not is_doji(c):
#         return False

#     # Clean candle
#     if not clean_candle_buy(c):
#         return False

#     # Volume confirmation
#     if c['volume'] < prev['volume'].max():
#         return False

#     return True


# def check_sell_signal(data):
#     c = data.iloc[-1]
#     prev = data.iloc[-4:-1]

#     if c['ha_close'] >= c['ema100']:
#         return False

#     if not all(p['ha_close'] > p['ha_open'] for _, p in prev.iterrows()):
#         return False

#     if not is_doji(c):
#         return False

#     if not clean_candle_sell(c):
#         return False

#     if c['volume'] < prev['volume'].max():
#         return False

#     return True

# # def check_entry(bar, ema_value=None):
# #     """
# #     Live / paper trading entry logic
# #     bar = single candle (open, high, low, close, etc.)
# #     """

# #     # Example logic — adapt to your rules
# #     if bar.close > bar.open and bar.close > ema_value:
# #         return True

# #     return False

# def check_entry(bar):
#     if ema is None:
#         return False
#     ema_value = get_ema()

#     # 🚨 Guard clause
#     if ema_value is None:
#         return False

#     if bar.close > bar.open and bar.close > ema_value:
#         return True

#     return False



# def check_exit(bar, ema_value=None):
#     """
#     Live / paper trading exit logic
#     """

#     if bar.close < ema_value:
#         return True

#     return False


# strategy.py

# from indicators import get_ema

# # =========================
# # ENTRY LOGIC (LIVE)
# # =========================
# def check_entry(bar):
#     ema_value = get_ema(20)

#     print(f"   Entry check | EMA20: {ema_value}")

#     if ema_value is None:
#         return False

#     # Example strategy
#     return (
#         bar.close > bar.open and
#         bar.close > ema_value
#     )

# # =========================
# # EXIT LOGIC (LIVE)
# # =========================
# def check_exit(bar):
#     ema_value = get_ema(20)

#     if ema_value is None:
#         return False

#     return bar.close < ema_value



# strategy.py

from indicators import get_ema

# =========================
# ENTRY LOGIC
# =========================
def check_entry(bar):
    ema_value = get_ema(20)

    print(f"   Entry check | EMA20: {ema_value}")

    if ema_value is None:
        return False

    return (
        bar.close > bar.open and
        bar.close > ema_value
    )

# =========================
# EXIT LOGIC
# =========================
def check_exit(bar):
    ema_value = get_ema(20)

    if ema_value is None:
        return False

    return bar.close < ema_value
