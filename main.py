# """
# Main entry point for the trading system.

# Change MODE to switch between:
# - "backtest": runs historical simulation
# - "paper": runs live paper trading
# """

# MODE = "paper"   # change to "paper" when ready


# def main():
#     if MODE == "backtest":
#         from run_backtest import run_backtest
#         run_backtest()

#     elif MODE == "paper":
#         from paper_trade import start_paper_trading
#         start_paper_trading()

#     else:
#         raise ValueError("Invalid MODE. Use 'backtest' or 'paper'.")


# if __name__ == "__main__":
#     main()



"""
Main entry point for the trading system.

Change MODE to switch between:
- "backtest": runs historical simulation
- "paper": runs live paper trading
"""

MODE = "paper"   # or "backtest"


def main():
    # ✅ Always initialize CSV at startup
    from trade_log import initialize_csv
    initialize_csv()

    if MODE == "backtest":
        from run_backtest import run_backtest
        run_backtest()

    elif MODE == "paper":
        from paper_trade import start_paper_trading
        start_paper_trading()

    else:
        raise ValueError("Invalid MODE. Use 'backtest' or 'paper'.")


if __name__ == "__main__":
    main()
