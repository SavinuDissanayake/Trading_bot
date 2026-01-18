from data import load_data
from indicators import heikin_ashi, ema
from backtest import backtest
from strategy import *

def run_backtest():
    symbols = ["AAPL", "MSFT", "NVDA"]
    timeFrame = "5m"

    for sym in symbols:
        print(f"\nBacktesting for {sym} ({timeFrame})")

        # ---- LOAD & PREP DATA ----
        df = load_data(sym, timeframe=timeFrame)
        df = heikin_ashi(df)
        df["ema100"] = ema(df["ha_close"])

        # ---- RUN BACKTEST ----
        balance, trades, max_dd = backtest(df)

        # ---- METRICS ----
        total_trades = len(trades)
        wins = trades.count(2)
        losses = trades.count(-1)

        win_rate = wins / total_trades if total_trades > 0 else 0
        loss_rate = 1 - win_rate

        # Fixed by strategy design (1:2 RR)
        avg_win = 2.0
        avg_loss = 1.0

        expectancy = (win_rate * avg_win) - (loss_rate * avg_loss)

        # ---- OUTPUT ----
        print(f"Final Balance: {round(balance, 2)}")
        print(f"Total Trades: {total_trades}")
        print(f"Winning Trades: {wins}")
        print(f"Losing Trades: {losses}")
        print(f"Win Rate: {round(win_rate * 100, 2)}%")
        print(f"Expectancy: {round(expectancy, 3)} R")
        print(f"Max Drawdown: {round(max_dd * 100, 2)}%")
        print("-" * 50)
