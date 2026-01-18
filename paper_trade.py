# paper_trade.py

from strategy import check_entry
from indicators import update_indicators
from trade_log import log_trade

# ======================
# CONFIG
# ======================
STOP_PCT = 0.005     # 0.5% stop
RR = 2.0             # Risk : Reward = 1 : 2

positions = {}  # positions[symbol] = {entry, stop, tp}

# ======================
# BAR HANDLER
# ======================
async def handle_bar(bar):
    symbol = bar.symbol
    close = bar.close

    # 🔴 VERY IMPORTANT: update indicators FIRST
    update_indicators(bar)

    print(f"🟢 New bar | {symbol} | Close: {round(close, 2)}")

    if symbol not in positions:
        positions[symbol] = None

    # ======================
    # ENTRY
    # ======================
    if positions[symbol] is None:
        if check_entry(bar):
            entry = close
            stop = entry * (1 - STOP_PCT)
            tp = entry + (entry - stop) * RR

            positions[symbol] = {
                "entry": entry,
                "stop": stop,
                "tp": tp
            }

            print(f"📈 BUY {symbol} @ {round(entry, 2)}")
            print(f"   SL: {round(stop, 2)} | TP: {round(tp, 2)}")

    # ======================
    # EXIT
    # ======================
    else:
        pos = positions[symbol]

        # Stop Loss
        if close <= pos["stop"]:
            print(f"🛑 STOP LOSS {symbol} @ {round(close, 2)}")

            log_trade(
                symbol=symbol,
                side="long",
                entry_price=pos["entry"],
                exit_price=close,
                result_r=-1,
                reason="stop_loss"
            )

            positions[symbol] = None

        # Take Profit
        elif close >= pos["tp"]:
            print(f"✅ TAKE PROFIT {symbol} @ {round(close, 2)}")

            log_trade(
                symbol=symbol,
                side="long",
                entry_price=pos["entry"],
                exit_price=close,
                result_r=RR,
                reason="take_profit"
            )

            positions[symbol] = None


# ======================
# START PAPER TRADING
# ======================
def start_paper_trading():
    from data_live import start_stream

    symbols = ["ETH/USD"]
    start_stream(symbols, handle_bar)
