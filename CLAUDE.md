# CLAUDE.md — FP&A repo 規則

> 這個 repo 是檔案式財務帳本，由人 + Claude Code 共同維護。以下是硬規則。

## 1. 口徑（改這區前先問 owner）

- 金額一律 **USD**（其他幣別在備註欄標原幣金額 + 當日匯率）。<!-- TODO: 改成你的幣別 -->
- 日期一律 ISO `YYYY-MM-DD`。
- 月結週期：日曆月。

## 2. 機密政策（不可違反）

- API key、token、帳號密碼一律進 `.env`（已 gitignore），**絕不進任何被追蹤的檔案**。
- commit / push 前先 `git status`，確認沒有憑證、身分證件、含個資的對帳單被 staged。
- 收據裡若含完整卡號，存檔前先遮蔽（只留末四碼）。

## 3. 流程

- **新訂閱**：先加進 `recurring-subscriptions.md` 的 register 表，再進 `pending-claims/`。
- **新支出**：在 `pending-claims/` 開 `YYYY-MM-DD_<供應商>-<品項>/`，放憑證（.pdf/.eml/截圖）+ 在 README 清單加一列。
- **報銷完成**：狀態改 ✅，整個資料夾移到 `expenses/`。
- **每月月初**：跑 `python3 finops.py --month <上月>`，核對 register 表的扣款日 vs 實際扣款。

## 4. 產物 vs 真相源

- `finops.html` 是產物（gitignored），隨時重生；真相源是 register 表 + 各支出資料夾。
- 口徑變更要在本檔留一行：改了什麼、為什麼、從哪天生效。
