import glob
import hashlib
import json
import os
import shutil

QUIZZES_DIR = r"c:\Agy\出題高手\quizzes"
FALLBACK_JSON_PATH = r"c:\Agy\出題高手\第5課_西力衝擊下的晚清變革_題庫.json"
OUT_HTML = r"c:\Agy\出題高手\出題高手_互動測驗與試卷系統.html"
DIST_QUIZZES_DIR = r"c:\Agy\出題高手\dist\quizzes"

DEFAULT_PWD_HASH = hashlib.sha256("0680122".encode("utf-8")).hexdigest()

builtin_quizzes = []
os.makedirs(DIST_QUIZZES_DIR, exist_ok=True)
for path in sorted(glob.glob(os.path.join(QUIZZES_DIR, "*.json"))):
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["_key"] = "builtin:" + os.path.splitext(os.path.basename(path))[0]
    builtin_quizzes.append(data)
    shutil.copy2(path, os.path.join(DIST_QUIZZES_DIR, os.path.basename(path)))

if not builtin_quizzes and os.path.exists(FALLBACK_JSON_PATH):
    with open(FALLBACK_JSON_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)
    data["_key"] = "builtin:default"
    builtin_quizzes.append(data)

builtin_quizzes_json = json.dumps(builtin_quizzes, ensure_ascii=False)

