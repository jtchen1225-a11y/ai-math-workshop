# 後台工程支撐腳本說明 (`_scripts/`)

本資料夾存放生成與驗證《AI 助教：中學數學教師工作坊 V1.0 線上工作坊版》靜態網站之自動化 Python 腳本，確保專案根目錄僅保留純交付網頁成果與 `resources/` 教材資源，並具備 100% 可重現性（Reproducibility）。

## 腳本清單與用途

| 腳本檔名 | 作用說明 | 輸入／輸出 |
|---|---|---|
| `sync_resources.py` | 自正式發行包同步全部 69 份教材與抽頁 PDF/DOCX/PPTX 至 `resources/`，並逐檔執行 SHA-256 雜湊一致性校驗 | 輸入：正式發行包目錄 → 輸出：`../resources/*` 及 `resource_index.json` |
| `site_common.py` | 全站共用 HTML5 骨架、語意化 CSS Design Tokens（對齊原簡報 `#007F83` / `#153344` 色系）、手機響應式與巢狀卡片扁平化規則 | 共用模組，供各頁建置腳本載入 |
| `build_index.py` | 生成工作坊總覽首頁 | 輸出：`../index.html` |
| `build_deck.py` | 生成 41 頁線上授課簡報投影台（含 SVG 函數圖、雙軌分段倒數計時器與導師講稿抽屜） | 輸出：`../deck.html` |
| `build_facilitator.py` | 生成導師操作主控台（勘誤 E01–E06、D−7 清單、分時派發時間軸與受限答案庫） | 輸出：`../facilitator.html` |
| `build_flow.py` | 生成 240 分鐘逐模組教學流程頁 | 輸出：`../workshop-flow.html` |
| `build_prompts.py` | 生成 P01–P18 提示詞工具包與 G01–G06 六要素共用情境產生器 | 輸出：`../prompts.html` |
| `build_cases.py` | 生成六組數學教材案例、AI 錯誤診所計分台與 35 份模擬學生作答頁 | 輸出：`../cases.html` |
| `build_assessment.py` | 生成六維 100 分評議試算器、A19 強制數學核查表與個人前評／離堂／遷移線上表單 | 輸出：`../assessment.html` |
| `build_resources.py` | 生成按階段與教學用途分組之資源下載中心 | 輸出：`../resources.html` |
| `build_troubleshooting.py` | 生成離線應急 SOP、六大卡點排解與 12A 預置初稿頁 | 輸出：`../troubleshooting.html` |
| `validate_site.py` | 自動檢查全站 9 個 HTML 頁面的本地超連結、資源檔案存在性、導覽一致性與時間加總 | 輸出：終端機驗證報告 |
| `verify_responsive.py` | 啟動無頭 Chrome (CDP) 實測全站 9 頁於 Desktop (1280px)、Tablet (768px) 與 Mobile (430/390/375px) 及 41 頁簡報之零橫向溢位與字級觸控區規準 | 輸出：終端機響應式檢驗報告 |

## 重新建置與驗證方式

於專案根目錄執行：

```powershell
python _scripts/sync_resources.py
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
```
