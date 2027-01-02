# AGENTS.md

給在這個資料夾工作的 AI 代理（Claude Code、Codex 等）。這裡只放**長期有效的規則**；目前進度、發布網址、待辦寫在 `交接.md`（只在本機，不進 git），開工前一併讀過。

## 一律用繁體中文

回覆、文件、commit 訊息、網站內容都用繁體中文（台灣用語）。高中教程的 OCR 是簡體，轉寫時改成繁體。

## 專案是什麼

給台灣數學教育圈的競賽數學知識平台。重點是證明寫作與思路，不做按鈕式測驗。

- 四大領域：A 代數、N 數論、C 組合、G 幾何；單元編號如 `G-4-3`。G 分為綜合法（G-1～G-6）、計算法（G-7、G-8）、立體（G-9）、不等式（G-10）。
- 難度四級：C 最基礎、B 偏低、A 有難度、S 挑戰。依解法複雜度估計；評級不能假設學生會做大數計算。
- 年級、課綱只當輕量標籤（`data/curriculum.txt`）。
- 一題可多解，每個解法連到用到的單元，單元頁自動產生反向連結並標「另有他解」。也可依考卷（比賽、年份）瀏覽。
- 幾何題附可拖動的互動圖，輔助線、輔助圓用按鈕切換；另有畫板讓學生自己畫線、畫圓、量角度。
- 網站分兩站：競賽站（現在做）與基礎大眾站（之後再做）。

## 著作權（一定要遵守）

網站會公開。

- 講解、定理說明、證明、詳解**一律用自己的話重寫**，不逐字翻譯或照抄原書。
- 題目敘述可以翻譯，但要標出處：比賽名稱、年份、題號，以及資料來源（書名、講次、題號）。
- 掃描書、OCR、講義原文（含 `教大講義/`）、官方 PDF 原檔只留在本機。**不要改動 `.gitignore` 的排除規則**，也不要把這些檔案加進 git。
- 原題庫的原文公式可能失真，放進單元頁前先對照官方 PDF 改寫成正確的 LaTeX。

## 寫作風格（使用者指定）

- 從最小的情形開始：二次 → 三次 → 看出規律 → 一般式，不要直接丟一般式。
- 每個例子要有完整題目情境，不寫只有懂的人才看得懂的片段。
- 連續推導寫成同一個 `aligned`，等號對齊。
- 標題裡的數學也用 `$…$`，不用 Unicode 上下標。
- 組合、排列用台灣寫法 $\mathrm C^n_k$、$\mathrm P^n_k$（總數在上、取幾個在下），不用大陸的 $\mathrm C_n^k$。
- 領域 C 一律叫「組合」，不叫「計數」。
- 詳解不要壓縮：分「第 1 步、第 2 步」寫，每步先說要做什麼、為什麼，能先做一個有數字的小例子就先做。
- 「顯然／易知／同理」一律寫成 `⟦顯然｜拆解⟧`，網頁上顯示 ▼ 可展開。
- 同一系列的講義、詳解一律沿用上一份的版面（本機的 AIME 上課講義用 `tools/build_aime.py` 的樣式），不要另做一套風格。
- 書本編譯的完整規範在 `docs/書本編譯規範.md`，動 `data/books/`、`data/units/` 前必讀。

## 公開頁面的文字（使用者指定）

- `school/` 與首頁是給不熟數學和學制的家長看的，多數考慮申請國外大學。字要少，一眼看得懂，版面對齊。
- 查不到、沒公布、還沒確認的東西**不要放上網站**，整項拿掉，查證狀況寫在 `交接.md` 或 `docs/`。估計的內容只用一句短話標明。
- 學習站與進度總覽的單元、章、節名稱以學校英文名為主，下面小字附中文（共用函式 `duo`）；章節頁列出對應的台灣章節並可點過去。
- 學習站選單：上排選 G7／G8／G9，下排選 Pre-Honors／Honors，章節旁標 `W1` 這類週次。
- 大改版後，用不熟內容的家長角度實際點過一遍再交。

## 檔案配置

