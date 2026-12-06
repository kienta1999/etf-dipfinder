"""Turn a dated memo's buys into Alpaca bracket orders. DRY-RUN BY DEFAULT.

    uv run python scripts/execute.py 2026-11-27-r2 100000              # print orders only
    uv run python scripts/execute.py 2026-11-27-r2 100000 GRID,NLR     # override the buy list (memo deviations)
    uv run python scripts/execute.py 2026-11-27-r2 100000 --submit     # send to PAPER account
    uv run python scripts/execute.py 2026-11-27-r2 100000 --submit --live   # REAL money (asks you to type YES)

Sizing is consolidate.deploy() (risk parity: every position loses the same $ at its stop). Each buy becomes one
bracket order: market buy + take-profit limit at tp_pct + stop at sl_pct, both measured from the last price.
Core holds (long-term, no stop) are NOT traded here - they are a separate decision.

Keys: env ALPACA_KEY_ID / ALPACA_SECRET_KEY. Never put them in the repo. Stdlib only.
"""
import argparse, json, math, os, sys, urllib.error, urllib.request
from pathlib import Path

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
from consolidate import deploy  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
PAPER, LIVE = "https://paper-api.alpaca.markets", "https://api.alpaca.markets"
DATA = "https://data.alpaca.markets"


def call(base, path, method="GET", body=None):
    h = {"APCA-API-KEY-ID": os.environ["ALPACA_KEY_ID"], "APCA-API-SECRET-KEY": os.environ["ALPACA_SECRET_KEY"],
         "Content-Type": "application/json"}
    req = urllib.request.Request(base + path, method=method, headers=h,
                                 data=json.dumps(body).encode() if body is not None else None)
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return json.load(r)
    except urllib.error.HTTPError as e:
        raise SystemExit(f"Alpaca {method} {path} -> {e.code}: {e.read().decode()[:300]}")


def last_price(sym, fallback):
    """Latest IEX trade (free feed); falls back to the frozen scan close if keys/data are unavailable."""
    try:
        return float(call(DATA, f"/v2/stocks/{sym}/trades/latest?feed=iex")["trade"]["p"])
    except (KeyError, SystemExit):
        return fallback


def build_orders(plan, scan, max_usd, prices=None):
    """plan: deploy() frame. Returns (orders, notes). Whole shares only: bracket orders can't be fractional."""
    orders, notes = [], []
    for t, r in plan.iterrows():
        px = (prices or {}).get(t) or float(scan.price[t])
        usd = min(float(r.usd), max_usd) if max_usd else float(r.usd)
        qty = math.floor(usd / px)
        if qty < 1:
            notes.append(f"{t}: ${usd:,.0f} buys <1 share at ${px:,.2f} - skipped")
            continue
        orders.append({"symbol": t, "qty": str(qty), "side": "buy", "type": "market", "time_in_force": "day",
                       "order_class": "bracket",
                       "take_profit": {"limit_price": f"{px * (1 + r.tp_pct):.2f}"},
                       "stop_loss": {"stop_price": f"{px * (1 + r.sl_pct):.2f}"},
                       "_px": px, "_usd": qty * px})
    return orders, notes


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("date"); ap.add_argument("capital", type=float)
    ap.add_argument("tickers", nargs="?", help="comma list overriding the memo's bucket == buy")
    ap.add_argument("--submit", action="store_true", help="actually send orders (default: print only)")
    ap.add_argument("--live", action="store_true", help="real-money endpoint (default: paper)")
    ap.add_argument("--max-usd", type=float, help="hard cap per position, applied before share rounding")
    a = ap.parse_args()

    scores = pd.read_csv(ROOT / "output" / a.date / "scores.csv", index_col=0)
    scan = pd.read_csv(ROOT / "output" / a.date / "scan.csv", index_col=0)
    only = a.tickers.split(",") if a.tickers else None
    if only is None and not (scores.bucket == "buy").any():
        sys.exit(f"{a.date}: no bucket == buy in scores.csv - nothing to trade (pass tickers to override).")
    if only and (missing := [t for t in only if t not in scores.index]):
        sys.exit(f"not scored in {a.date}: {', '.join(missing)} (candidates: {', '.join(scores.index)})")
    plan = deploy(scores, a.capital, only)
    have_keys = "ALPACA_KEY_ID" in os.environ and "ALPACA_SECRET_KEY" in os.environ
    prices = {t: last_price(t, None) for t in plan.index} if have_keys else None
    orders, notes = build_orders(plan, scan, a.max_usd, prices)

    base = LIVE if a.live else PAPER
    print(f"{'LIVE' if a.live else 'PAPER'} | memo {a.date} | ${a.capital:,.0f} | "
          f"{'SUBMIT' if a.submit else 'DRY RUN'} | prices from {'Alpaca IEX' if prices else 'frozen scan (stale)'}")
    for o in orders:
        print(f"  BUY {o['qty']:>5} {o['symbol']:<5} ~${o['_px']:,.2f} (${o['_usd']:,.0f})  "
              f"TP {o['take_profit']['limit_price']}  SL {o['stop_loss']['stop_price']}")
    for n in notes:
        print("  " + n)
    print(f"  total ~${sum(o['_usd'] for o in orders):,.0f}")
    if not a.submit:
        return print("dry run - nothing sent. Add --submit to send.")
    if not have_keys:
        sys.exit("set ALPACA_KEY_ID and ALPACA_SECRET_KEY first")
    acct = call(base, "/v2/account")
    need = sum(o["_usd"] for o in orders)
    print(f"account {acct['account_number']} status {acct['status']} buying power ${float(acct['buying_power']):,.0f}")
    if float(acct["buying_power"]) < need:
        sys.exit(f"buying power too low for ${need:,.0f}")
    if a.live and input("LIVE real-money orders. Type YES to send: ") != "YES":
        sys.exit("aborted")
    for o in orders:
        body = {k: v for k, v in o.items() if not k.startswith("_")}
        res = call(base, "/v2/orders", "POST", body)
        print(f"  sent {o['symbol']}: id {res['id']} status {res['status']}")


if __name__ == "__main__":
    main()
