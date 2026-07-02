# fpna-starter — 用 Claude Code 做個人/小公司 FP&A 的起手 repo

這是一個可以直接 clone 的模板：把財務流程寫成 repo 裡的**規則（CLAUDE.md）+ 檔案帳本 + 腳本**，讓 Claude Code 當你的財務助理照著跑。

## 核心心法（三條）

1. **檔案 + git 就是你的帳本，不要一開始就上資料庫。** 訂閱清單是一個 markdown 表格、每筆支出是一個資料夾，全部進 git。Claude Code 對「讀寫檔案 + 跑腳本」是原生強項；DB 是之後量大了才需要的下游。
2. **把「口徑」寫成 CLAUDE.md，不是記在腦裡。** 金額幣別、機密政策、流程順序都寫下來，每次開 Claude Code 它都自動照規則做——等於把財務 SOP 變成 agent 的行為。
3. **人只做拍照和拍板，其他讓 agent 做。** 你丟收據截圖/email 進資料夾，Claude Code 負責建檔、聚合、對帳、產 dashboard、寫 connector 抓 API 帳單。

## 目錄結構

| 檔案 / 目錄 | 用途 |
|---|---|
| `CLAUDE.md` | 給 Claude Code 的規則：口徑、機密政策、流程。**先改這份再開工** |
| `recurring-subscriptions.md` | 經常性訂閱列管表（register）：週期、金額、扣款日、帳單 URL、狀態燈 |
| `pending-claims/` | 待報銷單據：每筆一個資料夾放憑證 + 一行明細 |
| `expenses/` | 已報銷 archive：報完把整個資料夾從 pending-claims 移過來 |
| `finops.py` | 聚合腳本：掃支出檔 → 按月/類別加總 → 套預算 → 產 `finops.html` dashboard |
| `budgets.json` | 每月預算（改額度只動這支） |

## 起手四步（第一個週末就能完成）

1. **clone 後先改 `CLAUDE.md`**：填你的幣別口徑、報銷對象、機密規則。
2. **建立你的第一批資料**：把現有訂閱填進 `recurring-subscriptions.md`，手上的收據開資料夾丟進 `pending-claims/`。格式不確定就直接叫 Claude Code：「照 README 的慣例幫我把這張收據建檔」。
3. **跑 dashboard**：`python3 finops.py`，產出 `finops.html`（超過月預算 80% 亮 🟡、100% 亮 🔴）。
4. **接 API 自動化**（進階）：有 API 的服務（Stripe、雲服務帳單、廣告平台）叫 Claude Code 寫 connector 定時抓，再用 cron/launchd 每天自動跑、往 trend 檔 append 一列——你每天只看一行數字有沒有異常。

## 常見的坑

- 憑證（API key、帳號密碼）一律放 `.env` 並 gitignore；CLAUDE.md 已寫死這條，Claude Code commit 前會自己檢查。
- 口徑一改要留痕（為什麼改、從哪天生效），不然趨勢前後不可比。
- Dashboard 是產物不是真相源，隨時可重生；真相源永遠是進 git 的原始檔。
