# import csv
# from datetime import datetime

# TRADES = []

# def log_trade(symbol, side, entry_price, exit_price, result_r, reason):
#     trade = {
#         "time": datetime.utcnow().isoformat(),
#         "symbol": symbol,
#         "side": side,
#         "entry": entry_price,
#         "exit": exit_price,
#         "R": result_r,
#         "reason": reason
#     }

#     TRADES.append(trade)

#     with open("trades.csv", "a", newline="") as f:
#         writer = csv.DictWriter(f, fieldnames=trade.keys())
#         if f.tell() == 0:
#             writer.writeheader()
#         writer.writerow(trade)



# trade_logger.py

# trade_logger.py

import csv
from pathlib import Path

CSV_FILE = Path("trades.csv")
FIELDS = ["time", "symbol", "side", "entry", "exit", "R", "reason"]

def initialize_csv():
    """
    Creates trades.csv with headers if it does not exist
    """
    if not CSV_FILE.exists():
        with open(CSV_FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(FIELDS)


def log_trade(symbol, side, entry_price, exit_price, result_r, reason):
    from datetime import datetime

    trade = [
        datetime.utcnow().isoformat(),
        symbol,
        side,
        entry_price,
        exit_price,
        result_r,
        reason
    ]

    with open(CSV_FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(trade)
