import pandas as pd
from nlp_parser import parse_nl
from code_generator import dsl_to_python

df = pd.read_csv("data.csv")
print(df)

rule = parse_nl("Buy when close above SMA and volume > 1M")
print(rule)

df["sma20"] = df["close"].rolling(2).mean()

python_logic = dsl_to_python()
df["entry"] = eval(python_logic)
df["exit"] = df["close"] < df["sma20"]


print(df[["close", "sma20", "volume", "entry", "exit"]])

from backtester import backtest

trades, report = backtest(df)

print("\nTrades:")
for t in trades:
    print(t)

print("\nBacktest Report:")
print("Total Return:", report["total_return"])
print("Max Drawdown:", report["max_drawdown"])
print("Number of Trades:", report["num_trades"])
