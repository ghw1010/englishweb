# 出題高手（Quiz Master）專案規範

本專案為「台灣 108 課綱國中全科命題與互動測驗／試卷系統」。

## 每次對話必做流程
1. **開始任務前**：先閱讀 [PROJECT_INDEX.md](PROJECT_INDEX.md) 與 [PROGRESS.md](PROGRESS.md)，掌握目前所有檔案位置、設計決策、教師密碼設定與線上部署資訊。
2. **修改網頁時**：
   - 優先修改 `scripts/build_web_app.py`，再執行建置產出 `出題高手_互動測驗與試卷系統.html`。
   - 務必同步複製一份到 `dist/index.html`，並用 `node --check` 驗證內嵌 JS 無語法錯誤。
3. **需要重新部署時**：
   - **主要部署（GitHub Pages）**：`git add`、`git commit` 後推送至 `origin main`（`https://github.com/ghw1010/englishweb`），由 `.github/workflows/deploy.yml` 自動將 `dist/` 發佈至 https://ghw1010.github.io/englishweb/ 。
   - **備用部署（Netlify，視需要）**：可使用 Netlify MCP `netlify-deploy-services-updater` 部署至 `quiz-master-edu`（`siteId: 4010d516-5b4a-4222-93c5-0b151d29f091`），勿另建重複站台。
4. **結束對話前**：
   - 將本次對話的重要決策、新增檔案、進度變更與待辦事項更新至 `PROGRESS.md` 與 `PROJECT_INDEX.md`，確保下一次對話可無縫接軌。
