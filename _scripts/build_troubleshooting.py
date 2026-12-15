"""
Build troubleshooting.html: Realistic Workshop Blockers, 2-Minute Network Outage Switch SOP,
Online 12A Pre-built Offline AI Drafts (for zero-network / rate-limited practice), and Errata E01-E06.
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

ISSUES = [
    (
        "狀況 1｜場地 Wi-Fi 中斷或多組超過 2 分鐘無法連上免費 AI 平台",
        "校園防火牆限制、同時 30 人連線頻寬不足，或外部 AI 服務暫時異常。",
        "立即遵循「2 分鐘止損原則」停止等待，切換至下方《12A 離線預置初稿》或紙本 C01–C07！學員照常手寫六要素提示詞，由組內「回應模擬員」讀出預置初稿，全員執行獨立數學驗算、試做與人工修訂（保留實作模式標記為「離線／混合」；課後復網再補做一次真實平台生成存證）。",
        "確認各組在原定簡報時標內產出手寫提示詞與修訂稿，不延誤後續模組時間，且不將模擬初稿冒記為真實平台輸出。"
    ),
    (
        "狀況 2｜個別教師免費 AI 帳號額度用盡或無法登入",
        "免費方案每小時對話次數上限或忘記個人密碼。",
        "先保存已有對話至本地 Word；改由同組 AI 操作員統一輸入本組共同提示詞（嚴禁多人共用同一個人帳密！），或使用 P17「500字交接摘要」精簡提問；個人實作 P01 亦可改用 12A p.2 預置初稿在紙本／Word 完成修訂。",
        "每位教師仍保有自己的提示詞與修訂紀錄，且無任何帳密共用行為。"
    ),
    (
        "狀況 3｜免費 AI 平台無法上傳 PDF／Word 教材或無法直接下載圖表",
        "免費文字對話介面不支援附件上傳或檔案匯出。",
        "不必上傳整份檔案！直接複製《提示詞工具包》中的純文字課題與數學條件摘要貼入對話；AI 輸出直接複製純文字到本地 Word 模板（05/06/08/09），函數與幾何圖使用本網站 SVG、紙筆直尺或黑板手繪（可搭配 P09 生成手繪座標關鍵點）。",
        "本地 Word 文件成功保存純文字教案與工作紙，圖像座標、單位與代數式核對一致。"
    ),
    (
        "狀況 4｜AI 生成的數學答案錯誤、漏寫定義域或把周長當兩邊和",
        "語言模型依語料機率預測文字，並非符號代數驗算引擎（例如將 20 米圍欄另一邊寫成 20−x，或配方 −x²+10x 寫成 −(x−5)²−25）。",
        "這正是本工作坊的核心訓練素材！教師先不看 AI 答案獨立求解，或使用 P15 獨立核查結構、逐一代回原式與邊界值（如 x=0, x=5, x=11）檢驗，再用 P16 只局部修訂有誤題號並記錄為模組六匯報的「人工修訂證據」。",
        "A19 數學準確性檢核表七項全數核實；未修正或來不及驗算的題目明確標記「待核」，絕不直接發給學生。"
    ),
    (
        "狀況 5｜40 分鐘微型教案加上 18 分鐘探究後總時間變成 45 或 58 分鐘",
        "AI 或組員誤將《05 探究模板》的 18 分鐘重複加在《06 微型教案》的 15 分鐘探究之外，或要求學生在 5 分鐘分層練習做完 A/B/C 全部 8 題。",
        "依【勘誤 E03】修正：全課固定為 5（導入）＋5（回顧）＋15（數學探究）＋8（交流說理）＋5（分層選做）＋2（離堂）＝40 分鐘；其中 18 分鐘探究跨越「15 分鐘探究＋交流說理首 3 分鐘」。分層練習 5 分鐘僅讓學生按學習證據選做 1 題合適任務，其餘留作課後延伸。",
        "檢查教案各環節分鐘數加總恰好等於 40 分鐘，且學生工作紙註明「依教師指示選做」。"
    ),
    (
        "狀況 6｜分層工作紙 B1 要求學生自主建模，但同頁上方 A1 已印出函數公式",
        "同一張學生工作紙同時列出帶代入支架的 A1（已給 y=20+10x）與考建模的 B1。",
        "在學生版工作紙明確指示「做 B1 時遮蓋 A 區算式」，或將 B1 連同共同收費表單獨抽印派發；同時檢查 A/B/C 是否具備真正認知差異（A 代入支架、B 自主建模比較、C 改變條件推理解釋），而非三題都是代入只改數字。",
        "A19 第 6 項「學生版未誤載答案或洩題」檢核通過。"
    )
]

OFFLINE_DRAFTS = [
    ("P01 共同預置初稿（一次函數）",
     "模擬初稿 A（一般提問輸出）：「目標：理解一次函數。教師講解公式，展示例題，學生完成10題練習。課後布置作業。」\n模擬初稿 B（結構化提問輸出，仍含刻意缺陷）：「列式：A=20+10x、B=15x。探究：填表、猜想、建式、求交點、改基本費。目標：理解交點。教學流程：講解10分鐘、探究20分鐘、工作紙15分鐘。」",
     "人工修訂任務：找出 B 仍需改善的缺陷（例如「理解交點」不可直接觀察評量、10+20+15=45分鐘超時、缺離堂評量與教師驗算），用自己的課題寫出完整六要素提示詞與一句局部修訂指令。"),
    ("P02 共同預置初稿（五層探究缺陷版）",
     "模擬初稿活動紙：「觀察：算1,2,3小時費用。猜想：B無基本費故B較便宜，對嗎？建模：直接抄寫 A=20+10x、B=15x。驗證：求 A 費用等於 0 時的 x 視為兩方案交點。遷移：A 基本費改 30 元仍選原來較便宜方案。教師指引：教師先公布公式與答案讓學生抄寫，15分鐘全用於獨立計算無需交流。」",
     "人工修訂任務：糾正「令 A=0 求交點（應為 20+10x=15x → (4,60)）」、「改 30 元決策不變（應移至 (6,90)）」及「直接抄公式無思考交流」三大缺陷，重寫五層問題鏈並由兩位組員試做。"),
    ("P03 共同預置初稿（40分鐘教案與假分層缺陷版）",
     "模擬初稿教案：導入5＋回顧5＋探究15＋交流8＋分層10（要求全班做完所有題）＋離堂2＝45分鐘。\n模擬初稿學生工作紙（誤附答案且錯算）：「A：求 A=20+10x 當 x=2 費用；B：求 x=4 費用；C：求 x=6 費用。答案（印在學生版）：40、60、90元。」",
     "人工修訂任務：① 總時長改回 40 分鐘（分層練習 5 分鐘選做）；② 糾正 C 題算術錯誤（A(6)=80 元而非 90 元）並移除學生版答案；③ 將 B 改為自主建模求交點、C 改為基本費 30 元遷移說理。"),
    ("P05 共同預置初稿（過度診斷與無效補救缺陷版）",
     "針對 S02（20=25x，x=0.8）的模擬 AI 診斷初稿：「S02 學生肯定不懂方程、數學能力差。回饋：答案是 4 小時。補救題：重做 20+10x=15x；再評量：重做 20+10x=15x（提示兩邊同減 10x），參考答案 x=0.8。」",
     "人工修訂任務：刪除武斷能力定性與直接給答案；改為證據＋假設＋追問＋引導回饋（「兩邊同減 10x 後剩甚麼？」），設計有支架新補救題 12+3x=7x（x=3）與無支架再評量新題 18+4x=10x（x=3），附上 3 分規準驗算。"),
    ("G01–G06 各組離線專屬待核查教師說法（節錄自 12A p.8–19）",
     "• G01 方程待核說法：「兩套總價為 2x+3；只要解 2x+3=14。」\n• G02 一次函數待核說法：「交點只須解 20+10x=0；求到交點後不用說明哪段時間選哪方案。」\n• G03 二次函數待核說法：「另一邊 = 20−x，S = x(20−x)，最大 100 平方米；x 可任意取值。」\n• G04 三角形全等待核說法：「只要 AO=CO、BO=DO 兩組邊相等即可判全等；△AOB ≅ △DOC。」\n• G05 統計概率待核說法：「藍頻率 20/40=1/2，所以藍理論概率一定 1/2；規則 A 較有利。」\n• G06 數列待核說法：「每個正方形 4 根，所以 aₙ = 4n；42 根求得非整數 13.67 就四捨五入取 14 個。」",
     "人工修訂任務：各組獨立找出上述預置說法的數學錯誤與漏缺條件，搭配《六組案例與診所》頁的本組模擬作答完成 P02–P06 全套修訂與驗算。")
]

def main():
    hero = f"""
      <span class="hero-eyebrow">TROUBLESHOOTING &amp; OFFLINE FALLBACK · 材料 12 ＆ 勘誤排障指南</span>
      <h1>離線應急預置初稿與現場常見問題排解</h1>
      <p class="lead">即使現場斷網或免費 AI 額度用盡，亦無須取消實作！超過 2 分鐘未恢復即切換本頁內建《12A 離線預置 AI 初稿》，以教師專業判斷與人工驗算完成全部六項任務。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#blockers">🛠 六大現場卡點排解</a>
        <a class="btn btn-accent" href="#offline-drafts">📴 12A 離線預置初稿線上看</a>
        <a class="btn btn-outline-light" href="{res_url('resources/05_emergency/participant/12_離線AI生成案例_學員版_V1.0.pdf')}" target="_blank" rel="noopener">📄 下載 12A 離線學員全冊 PDF</a>
      </div>
    """

    issue_cards = []
    for title, cause, fix, verify in ISSUES:
        issue_cards.append(f"""
        <div class="card" style="margin-bottom:16px;">
          <h3>{title}</h3>
          <p><strong>可能原因（Likely cause）：</strong>{cause}</p>
          <div class="facilitator-box"><strong>處置方案（Fix）：</strong>{fix}</div>
          <div class="check" style="margin-bottom:0;"><strong>如何確認已解決（How to verify）：</strong>{verify}</div>
        </div>
        """)

    draft_cards = []
    for idx, (d_title, d_raw, d_task) in enumerate(OFFLINE_DRAFTS, 1):
        draft_cards.append(f"""
        <div class="card" style="margin-bottom:16px;">
          <span class="role-tag role-restricted">預置模擬初稿（內含刻意缺陷・未核查嚴禁直用）</span>
          <h3>{d_title}</h3>
          <div class="prompt">
            <div class="prompt-header">
              <span>12A 預置初稿內容（可複製至本地 Word 進行人工修訂）</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('off-dr-{idx}', this)">複製初稿</button>
            </div>
            <pre id="off-dr-{idx}">{d_raw}</pre>
          </div>
          <div class="out" style="margin-bottom:0;"><strong>教師人工核查與修訂任務：</strong>{d_task}</div>
        </div>
        """)

    main_html = f"""
      <section class="block" id="sop">
        <div class="section-head">
          <span class="section-kicker">EMERGENCY SWITCH SOP · 材料 12B p.1 四級應急啟動規則</span>
          <h2>斷網、限額與中途復網標準處置流程</h2>
        </div>
        <div class="grid-2">
          <div class="card">
            <h3>1. 個別無法登入／額度不足</h3>
            <p class="muted" style="margin:0;">先使用本組預置初稿或組內協作（由一位組員操作 AI，每人仍各自撰寫提示詞與修訂紀錄）；<strong>嚴禁共用個人帳號密碼</strong>。</p>
          </div>
          <div class="card">
            <h3>2. 多組斷網超過 2 分鐘</h3>
            <p class="muted" style="margin:0;"><strong>立即停止等待</strong>，按當前簡報時標切換下方 12A 預置初稿或紙本 C01–C07；由組內「回應模擬員」依初稿互動，不延長 240 分鐘總課時。</p>
          </div>
          <div class="card">
            <h3>3. 中途恢復網絡</h3>
            <p class="muted" style="margin:0;"><strong>只在下一模組邊界</strong>選擇續用線上 AI；<strong>絕對不可讓 AI 覆寫前階段已人工核查正確的版本</strong>。</p>
          </div>
          <div class="card">
            <h3>4. 誠實標記與課後復網補驗</h3>
            <p class="muted" style="margin:0;">收件時誠實標記實作模式（在線／混合／全離線）；全程離線者於課後復網另補一次真實平台生成與修訂存證，不冒記平台操作得分。</p>
          </div>
        </div>
      </section>

      <section class="block" id="blockers">
        <div class="section-head">
          <span class="section-kicker">REALISTIC BLOCKERS · 症狀 → 原因 → 解法 → 驗證</span>
          <h2>工作坊六大常見技術與教學卡點排解</h2>
        </div>
        {"".join(issue_cards)}
      </section>

      <section class="block" id="offline-drafts">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 12A ONLINE · 離線預置 AI 模擬初稿工作區</span>
          <h2>無網絡／限額時直接使用的預置初稿（含刻意教學與數學缺陷）</h2>
          <p class="muted">聲明：以下所有初稿均為預先編寫的教學模擬素材，並非任何真實 AI 平台之實測輸出。請先獨立寫出提示詞，再複製下方初稿至本地文件進行勘誤與修訂（完整雙頁版見 <a href="{res_url('resources/05_emergency/participant/12_離線AI生成案例_學員版_V1.0.pdf')}" target="_blank" rel="noopener">12A 離線學員版 PDF</a>）。</p>
        </div>
        {"".join(draft_cards)}
      </section>
    """

    html = render_page("troubleshooting.html", "離線應急與常見問題排解", hero, main_html, wide=True)
    (PROJECT_ROOT / "troubleshooting.html").write_text(html, encoding="utf-8")
    print("Generated troubleshooting.html successfully.")

if __name__ == "__main__":
    main()