| 位置 | 內容 |
|---|---|
| `math-map.html` | 網站本體（單元地圖、書本、AMC 課程、依考卷、畫板）。`index.html` 轉到這裡；`#home` 是全站唯一的總入口 |
| `school/index.html` | 進度總覽，給家長看：各校什麼時間上什麼、考試日曆、AMC 8。康橋 G7–G9 依期中考、期末考列範圍。資料在 `hub/*.js`。不放出卷方式、學費、給老師看的字眼；推估的進度要標明 |
| `school/study.html` | 學習站：G7–G9 逐章重點、每週小考、單元考、延伸到 AMC。進度總覽只列標題，點了連到這裡 |
| `school/progress.js` | 週次共用函式：進度總覽用它推考試範圍，章節旁標 `W1` 這類學校週次。不另做每週進度表 |
| `school/calculus.html` | 微積分進度整合：康橋、台北美國學校、AP、IB 對照。資料在 `school/hub/calc.js`，整理稿在 `docs/微積分進度整合.md` |
| `school/study/src/<G7\|G8\|G9>/*.txt` | 學習站來源，一章一檔、一單元一檔，格式見 `docs/學習站編寫規範.md`；`school/study/*.js` 是建置產物。`src/zh/*.txt` 是題目的中文對照，改英文題目時要一起改 |
| `school/hub/twmap.js` | 學習站每章對應台灣國中六冊哪幾節（空陣列＝國中沒有、`國小`＝國小學過）；加新章時要補，兩頁的雙向連結都從這裡產生 |
| `school/hub/usa.js` | 美國當地學制：學區校曆、各年級常見數學課、資料來源 |
| `school/hub/contests.js` | 考試日曆，以及 AMC 8／10／12 頁的考試日期、計分、報名（`amc` 欄位）；每年公布新日期時只改這裡。`layer` 圖層（amc／intl／tw）、`diff` 難度、`how` 台灣怎麼報名、`est` 往年時間、`uni` 申請大學看哪些競賽（要附官方出處） |
| `theme.js` | 全站共用的深淺色切換按鈕，每頁 `<head>` 都要載入。新頁面的顏色用變數寫，深色、淺色都要看過；發布到 Claude 頁面時也要附上 |
| `school/nav.js`、`school/site.css` | `school/` 兩頁共用的選單與樣式。選單和 `math-map.html` 相同，改一邊要同步改另一邊 |
| `school/materials/` | AMC 8 講義原檔，只留本機，不要 commit；內容已經放上 `#amc8` |
| `own/*.html` | 本站題庫的單題互動圖解，一題一頁；題目本身寫在 `math-map.html` 的 `PROBLEMS`，編號 `own-<領域>-<三位數>`（如 `own-g-001`），用 `page` 連到這裡 |
| `amc8/src/` | AMC 8 四領域（`#amc8`、`#amc8-A`／`N`／`C`／`G`）：`<領域>.txt` 是觀念（小例子、重點、容易錯的地方）、題號清單與單字表，`problems-<領域>.txt` 是 201 題的中英敘述、附圖、詳解，程度以「前 20 題拿得到」為準，寫得白話、步驟細；第 21～25 題自動收進「挑戰」。頁面只放講義題目和歷屆試題，不放自編例題、練習（使用者指定；來源檔裡留著沒刪）。格式見 `tools/build_amc8.py` 開頭；`amc8/course.js` 是建置產物。英文要自己改寫，不貼官方原文 |
| `aime/src/` | AIME 專題來源：`<單元>.html` 觀念與證明、`problems.py` 題目與提示、`handout.txt` 第 1～18 題分步詳解（附圖在 `bankfigs/handout.py`）、`figs.py` 附圖；上課內容在 `lesson1.txt`、`lesson2.txt`（`#aime-lesson1`），第 19 題起的題目在 `bank/*.txt`、附圖在 `bankfigs/*.py`，加題只要在 `bank/` 加一段、把題號放進 `lesson<N>.txt`；網站上是 `math-map.html` 的 `#aime`，版面和 AMC 10／12 相同。`aime/course.js` 是建置產物，`aime/index.html` 只把舊網址轉過去 |
| `data/books/<cz\|gz>/L<NN>.txt` | 書本入口：初中／高中教程逐講重寫 |
| `data/books/jd/L<NN>.txt` | 教大講義專欄（`#book-jd`）：講義與平時考的題目，詳解重寫。老師的 PDF 在 `教大講義/`，只留本機 |
| `data/units/<單元>/<book>-L<NN>.txt` | 單元入口：消化後的重點圖卡 |
| `data/amc_zh/chNN.txt` | AMC 課程中譯與重寫，一章一檔，格式見 `tools/build_amc_course.py` 開頭 |
| `data/bank_zh/<IMO\|APMO>-<年>.txt` | 題庫中譯 |
| `data/curriculum.txt` | 單元的課綱／競賽階段標註 |
| `data/imo.json`、`data/apmo.json`、`data/amc_index.json` | 原題索引 |
| `books/*.js`、`amc/course.js`、`amc/fig/`、`bank/zh.js`、`curric.js` | **建置產物**，不要手改，改來源再重建 |
| `docs/` | 書本編譯規範、題目來源調查 |
| `tools/` | 抽取、建置、檢查腳本 |

