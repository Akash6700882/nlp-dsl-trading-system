def backtest(df):
    position = False
    entry_price = 0
    entry_date = None
    trades = []
    equity = [0]  # cumulative profit curve

    cumulative_pnl = 0

    for i in range(len(df)):
        if df["entry"].iloc[i] and not position:
            position = True
            entry_price = df["close"].iloc[i]
            entry_date = df["date"].iloc[i]

        elif position and df["exit"].iloc[i]:
            exit_price = df["close"].iloc[i]
            exit_date = df["date"].iloc[i]
            profit = exit_price - entry_price

            cumulative_pnl += profit
            equity.append(cumulative_pnl)

            trades.append({
                "entry_date": entry_date,
                "exit_date": exit_date,
                "entry_price": entry_price,
                "exit_price": exit_price,
                "profit": profit
            })

            position = False

    # ✅ Force exit at last row
    if position:
        exit_price = df["close"].iloc[-1]
        exit_date = df["date"].iloc[-1]
        profit = exit_price - entry_price

        cumulative_pnl += profit
        equity.append(cumulative_pnl)

        trades.append({
            "entry_date": entry_date,
            "exit_date": exit_date,
            "entry_price": entry_price,
            "exit_price": exit_price,
            "profit": profit
        })

    # ✅ Total Return
    total_return = cumulative_pnl

    # ✅ Max Drawdown Calculation
    peak = equity[0]
    max_drawdown = 0
    for value in equity:
        if value > peak:
            peak = value
        drawdown = peak - value
        if drawdown > max_drawdown:
            max_drawdown = drawdown

    report = {
        "total_return": total_return,
        "max_drawdown": max_drawdown,
        "num_trades": len(trades)
    }

    return trades, report
