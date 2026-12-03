import pandas as pd
import yfinance as yf
from pathlib import Path

from yfinance.utils import auto_adjust

TICKER = "PKN.WA"
#TICKER = "bad_ticket"

orlen = yf.Ticker(TICKER)

data = orlen.history(period = "max", interval = "1d", auto_adjust = False)

if data.empty:
    raise ValueError("No data....(data Orlen Ticker)")

output_dir = Path(__file__).resolve().parents[2]
output_dir = output_dir / "data/raw/stock_prices"
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "orlen_pkn_daily.csv"
data.to_csv(output_file)

print("ORLEN Intelligence - Stock Data")
print(f"Records num: {len(data)}")
print(f"First date: {data.index.min()}")
print(f"Last date: {data.index.max()}")

#pd.set_option("display.max_columns", None)
print(f"First 5 records:")
print(data.head())
#pd.reset_option("display.max_columns")

print(f"Basic informations:")
print(data.info())

print(f"Saved to file {output_file}")
