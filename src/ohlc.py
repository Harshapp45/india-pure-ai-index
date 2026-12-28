"""BAIX - daily open/high/low/close for the candlestick chart.

Display only: the official index is the close in data/processed/baix_LIVE.csv, which this script never changes.
  Open  = the 8 stocks' opening prices x frozen index shares / divisor   (same formula as the close)
  High  = the stocks' daily highs x index shares / divisor               (APPROXIMATE: an upper bound,
  Low   = the stocks' daily lows  x index shares / divisor                because the stocks do not all hit
                                                                          their high or low at the same minute)
Nifty 50 uses its own published open/high/low/close. Both are rebased so the base-date close = 1,000.
"""
import json
import sys
from pathlib import Path
import pandas as pd

RAW = Path("data/raw/prices")
LEVELS = "data/processed/baix_LIVE.csv"
OUT = "data/processed/ohlc_LIVE.csv"


def load(name):
    return pd.read_csv(RAW / name, index_col=0, parse_dates=True)


def main(base_date):
    folder = Path("data/frozen") / base_date
    w = pd.read_csv(folder / "index_shares.csv").set_index("symbol")
    divisor = json.loads((folder / "index_meta.json").read_text())["divisor"]
    shares, syms = w["index_shares"], list(w.index)
    base = pd.Timestamp(base_date)

    lv = pd.read_csv(LEVELS, index_col=0, parse_dates=True)
    close, opn, high, low = load("close.csv"), load("open.csv"), load("high.csv"), load("low.csv")
    days = lv.index
    c = close.reindex(days)[syms].ffill()
    # a missing open/high/low falls back to that day's close (never invented)
    o = opn.reindex(days)[syms].where(lambda x: x > 0).fillna(c)
    h = high.reindex(days)[syms].where(lambda x: x > 0).fillna(c)
    l = low.reindex(days)[syms].where(lambda x: x > 0).fillna(c)

    out = pd.DataFrame(index=days)
    out["BAIX_O"] = (o * shares).sum(axis=1) / divisor
    out["BAIX_C"] = lv["BAIX"]                                 # the official close, unchanged
    out["BAIX_H"] = pd.concat([(h * shares).sum(axis=1) / divisor, out.BAIX_O, out.BAIX_C], axis=1).max(axis=1)
    out["BAIX_L"] = pd.concat([(l * shares).sum(axis=1) / divisor, out.BAIX_O, out.BAIX_C], axis=1).min(axis=1)

    if "NIFTY50" in close and pd.notna(close["NIFTY50"].get(base)):
        k = 1000.0 / close.loc[base, "NIFTY50"]
        nc = close["NIFTY50"].reindex(days).ffill()
        no = opn["NIFTY50"].reindex(days).where(lambda x: x > 0).fillna(nc) if "NIFTY50" in opn else nc
        nh = high["NIFTY50"].reindex(days).where(lambda x: x > 0).fillna(nc) if "NIFTY50" in high else nc
        nl = low["NIFTY50"].reindex(days).where(lambda x: x > 0).fillna(nc) if "NIFTY50" in low else nc
        out["NIFTY50_O"], out["NIFTY50_C"] = no * k, nc * k
        out["NIFTY50_H"] = pd.concat([nh * k, out.NIFTY50_O, out.NIFTY50_C], axis=1).max(axis=1)
        out["NIFTY50_L"] = pd.concat([nl * k, out.NIFTY50_O, out.NIFTY50_C], axis=1).min(axis=1)

    out.index.name = "date"
    out.round(2).to_csv(OUT)
    print(f"Wrote {OUT}: {len(out)} days")
    print(out.round(2).tail(3).to_string())


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "2026-11-13")
