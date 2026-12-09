# 專案檔案索引（PROJECT_INDEX）

> 本文件為「出題高手」專案的統一檔案地圖，供所有對話快速定位檔案與理解用途。每次新增、更名或刪除重要檔案時，請同步更新本索引。

---

## 一、 核心交付檔案（工作區根目錄 `c:\Agy\出題高手`）

| 檔案／資料夾 | 用途說明 | 備註 |
|---|---|---|
| `出題高手_互動測驗與試卷系統.html` | 單頁獨立版網頁系統（雙模式、6種風格、SHA-256 教師密碼鎖、錯題過濾與重練、雙欄固定題組、選項洗牌、截圖成績卡、`?bank=` 網址載入、獨立 HTML 匯出、英文 TTS 與數理草稿板） | 由 `scripts/build_web_app.py` 產出 |
| `dist/` | Netlify 線上部署用靜態目錄（含 `index.html` 與 `quizzes/*.json` 供 `?bank=` 參數載入） | 部署目標資料夾 |
| `quizzes/` | 內建題庫唯一來源（存放各課 `.json` 題庫，`build_web_app.py` 會自動打包進網頁並同步至 `dist/quizzes/`） | 含歷史第 5、6 課、地理第 5、6 課、公民第 5、6 課與英語第 3、4 課（共 8 課） |
| `國中歷史2上_第5課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 第 5 課學生卷（無卷頭欄位、20 題混合題型） | 由 `scripts/generate_quizzes.py` 產出 |
| `國中歷史2上_第5課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 第 5 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `scripts/generate_quizzes.py` 產出 |
| `國中歷史2上_第6課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 第 6 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/02_...json` 產出 |
| `國中歷史2上_第6課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 第 6 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `quizzes/02_...json` 產出 |
| `國中地理2上_第5課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 地理第 5 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/03_...json` 產出 |
| `國中地理2上_第5課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 地理第 5 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `quizzes/03_...json` 產出 |
| `國中地理2上_第6課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 地理第 6 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/04_...json` 產出 |
| `國中地理2上_第6課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 地理第 6 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `quizzes/04_...json` 產出 |
| `國中公民2上_第5課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 公民第 5 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/05_...json` 產出 |
| `國中公民2上_第5課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 公民第 5 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `quizzes/05_...json` 產出 |
| `國中公民2上_第6課_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 公民第 6 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/06_...json` 產出 |
| `國中公民2上_第6課_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 公民第 6 課教師詳解卷（含解答速查表、三步提示與課本頁碼） | 由 `quizzes/06_...json` 產出 |
| `國中英語2上_Lesson3_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 英語第 3 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/07_...json` 產出 |
| `國中英語2上_Lesson3_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 英語第 3 課教師詳解卷（含解答速查表、三步提示與講義頁碼） | 由 `quizzes/07_...json` 產出 |
| `國中英語2上_Lesson4_隨堂測驗卷_學生卷.docx` | 可列印／編輯 Word 英語第 4 課學生卷（無卷頭欄位、20 題混合題型） | 由 `quizzes/08_...json` 產出 |
| `國中英語2上_Lesson4_隨堂測驗卷_教師詳解卷.docx` | 可列印／編輯 Word 英語第 4 課教師詳解卷（含解答速查表、三步提示與講義頁碼） | 由 `quizzes/08_...json` 產出 |
| `netlify.toml` | Netlify 建置與發布設定（`publish = "dist"`） | 部署設定 |

---

## 二、 建置腳本與系統設定