## 建置與檢查

Python 一律加 `-I`。改了來源檔就重建對應產物，並和來源一起 commit。

| 改了什麼 | 執行 |
|---|---|
| `data/books/`、`data/units/` | `python -I tools/build_books.py`，再 `python -I tools/check_books.py` |
| 附圖 | `python -I tools/check_figs.py <舊版 commit> [檔案 ...]` 比對前後差異 |
| `data/amc_zh/` | `python -I tools/build_amc_course.py` |
| `amc8/src/` | `python -I tools/build_amc8.py`，再 `python -I tools/stamp.py` |
| `aime/src/` | `python -I tools/build_aime.py`，再 `python -I tools/stamp.py` |
| `data/bank_zh/` | `python -I tools/build_bank_zh.py` |
| `data/curriculum.txt` | `python -I tools/build_curriculum.py` |
| `school/study/src/` | `python -I tools/build_study.py`（單檔檢查加 `--check <檔案>`），再 `python -I tools/stamp.py` |
| 任何 `books/`、`bank/`、`amc/course.js`、`curric.js`、`board.js`、`school/` 的 js 有變動 | `python -I tools/stamp.py`（更新 `math-map.html` 與 `school/` 兩頁的版本號，否則瀏覽器會沿用舊快取；`build_books.py` 結束時會自動跑） |
| IMO／APMO 原題 | `ext.py` → `parse_imo.py`／`parse_apmo.py` → `build_bank.py` |
| AMC 講義重抽 | `parse_amc_book.py` → `amc_figs.py` → `build_amc_course.py` |
| OCR | `render_pages.py` → `ocr_win.ps1` → `ocr_clean.py` |

本機預覽：`.claude/launch.json` 的 `static`（`python -m http.server 8765`），開 `http://localhost:8765/math-map.html`。

## Git 與工作階段

- 在 `main` 上工作；平行工作階段用各自的 worktree 分支，完成後合併回 `main`，合併 commit 寫成「合併：<分支名>（做了什麼）」。
- 修正做完、檢查過，就直接 commit 並 push 到 `main`（公開站會自動更新），不用先問；推完核對公開站內容，再回報（使用者 2026-12-30 指定）。只由主工作階段 push，其他工作階段把成果留在自己的分支。
- 以下仍要先問：`school/materials/`、`備課/`、標「公開前要再確認」的內容、刪除既有內容。著作權規則照舊，`只留本機` 的檔案一律不 push。
- 大量轉譯工作先用 Haiku（low effort）開一個工作階段試一章，沒問題再全部交給 Haiku。
- 同一批檔案一次只讓一個工作階段寫。

## 備份（外接硬碟）

整個專案（含 `.git`、`data/` 裡不進 git 的掃描書與課本）備份到 `H:\AI-backup\競賽網頁`，用 `tools/backup.ps1`（robocopy 增量複製，只搬有變動的檔案）。

- **每次重大更動後**（合併分支、批次轉譯完成、新增大量資料、改建置流程）跑一次備份：
  `powershell -ExecutionPolicy Bypass -File tools\backup.ps1`
- **每 30 天**做一次同步檢查：Windows 工作排程器「競賽網頁備份檢查」每 30 天自動跑一次備份（等於檢查並補齊），H 槽沒接上就跳過。手動只檢查不複製用 `-Check`，回報待備份檔數，有落差就補跑備份。
- 備份端的 `_上次備份.txt` 記錄最後備份時間；超過 30 天沒更新就提醒使用者。
- 預設**不刪除**備份裡來源已刪的檔案，以免誤刪連帶清掉備份；確定要清理才加 `-Mirror`，並先問使用者。
- H 槽沒接上時腳本會直接結束，告訴使用者即可，不要改備份到別的位置。

## 維護這份檔案

定下新的長期規則（使用者說「以後都…」或「一律…」）時更新這裡；只是進度或一次性的事寫進 `交接.md`。