html_template = r"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>出題高手｜互動測驗與試卷系統</title>
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.css" crossorigin="anonymous">
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/katex.min.js" crossorigin="anonymous"></script>
  <script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/contrib/auto-render.min.js" crossorigin="anonymous" onload="if(window.app) window.app.renderMath();"></script>
  <style>
    :root {
      --bg-page: #f1f5f9;
      --bg-surface: #ffffff;
      --bg-subtle: #f8fafc;
      --bg-passage: #f1f5f9;
      --text-main: #0f172a;
      --text-muted: #475569;
      --accent: #4f46e5;
      --accent-soft: #eef2ff;
      --accent-text: #ffffff;
      --border: #cbd5e1;
      --danger: #dc2626;
      --danger-soft: #fef2f2;
      --success: #16a34a;
      --success-soft: #f0fdf4;
      --warn: #d97706;
      --warn-soft: #fffbeb;
      --radius: 12px;
      --shadow: 0 4px 16px rgba(15, 23, 42, 0.06);
      --font-main: "Microsoft JhengHei", "PingFang TC", "Noto Sans TC", system-ui, sans-serif;
      --font-heading: "Microsoft JhengHei", "PingFang TC", "Noto Sans TC", system-ui, sans-serif;
    }

    /* 風格 A：古典史卷風 */
    body.theme-classic {
      --bg-page: #efe7d6;
      --bg-surface: #fbf7ee;
      --bg-subtle: #f4ecdc;
      --bg-passage: #f2e8d5;
      --text-main: #2b2118;
      --text-muted: #5c4b3b;
      --accent: #9e2a2b;
      --accent-soft: #f9e8e8;
      --accent-text: #fffaf0;
      --border: #cbbba0;
      --danger: #9e2a2b;
      --danger-soft: #fdf0ef;
      --success: #2d6a4f;
      --success-soft: #edf6f0;
      --warn: #b45309;
      --warn-soft: #fef6e7;
      --radius: 6px;
      --shadow: 0 4px 18px rgba(43, 33, 24, 0.09);
      --font-heading: "PMingLiU", "Noto Serif TC", "Songti TC", serif;
    }

    /* 風格 B：現代學堂簡約風 */
    body.theme-modern {
      --bg-page: #f1f5f9;
      --bg-surface: #ffffff;
      --bg-subtle: #f8fafc;
      --bg-passage: #f1f5f9;
      --text-main: #0f172a;
      --text-muted: #475569;
      --accent: #4f46e5;
      --accent-soft: #eef2ff;
      --accent-text: #ffffff;
      --border: #cbd5e1;
      --radius: 12px;
    }

    /* 風格 C：遊戲闖關活潑風 */
    body.theme-game {
      --bg-page: #e0f2fe;
      --bg-surface: #ffffff;
      --bg-subtle: #f0f9ff;
      --bg-passage: #fef9c3;
      --text-main: #0c4a6e;
      --text-muted: #0369a1;
      --accent: #0284c7;
      --accent-soft: #e0f2fe;
      --accent-text: #ffffff;
      --border: #7dd3fc;
      --warn: #d97706;
      --warn-soft: #fef3c7;
      --radius: 18px;
      --shadow: 0 8px 20px rgba(2, 132, 199, 0.14);
    }

    /* 風格 D：極簡純粹考卷風 */
    body.theme-minimal {
      --bg-page: #e5e7eb;
      --bg-surface: #ffffff;
      --bg-subtle: #ffffff;
      --bg-passage: #fafafa;
      --text-main: #111827;
      --text-muted: #4b5563;
      --accent: #111827;
      --accent-soft: #f3f4f6;
      --accent-text: #ffffff;
      --border: #9ca3af;
      --radius: 2px;
      --shadow: none;
    }

    /* 風格 E：Blox Fruits 惡魔果實海洋冒險風 */
    body.theme-bloxfruits {
      --bg-page: #0b2545;
      --bg-surface: #ffffff;
      --bg-subtle: #f5f3ff;
      --bg-passage: #fffbeb;
      --text-main: #1e1b4b;
      --text-muted: #4c1d95;
      --accent: #7c3aed;
      --accent-soft: #ede9fe;
      --accent-text: #ffffff;
      --border: #a78bfa;
      --danger: #e11d48;
      --danger-soft: #fff1f2;
      --success: #059669;
      --success-soft: #ecfdf5;
      --warn: #d97706;
      --warn-soft: #fef3c7;
      --radius: 16px;
      --shadow: 0 8px 0 rgba(76, 29, 149, 0.35), 0 12px 24px rgba(11, 37, 69, 0.45);
      background-image: radial-gradient(circle at 20% 20%, rgba(124, 58, 237, 0.28), transparent 45%),
                        radial-gradient(circle at 80% 10%, rgba(251, 191, 36, 0.22), transparent 40%),
                        linear-gradient(180deg, #0b2545 0%, #134074 100%);
      background-attachment: fixed;
    }
    body.theme-bloxfruits .topbar {
      background: linear-gradient(90deg, #1e1b4b 0%, #312e81 100%);
      color: #fef3c7;
      border-bottom: 3px solid #fbbf24;
    }
    body.theme-bloxfruits .topbar .brand-title,
    body.theme-bloxfruits .topbar #unitTitleTop {
      color: #fef3c7 !important;
    }
    body.theme-bloxfruits .paper {
      border: 3px solid #7c3aed;
    }
    body.theme-bloxfruits .paper-header {
      border-bottom: 3px solid #f59e0b;
    }
    body.theme-bloxfruits .btn-primary {
      background: linear-gradient(180deg, #8b5cf6 0%, #6d28d9 100%);
      border: 2px solid #4c1d95;
      box-shadow: 0 3px 0 #4c1d95;
    }

    /* 風格 F：Minecraft 麥塊像素方塊風 */
    body.theme-minecraft {
      --bg-page: #4a7c32;
      --bg-surface: #f4f1ea;
      --bg-subtle: #e5e0d5;
      --bg-passage: #e2f0d9;
      --text-main: #1f2421;
      --text-muted: #4b5348;
      --accent: #2e7d32;
      --accent-soft: #dcfce7;
      --accent-text: #ffffff;
      --border: #5c5346;
      --danger: #b91c1c;
      --danger-soft: #fee2e2;
      --success: #15803d;
      --success-soft: #dcfce7;
      --warn: #b45309;
      --warn-soft: #fef3c7;
      --radius: 0px;
      --shadow: 6px 6px 0px #2b2620;
      --font-heading: "Consolas", "Microsoft JhengHei", monospace;
      background-image:
        linear-gradient(rgba(0,0,0,0.06) 1px, transparent 1px),
        linear-gradient(90deg, rgba(0,0,0,0.06) 1px, transparent 1px),
        linear-gradient(180deg, #558b2f 0px, #558b2f 64px, #6d4c41 64px, #5d4037 100%);
      background-size: 24px 24px, 24px 24px, 100% 100%;
    }
    body.theme-minecraft .topbar {
      background: #3e2723;
      color: #f4f1ea;
      border-bottom: 4px solid #558b2f;
    }
    body.theme-minecraft .topbar .brand-title,
    body.theme-minecraft .topbar #unitTitleTop {
      color: #f4f1ea !important;
    }
    body.theme-minecraft .paper,
    body.theme-minecraft .subtoolbar,
    body.theme-minecraft .btn,
    body.theme-minecraft .opt-btn,
    body.theme-minecraft .paper-opt-btn,
    body.theme-minecraft .nav-pill,
    body.theme-minecraft .passage-box,
    body.theme-minecraft .teacher-box,
    body.theme-minecraft .scaffold-card,
    body.theme-minecraft select.theme-select {
      border-radius: 0 !important;
      border-width: 2px;
      border-color: #3f3a34;
    }
    body.theme-minecraft .btn,
    body.theme-minecraft .nav-pill {
      box-shadow: 3px 3px 0px #2b2620;
    }
    body.theme-minecraft .btn-primary {
      background: #2e7d32;
      border-color: #1b5e20;
      color: #ffffff;
    }

    * { box-sizing: border-box; }
    body {
      margin: 0;
      font-family: var(--font-main);
      background: var(--bg-page);
      color: var(--text-main);
      line-height: 1.65;
      transition: background 0.2s ease, color 0.2s ease;
    }

    /* Top Bar */
    .topbar {
      position: sticky;
      top: 0;
      z-index: 50;
      background: var(--bg-surface);
      border-bottom: 1px solid var(--border);
      padding: 10px 20px;
      display: flex;
      flex-wrap: wrap;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04);
    }
    .brand {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }
    .brand-title {
      font-family: var(--font-heading);
      font-weight: 700;
      font-size: 1.05rem;
    }
    .badge {
      display: inline-block;
      padding: 2px 10px;
      border-radius: 999px;
      font-size: 0.78rem;
      font-weight: 600;
      background: var(--accent-soft);
      color: var(--accent);
      border: 1px solid var(--border);
    }
    .controls {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .segmented {
      display: inline-flex;
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 999px;
      padding: 3px;
      gap: 2px;
    }
    .segmented button {
      border: none;
      background: transparent;
      color: var(--text-muted);
      padding: 5px 14px;
      border-radius: 999px;
      cursor: pointer;
      font-size: 0.88rem;
      font-weight: 600;
      font-family: inherit;
    }
    .segmented button.active {
      background: var(--accent);
      color: var(--accent-text);
    }
    .btn {
      border: 1px solid var(--border);
      background: var(--bg-surface);
      color: var(--text-main);
      padding: 6px 12px;
      border-radius: 8px;
      cursor: pointer;
      font-size: 0.86rem;
      font-weight: 600;
      font-family: inherit;
      display: inline-flex;
      align-items: center;
      gap: 5px;
    }
    .btn:hover { background: var(--bg-subtle); }
    .btn-primary {
      background: var(--accent);
      color: var(--accent-text);
      border-color: var(--accent);
    }
    .btn-primary:hover { opacity: 0.92; background: var(--accent); }
    select.theme-select {
      padding: 6px 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--bg-surface);
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.86rem;
      font-weight: 600;
      cursor: pointer;
    }

    /* Main Container */
    .container {
      max-width: 960px;
      margin: 22px auto 48px;
      padding: 0 16px;
    }

    /* Paper Card */
    .paper {
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      box-shadow: var(--shadow);
      padding: 30px 34px;
    }
    .subtoolbar {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 10px;
      margin-bottom: 16px;
      padding: 10px 14px;
      background: var(--bg-surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
    }
    .paper-header {
      text-align: center;
      border-bottom: 2px solid var(--accent);
      padding-bottom: 12px;
      margin-bottom: 20px;
    }
    .paper-header h1 {
      margin: 0 0 6px;
      font-size: 1.45rem;
      font-family: var(--font-heading);
    }
    .paper-meta {
      font-size: 0.9rem;
      color: var(--text-muted);
    }
    .section-title {
      font-family: var(--font-heading);
      font-size: 1.12rem;
      font-weight: 700;
      color: var(--accent);
      margin: 22px 0 12px;
      padding-left: 10px;
      border-left: 4px solid var(--accent);
    }
    .passage-box {
      background: var(--bg-passage);
      border: 1px solid var(--border);
      border-left: 4px solid var(--accent);
      border-radius: 8px;
      padding: 14px 16px;
      margin: 14px 0;
      font-size: 0.95rem;
      white-space: pre-line;
    }
    .q-block {
      margin-bottom: 16px;
      padding-bottom: 12px;
      border-bottom: 1px dashed var(--border);
      break-inside: avoid;
    }
    .q-block:last-child { border-bottom: none; }
    .q-stem {
      font-size: 1rem;
      font-weight: 600;
      margin-bottom: 6px;
    }
    .q-blank {
      display: inline-block;
      min-width: 44px;
      text-align: center;
      font-weight: 700;
      color: var(--danger);
    }
    .q-options {
      margin-left: 24px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 4px 16px;
      font-size: 0.96rem;
    }
    .teacher-box {
      margin: 8px 0 0 24px;
      padding: 10px 14px;
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 8px;
      font-size: 0.9rem;
    }
    .teacher-box .ans-line {
      color: var(--danger);
      font-weight: 700;
      margin-bottom: 4px;
    }
    .teacher-box .hint-line { color: var(--text-muted); margin: 2px 0; }
    .teacher-box .exp-line { color: var(--text-main); margin-top: 4px; }

    /* Online Paper Interactive Options */
    .paper-opt-row {
      margin-left: 24px;
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
      gap: 6px 12px;
      margin-top: 6px;
    }
    .paper-opt-btn {
      text-align: left;
      padding: 7px 12px;
      border: 1px solid var(--border);
      border-radius: 8px;
      background: var(--bg-surface);
      color: var(--text-main);
      font-family: inherit;
      font-size: 0.95rem;
      cursor: pointer;
      display: flex;
      align-items: flex-start;
      gap: 6px;
      transition: background 0.12s ease, border-color 0.12s ease;
    }
    .paper-opt-btn:hover:not(:disabled) {
      border-color: var(--accent);
      background: var(--accent-soft);
    }
    .paper-opt-btn.selected {
      border-color: var(--accent);
      background: var(--accent-soft);
      color: var(--accent);
      font-weight: 700;
    }
    .paper-opt-btn.graded-ok {
      border-color: var(--success);
      background: var(--success-soft);
      color: var(--success);
      font-weight: 700;
    }
    .paper-opt-btn.graded-wrong {
      border-color: var(--danger);
      background: var(--danger-soft);
      color: var(--danger);
      font-weight: 700;
    }
    .grade-banner {
      display: flex;
      flex-wrap: wrap;
      justify-content: space-between;
      align-items: center;
      gap: 12px;
      padding: 14px 18px;
      margin-bottom: 18px;
      border-radius: 10px;
      background: var(--accent-soft);
      border: 1.5px solid var(--accent);
    }
    .paper-actions-bottom {
      margin-top: 24px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
      display: flex;
      justify-content: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    /* Answer Summary Table */
    .ans-table {
      width: 100%;
      border-collapse: collapse;
      margin: 12px 0 20px;
      font-size: 0.9rem;
    }
    .ans-table th, .ans-table td {
      border: 1px solid var(--border);
      padding: 5px 6px;
      text-align: center;
    }
    .ans-table th { background: var(--bg-subtle); }
    .ans-table td { color: var(--danger); font-weight: 700; }

    /* Interactive Game Mode */
    .game-status {
      display: flex;
      justify-content: space-between;
      align-items: center;
      flex-wrap: wrap;
      gap: 10px;
      margin-bottom: 12px;
    }
    .progress-wrap {
      width: 100%;
      height: 10px;
      background: var(--bg-subtle);
      border: 1px solid var(--border);
      border-radius: 999px;
      overflow: hidden;
      margin-bottom: 14px;
    }
    .progress-fill {
      height: 100%;
      background: var(--accent);
      transition: width 0.25s ease;
    }
    .nav-pills {
      display: flex;
      flex-wrap: wrap;
      gap: 6px;
      margin-bottom: 16px;
    }
    .nav-pill {
      width: 32px;
      height: 32px;
      border-radius: 8px;
      border: 1px solid var(--border);
      background: var(--bg-surface);
      color: var(--text-main);
      font-weight: 700;
      cursor: pointer;
      font-family: inherit;
    }
    .nav-pill.current { border: 2px solid var(--accent); box-shadow: 0 0 0 2px var(--accent-soft); }
    .nav-pill.ok { background: var(--success-soft); color: var(--success); border-color: var(--success); }
    .nav-pill.wrong { background: var(--danger-soft); color: var(--danger); border-color: var(--danger); }

    .opt-btn {
      width: 100%;
      text-align: left;
      padding: 12px 16px;
      margin-bottom: 10px;
      border: 1.5px solid var(--border);
      border-radius: 10px;
      background: var(--bg-surface);
      color: var(--text-main);
      font-size: 1rem;
      font-family: inherit;
      cursor: pointer;
      display: flex;
      align-items: flex-start;
      gap: 10px;
      transition: transform 0.08s ease, border-color 0.15s ease, background 0.15s ease;
    }
    .opt-btn:hover:not(:disabled) {
      border-color: var(--accent);
      background: var(--accent-soft);
      transform: translateY(-1px);
    }
    .opt-btn.is-correct {
      border-color: var(--success);
      background: var(--success-soft);
      color: var(--success);
      font-weight: 700;
    }
    .opt-btn.is-wrong {
      border-color: var(--danger);
      background: var(--danger-soft);
      color: var(--danger);
    }
    .scaffold-card {
      margin-top: 14px;
      padding: 12px 16px;
      border-radius: 10px;
      border: 1px solid var(--border);
      font-size: 0.95rem;
    }
    .scaffold-h1 { background: var(--warn-soft); border-color: var(--warn); }
    .scaffold-h2 { background: var(--accent-soft); border-color: var(--accent); }
    .scaffold-exp { background: var(--success-soft); border-color: var(--success); }

    .game-footer {
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: 18px;
      gap: 10px;
      flex-wrap: wrap;
    }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(15, 23, 42, 0.55);
      display: none;
      align-items: center;
      justify-content: center;
      z-index: 100;
      padding: 16px;
    }
    .modal-backdrop.open { display: flex; }
    .modal {
      background: var(--bg-surface);
      color: var(--text-main);
      border: 1px solid var(--border);
      border-radius: 14px;
      max-width: 640px;
      width: 100%;
      padding: 22px;
      box-shadow: 0 20px 45px rgba(0,0,0,0.22);
    }
    .modal textarea {
      width: 100%;
      height: 180px;
      margin: 10px 0;
      padding: 10px;
      border-radius: 8px;
      border: 1px solid var(--border);
      font-family: Consolas, monospace;
      font-size: 0.85rem;
      background: var(--bg-subtle);
      color: var(--text-main);
    }

    /* Two-column sticky layout for passage groups on wide screens */
    @media (min-width: 768px) {
      .passage-group-layout {
        display: grid;
        grid-template-columns: 1fr 1.15fr;
        gap: 20px;
        align-items: start;
        margin: 12px 0 18px;
      }
      .passage-group-layout .passage-box {
        position: sticky;
        top: 72px;
        max-height: 75vh;
        overflow-y: auto;
        margin: 0;
      }
    }

    @media (max-width: 768px) {
      .topbar { position: static; }
      .paper { padding: 18px 14px; }
    }

    /* Subject Helpers: TTS & Scratchpad */
    .tts-btn {
      border: 1px solid var(--border);
      background: var(--bg-subtle);
      color: var(--accent);
      border-radius: 999px;
      padding: 2px 8px;
      font-size: 0.78rem;
      cursor: pointer;
      margin-left: 6px;
      vertical-align: middle;
    }
    .tts-btn:hover { background: var(--accent-soft); }
    .scratchpad-fab {
      position: fixed;
      right: 20px;
      bottom: 20px;
      z-index: 80;
      padding: 10px 16px;
      border-radius: 999px;
      box-shadow: 0 6px 18px rgba(0,0,0,0.2);
    }
    .scratchpad-overlay {
      position: fixed;
      inset: 0;
      z-index: 90;
      background: rgba(255, 255, 255, 0.25);
      display: none;
    }
    .scratchpad-overlay.open { display: block; }
    .scratchpad-toolbar {
      position: fixed;
      top: 14px;
      right: 16px;
      z-index: 95;
      display: flex;
      gap: 8px;
      background: var(--bg-surface);
      padding: 8px 12px;
      border-radius: 10px;
      border: 1px solid var(--border);
      box-shadow: var(--shadow);
    }
    .cert-card {
      margin: 16px auto;
      padding: 18px 20px;
      border: 2px solid var(--accent);
      border-radius: 12px;
      background: var(--bg-subtle);
      max-width: 520px;
      text-align: left;
    }

    /* Print */
    @media print {
      .no-print { display: none !important; }
      body { background: #ffffff !important; color: #000000 !important; }
      .container { max-width: 100%; margin: 0; padding: 0; }
      .paper {
        border: none !important;
        box-shadow: none !important;
        padding: 0 !important;
        background: #ffffff !important;
      }
      .passage-group-layout { display: block !important; }
      .passage-group-layout .passage-box {
        position: static !important;
        max-height: none !important;
        overflow: visible !important;
        margin: 10px 0 !important;
      }
      .paper-opt-row {
        gap: 2px 12px !important;
        margin-top: 2px !important;
      }
      .paper-opt-btn {
        border: none !important;
        padding: 2px 0 !important;
        background: transparent !important;
        font-size: 0.92rem !important;
      }
      .passage-box, .teacher-box {
        background: #f8fafc !important;
        border-color: #94a3b8 !important;
      }
      .paper-header { border-bottom-color: #000000 !important; }
      .section-title { color: #000000 !important; border-left-color: #000000 !important; }
    }
  </style>
</head>
<body class="theme-classic">
  <header class="topbar no-print">
    <div class="brand">
      <span class="brand-title">📚 出題高手</span>
      <span class="badge" id="subjectBadge">社會</span>
      <span id="unitTitleTop" style="font-size:0.9rem;color:var(--text-muted);font-weight:600;"></span>
    </div>
    <div class="controls">
      <div class="segmented" role="tablist">
        <button id="modePaperBtn" class="active" onclick="app.setMode('paper')">📝 測驗卷模式</button>
        <button id="modeGameBtn" onclick="app.setMode('game')">🎮 互動闖關</button>
      </div>
      <select id="quizSelect" class="theme-select" style="max-width:220px;" title="選擇已保存的題庫" onchange="app.selectQuiz(this.value)"></select>
      <button class="btn" onclick="app.openImportModal()">📂 匯入 JSON</button>
      <button class="btn" onclick="app.oneClickRegenerate()" title="一鍵系統重新出題（從大題庫重抽 20 題全新試卷並洗牌選項）">🔄 一鍵重新出題</button>
      <select id="randomSelect" class="theme-select" title="進階隨機出題設定" onchange="app.handleRandomAction(this.value); this.value='';">
        <option value="">🎲 隨機出題…</option>
        <option value="20">📝 重抽 20 題（標準 100 分卷）</option>
        <option value="10">🎲 隨機抽 10 題（隨堂小考）</option>
        <option value="8">⚡ 隨機抽 8 題（快速測驗）</option>
        <option value="all">🔀 題庫全部題目洗牌</option>
        <option value="reset">↺ 恢復預設 20 題原序</option>
      </select>
      <select id="themeSelect" class="theme-select" title="切換視覺風格" onchange="app.setTheme(this.value)">
        <option value="theme-classic">🎨 古典史卷風</option>
        <option value="theme-modern">🎨 現代學堂風</option>
        <option value="theme-game">🎨 遊戲闖關風</option>
        <option value="theme-minimal">🎨 極簡考卷風</option>
        <option value="theme-bloxfruits">🍈 Blox Fruits 風</option>
        <option value="theme-minecraft">⛏️ Minecraft 風</option>
      </select>
    </div>
  </header>

  <main class="container">
    <div id="paperView"></div>
    <div id="gameView" style="display:none;"></div>
  </main>

  <!-- Password Modal -->
  <div class="modal-backdrop" id="pwdModal">
    <div class="modal" style="max-width:400px;">
      <h3 style="margin-top:0;" id="pwdModalTitle">🔒 請輸入教師密碼</h3>
      <p style="font-size:0.88rem;color:var(--text-muted);margin:6px 0;" id="pwdModalDesc">
        需驗證教師密碼才可檢視解答或批改。
      </p>
      <input type="password" id="pwdInput" placeholder="請輸入密碼..." style="width:100%;padding:10px 12px;border-radius:8px;border:1px solid var(--border);font-size:1rem;margin:8px 0;background:var(--bg-subtle);color:var(--text-main);" onkeydown="if(event.key==='Enter') app.submitPassword()" />
      <div id="pwdError" style="color:var(--danger);font-size:0.85rem;min-height:20px;margin-bottom:8px;"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="btn" onclick="app.closePwdModal()">取消</button>
        <button class="btn btn-primary" onclick="app.submitPassword()">確認</button>
      </div>
    </div>
  </div>

  <!-- Change Password Modal -->
  <div class="modal-backdrop" id="changePwdModal">
    <div class="modal" style="max-width:400px;">
      <h3 style="margin-top:0;">🔑 變更教師密碼</h3>
      <input type="password" id="newPwdInput" placeholder="請輸入新密碼（至少 4 碼）..." style="width:100%;padding:10px 12px;border-radius:8px;border:1px solid var(--border);font-size:1rem;margin:8px 0;background:var(--bg-subtle);color:var(--text-main);" />
      <input type="password" id="confirmPwdInput" placeholder="再次輸入新密碼..." style="width:100%;padding:10px 12px;border-radius:8px;border:1px solid var(--border);font-size:1rem;margin:4px 0 8px;background:var(--bg-subtle);color:var(--text-main);" onkeydown="if(event.key==='Enter') app.saveNewPassword()" />
      <div id="changePwdError" style="color:var(--danger);font-size:0.85rem;min-height:20px;margin-bottom:8px;"></div>
      <div style="display:flex;justify-content:flex-end;gap:8px;">
        <button class="btn" onclick="app.closeChangePwdModal()">取消</button>
        <button class="btn btn-primary" onclick="app.saveNewPassword()">儲存密碼</button>
      </div>
    </div>
  </div>

  <!-- JSON Import Modal -->
  <div class="modal-backdrop" id="importModal">
    <div class="modal">
      <h3 style="margin-top:0;">📂 匯入其他課的 JSON 題庫</h3>
      <p style="font-size:0.9rem;color:var(--text-muted);margin:6px 0;">
        支援本系統標準題庫格式（含 <code>subject</code>、<code>unitTitle</code>、<code>questions</code>，每題含 <code>hint1</code>、<code>hint2</code>、<code>explanation</code>；數理公式支援 <code>$...$</code>）。
      </p>
      <div style="margin:10px 0;">
        <input type="file" id="jsonFileInput" accept=".json,application/json" onchange="app.handleFileSelect(event)" />
      </div>
      <textarea id="jsonPasteArea" placeholder="或者直接在此貼上 JSON 內容..."></textarea>
      <div id="savedCustomList" style="margin:6px 0 10px;font-size:0.86rem;"></div>
      <div id="importError" style="color:var(--danger);font-size:0.86rem;margin-bottom:8px;"></div>
      <div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;">
        <div style="display:flex;gap:8px;flex-wrap:wrap;">
          <button class="btn" onclick="app.resetDefault()">↺ 恢復預設第 5 課</button>
          <button class="btn" onclick="app.exportStandaloneHtml()">📦 匯出本題庫獨立 HTML</button>
        </div>
        <div style="display:flex;gap:8px;">
          <button class="btn" onclick="app.closeImportModal()">取消</button>
          <button class="btn btn-primary" onclick="app.importFromText()">載入題庫</button>
        </div>
      </div>
    </div>
  </div>

  <!-- Math/Science Scratchpad Overlay -->
  <button id="scratchpadFab" class="btn btn-primary scratchpad-fab no-print" style="display:none;" onclick="app.toggleScratchpad()">✏️ 計算草稿紙</button>
  <div id="scratchpadOverlay" class="scratchpad-overlay no-print">
    <div class="scratchpad-toolbar">
      <button class="btn" onclick="app.setPenColor('#dc2626')">🔴 紅筆</button>
      <button class="btn" onclick="app.setPenColor('#1d4ed8')">🔵 藍筆</button>
      <button class="btn" onclick="app.setPenColor('#111827')">⚫ 黑筆</button>
      <button class="btn" onclick="app.clearScratchpad()">🧹 清除</button>
      <button class="btn btn-primary" onclick="app.toggleScratchpad()">✖ 關閉草稿</button>
    </div>
    <canvas id="scratchpadCanvas"></canvas>
  </div>

  <script>
    const BUILTIN_QUIZZES = /*__BUILTIN_START__*/__BUILTIN_QUIZZES_JSON__/*__BUILTIN_END__*/;
    const DEFAULT_QUIZ = BUILTIN_QUIZZES[0];
    const DEFAULT_PWD_HASH = "__DEFAULT_PWD_HASH__";

    const SUBJECT_MAP = {
      chinese: "國文",
      english: "英文",
      math: "數學",
      social: "社會",
      geography: "地理",
      civics: "公民",
      science: "自然理化"
    };

    const LABELS = ["(A)", "(B)", "(C)", "(D)"];
    const LETTERS = ["A", "B", "C", "D"];

    const app = {
      savedCustomQuizzes: [],
      currentQuizKey: DEFAULT_QUIZ ? DEFAULT_QUIZ._key : "builtin:default",
      baseQuiz: JSON.parse(JSON.stringify(DEFAULT_QUIZ)),
      quiz: JSON.parse(JSON.stringify(DEFAULT_QUIZ)),
      isRandomized: false,
      lastRandomMode: "20",
      mode: "paper",       // 'paper' | 'game'
      paperRole: "student",// 'student' | 'teacher'
      showDiffTag: false,
      theme: localStorage.getItem("quiz_theme") || "theme-classic",
      // Paper online answering state
      paperAnswers: {},    // id -> selected optIdx
      paperGraded: false,
      paperOnlyWrong: false,
      pendingAuthAction: null, // 'teacher' | 'grade'
      // Game state
      currentIdx: 0,
      gameState: {}, // id -> { attempts: 0, wrongChoices: [], solved: false, revealed: false, firstTryOk: false }
      showSummary: false,
      completedAtText: "",
      studentMeta: { cls: "", seat: "", name: "" },
      penColor: "#1d4ed8",

      async init() {
        this.loadSavedCustomQuizzes();
        await this.loadBankFromUrl();
        this.quiz = this.getInitialQuizView(this.baseQuiz);
        this.renderQuizSelect();
        this.setTheme(this.theme);
        document.getElementById("themeSelect").value = this.theme;
        this.initScratchpad();
        this.restoreProgress();
        this.renderHeader();
        this.render();
      },

      async loadBankFromUrl() {
        try {
          const bankParam = new URLSearchParams(window.location.search).get("bank");
          if (!bankParam) return;
          const resp = await fetch(bankParam);
          if (!resp.ok) return;
          const parsed = await resp.json();
          if (parsed && Array.isArray(parsed.questions) && parsed.questions.length > 0) {
            parsed.questions.forEach((q, idx) => { if (!q.id) q.id = idx + 1; });
            parsed._key = "url:" + bankParam;
            this.currentQuizKey = parsed._key;
            this.baseQuiz = JSON.parse(JSON.stringify(parsed));
            this.quiz = parsed;
          }
        } catch (e) {}
      },

      async sha256Hex(str) {
        const bytes = new TextEncoder().encode(str);
        if (window.crypto && window.crypto.subtle) {
          const buf = await window.crypto.subtle.digest("SHA-256", bytes);
          return Array.from(new Uint8Array(buf)).map(b => b.toString(16).padStart(2, "0")).join("");
        }
        // Pure-JS SHA-256 fallback for file:// insecure context
        const K = [
          0x428a2f98,0x71374491,0xb5c0fbcf,0xe9b5dba5,0x3956c25b,0x59f111f1,0x923f82a4,0xab1c5ed5,
          0xd807aa98,0x12835b01,0x243185be,0x550c7dc3,0x72be5d74,0x80deb1fe,0x9bdc06a7,0xc19bf174,
          0xe49b69c1,0xefbe4786,0x0fc19dc6,0x240ca1cc,0x2de92c6f,0x4a7484aa,0x5cb0a9dc,0x76f988da,
          0x983e5152,0xa831c66d,0xb00327c8,0xbf597fc7,0xc6e00bf3,0xd5a79147,0x06ca6351,0x14292967,
          0x27b70a85,0x2e1b2138,0x4d2c6dfc,0x53380d13,0x650a7354,0x766a0abb,0x81c2c92e,0x92722c85,
          0xa2bfe8a1,0xa81a664b,0xc24b8b70,0xc76c51a3,0xd192e819,0xd6990624,0xf40e3585,0x106aa070,
          0x19a4c116,0x1e376c08,0x2748774c,0x34b0bcb5,0x391c0cb3,0x4ed8aa4a,0x5b9cca4f,0x682e6ff3,
          0x748f82ee,0x78a5636f,0x84c87814,0x8cc70208,0x90befffa,0xa4506ceb,0xbef9a3f7,0xc67178f2
        ];
        let H = [0x6a09e667,0xbb67ae85,0x3c6ef372,0xa54ff53a,0x510e527f,0x9b05688c,0x1f83d9ab,0x5be0cd19];
        const l = bytes.length * 8;
        const padded = new Uint8Array(((bytes.length + 9 + 63) >> 6) << 6);
        padded.set(bytes);
        padded[bytes.length] = 0x80;
        const dv = new DataView(padded.buffer);
        dv.setUint32(padded.length - 4, l, false);
        const rotr = (n, x) => (x >>> n) | (x << (32 - n));
        for (let i = 0; i < padded.length; i += 64) {
          const w = new Array(64);
          for (let t = 0; t < 16; t++) w[t] = dv.getUint32(i + t * 4, false);
          for (let t = 16; t < 64; t++) {
            const s0 = rotr(7, w[t-15]) ^ rotr(18, w[t-15]) ^ (w[t-15] >>> 3);
            const s1 = rotr(17, w[t-2]) ^ rotr(19, w[t-2]) ^ (w[t-2] >>> 10);
            w[t] = (w[t-16] + s0 + w[t-7] + s1) | 0;
          }
          let [a,b,c,d,e,f,g,h] = H;
          for (let t = 0; t < 64; t++) {
            const S1 = rotr(6, e) ^ rotr(11, e) ^ rotr(25, e);
            const ch = (e & f) ^ (~e & g);
            const temp1 = (h + S1 + ch + K[t] + w[t]) | 0;
            const S0 = rotr(2, a) ^ rotr(13, a) ^ rotr(22, a);
            const maj = (a & b) ^ (a & c) ^ (b & c);
            const temp2 = (S0 + maj) | 0;
            h = g; g = f; f = e; e = (d + temp1) | 0; d = c; c = b; b = a; a = (temp1 + temp2) | 0;
          }
          H = [H[0]+a, H[1]+b, H[2]+c, H[3]+d, H[4]+e, H[5]+f, H[6]+g, H[7]+h].map(x => x | 0);
        }
        return H.map(x => (x >>> 0).toString(16).padStart(8, "0")).join("");
      },

      loadSavedCustomQuizzes() {
        try {
          const raw = localStorage.getItem("quiz_saved_banks");
          this.savedCustomQuizzes = raw ? JSON.parse(raw) : [];
          if (!Array.isArray(this.savedCustomQuizzes)) this.savedCustomQuizzes = [];
        } catch (e) {
          this.savedCustomQuizzes = [];
        }
      },

      persistSavedCustomQuizzes() {
        try {
          localStorage.setItem("quiz_saved_banks", JSON.stringify(this.savedCustomQuizzes));
        } catch (e) {}
      },

      getAllQuizzes() {
        return [...BUILTIN_QUIZZES, ...this.savedCustomQuizzes];
      },

      renderQuizSelect() {
        const sel = document.getElementById("quizSelect");
        if (!sel) return;
        const all = this.getAllQuizzes();
        const groups = {};
        all.forEach(q => {
          const isCustom = q._key && q._key.startsWith("custom:");
          const subj = SUBJECT_MAP[q.subject] || q.subject || "全科";
          const groupLabel = isCustom ? `💾 自訂題庫` : `📚 ${subj}`;
          if (!groups[groupLabel]) groups[groupLabel] = [];
          const prefix = isCustom ? "💾 " : "📚 ";
          const label = `${prefix}[${subj}] ${q.unitTitle || "未命名單元"}（${(q.questions || []).length}題）`;
          groups[groupLabel].push(`<option value="${this.escapeHtml(q._key)}">${this.escapeHtml(label)}</option>`);
        });
        sel.innerHTML = Object.entries(groups)
          .map(([gLabel, opts]) => `<optgroup label="${this.escapeHtml(gLabel)}">${opts.join("")}</optgroup>`)
          .join("");
        sel.value = this.currentQuizKey;
      },

      selectQuiz(key) {
        const found = this.getAllQuizzes().find(q => q._key === key);
        if (!found) return;
        this.currentQuizKey = found._key;
        this.baseQuiz = JSON.parse(JSON.stringify(found));
        this.quiz = this.getInitialQuizView(this.baseQuiz);
        this.isRandomized = false;
        this.resetGameState();
        this.renderHeader();
        this.render();
      },

      getInitialQuizView(base) {
        const copy = JSON.parse(JSON.stringify(base));
        const qs = copy.questions || [];
        if (qs.length <= 20) return copy;
        const tf = qs.filter(q => this.isTrueFalse(q) && !q.passage).slice(0, 5);
        const mc = qs.filter(q => !this.isTrueFalse(q) && !q.passage).slice(0, 9);
        const grpMap = new Map();
        qs.filter(q => !!q.passage).forEach(q => {
          if (!grpMap.has(q.passage)) grpMap.set(q.passage, []);
          grpMap.get(q.passage).push(q);
        });
        const grp = Array.from(grpMap.values()).slice(0, 2).flat();
        copy.questions = [...tf, ...mc, ...grp].map((q, idx) => ({ ...q, id: idx + 1 }));
        return copy;
      },

      setTheme(themeName) {
        this.theme = themeName;
        document.body.className = themeName;
        localStorage.setItem("quiz_theme", themeName);
      },

      setMode(mode) {
        this.mode = mode;
        document.getElementById("modePaperBtn").classList.toggle("active", mode === "paper");
        document.getElementById("modeGameBtn").classList.toggle("active", mode === "game");
        document.getElementById("paperView").style.display = mode === "paper" ? "block" : "none";
        document.getElementById("gameView").style.display = mode === "game" ? "block" : "none";
        this.render();
      },

      getTeacherPwdHash() {
        return localStorage.getItem("quiz_teacher_pwd_hash") || DEFAULT_PWD_HASH;
      },

      requirePassword(actionType) {
        this.pendingAuthAction = actionType;
        document.getElementById("pwdModalTitle").textContent =
          actionType === "teacher" ? "🔒 切換教師詳解卷" : "🔒 一鍵對答案（教師驗證）";
        document.getElementById("pwdInput").value = "";
        document.getElementById("pwdError").textContent = "";
        document.getElementById("pwdModal").classList.add("open");
        setTimeout(() => document.getElementById("pwdInput").focus(), 50);
      },

      closePwdModal() {
        document.getElementById("pwdModal").classList.remove("open");
        this.pendingAuthAction = null;
      },

      async submitPassword() {
        const val = document.getElementById("pwdInput").value;
        const hash = await this.sha256Hex(val);
        if (hash !== this.getTeacherPwdHash()) {
          document.getElementById("pwdError").textContent = "密碼錯誤，請再試一次。";
          return;
        }
        const action = this.pendingAuthAction;
        this.closePwdModal();
        if (action === "teacher") {
          this.paperRole = "teacher";
          this.showDiffTag = true;
          this.render();
        } else if (action === "grade") {
          this.paperGraded = true;
          this.paperOnlyWrong = false;
          this.saveProgress();
          this.renderPaper();
          this.renderMath();
          window.scrollTo({ top: 0, behavior: "smooth" });
        }
      },

      openChangePwdModal() {
        document.getElementById("newPwdInput").value = "";
        document.getElementById("confirmPwdInput").value = "";
        document.getElementById("changePwdError").textContent = "";
        document.getElementById("changePwdModal").classList.add("open");
        setTimeout(() => document.getElementById("newPwdInput").focus(), 50);
      },

      closeChangePwdModal() {
        document.getElementById("changePwdModal").classList.remove("open");
      },

      async saveNewPassword() {
        const p1 = document.getElementById("newPwdInput").value;
        const p2 = document.getElementById("confirmPwdInput").value;
        const err = document.getElementById("changePwdError");
        if (p1.length < 4) {
          err.textContent = "新密碼至少需要 4 個字元。";
          return;
        }
        if (p1 !== p2) {
          err.textContent = "兩次輸入的密碼不一致。";
          return;
        }
        const hash = await this.sha256Hex(p1);
        localStorage.setItem("quiz_teacher_pwd_hash", hash);
        this.closeChangePwdModal();
        alert("教師密碼已更新！");
      },

      setPaperRole(role) {
        if (role === "teacher" && this.paperRole !== "teacher") {
          this.requirePassword("teacher");
          return;
        }
        this.paperRole = role;
        this.showDiffTag = role === "teacher";
        this.render();
      },

      selectPaperAnswer(qId, optIdx) {
        if (this.paperGraded || this.paperRole === "teacher") return;
        this.paperAnswers[qId] = optIdx;
        this.saveProgress();
        this.renderPaper();
        this.renderMath();
      },

      gradePaper() {
        const qs = this.quiz.questions || [];
        const unanswered = qs.filter(q => typeof this.paperAnswers[q.id] !== "number").length;
        if (unanswered > 0 && !confirm(`尚有 ${unanswered} 題未作答，確定要交卷對答案嗎？`)) {
          return;
        }
        this.requirePassword("grade");
      },

      resetPaperAnswers() {
        this.paperAnswers = {};
        this.paperGraded = false;
        this.paperOnlyWrong = false;
        this.saveProgress();
        this.renderPaper();
        this.renderMath();
      },

      toggleOnlyWrong() {
        this.paperOnlyWrong = !this.paperOnlyWrong;
        this.renderPaper();
        this.renderMath();
      },

      retryWrongInGame() {
        const qs = this.quiz.questions || [];
        const wrongQs = qs.filter(q => this.paperAnswers[q.id] !== q.answerIndex);
        if (!wrongQs.length) {
          alert("太棒了！全部都答對了，沒有錯題需要重練。");
          return;
        }
        this.quiz = {
          ...this.baseQuiz,
          questions: wrongQs.map((q, idx) => ({ ...JSON.parse(JSON.stringify(q)), id: idx + 1 }))
        };
        this.isRandomized = true;
        this.resetGameState();
        this.renderHeader();
        this.setMode("game");
      },

      retryWrongFromGame() {
        const qs = this.quiz.questions || [];
        const wrongQs = qs.filter(q => !this.gameState[q.id]?.firstTryOk);
        if (!wrongQs.length) {
          alert("全部都一次答對了！");
          return;
        }
        this.quiz = {
          ...this.baseQuiz,
          questions: wrongQs.map((q, idx) => ({ ...JSON.parse(JSON.stringify(q)), id: idx + 1 }))
        };
        this.isRandomized = true;
        this.resetGameState();
        this.renderHeader();
        this.render();
      },

      toggleDiffTag(checked) {
        this.showDiffTag = checked;
        this.render();
      },

      shuffleArray(arr) {
        const copy = arr.slice();
        for (let i = copy.length - 1; i > 0; i--) {
          const j = Math.floor(Math.random() * (i + 1));
          [copy[i], copy[j]] = [copy[j], copy[i]];
        }
        return copy;
      },

      oneClickRegenerate() {
        const total = (this.baseQuiz.questions || []).length;
        const mode = (total > 20 && (!this.lastRandomMode || this.lastRandomMode === "all")) ? "20" : (this.lastRandomMode || "20");
        this.handleRandomAction(mode);
        window.scrollTo({ top: 0, behavior: "smooth" });
      },

      pickPreferUnseen(items, count, curTexts) {
        const unseen = this.shuffleArray(items.filter(q => !curTexts.has(q.question)));
        const seen = this.shuffleArray(items.filter(q => curTexts.has(q.question)));
        return [...unseen, ...seen].slice(0, count);
      },

      handleRandomAction(action) {
        if (!action) return;
        if (action === "reset") {
          this.lastRandomMode = "20";
          this.quiz = this.getInitialQuizView(this.baseQuiz);
          this.isRandomized = false;
          this.resetGameState();
          this.renderHeader();
          this.render();
          return;
        }
        this.lastRandomMode = action;
        const curTexts = new Set((this.quiz.questions || []).map(q => q.question));
        const sourceQs = JSON.parse(JSON.stringify(this.baseQuiz.questions || []));
        // Group questions by passage so passage-group questions stay together
        const units = [];
        const passageMap = new Map();
        sourceQs.forEach(q => {
          if (q.passage) {
            if (!passageMap.has(q.passage)) {
              const grp = { type: "group", items: [] };
              passageMap.set(q.passage, grp);
              units.push(grp);
            }
            passageMap.get(q.passage).items.push(q);
          } else {
            units.push({ type: "single", items: [q] });
          }
        });

        let picked = [];
        if (action === "20" && sourceQs.length >= 20) {
          const tfPool = sourceQs.filter(q => this.isTrueFalse(q) && !q.passage);
          const mcPool = sourceQs.filter(q => !this.isTrueFalse(q) && !q.passage);
          const grpUnits = units.filter(u => u.type === "group");
          const unseenGrps = this.shuffleArray(grpUnits.filter(u => u.items.some(q => !curTexts.has(q.question))));
          const seenGrps = this.shuffleArray(grpUnits.filter(u => u.items.every(q => curTexts.has(q.question))));
          const pickedGrps = [...unseenGrps, ...seenGrps].slice(0, 2).flatMap(u => u.items);
          const tfPicked = this.pickPreferUnseen(tfPool, 5, curTexts);
          const mcPicked = this.pickPreferUnseen(mcPool, 9, curTexts);
          picked = [...tfPicked, ...mcPicked, ...pickedGrps];
        } else {
          const shuffledUnits = this.shuffleArray(units);
          if (action === "all") {
            shuffledUnits.forEach(u => { picked = picked.concat(u.items); });
          } else {
            const targetCount = Math.min(parseInt(action, 10) || 10, sourceQs.length);
            for (const u of shuffledUnits) {
              if (picked.length >= targetCount) break;
              if (picked.length + u.items.length <= targetCount) {
                picked = picked.concat(u.items);
              }
            }
            if (picked.length < targetCount) {
              const pickedSet = new Set(picked);
              for (const u of shuffledUnits) {
                for (const item of u.items) {
                  if (!pickedSet.has(item) && picked.length < targetCount) {
                    picked.push(item);
                    pickedSet.add(item);
                  }
                }
              }
            }
          }
        }

        // Re-order so TF -> MC -> Group stay grouped cleanly, shuffle non-TF options, and renumber
        const tf = picked.filter(q => this.isTrueFalse(q) && !q.passage);
        const mc = picked.filter(q => !this.isTrueFalse(q) && !q.passage);
        const grp = picked.filter(q => !!q.passage);
        const finalQs = [...tf, ...mc, ...grp].map((q, idx) => {
          const item = { ...q, id: idx + 1 };
          if (!this.isTrueFalse(item) && Array.isArray(item.options) && item.options.length > 2) {
            const correctText = item.options[item.answerIndex];
            const shuffledOpts = this.shuffleArray(item.options);
            const newAnsIdx = shuffledOpts.indexOf(correctText);
            item.options = shuffledOpts;
            item.answerIndex = newAnsIdx;
            if (item.explanation) {
              item.explanation = item.explanation.replace(/答案為\s*\([A-D]\)/g, `答案為 ${LABELS[newAnsIdx]}`);
            }
          }
          return item;
        });

        this.quiz = {
          ...this.baseQuiz,
          questions: finalQs
        };
        this.isRandomized = true;
        this.resetGameState();
        this.renderHeader();
        this.render();
      },

      speakText(text) {
        if (!("speechSynthesis" in window)) return;
        window.speechSynthesis.cancel();
        const utt = new SpeechSynthesisUtterance(text);
        utt.lang = "en-US";
        utt.rate = 0.92;
        window.speechSynthesis.speak(utt);
      },

      ttsBtnHtml(text) {
        if (this.quiz.subject !== "english") return "";
        const safe = this.escapeHtml(text).replace(/'/g, "&#39;").replace(/"/g, "&quot;");
        return `<button type="button" class="tts-btn no-print" title="朗讀英文" onclick="event.stopPropagation(); app.speakText('${safe}')">🔊</button>`;
      },

      saveProgress() {
        try {
          sessionStorage.setItem("quiz_progress_" + this.currentQuizKey, JSON.stringify({
            paperAnswers: this.paperAnswers,
            paperGraded: this.paperGraded,
            gameState: this.gameState,
            currentIdx: this.currentIdx
          }));
        } catch (e) {}
      },

      restoreProgress() {
        this.resetGameState();
        try {
          const raw = sessionStorage.getItem("quiz_progress_" + this.currentQuizKey);
          if (!raw) return;
          const saved = JSON.parse(raw);
          if (saved.paperAnswers) this.paperAnswers = saved.paperAnswers;
          if (typeof saved.paperGraded === "boolean") this.paperGraded = saved.paperGraded;
          if (saved.gameState) this.gameState = saved.gameState;
          if (typeof saved.currentIdx === "number") this.currentIdx = saved.currentIdx;
        } catch (e) {}
      },

      initScratchpad() {
        const canvas = document.getElementById("scratchpadCanvas");
        if (!canvas) return;
        const ctx = canvas.getContext("2d");
        const resize = () => {
          canvas.width = window.innerWidth;
          canvas.height = window.innerHeight;
        };
        resize();
        window.addEventListener("resize", resize);
        let drawing = false;
        const getPos = (e) => {
          const t = e.touches ? e.touches[0] : e;
          return { x: t.clientX, y: t.clientY };
        };
        const start = (e) => {
          drawing = true;
          const p = getPos(e);
          ctx.beginPath();
          ctx.moveTo(p.x, p.y);
          ctx.strokeStyle = this.penColor;
          ctx.lineWidth = 3;
          ctx.lineCap = "round";
        };
        const move = (e) => {
          if (!drawing) return;
          e.preventDefault();
          const p = getPos(e);
          ctx.lineTo(p.x, p.y);
          ctx.stroke();
        };
        const stop = () => { drawing = false; };
        canvas.addEventListener("mousedown", start);
        canvas.addEventListener("mousemove", move);
        window.addEventListener("mouseup", stop);
        canvas.addEventListener("touchstart", start, { passive: false });
        canvas.addEventListener("touchmove", move, { passive: false });
        window.addEventListener("touchend", stop);
      },

      toggleScratchpad() {
        document.getElementById("scratchpadOverlay").classList.toggle("open");
      },

      setPenColor(c) { this.penColor = c; },

      clearScratchpad() {
        const c = document.getElementById("scratchpadCanvas");
        if (c) c.getContext("2d").clearRect(0, 0, c.width, c.height);
      },

      renderHeader() {
        const subj = SUBJECT_MAP[this.quiz.subject] || this.quiz.subject || "全科";
        document.getElementById("subjectBadge").textContent = subj;
        const randTag = this.isRandomized ? `（🎲 隨機 ${this.quiz.questions.length} 題）` : "";
        document.getElementById("unitTitleTop").textContent = (this.quiz.unitTitle || "未命名單元") + randTag;
        const fab = document.getElementById("scratchpadFab");
        if (fab) {
          const needPad = this.quiz.subject === "math" || this.quiz.subject === "science";
          fab.style.display = needPad ? "inline-flex" : "none";
        }
      },

      isTrueFalse(q) {
        if (q.questionType === "tf") return true;
        return Array.isArray(q.options) && q.options.length === 2;
      },

      getAnswerDisplay(q) {
        if (this.isTrueFalse(q)) {
          return q.answerIndex === 0 ? "O" : "X";
        }
        return LETTERS[q.answerIndex] || "?";
      },

      renderMath() {
        if (typeof renderMathInElement === "function") {
          try {
            renderMathInElement(document.body, {
              delimiters: [
                { left: "$$", right: "$$", display: true },
                { left: "$", right: "$", display: false }
              ],
              throwOnError: false
            });
          } catch (e) {}
        }
      },

      render() {
        if (this.mode === "paper") {
          this.renderPaper();
        } else {
          this.renderGame();
        }
        this.renderMath();
      },

      escapeHtml(str) {
        return String(str || "")
          .replace(/&/g, "&amp;")
          .replace(/</g, "&lt;")
          .replace(/>/g, "&gt;");
      },

      renderPaper() {
        const isTeacher = this.paperRole === "teacher";
        const isGraded = !isTeacher && this.paperGraded;
        const qs = this.quiz.questions || [];
        const ptsEach = qs.length > 0 ? +(100 / qs.length).toFixed(1) : 0;
        const answeredCount = qs.filter(q => typeof this.paperAnswers[q.id] === "number").length;

        let correctCount = 0;
        if (isGraded) {
          correctCount = qs.filter(q => this.paperAnswers[q.id] === q.answerIndex).length;
        }
        const totalScore = qs.length > 0 ? Math.round((correctCount / qs.length) * 100) : 0;

        let html = `
          <div class="subtoolbar no-print">
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              <div class="segmented">
                <button class="${!isTeacher ? "active" : ""}" onclick="app.setPaperRole('student')">👩‍🎓 學生線上作答卷</button>
                <button class="${isTeacher ? "active" : ""}" onclick="app.setPaperRole('teacher')">👨‍🏫 教師詳解卷</button>
              </div>
              <label style="font-size:0.86rem;color:var(--text-muted);display:inline-flex;align-items:center;gap:4px;cursor:pointer;">
                <input type="checkbox" ${this.showDiffTag ? "checked" : ""} onchange="app.toggleDiffTag(this.checked)" />
                顯示難度標籤
              </label>
            </div>
            <div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">
              ${isTeacher ? `<button class="btn" onclick="app.openChangePwdModal()">🔑 變更密碼</button>` : ""}
              ${!isTeacher && !isGraded ? `<button class="btn btn-primary" onclick="app.gradePaper()">🔒 一鍵對答案（${answeredCount}/${qs.length}）</button>` : ""}
              ${!isTeacher && isGraded ? `<button class="btn" onclick="app.resetPaperAnswers()">🔄 清空重寫</button>` : ""}
              <button class="btn" onclick="window.print()">🖨️ 列印／另存 PDF</button>
            </div>
          </div>
          <div class="paper">
            <div class="paper-header">
              <h1>${this.escapeHtml(this.quiz.unitTitle)} 隨堂測驗卷（${isTeacher ? "教師詳解卷" : "學生卷"}）</h1>
              <div class="paper-meta">總題數：${qs.length} 題　｜　配分：每題 ${ptsEach} 分，共 100 分</div>
            </div>
        `;

        if (isGraded) {
          const wrongCount = qs.length - correctCount;
          html += `
            <div class="grade-banner no-print">
              <div>
                <div style="font-size:1.25rem;font-weight:800;color:var(--accent);">批改結果：${totalScore} 分（答對 ${correctCount} / ${qs.length} 題）</div>
                <div style="font-size:0.88rem;color:var(--text-muted);">下方已標示每題對錯，並自動展開解析與課本出處。</div>
              </div>
              <div style="display:flex;gap:8px;flex-wrap:wrap;">
                ${wrongCount > 0 ? `<button class="btn" onclick="app.toggleOnlyWrong()">${this.paperOnlyWrong ? "📋 顯示全部題目" : `🔍 只看錯題（${wrongCount} 題）`}</button>` : ""}
                ${wrongCount > 0 ? `<button class="btn btn-primary" onclick="app.retryWrongInGame()">🎯 錯題重練（進闖關）</button>` : ""}
                <button class="btn" onclick="app.resetPaperAnswers()">🔄 重新作答</button>
              </div>
            </div>
          `;
        }

        if (isTeacher && qs.length > 0) {
          html += `<div style="font-weight:700;margin-bottom:6px;">【解答速查表】</div>`;
          const perRow = Math.min(10, qs.length);
          html += `<table class="ans-table">`;
          for (let start = 0; start < qs.length; start += perRow) {
            const slice = qs.slice(start, start + perRow);
            html += `<tr>`;
            slice.forEach(q => { html += `<th>${q.id}</th>`; });
            html += `</tr><tr>`;
            slice.forEach(q => { html += `<td>${this.getAnswerDisplay(q)}</td>`; });
            html += `</tr>`;
          }
          html += `</table>`;
        }

        // Group into sections: 是非題, 單選題, 題組題
        const tfQs = qs.filter(q => this.isTrueFalse(q) && !q.passage);
        const mcQs = qs.filter(q => !this.isTrueFalse(q) && !q.passage);
        const groupQs = qs.filter(q => !!q.passage);

        const sections = [];
        if (tfQs.length) sections.push({ title: `是非題（共 ${tfQs.length} 題）`, list: tfQs });
        if (mcQs.length) sections.push({ title: `單選題（共 ${mcQs.length} 題）`, list: mcQs });
        if (groupQs.length) sections.push({ title: `題組題（共 ${groupQs.length} 題）`, list: groupQs });

        const cnNums = ["一", "二", "三", "四"];
        sections.forEach((sec, sIdx) => {
          const visibleList = (isGraded && this.paperOnlyWrong)
            ? sec.list.filter(q => this.paperAnswers[q.id] !== q.answerIndex)
            : sec.list;
          if (!visibleList.length) return;

          html += `<div class="section-title">${cnNums[sIdx] || (sIdx + 1)}、${sec.title}</div>`;

          // Group consecutive questions sharing the same passage
          const chunks = [];
          visibleList.forEach(q => {
            if (q.passage) {
              const last = chunks[chunks.length - 1];
              if (last && last.passage === q.passage) {
                last.items.push(q);
              } else {
                chunks.push({ passage: q.passage, items: [q] });
              }
            } else {
              chunks.push({ passage: null, items: [q] });
            }
          });

          const renderQuestionBlock = (q) => {
            const ansText = this.getAnswerDisplay(q);
            const userChoice = this.paperAnswers[q.id];
            const hasUserChoice = typeof userChoice === "number";
            const isCorrect = hasUserChoice && userChoice === q.answerIndex;

            let blank = "（　）";
            if (isTeacher) {
              blank = `（ ${ansText} ）`;
            } else if (isGraded) {
              const userText = hasUserChoice ? (this.isTrueFalse(q) ? (userChoice === 0 ? "O" : "X") : LETTERS[userChoice]) : "未作答";
              blank = isCorrect
                ? `<span style="color:var(--success);">（✓ ${userText}）</span>`
                : `<span style="color:var(--danger);">（✕ ${userText} → 正解 ${ansText}）</span>`;
            } else if (hasUserChoice) {
              const userText = this.isTrueFalse(q) ? (userChoice === 0 ? "O" : "X") : LETTERS[userChoice];
              blank = `<span style="color:var(--accent);">（ ${userText} ）</span>`;
            }

            const diffBadge = this.showDiffTag && q.type ? `<span class="badge" style="margin-left:6px;">${this.escapeHtml(q.type)}</span>` : "";

            let qHtml = `<div class="q-block">`;
            qHtml += `<div class="q-stem"><span class="q-blank">${blank}</span> ${q.id}. ${this.escapeHtml(q.question)}${this.ttsBtnHtml(q.question)}${diffBadge}</div>`;

            if (!isTeacher) {
              qHtml += `<div class="paper-opt-row">`;
              q.options.forEach((opt, i) => {
                let cls = "paper-opt-btn";
                if (isGraded) {
                  if (i === q.answerIndex) cls += " graded-ok";
                  else if (userChoice === i) cls += " graded-wrong";
                } else if (userChoice === i) {
                  cls += " selected";
                }
                const prefix = this.isTrueFalse(q) ? "" : `<strong>${LABELS[i]}</strong>`;
                qHtml += `
                  <button class="${cls}" ${isGraded ? "disabled" : ""} onclick="app.selectPaperAnswer(${q.id}, ${i})">
                    ${prefix}<span>${this.escapeHtml(opt)}${this.ttsBtnHtml(opt)}</span>
                  </button>
                `;
              });
              qHtml += `</div>`;
            } else if (!this.isTrueFalse(q)) {
              qHtml += `<div class="q-options">`;
              q.options.forEach((opt, i) => {
                qHtml += `<div>${LABELS[i]} ${this.escapeHtml(opt)}</div>`;
              });
              qHtml += `</div>`;
            }

            if (isTeacher || isGraded) {
              const fullAns = this.isTrueFalse(q) ? ansText : `${LABELS[q.answerIndex]} ${this.escapeHtml(q.options[q.answerIndex] || "")}`;
              qHtml += `
                <div class="teacher-box">
                  <div class="ans-line">【正確答案】${fullAns}</div>
                  <div class="hint-line">• 提示一（審題關鍵）：${this.escapeHtml(q.hint1)}</div>
                  <div class="hint-line">• 提示二（解題線索）：${this.escapeHtml(q.hint2)}</div>
                  <div class="exp-line">• 詳解與出處：${this.escapeHtml(q.explanation)}</div>
                </div>
              `;
            }
            qHtml += `</div>`;
            return qHtml;
          };

          chunks.forEach(chunk => {
            if (chunk.passage) {
              html += `<div class="passage-group-layout">`;
              html += `<div class="passage-box">${this.escapeHtml(chunk.passage)}</div>`;
              html += `<div>${chunk.items.map(renderQuestionBlock).join("")}</div>`;
              html += `</div>`;
            } else {
              html += chunk.items.map(renderQuestionBlock).join("");
            }
          });
        });

        if (!isTeacher) {
          html += `
            <div class="paper-actions-bottom no-print">
              ${!isGraded
                ? `<button class="btn btn-primary" style="padding:10px 24px;font-size:1rem;" onclick="app.gradePaper()">🔒 交卷・一鍵對答案（已答 ${answeredCount} / ${qs.length} 題）</button>`
                : `<button class="btn btn-primary" style="padding:10px 24px;font-size:1rem;" onclick="app.resetPaperAnswers()">🔄 清空答案・重新作答</button>`
              }
            </div>
          `;
        }

        html += `</div>`;
        document.getElementById("paperView").innerHTML = html;
      },

      resetGameState() {
        this.paperAnswers = {};
        this.paperGraded = false;
        this.currentIdx = 0;
        this.showSummary = false;
        this.gameState = {};
        (this.quiz.questions || []).forEach(q => {
          this.gameState[q.id] = {
            attempts: 0,
            wrongChoices: [],
            solved: false,
            revealed: false,
            firstTryOk: false
          };
        });
      },

      selectOption(qId, optIdx) {
        const q = this.quiz.questions.find(item => item.id === qId);
        const st = this.gameState[qId];
        if (!q || !st || st.solved || st.revealed) return;

        st.attempts += 1;
        if (optIdx === q.answerIndex) {
          st.solved = true;
          if (st.attempts === 1) st.firstTryOk = true;
        } else {
          if (!st.wrongChoices.includes(optIdx)) {
            st.wrongChoices.push(optIdx);
          }
        }
        this.saveProgress();
        this.renderGame();
        this.renderMath();
      },

      revealAnswer(qId) {
        const st = this.gameState[qId];
        if (!st) return;
        st.revealed = true;
        this.saveProgress();
        this.renderGame();
        this.renderMath();
      },

      goQuestion(idx) {
        this.showSummary = false;
        this.currentIdx = idx;
        this.saveProgress();
        this.renderGame();
        this.renderMath();
      },

      openSummary() {
        this.showSummary = true;
        this.completedAtText = new Date().toLocaleString("zh-TW", { hour12: false });
        this.renderGame();
      },

      updateStudentMeta(field, val) {
        this.studentMeta[field] = val;
        const preview = document.getElementById("certStudentDisplay");
        if (preview) {
          const parts = [this.studentMeta.cls, this.studentMeta.seat ? this.studentMeta.seat + "號" : "", this.studentMeta.name].filter(Boolean);
          preview.textContent = parts.length ? parts.join(" ／ ") : "（未填寫學生資訊）";
        }
      },

      renderGame() {
        const qs = this.quiz.questions || [];
        if (!qs.length) {
          document.getElementById("gameView").innerHTML = `<div class="paper">目前題庫沒有題目。</div>`;
          return;
        }

        const completedCount = qs.filter(q => this.gameState[q.id]?.solved || this.gameState[q.id]?.revealed).length;
        const firstTryCount = qs.filter(q => this.gameState[q.id]?.firstTryOk).length;
        const pct = Math.round((completedCount / qs.length) * 100);

        let navHtml = `<div class="nav-pills">`;
        qs.forEach((q, idx) => {
          const st = this.gameState[q.id];
          let cls = "nav-pill";
          if (!this.showSummary && idx === this.currentIdx) cls += " current";
          if (st.solved && st.firstTryOk) cls += " ok";
          else if (st.solved || st.revealed || st.wrongChoices.length > 0) cls += " wrong";
          navHtml += `<button class="${cls}" onclick="app.goQuestion(${idx})">${q.id}</button>`;
        });
        navHtml += `</div>`;

        if (this.showSummary) {
          const score = Math.round((firstTryCount / qs.length) * 100);
          const wrongGameCount = qs.length - firstTryCount;
          const byType = {};
          qs.forEach(q => {
            const t = q.type || "一般";
            if (!byType[t]) byType[t] = { total: 0, ok: 0 };
            byType[t].total += 1;
            if (this.gameState[q.id]?.firstTryOk) byType[t].ok += 1;
          });

          let breakdown = Object.entries(byType).map(([k, v]) =>
            `<div class="badge" style="padding:6px 12px;font-size:0.9rem;">${this.escapeHtml(k)}：${v.ok} / ${v.total} 題一次答對</div>`
          ).join(" ");

          const metaParts = [this.studentMeta.cls, this.studentMeta.seat ? this.studentMeta.seat + "號" : "", this.studentMeta.name].filter(Boolean);
          const metaDisplay = metaParts.length ? metaParts.join(" ／ ") : "（未填寫學生資訊）";

          document.getElementById("gameView").innerHTML = `
            <div class="paper">
              <div class="game-status">
                <strong>📊 闖關結算報告</strong>
                <div style="display:flex;gap:8px;flex-wrap:wrap;">
                  ${wrongGameCount > 0 ? `<button class="btn btn-primary" onclick="app.retryWrongFromGame()">🎯 只重練錯題（${wrongGameCount} 題）</button>` : ""}
                  <button class="btn" onclick="app.resetGameState(); app.saveProgress(); app.render();">🔄 重新挑戰全卷</button>
                </div>
              </div>
              <div class="progress-wrap"><div class="progress-fill" style="width:${pct}%"></div></div>
              ${navHtml}
              <div style="text-align:center;padding:14px 10px;">
                <div class="cert-card">
                  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:8px;">
                    <span class="badge">🏅 過關成績卡</span>
                    <span style="font-size:0.82rem;color:var(--text-muted);">完成時間：${this.escapeHtml(this.completedAtText)}</span>
                  </div>
                  <div style="font-weight:700;font-size:1.05rem;margin-bottom:6px;">${this.escapeHtml(this.quiz.unitTitle)}</div>
                  <div id="certStudentDisplay" style="font-size:0.95rem;color:var(--accent);font-weight:700;margin-bottom:10px;">${this.escapeHtml(metaDisplay)}</div>
                  <div style="display:flex;gap:6px;flex-wrap:wrap;margin-bottom:10px;" class="no-print">
                    <input type="text" placeholder="班級" value="${this.escapeHtml(this.studentMeta.cls)}" oninput="app.updateStudentMeta('cls', this.value)" style="flex:1;min-width:80px;padding:6px 8px;border:1px solid var(--border);border-radius:6px;" />
                    <input type="text" placeholder="座號" value="${this.escapeHtml(this.studentMeta.seat)}" oninput="app.updateStudentMeta('seat', this.value)" style="width:72px;padding:6px 8px;border:1px solid var(--border);border-radius:6px;" />
                    <input type="text" placeholder="姓名（截圖交作業用）" value="${this.escapeHtml(this.studentMeta.name)}" oninput="app.updateStudentMeta('name', this.value)" style="flex:1.4;min-width:120px;padding:6px 8px;border:1px solid var(--border);border-radius:6px;" />
                  </div>
                  <div style="font-size:2.3rem;font-weight:800;color:var(--accent);text-align:center;">${score} 分</div>
                  <div style="color:var(--text-muted);text-align:center;margin:4px 0 12px;">一次答對 ${firstTryCount} / ${qs.length} 題（完成度 ${completedCount}/${qs.length}）</div>
                  <div style="display:flex;justify-content:center;gap:6px;flex-wrap:wrap;">${breakdown}</div>
                </div>
                <button class="btn btn-primary" onclick="app.goQuestion(0)">回第 1 題檢視詳解</button>
              </div>
            </div>
          `;
          return;
        }

        const q = qs[this.currentIdx];
        const st = this.gameState[q.id];
        const done = st.solved || st.revealed;

        let html = `
          <div class="paper">
            <div class="game-status">
              <div>
                <strong>第 ${this.currentIdx + 1} / ${qs.length} 題</strong>
                <span class="badge" style="margin-left:6px;">${this.escapeHtml(q.type || "單選")}</span>
                <span class="badge">${this.isTrueFalse(q) ? "是非題" : "選擇題"}</span>
              </div>
              <div style="display:flex;gap:8px;align-items:center;">
                <span style="font-size:0.88rem;color:var(--text-muted);">一次答對：${firstTryCount} 題</span>
                <button class="btn" onclick="app.openSummary()">📊 結算</button>
              </div>
            </div>
            <div class="progress-wrap"><div class="progress-fill" style="width:${pct}%"></div></div>
            ${navHtml}
        `;

        if (q.passage) {
          html += `<div class="passage-box">${this.escapeHtml(q.passage)}</div>`;
        }

        html += `<div class="q-stem" style="font-size:1.12rem;margin:10px 0 14px;">${q.id}. ${this.escapeHtml(q.question)}${this.ttsBtnHtml(q.question)}</div>`;

        q.options.forEach((opt, i) => {
          let cls = "opt-btn";
          if (done && i === q.answerIndex) cls += " is-correct";
          else if (st.wrongChoices.includes(i)) cls += " is-wrong";
          const prefix = this.isTrueFalse(q) ? "" : `<strong>${LABELS[i]}</strong>`;
          html += `
            <button class="${cls}" ${done ? "disabled" : ""} onclick="app.selectOption(${q.id}, ${i})">
              ${prefix}<span>${this.escapeHtml(opt)}${this.ttsBtnHtml(opt)}</span>
            </button>
          `;
        });

        // Three-step scaffolding
        if (!done && st.attempts >= 1) {
          html += `<div class="scaffold-card scaffold-h1"><strong>💡 第一層提示（審題關鍵）：</strong>${this.escapeHtml(q.hint1)}</div>`;
        }
        if (!done && st.attempts >= 2) {
          html += `
            <div class="scaffold-card scaffold-h2">
              <div><strong>🔍 第二層提示（解題線索）：</strong>${this.escapeHtml(q.hint2)}</div>
              <div style="margin-top:8px;">
                <button class="btn" onclick="app.revealAnswer(${q.id})">直接看完整詳解</button>
              </div>
            </div>
          `;
        }
        if (done) {
          const statusTitle = st.solved
            ? (st.firstTryOk ? "🎉 一次答對！" : "✅ 訂正成功！")
            : "📖 已顯示解答";
          html += `
            <div class="scaffold-card scaffold-exp">
              <div style="font-weight:700;margin-bottom:4px;">${statusTitle}</div>
              <div>${this.escapeHtml(q.explanation)}</div>
            </div>
          `;
        }

        html += `
          <div class="game-footer">
            <button class="btn" ${this.currentIdx === 0 ? "disabled" : ""} onclick="app.goQuestion(${this.currentIdx - 1})">← 上一題</button>
            ${this.currentIdx < qs.length - 1
              ? `<button class="btn btn-primary" onclick="app.goQuestion(${this.currentIdx + 1})">下一題 →</button>`
              : `<button class="btn btn-primary" onclick="app.openSummary()">查看結算成績 →</button>`
            }
          </div>
          </div>
        `;
        document.getElementById("gameView").innerHTML = html;
      },

      openImportModal() {
        document.getElementById("importError").textContent = "";
        this.renderSavedCustomList();
        document.getElementById("importModal").classList.add("open");
      },

      renderSavedCustomList() {
        const box = document.getElementById("savedCustomList");
        if (!box) return;
        if (!this.savedCustomQuizzes.length) {
          box.innerHTML = "";
          return;
        }
        box.innerHTML = `<div style="font-weight:700;margin-bottom:4px;">💾 已保存於本機瀏覽器的題庫：</div>` +
          this.savedCustomQuizzes.map(q => `
            <div style="display:flex;justify-content:space-between;align-items:center;padding:4px 8px;background:var(--bg-subtle);border:1px solid var(--border);border-radius:6px;margin-bottom:4px;">
              <span>${this.escapeHtml(q.unitTitle || "未命名單元")}（${(q.questions || []).length}題）</span>
              <button class="btn" style="padding:2px 8px;font-size:0.78rem;" onclick="app.deleteCustomQuiz('${this.escapeHtml(q._key)}')">🗑️ 刪除</button>
            </div>
          `).join("");
      },

      deleteCustomQuiz(key) {
        this.savedCustomQuizzes = this.savedCustomQuizzes.filter(q => q._key !== key);
        this.persistSavedCustomQuizzes();
        if (this.currentQuizKey === key && DEFAULT_QUIZ) {
          this.selectQuiz(DEFAULT_QUIZ._key);
        }
        this.renderQuizSelect();
        this.renderSavedCustomList();
      },

      closeImportModal() {
        document.getElementById("importModal").classList.remove("open");
      },

      handleFileSelect(event) {
        const file = event.target.files[0];
        if (!file) return;
        const reader = new FileReader();
        reader.onload = (e) => {
          document.getElementById("jsonPasteArea").value = e.target.result;
        };
        reader.readAsText(file, "utf-8");
      },

      importFromText() {
        const raw = document.getElementById("jsonPasteArea").value.trim();
        const errEl = document.getElementById("importError");
        if (!raw) {
          errEl.textContent = "請先選擇 JSON 檔案或貼上 JSON 內容。";
          return;
        }
        try {
          const parsed = JSON.parse(raw);
          if (!parsed || !Array.isArray(parsed.questions) || parsed.questions.length === 0) {
            throw new Error("JSON 必須包含非空的 questions 陣列。");
          }
          parsed.questions.forEach((q, idx) => {
            if (!q.question || !Array.isArray(q.options) || typeof q.answerIndex !== "number") {
              throw new Error(`第 ${idx + 1} 題缺少 question、options 或 answerIndex。`);
            }
            if (!q.id) q.id = idx + 1;
          });
          const key = "custom:" + (parsed.unitTitle || "untitled") + "_" + Date.now();
          parsed._key = key;
          // Replace if same unitTitle already saved, or append
          const existingIdx = this.savedCustomQuizzes.findIndex(q => q.unitTitle === parsed.unitTitle);
          if (existingIdx >= 0) {
            parsed._key = this.savedCustomQuizzes[existingIdx]._key;
            this.savedCustomQuizzes[existingIdx] = JSON.parse(JSON.stringify(parsed));
          } else {
            this.savedCustomQuizzes.push(JSON.parse(JSON.stringify(parsed)));
          }
          this.persistSavedCustomQuizzes();
          this.currentQuizKey = parsed._key;
          this.baseQuiz = JSON.parse(JSON.stringify(parsed));
          this.quiz = parsed;
          this.isRandomized = false;
          this.renderQuizSelect();
          this.resetGameState();
          this.renderHeader();
          this.closeImportModal();
          this.render();
        } catch (err) {
          errEl.textContent = "格式錯誤：" + err.message;
        }
      },

      resetDefault() {
        if (!DEFAULT_QUIZ) return;
        this.selectQuiz(DEFAULT_QUIZ._key);
        this.closeImportModal();
      },

      exportStandaloneHtml() {
        try {
          let docStr = "<!DOCTYPE html>\n" + document.documentElement.outerHTML;
          const payload = JSON.stringify([this.quiz]);
          docStr = docStr.replace(
            /\/\*__BUILTIN_START__\*\/[\s\S]*?\/\*__BUILTIN_END__\*\//,
            "/*__BUILTIN_START__*/" + payload + "/*__BUILTIN_END__*/"
          );
          docStr = docStr.replace(/<div id="paperView">[\s\S]*?<\/div>\s*<div id="gameView"[\s\S]*?<\/div>/, '<div id="paperView"></div>\n    <div id="gameView" style="display:none;"></div>');
          const blob = new Blob([docStr], { type: "text/html;charset=utf-8" });
          const url = URL.createObjectURL(blob);
          const a = document.createElement("a");
          a.href = url;
          a.download = (this.quiz.unitTitle || "quiz") + "_獨立測驗卷.html";
          document.body.appendChild(a);
          a.click();
          document.body.removeChild(a);
          URL.revokeObjectURL(url);
        } catch (err) {
          alert("匯出失敗：" + err.message);
        }
      }
    };

    window.app = app;
    window.addEventListener("DOMContentLoaded", () => app.init());
  </script>
</body>
</html>
"""

final_html = html_template.replace("__BUILTIN_QUIZZES_JSON__", builtin_quizzes_json).replace("__DEFAULT_PWD_HASH__", DEFAULT_PWD_HASH)
with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(final_html)

print("Generated HTML:", OUT_HTML, "size:", os.path.getsize(OUT_HTML))