| 檔案／資料夾 | 用途說明 |
|---|---|
| `quizzes/` | 內建題庫資料夾（存放各課 `.json` 題庫，`build_web_app.py` 會自動打包進網頁供下拉選擇） | 目前含 `01_歷史2上_第5課_西力衝擊下的晚清變革.json` |
| `scripts/build_web_app.py` | 掃描 `quizzes/*.json` 並生成 `出題高手_互動測驗與試卷系統.html` |
| `scripts/generate_quizzes.py` | 依第 5 課題庫產生學生卷與教師詳解卷 `.docx`（需 `python-docx`） |
| `AGENTS.md` | 專案總覽、工作規範與跨對話接續指引 |
| `.agents/rules/project-memory.md` | Antigravity 自動載入之專案記憶規則（要求每次對話讀寫進度與索引） |
| `PROJECT_INDEX.md` | 本檔案索引 |
| `PROGRESS.md` | 專案進度、設計決策與更新日誌 |
| `.gitignore` | 排除 `.netlify/`、`__pycache__/` 等暫存與敏感狀態檔 |
| `.github/workflows/deploy.yml` | GitHub Actions 自動部署 `dist/` 至 GitHub Pages |

---

## 三、 外部教材來源（本機參考檔）
- 備課用書：`c:\Users\qmpc\Downloads\06_115國中歷史2上備課用書_第5課_西力衝擊下的晚清變革.pdf`
- 第 5 課課本（教）：`c:\Users\qmpc\Downloads\07_115國中歷史2上課本_第5課_ 西力衝擊下的晚清變革(教).pdf`
- 第 6 課備課用書：`c:\Users\qmpc\Downloads\07_115國中歷史2上備課用書_第6課_晚清的社會文化變遷.pdf`
- 地理第 5 課課本（教）／備課用書：`c:\Users\qmpc\Downloads\06_115國中地理2上課本_第5課_東北亞的自然環境(教).pdf`、`06_115國中地理2上備課用書_第5課_東北亞的自然環境.pdf`
- 地理第 6 課課本（教）／備課用書：`c:\Users\qmpc\Downloads\07_115國中地理2上課本_第6課_東北亞的經濟發展(教).pdf`、`07_115國中地理2上備課用書_第6課_東北亞的經濟發展.pdf`
- 公民第 5 課課本（教）／備課用書：`c:\Users\qmpc\Downloads\06_115國中公民2上課本_第5課_我國的地方政府(教).pdf`、`06_115國中公民2上備課用書_第5課_我國的地方政府.pdf`
- 公民第 6 課課本（教）／備課用書：`c:\Users\qmpc\Downloads\07_115國中公民2上課本_第6課_民主社會的政治參與及投票(教).pdf`、`07_115國中公民2上備課用書_第6課_民主社會的政治參與及投票.pdf`
- 英語第 3 課講義：`c:\Users\qmpc\Downloads\LessonS.pdf`（國中英語（三）Lesson 3，P.24–29）
- 英語第 4 課講義：`c:\Users\qmpc\Downloads\Lesson 4.pdf`（國中英語（三）Lesson 4，P.30–36）

---

## 四、 線上部署資訊（GitHub Pages 主站 ＋ Netlify 備用）
- **GitHub Repository（主要發佈）**：https://github.com/ghw1010/englishweb
- **GitHub Pages 公開網址**：https://ghw1010.github.io/englishweb/ （透過 `.github/workflows/deploy.yml` 自動發佈 `dist/`）
- **Netlify 備用網址**：https://quiz-master-edu.netlify.app
- **Netlify 專案名稱 / Site ID**：`quiz-master-edu` / `4010d516-5b4a-4222-93c5-0b151d29f091`
- **存取設定**：公開存取

---

## 五、 題庫 JSON 標準格式（全科通用）
```json
{
  "subject": "chinese | english | math | social | geography | civics | science",
  "unitTitle": "單元名稱",
  "questions": [
    {
      "id": 1,
      "questionType": "tf | mc | group（選填）",
      "type": "基礎 | 應用 | 素養",
      "passage": "閱讀短文或圖表數據描述（無則留空字串）",
      "question": "題幹內容",
      "options": ["選項A", "選項B", "選項C", "選項D"],
      "answerIndex": 0,
      "hint1": "第一層提示（審題關鍵）",
      "hint2": "第二層提示（解題線索）",
      "explanation": "完整解析（含教材頁碼依據）"
    }
  ]
}
```
> 若為是非題，`options` 設為 `["O（正確）", "X（錯誤）"]`（`answerIndex`: `0` 為 O、`1` 為 X）。
