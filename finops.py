#!/usr/bin/env python3
"""finops — 掃 pending-claims/ 與 expenses/ 的明細表，按月聚合、套預算、產 finops.html。

用法：
  python3 finops.py                 # 本月，印摘要 + 寫 finops.html
  python3 finops.py --month 2026-01
  python3 finops.py --all           # 全部歷史

資料來源：pending-claims/README.md 與 expenses/README.md 裡的 markdown 表格
（| 日期 | 品項 | 供應商 | 金額 | ... |）。金額欄支援 `US$13.18` 格式；
非 USD 的列會被標「待換算」不計入加總（照 CLAUDE.md 口徑先換成 USD 再入帳）。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCES = [("待報銷", ROOT / "pending-claims" / "README.md"),
           ("已報銷", ROOT / "expenses" / "README.md")]

ROW_RE = re.compile(r"^\|\s*(\d{4}-\d{2}-\d{2})\s*\|")
USD_RE = re.compile(r"US\$\s*([\d,]+(?:\.\d+)?)")


def parse_rows(path, bucket):
    if not path.exists():
        return []
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        m = ROW_RE.match(line.strip())
        if not m or "（範例）" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        date, item, vendor, amount_raw = (cells + ["", "", "", ""])[:4]
        usd = USD_RE.search(amount_raw)
        rows.append({
            "date": date, "month": date[:7], "item": item, "vendor": vendor,
            "amount_raw": amount_raw,
            "usd": float(usd.group(1).replace(",", "")) if usd else None,
            "bucket": bucket,
        })
    return rows


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--month")
    ap.add_argument("--all", action="store_true")
    args = ap.parse_args()

    rows = [r for label, p in SOURCES for r in parse_rows(p, label)]
    if not rows:
        print("沒有讀到任何明細列——先在 pending-claims/README.md 的表格加一列。")
        sys.exit(0)

    if not args.all:
        month = args.month or max(r["month"] for r in rows)
        rows = [r for r in rows if r["month"] == month]
        print(f"== {month} ==")

    budgets = json.loads((ROOT / "budgets.json").read_text(encoding="utf-8"))
    budget = budgets.get("default_monthly_budget_usd", 0)

    total = sum(r["usd"] for r in rows if r["usd"] is not None)
    pending = [r for r in rows if r["usd"] is None]
    ratio = total / budget if budget else 0
    light = "🔴" if ratio >= 1 else ("🟡" if ratio >= 0.8 else "🟢")

    for r in rows:
        amt = f"US${r['usd']:.2f}" if r["usd"] is not None else f"待換算({r['amount_raw']})"
        print(f"  {r['date']}  {amt:>16}  {r['vendor']:<12} {r['item']}  [{r['bucket']}]")
    print(f"\n合計 US${total:.2f} / 月預算 US${budget} → {light} {ratio:.0%}")
    if pending:
        print(f"⚠️ {len(pending)} 筆非 USD 未計入，先換算成 US$ 再入帳。")

    html_rows = "".join(
        f"<tr><td>{r['date']}</td><td>{r['item']}</td><td>{r['vendor']}</td>"
        f"<td style='text-align:right'>{r['amount_raw']}</td><td>{r['bucket']}</td></tr>"
        for r in rows)
    (ROOT / "finops.html").write_text(f"""<!doctype html><meta charset="utf-8">
<title>finops</title><style>body{{font-family:system-ui;max-width:720px;margin:2rem auto}}
table{{border-collapse:collapse;width:100%}}td,th{{border:1px solid #ddd;padding:.4rem .6rem}}</style>
<h1>{light} US${total:.2f} <small>/ 預算 US${budget}（{ratio:.0%}）</small></h1>
<table><tr><th>日期</th><th>品項</th><th>供應商</th><th>金額</th><th>狀態</th></tr>{html_rows}</table>
""", encoding="utf-8")
    print(f"已寫 {ROOT / 'finops.html'}")


if __name__ == "__main__":
    main()
