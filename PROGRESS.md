# 專案進度與決策紀錄（PROGRESS）

> 本文件紀錄「出題高手」的演進歷程、使用者確認的設計規格與最新狀態。每次對話結束前，請將重要變更與最新進度補記於此。

---

## 目前狀態總覽
- **最新里程碑**：已完成歷史第 5、6 課、地理第 5、6 課、公民第 5、6 課與英語第 3、4 課（共 8 課、每課 40 題大題庫），網頁預設顯示標準 20 題（100 分），點擊「🔄 一鍵重新出題」可從 40 題池優先抽取未出現過的新題並洗牌選項，已部署至 Netlify（https://quiz-master-edu.netlify.app ）。
- **目前預設教師密碼**：`0680122`（支援於教師詳解卷內透過 `localStorage` 變更）。

---

## 已確認的設計規格與重要決策
1. **命題與試卷規格**
   - 定位：**隨堂小考**，**不需要卷頭欄位**（無班級、座號、姓名、得分欄）。
   - 題數與題型：**共 20 題混合題型**（是非 5 題、單選 9 題、題組 2 組共 6 題，每題 5 分共 100 分）。
   - 出題原則：全課（P.114–123）平均出題，並於詳解標註課本頁碼與三步思維鷹架（`hint1` → `hint2` → `explanation`）。
2. **網頁系統規格（單一獨立 HTML）**
   - **雙模式切換**：`📝 測驗卷模式`（學生線上作答卷／教師詳解卷／A4 列印）＋ `🎮 互動闖關模式`。
   - **6 種視覺風格切換器（右上角）**：古典史卷風、現代學堂風、遊戲闖關風、極簡考卷風、Blox Fruits 風、Minecraft 風。
   - **線上作答與一鍵對答案**：學生可直接整卷點選作答，交卷一鍵批改後顯示總分與每題詳解。
   - **教師密碼保護**：切換「教師詳解卷」與點擊「一鍵對答案」皆須輸入密碼（預設 `0680122`），切回學生卷自動上鎖。
   - **隨機再出題**：右上角提供「🎲 隨機出題」（全部洗牌、抽 10 題、抽 8 題、恢復原序），題組題會保持聚集不拆散。
   - **擴充性**：支援「📂 匯入 JSON」載入其他課程題庫（含數理 `$...$` KaTeX 公式渲染）。
3. **部署架構**
   - 採用 **Netlify 純靜態部署**（`dist/index.html`），不額外串接後端 AI API，維持零 API 費用與高題目準確度；後續新增單元可透過「匯入 JSON」或更新網站多課選單再重部署。

---

## 對話更新日誌
### 2026-12-06（專案初始化與第 5 課上線）
- 讀取國中歷史二上第 5 課〈西力衝擊下的晚清變革〉課本與備課用書 PDF，產出 20 題混合測驗卷（`.docx` 學生卷與教師詳解卷）。
- 匯出標準題庫 `第5課_西力衝擊下的晚清變革_題庫.json`。
- 建置單頁雙模式網頁 `出題高手_互動測驗與試卷系統.html`，加入 4 種風格切換、線上作答＋一鍵對答案、教師密碼 `0680122`、隨機抽題洗牌與 JSON 匯入功能。
- 建立 Netlify 專案 `quiz-master-edu` 並部署 `dist/index.html`，關閉 SSO 限制使學生可公開存取（HTTP 200）。
- 建立專案初始化與記憶檔案：`AGENTS.md`、`.agents/rules/project-memory.md`、`PROJECT_INDEX.md`、`PROGRESS.md`、`.gitignore`、`scripts/`。
- 新增 **Blox Fruits 風** 與 **Minecraft 風** 兩種視覺風格（共 6 種可切換風格），同步更新 `dist/index.html` 並重新部署至 Netlify。
- 新增 **多題庫保存與下拉選擇**：建立 `quizzes/` 資料夾自動打包內建題庫，且網頁上透過「📂 匯入 JSON」載入的題庫會自動保存於瀏覽器 `localStorage`，並可透過頂部「📚 選擇題庫」下拉選單隨時切換（亦可管理刪除自訂題庫）。
- 全面優化與安全強化：教師密碼改用 **SHA-256 雜湊比對**（含離線純 JS fallback，無明碼外洩）；測驗卷批改後新增 **「🔍 只看錯題」** 與 **「🎯 錯題重練（進闖關）」**；題組於寬螢幕啟用 **左右雙欄固定閱讀區**；隨機出題同步 **洗牌選項順序**；闖關結算新增 **班級／座號／姓名與時間截圖成績卡** 及錯題重練；支援 **`?bank=xxx.json` 網址載入**、**「📦 匯出獨立 HTML」**、英文 **🔊 TTS 朗讀**、數理 **✏️ 懸浮計算草稿紙**，以及交卷未答提醒、作答暫存與手機／列印版面優化。移除根目錄重複 JSON，統一以 `quizzes/` 為主。
- 讀取國中歷史二上第 6 課〈晚清的社會文化變遷〉備課用書 PDF，新增 `quizzes/02_歷史2上_第6課_晚清的社會文化變遷.json`（20 題混合題型，涵蓋 P.124–129）與第 6 課 Word 學生卷／教師詳解卷；保留第 5 課並重建打包兩課至網頁與 Netlify 線上部署。
- 讀取國中地理二上第 5 課〈東北亞的自然環境〉課本與備課用書 PDF，新增 `quizzes/03_地理2上_第5課_東北亞的自然環境.json`（20 題混合題型，涵蓋 P.48–57）與地理第 5 課 Word 學生卷／教師詳解卷；於 `build_web_app.py` 新增 `geography: "地理"` 類別與 `<optgroup>` 科目分組選單，同步 `scripts/generate_quizzes.py` 支援 `--json` 匯入產出 Word 卷，並重建部署至 Netlify。
- 讀取國中地理二上第 6 課〈東北亞的經濟發展〉課本與備課用書 PDF，新增 `quizzes/04_地理2上_第6課_東北亞的經濟發展.json`（20 題混合題型，涵蓋 P.58–67）與地理第 6 課 Word 學生卷／教師詳解卷；保留既有 3 課並重建打包全 4 課至網頁與 Netlify 線上部署。
- 讀取國中公民二上第 5 課〈我國的地方政府〉與第 6 課〈民主社會的政治參與及投票〉課本與備課用書 PDF，新增 `quizzes/05_公民2上_第5課_我國的地方政府.json`（P.176–183）與 `quizzes/06_公民2上_第6課_民主社會的政治參與及投票.json`（P.184–193）及各自 Word 學生卷／教師詳解卷；於 `build_web_app.py` 新增 `civics: "公民"` 類別分組，重建打包全 6 課至網頁與 Netlify 線上部署。
- 於頂部工具列新增「🔄 一鍵重新出題」按鈕（`oneClickRegenerate()`），並將歷史 5–6、地理 5–6、公民 5–6 全 6 課題庫擴充至 **每課 40 題**（10 是非＋18 單選＋4 組題組共 12 題）。網頁預設顯示標準 20 題（100 分），按下「🔄 一鍵重新出題」即優先抽取未出現過的新題組成全新 20 題試卷（5 是非＋9 單選＋2 組題組）並洗牌選項，達成零 API 費用且高準確度的一鍵重新佈題。

