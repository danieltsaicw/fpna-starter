# 經常性訂閱 — 列管 + 報帳流程（recurring subscriptions）

> **用途：** 集中列管所有經常性扣款，定義 reminder → check → reimbursement → archive 的循環流程。
> **為什麼：** 經常性扣款若不列管，會漏報、漏抓漲價、漏抓殭屍訂閱。
> **真相源：** 本檔（清單 + 流程）。單筆憑證在 `pending-claims/`。

## 1. 訂閱清單（register）

| 服務 | 用途 | 週期 | 金額 | 付款卡 | 扣款日 | 報銷對象 | 狀態 |
|---|---|---|---|---|---|---|---|
| （範例）GitHub Pro | 開發 | 月 | US$4 | 個人卡末四碼 | 每月 5 號 | 公司 → 帳戶X | 🟢 列管中 |

> 圖例：🟢 已列管有扣款 · 🟡 待補資料 · ⚪ 免費無需報 · 🔴 待處理/異常
> 新增任何經常性訂閱 → **先加進這張表**，再進 pending-claims。

## 2. 管理 / 帳單 URL（對帳取 invoice 用）

| 服務 | 帳單 / 發票頁 | 服務管理頁 |
|---|---|---|
| （範例）GitHub | https://github.com/settings/billing | https://github.com/settings |

## 3. 每月循環

1. 月初跑 `python3 finops.py --month <上月>`，對照本表扣款日。
2. 實際扣款 ≠ 表列金額 → 狀態改 🔴，查漲價/異常。
3. 三個月沒用到的服務 → 標註候選退訂，下次月結拍板。
