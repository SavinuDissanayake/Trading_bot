def backtest(df, initial_balance=10000):
    balance = initial_balance
    equity_curve = []
    trades = []
    position = None

    for i in range(120, len(df)):
        window = df.iloc[:i]

        if position is None:
            if check_buy_signal(window):
                entry = df.iloc[i]['ha_close']
                sl = df.iloc[i]['ha_low']
                risk = entry - sl
                tp = entry + risk * 2
                position = ('buy', entry, sl, tp)

            elif check_sell_signal(window):
                entry = df.iloc[i]['ha_close']
                sl = df.iloc[i]['ha_high']
                risk = sl - entry
                tp = entry - risk * 2
                position = ('sell', entry, sl, tp)

        else:
            side, entry, sl, tp = position
            high = df.iloc[i]['high']
            low = df.iloc[i]['low']

            if side == 'buy':
                if low <= sl:
                    balance -= abs(entry - sl)
                    trades.append(-1)
                    equity_curve.append(balance)
                    position = None
                elif high >= tp:
                    balance += abs(tp - entry)
                    trades.append(2)
                    equity_curve.append(balance)
                    position = None

            if side == 'sell':
                if high >= sl:
                    balance -= abs(sl - entry)
                    trades.append(-1)
                    equity_curve.append(balance)
                    position = None
                elif low <= tp:
                    balance += abs(entry - tp)
                    trades.append(2)
                    equity_curve.append(balance)
                    position = None

    # ---- DRAWdown calculation ----
    peak = equity_curve[0] if equity_curve else initial_balance
    max_drawdown = 0

    for equity in equity_curve:
        peak = max(peak, equity)
        drawdown = (peak - equity) / peak
        max_drawdown = max(max_drawdown, drawdown)

    return balance, trades, max_drawdown