### 2026-12-08（新增英文科第 3 課）
- 以本機 Python 腳本擷取掃描版 `LessonS.pdf`（國中英語（三）Lesson 3，P.24–29）頁面影像並閱讀教材內容，涵蓋過去進行式（肯定／否定／Wh- 問答／Yes-No 與否定疑問句／瞬間動詞限制）、從屬連接詞（`when`/`while`、`before`/`after` 時態與未來式規則、介系詞＋`V-ing`）與時間逆讀法（`past/after`、`to`、`a quarter`、`half`）。
- 新增 `quizzes/07_英文2上_Lesson3_過去進行式與從屬連接詞.json`（40 題大題庫：10 是非＋18 單選＋4 組題組共 12 題）與 `國中英語2上_Lesson3_隨堂測驗卷_學生卷.docx`／`教師詳解卷.docx`。
- 重建 `出題高手_互動測驗與試卷系統.html` 並同步 `dist/index.html` 與 `dist/quizzes/`，通過 `node --check` JS 語法驗證並重新部署至 Netlify。

### 2026-12-09（改以 GitHub / GitHub Pages 作為主要發佈方式）
- 初始化 Git 倉庫並設定遠端 `origin` 為 `https://github.com/ghw1010/englishweb.git`。
- 新增 `.github/workflows/deploy.yml`，推送至 `main` 分支時自動將 `dist/` 部署至 GitHub Pages（`https://ghw1010.github.io/englishweb/`）。
- 更新 `AGENTS.md`、`.agents/rules/project-memory.md` 與 `PROJECT_INDEX.md`，改以 GitHub Pages 為主站，原 Netlify 站台 `quiz-master-edu` 保留備用。

### 2026-12-08（新增英文科第 4 課）
- 以本機 Python 腳本擷取掃描版 `Lesson 4.pdf`（國中英語（三）Lesson 4，P.30–36）頁面影像並閱讀教材內容，涵蓋不定詞（`to V`）作受詞與否定形式、動名詞（`V-ing`）作受詞與介系詞後用法、可接 `to V`／`V-ing` 且意思相同（`like`/`love`/`hate`/`begin`/`start`）與意思不同（`forget`/`need`/`remember`/`stop`/`try`）之動詞、動名詞當主詞（單數／複數判斷）與 `It` 虛主詞句型（`for + 人` vs `of + 人`）。
- 新增 `quizzes/08_英文2上_Lesson4_不定詞與動名詞.json`（40 題大題庫：10 是非＋18 單選＋4 組題組共 12 題）與 `國中英語2上_Lesson4_隨堂測驗卷_學生卷.docx`／`教師詳解卷.docx`。
- 重建 `出題高手_互動測驗與試卷系統.html` 並同步 `dist/index.html` 與 `dist/quizzes/`，通過 `node --check` JS 語法驗證並重新部署至 Netlify。

### 2026-12-09（改以 GitHub / GitHub Pages 作為主要發佈方式）
- 初始化 Git 倉庫並設定遠端 `origin` 為 `https://github.com/ghw1010/englishweb.git`。
- 新增 `.github/workflows/deploy.yml`，推送至 `main` 分支時自動將 `dist/` 部署至 GitHub Pages（`https://ghw1010.github.io/englishweb/`）。
- 更新 `AGENTS.md`、`.agents/rules/project-memory.md` 與 `PROJECT_INDEX.md`，改以 GitHub Pages 為主站，原 Netlify 站台 `quiz-master-edu` 保留備用。
