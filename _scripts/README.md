# 後台工程支撐腳本說明 (`_scripts/`)

本資料夾存放生成與驗證《AI 助教：中學數學教師工作坊（雲端收件升級版）》全端網站之自動化 Python 腳本，確保專案根目錄僅保留純交付網頁成果與 `resources/` 教材資源，並具備 100% 可重現性（Reproducibility）。雲端 API 與 D1 資料庫遷移設定則統一歸檔於 `../_worker/`。

## 腳本清單與用途

| 腳本檔名 | 作用說明 | 輸入／輸出 |
|---|---|---|
| `sync_resources.py` | 自正式發行包同步全部 69 份教材與抽頁 PDF/DOCX/PPTX 至 `resources/`，並逐檔執行 SHA-256 雜湊一致性校驗 | 輸入：正式發行包目錄 → 輸出：`../resources/*` 及 `resource_index.json` |
| `qr_svg_lib.py` | 純前端離線向量 SVG QR Code 產生器（ISO/IEC 18004 Byte Mode Level L，Version 1–6 支援最長 134 UTF-8 bytes，零外部 CDN 依賴） | 共用模組，嵌入 `site_common.py` 與 `deck.html` |
| `site_common.py` | 全站共用 HTML5 骨架、語意化 CSS Design Tokens（`#007F83` / `#153344` / `#C26C27`）、全站即時場次資訊橫幅與「⚙️ 場次設定面板」（同步 `/api/session`）及手機巢狀卡片扁平化規則 | 共用模組，供各頁建置腳本載入 |
| `build_index.py` | 生成工作坊總覽首頁 | 輸出：`../index.html` |
| `build_icebreaker.py` | 生成「課前 20 分鐘雲端破冰互動遊戲」與導師大屏即時看板（真心話民調、4 題 AI 數學捉蟲積分賽、即時彈幕牆、幸運抽籤與 CSV 匯出） | 輸出：`../icebreaker.html` |
| `build_animated_pptx.py` | 以官方 41 頁簡報為基底，插入 4 頁課前 20 分鐘破冰投影片（含真實可掃描二維碼），修復原圖表線段負高度坐標，並由 PowerPoint COM 寫入全套 45 頁原生轉場與分組入場動畫 | 輸出：`../AI助教_中學數學教師工作坊_動畫互動版_含20分鐘破冰遊戲.pptx` |
| `build_deck.py` | 生成 41 頁線上授課簡報投影台（含 240 分鐘全場總時鐘與進度燈號、雙軌倒數計時器、紅點雷射筆 `L`、三色白板畫筆 `P`、課堂分時掃碼派發視窗 `Q` 與導師講稿抽屜 `N`） | 輸出：`../deck.html` |
| `build_facilitator.py` | 生成導師操作主控台與 **Cloudflare D1 即時統計看板**（B03 六組總表、B05 三十人達標統計、B04 線上逐題評閱彈窗、UTF-8 BOM CSV 匯出、勘誤 E01–E06 與分時派發時間軸） | 輸出：`../facilitator.html` |
| `build_flow.py` | 生成 240 分鐘逐模組教學流程頁 | 輸出：`../workshop-flow.html` |
| `build_prompts.py` | 生成 P01–P18 提示詞工具包與 G01–G06 六要素共用情境產生器 | 輸出：`../prompts.html` |
| `build_cases.py` | 生成六組數學教材案例、AI 錯誤診所 18 分計分台（支援一鍵回傳雲端看板）與 35 份模擬學生作答頁 | 輸出：`../cases.html` |
| `build_assessment.py` | 生成學員線上收件表單（表單 A 前評／表單 B 5分鐘離堂／表單 C 獨立數學短題 M01／表單 D 兩星期遷移）、六維 100 分小組評議雲端提交與 A19 強制數學核查表 | 輸出：`../assessment.html` |
| `build_resources.py` | 生成按階段與教學用途分組之資源下載中心 | 輸出：`../resources.html` |
| `build_troubleshooting.py` | 生成離線應急 SOP、六大卡點排解與 12A 預置初稿頁 | 輸出：`../troubleshooting.html` |
| `validate_site.py` | 自動檢查專案根目錄整潔度、全站 9 個 HTML 頁面的本地超連結、資源檔案存在性、錨點與 240 分鐘時間加總 | 輸出：終端機驗證報告 |
| `verify_responsive.py` | 啟動無頭 Chrome (CDP) 實測全站 9 頁於 Desktop (1280px)、Tablet (768px) 與 Mobile (430/390/375px) 及 41 頁簡報之零橫向溢位、零 JS 例外與觸控區規準 | 輸出：終端機響應式檢驗報告 |

## 重新建置、驗證與部署方式

於專案根目錄執行：

```powershell
python _scripts/build_index.py
python _scripts/build_deck.py
python _scripts/build_facilitator.py
python _scripts/build_flow.py
python _scripts/build_prompts.py
python _scripts/build_cases.py
python _scripts/build_assessment.py
python _scripts/build_resources.py
python _scripts/build_troubleshooting.py
python _scripts/validate_site.py
python _scripts/verify_responsive.py
npx wrangler deploy --config _worker/wrangler.jsonc
```
