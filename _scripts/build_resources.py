"""
Build resources.html: Complete Purpose-Grouped & Stage-Ordered Resource Download Center.
Every single link points to a verified local file inside resources/.
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

RESOURCE_GROUPS = [
    (
        "01｜報到前與開場常備材料（00:00 前派發）",
        "學員入座即可開啟使用；注意 02:29 解密前只使用 A01 開場版手冊，不提前翻閱解密頁。",
        [
            ("A20 個人前評（1頁 PDF）", "培訓前 3 分鐘 AI 能力基線自評（印 30 份單面）", "報到前完成並收齊", "必備", "resources/03_print/A_regular/A20_個人前評.pdf"),
            ("A01 學員培訓手冊_開場版（14頁 PDF）", "學員全程同步操作與紀錄手冊（已抽除 p.11, 16 解密頁）", "報到時派發（00:00–04:00）", "必備", "resources/03_print/A_regular/A01_學員手冊_開場.pdf"),
            ("03 AI數學教學提示詞工具包 V1.0（14頁 DOCX）", "可編輯重用的 P01–P18 完整提示詞母檔與六要素情境卡", "P01–P06 及課後重用", "必備", "resources/02_participant/03_AI數學教學提示詞工具包_V1.0.docx"),
        ]
    ),
    (
        "02｜六組數學教材案例包（00:50 模組二派發，貫穿全程）",
        "每組 5 人選定對應課題貫穿 P02–P06；可下載單組雙頁抽印檔或全冊。",
        [
            ("A03 六組共用操作指引（2頁 PDF）", "P01–P06 六項任務串連索引與品質底線（每組 1 份）", "00:50 分組時", "必備", "resources/03_print/A_regular/A03_六組共用指引.pdf"),
            ("A04 G01 專屬教材｜一元一次方程（2頁 PDF）", "初一：文具套裝的未知價格 2(x+3)=14", "00:50 第1組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A04_G01_專屬教材.pdf"),
            ("A05 G02 專屬教材｜一次函數（2頁 PDF）", "初二：單車租借方案 y=20+10x 與 y=15x", "00:50 第2組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A05_G02_專屬教材.pdf"),
            ("A06 G03 專屬教材｜二次函數（2頁 PDF）", "初三：20米圍欄長方形花圃最大面積", "00:50 第3組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A06_G03_專屬教材.pdf"),
            ("A07 G04 專屬教材｜三角形全等（2頁 PDF）", "初二：利用 SAS 全等推算不便直接測量的距離", "00:50 第4組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A07_G04_專屬教材.pdf"),
            ("A08 G05 專屬教材｜統計與概率（2頁 PDF）", "初二：攤位五區公平轉盤頻率與理論概率", "00:50 第5組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A08_G05_專屬教材.pdf"),
            ("A09 G06 專屬教材｜數列（2頁 PDF）", "初三／高一：單行共邊火柴棒正方形通項 3n+1", "00:50 第6組（印5份雙面）", "分組必備", "resources/03_print/A_regular/A09_G06_專屬教材.pdf"),
            ("04 六組數學教材案例_學員版全冊（14頁 PDF）", "含共用指引及 G01–G06 全部六組學員版合訂本", "課後跨組參考重用", "選用參考", "resources/02_participant/04_六組數學教材案例_學員版_V1.0.pdf"),
        ]
    ),
    (
        "03｜小組實作可編輯模板與紙本備援（模組 02 · 03 · 06）",
        "數碼操作順暢時直接下載 DOCX / PPTX 編輯（內含 G02 一次函數完整填寫示範）；無電腦時使用 E01–E03 空白紙本。",
        [
            ("05 數學探究活動設計模板 V1.0（9頁 DOCX）", "五層探究空白模板（p.1–4）＋ G02 單車租借 18 分鐘完整示範（p.5–9）", "00:53 實作 02", "必備", "resources/02_participant/05_數學探究活動設計模板_V1.0.docx"),
            ("06 微型教案及分層工作紙模板 V1.0（11頁 DOCX）", "40分鐘教案與 A/B/C 工作紙空白版（p.1–5）＋ G02 八題 30 分完整示範（p.6–11）", "01:30 實作 03", "必備", "resources/02_participant/06_微型教案及分層工作紙模板_V1.0.docx"),
            ("09 小組成果展示模板_三分鐘匯報 V1.0（11頁 PPTX）", "五頁空白匯報簡報（p.2–6，對應 30/60/45/30/15 秒）＋ G02 示範（p.7–11）", "03:20 實作 06 ＆ 03:30 匯報", "必備", "resources/02_participant/09_小組成果展示模板_三分鐘匯報_V1.0.pptx"),
            ("09 小組成果展示模板_資源包整合指引 V1.0（11頁 DOCX）", "六部分資源包總索引空白表（p.2–5）＋ G02 六部分完整示範與逐段講稿（p.6–11）", "03:20 實作 06", "必備", "resources/02_participant/09_小組成果展示模板_資源包整合及匯報指引_V1.0.docx"),
            ("E01 探究空白模板（4頁 PDF）", "紙本備援（數碼順利時可免印）", "00:53 紙本備援", "備援選用", "resources/03_print/E_paper_backup/E01_探究空白模板.pdf"),
            ("E02 微型教案工作紙空白模板（5頁 PDF）", "紙本備援（數碼順利時可免印）", "01:30 紙本備援", "備援選用", "resources/03_print/E_paper_backup/E02_微型教案工作紙空白.pdf"),
            ("E03 整合匯報空白模板（4頁 PDF）", "紙本備援（數碼順利時可免印）", "03:20 紙本備援", "備援選用", "resources/03_print/E_paper_backup/E03_整合匯報空白模板.pdf"),
        ]
    ),
    (
        "04｜AI 錯誤診所競賽卡與 02:29 後解密附錄（模組 04）",
        "02:17 先派發 A10 與 A11 進行三題競賽；02:29 解密後才開啟 A02 解密頁與 02 完整版手冊。",
        [
            ("A10 遊戲規則及小組競賽計分表（2頁 PDF）", "1+2+2+1 計分表與 P04 本組延伸紀錄表（每組 1 份）", "02:17 競賽開始", "必備", "resources/03_print/A_regular/A10_遊戲規則及計分.pdf"),
            ("A11 共同挑戰 C01–C03 及自編空白卡（2頁 PDF）", "代數、幾何、概率三張挑戰卡與 P04 空白卡（每組 1 份）", "02:17 競賽開始", "必備", "resources/03_print/A_regular/A11_共同挑戰及空白卡.pdf"),
            ("A12 六組專屬延伸錯誤卡（3頁 PDF）", "G01–G06 各組專屬模擬錯誤裁剪卡", "02:35 實作 04 參照", "選用參照", "resources/03_print/A_regular/A12_六組延伸卡.pdf"),
            ("07 AI錯誤診所遊戲卡_學員競賽版全冊（7頁 PDF）", "A10–A12 完整合訂本", "模組 04 及課後重用", "選用參考", "resources/02_participant/07_AI錯誤診所遊戲卡_學員競賽版_V1.0.pdf"),
            ("A02 手冊解密及附錄（2頁 PDF · 原手冊 p.11, 16）", "C01–C03 參考分析與一次函數示範完整解答附錄", "02:29 競賽解密後派發", "分時管制", "resources/03_print/A_regular/A02_手冊解密及附錄.pdf"),
            ("02 學員培訓手冊完整原件（16頁 PDF）", "含開場版與解密附錄完整合訂本", "02:29 後或課後歸檔", "課後歸檔", "resources/02_participant/02_AI助教_中學數學教師工作坊_學員培訓手冊.pdf"),
        ]
    ),
    (
        "05｜模擬學生作答與學習診斷模板（模組 05 · 02:52–03:18）",
        "全部為原創教學模擬作答，不含任何真實學生資料。",
        [
            ("A13 共同 S01 至 S05 模擬作答（1頁 PDF）", "單車租借交點題五份典型作答（每組 1 份）", "02:52 共同示範", "必備", "resources/03_print/A_regular/A13_共同S01至S05作答.pdf"),
            ("A14 六組專屬模擬作答_逐組派發（6頁 PDF）", "G01–G06 各組五份備用模擬作答（每組取對應 1 頁）", "03:06 實作 05 備用", "分組備用", "resources/03_print/A_regular/A14_六組專屬作答_逐組派發.pdf"),
            ("A15 三列學習診斷與補救再評量空白表（2頁 PDF）", "P05 三列診斷與支援新題填寫表（每組 1 份雙面）", "03:06 實作 05", "必備", "resources/03_print/A_regular/A15_學習診斷空白表.pdf"),
            ("08 模擬學生作答資料_學員版全冊（10頁 DOCX）", "可編輯 Word 版共同＋六組作答與三列診斷空白模板", "02:52–03:18 數碼填寫", "必備", "resources/02_participant/08_模擬學生作答資料_學員版_V1.0.docx"),
        ]
    ),
    (
        "06｜成果評估規準、強制數學核查與個人離堂遷移（03:20–課後 14 日）",
        "支援模組六強制數學核查、小組自評互評、最後 5 分鐘個人獨立離堂與 D+14 課堂追蹤。",
        [
            ("A19 數學準確性強制放行檢核表（1頁 PDF）", "七項強制數學核查（通過／待核／未通過，每組 1 份）", "03:20 實作 06 必檢", "必備", "resources/03_print/A_regular/A19_數學核查.pdf"),
            ("A16 六維度 100 分表現規準（2頁 PDF）", "五級分析式評估規準說明（每組 1 份雙面）", "03:30 匯報評議參照", "必備", "resources/03_print/A_regular/A16_六維評估規準.pdf"),
            ("A17 指定觀察組同儕互評表（1頁 PDF）", "G01→G02→…→G06→G01 循環觀察評議（每組 1 份）", "03:30–03:52", "必備", "resources/03_print/A_regular/A17_同儕互評.pdf"),
            ("A18 本組形成性小組自評表（1頁 PDF）", "本組資源包六維自評與優先修訂紀錄（每組 1 份）", "03:48–03:50", "必備", "resources/03_print/A_regular/A18_小組自評.pdf"),
            ("A21 5分鐘個人獨立離堂任務表（1頁 PDF）", "E01–E04 獨立六要素提示詞與兩週實施計劃（每人 1 份收齊）", "03:55–04:00 必交", "必備", "resources/03_print/A_regular/A21_個人離堂.pdf"),
            ("A23 兩星期教學遷移紀錄表（1頁 PDF）", "課後 14 日內真實課堂實施與反思提交表（每人 1 份）", "課後 D+14 追蹤", "課後必備", "resources/03_print/A_regular/A23_兩星期遷移.pdf"),
        ]
    ),
    (
        "07｜離線應急學員包（網絡中斷約 2 分鐘或平台限額時啟動）",
        "內含刻意設計缺陷的「預置 AI 模擬初稿」，供學員在無網絡下照常完成人工驗算、試做與修訂。",
        [
            ("C01 離線共同指引與 P01–P06 六模組初稿（7頁 PDF）", "每組 1 套共同示範預置初稿", "應急啟動時", "應急備用", "resources/03_print/C_emergency_participant/C01_離線共同指引與六模組.pdf"),
            ("C02–C07 六組離線專屬案例（各 2 頁 PDF）", "G01–G06 各組離線預置初稿（可點此下載全冊 12A 19頁 PDF）", "00:50 或斷網切換時", "應急備用", "resources/05_emergency/participant/12_離線AI生成案例_學員版_V1.0.pdf"),
            ("C02 G01 離線案例 PDF", "第1組一元一次方程離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C02_G01_離線案例.pdf"),
            ("C03 G02 離線案例 PDF", "第2組一次函數離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C03_G02_離線案例.pdf"),
            ("C04 G03 離線案例 PDF", "第3組二次函數離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C04_G03_離線案例.pdf"),
            ("C05 G04 離線案例 PDF", "第4組三角形全等離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C05_G04_離線案例.pdf"),
            ("C06 G05 離線案例 PDF", "第5組統計與概率離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C06_G05_離線案例.pdf"),
            ("C07 G06 離線案例 PDF", "第6組數列離線雙頁", "應急分組", "應急備用", "resources/03_print/C_emergency_participant/C07_G06_離線案例.pdf"),
        ]
    )
]

RESTRICTED_FILES = [
    ("04 版本驗收報告及勘誤（4頁 PDF）", "跨文件勘誤 E01–E06 與 16 項核心數學核查紀錄", "導師開課前先讀", "resources/00_admin/04_版本驗收報告及勘誤.pdf"),
    ("01 240分鐘導師操作總指引（7頁 PDF）", "41 頁簡報逐頁時標、導師操作與核查執行表", "導師全程控場", "resources/00_admin/01_240分鐘導師操作總指引.pdf"),
    ("02 培訓前七天準備清單（2頁 PDF）", "D−7 至 D+14 準備、演練放行簽核表", "課前籌備", "resources/00_admin/02_培訓前七天準備清單.pdf"),
    ("03 印刷派發總表（5頁 PDF）", "全套 628 張 A4 印刷規格、裝袋與派發管制表", "助教印製分裝", "resources/00_admin/03_印刷派發總表.pdf"),
    ("manifest.csv ／ 印刷批次.csv ／ SHA256SUMS.txt", "19 份原件清單與雜湊校驗檔（點此下載 manifest.csv）", "版本管理", "resources/00_admin/manifest.csv"),
    ("01 導師授課簡報（41頁 PPTX）", "工作坊主投影簡報原檔（含完整備忘講稿）", "導師授課投影", "resources/01_facilitator/01_AI助教_中學數學教師工作坊_導師授課簡報.pptx"),
    ("04B 六組數學教材案例_導師參考答案（8頁 PDF）", "G01–G06 探究、分層與錯誤核查答案（同 B06）", "導師巡組核查", "resources/01_facilitator/04_六組數學教材案例_導師參考答案及核查指引_V1.0.pdf"),
    ("07B AI錯誤診所遊戲卡_導師解密版（6頁 PDF）", "C01–C03 與 G01–G06 延伸卡完整解密（同 B07）", "02:29 後導師解密", "resources/01_facilitator/07_AI錯誤診所遊戲卡_導師解密版_V1.0.pdf"),
    ("08B 模擬學生作答資料_導師參考答案（15頁 DOCX）", "35 份模擬作答診斷與 70 道 3 分規準支援題解答（PDF版見 B08）", "模組 05 導師巡組", "resources/01_facilitator/08_模擬學生作答資料_導師參考答案_V1.0.docx"),
    ("10 教學成果評估量表全冊（11頁 PDF · 同 B01）", "含 B02 導師評分、B03 六組總表、G02 82分評分示範、個人規準與成效追蹤", "模組 06 及課後評閱", "resources/04_assessment/10_教學成果評估量表_V1.0.pdf"),
    ("11 個人學習反思表完整冊（8頁 DOCX / PDF）", "含 p.5 個人評閱表（B04）及 p.6–8 三十人統計表（B05）", "收卷後導師評閱", "resources/04_assessment/11_個人學習反思表_V1.0.docx"),
    ("11 電子表單題目配置（3頁 DOCX）", "Google / Microsoft Forms 四份表單建表規格與後台邏輯", "D−3 建立電子表單", "resources/04_assessment/11_電子表單題目配置_V1.0.docx"),
    ("A22 個人數學短題_裁剪（1頁 PDF · M01）", "未曝光獨立數學錯誤辨識短題（印8張裁32卡，收卷前勿公開）", "02:33 或另測收卷", "resources/03_print/A_regular/A22_個人數學短題_裁剪.pdf"),
    ("12B 離線AI生成案例_導師應急指引（13頁 PDF · 同 D01）", "240分鐘離線授課時表與全部預置初稿缺陷解密", "離線應急導師專用", "resources/05_emergency/facilitator/12_離線AI生成案例_導師應急指引_V1.0.pdf"),
]

def main():
    hero = """
      <span class="hero-eyebrow">RESOURCE CENTER · 全套 V1.0 正式發行包線上資源庫</span>
      <h1>分時教材與可編輯模板下載中心</h1>
      <p class="lead">按工作坊實際使用階段與教學目的分組整理（全套原件均通過 SHA-256 完整性驗證）。學員可直接下載當下模組所需檔案；導師受限答案與評估冊置於底部防劇透摺疊區。</p>
    """

    sections = []
    for g_title, g_desc, items in RESOURCE_GROUPS:
        rows = []
        for name, purpose, when, req, path in items:
            ext = path.split(".")[-1].upper()
            dl_attr = " download" if ext in ("DOCX", "PPTX", "CSV") else ' target="_blank" rel="noopener"'
            btn_txt = f"⬇ 下載 {ext}" if ext in ("DOCX", "PPTX", "CSV") else f"📄 開啟 {ext}"
            rows.append(f"""
              <tr>
                <td><strong>{name}</strong></td>
                <td>{purpose}</td>
                <td>{when}</td>
                <td><span class="role-tag role-participant">{req}</span></td>
                <td><a class="btn btn-sm btn-secondary" href="{res_url(path)}"{dl_attr}>{btn_txt}</a></td>
              </tr>
            """)
        sections.append(f"""
        <section class="block">
          <div class="section-head">
            <h2>{g_title}</h2>
            <p class="muted">{g_desc}</p>
          </div>
          <div class="tw">
            <table>
              <thead><tr><th>資源名稱</th><th>教學用途</th><th>使用時點</th><th>性質</th><th style="width:135px;">開啟／下載</th></tr></thead>
              <tbody>{"".join(rows)}</tbody>
            </table>
          </div>
        </section>
        """)

    rest_rows = []
    for name, purpose, when, path in RESTRICTED_FILES:
        ext = path.split(".")[-1].upper()
        dl_attr = " download" if ext in ("DOCX", "PPTX", "CSV") else ' target="_blank" rel="noopener"'
        btn_txt = f"⬇ 下載 {ext}" if ext in ("DOCX", "PPTX", "CSV") else f"📄 開啟 {ext}"
        rest_rows.append(f"""
          <tr>
            <td><strong>{name}</strong></td>
            <td>{purpose}</td>
            <td>{when}</td>
            <td><a class="btn btn-sm btn-secondary" href="{res_url(path)}"{dl_attr}>{btn_txt}</a></td>
          </tr>
        """)

    sections.append(f"""
      <section class="block" id="facilitator-files">
        <details class="gate restricted">
          <summary>🔒 導師與主辦管理專區｜展開發行管理文件、導師參考答案與受限評估冊（學員實作前請勿展開）</summary>
          <div class="gate-body">
            <div class="tw">
              <table>
                <thead><tr><th>受限／管理檔案名稱</th><th>用途說明</th><th>使用時點</th><th style="width:135px;">開啟／下載</th></tr></thead>
                <tbody>{"".join(rest_rows)}</tbody>
              </table>
            </div>
          </div>
        </details>
      </section>
    """)

    html = render_page("resources.html", "分時教材與資源下載中心", hero, "\n".join(sections), wide=True)
    (PROJECT_ROOT / "resources.html").write_text(html, encoding="utf-8")
    print("Generated resources.html successfully.")

if __name__ == "__main__":
    main()
