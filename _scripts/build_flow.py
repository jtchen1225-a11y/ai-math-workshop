"""
Build workshop-flow.html: Complete 240-minute phase-by-phase instructional guide
following training-workshop-site-scaffold Section 10 & Section 34.
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

def main():
    hero = """
      <span class="hero-eyebrow">240-MINUTE WORKSHOP FLOW · 導師與學員同步操作手冊</span>
      <h1>240 分鐘逐模組教學流程（P01–P06）</h1>
      <p class="lead">完全對齊《01 導師授課簡報》41 頁時標與《02 學員培訓手冊》16 頁路線。每個模組清楚區分導師示範與學員實作、所需材料、可直接複製的提示詞、最低交付成果與檢核點。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#phase-1">01 AI協作 (00:00)</a>
        <a class="btn btn-outline-light" href="#phase-2">02 探究活動 (00:25)</a>
        <a class="btn btn-outline-light" href="#phase-3">03 備課分層 (01:15)</a>
        <a class="btn btn-outline-light" href="#phase-break">中場休息 (01:50)</a>
        <a class="btn btn-outline-light" href="#phase-4">04 錯誤診所 (02:05)</a>
        <a class="btn btn-outline-light" href="#phase-5">05 課後診斷 (02:45)</a>
        <a class="btn btn-outline-light" href="#phase-6">06 整合匯報 (03:20)</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="phase-1">
        <div class="card">
          <div class="time-badge">00:00–00:25 ｜ 25 分鐘 ｜ 簡報 01–07 ｜ 手冊 p.3–4</div>
          <h2>模組 01｜AI 協作與六要素提示詞（實作 01）</h2>
          <p><strong>階段目的：</strong>建立「AI 是助教、教師保有數學核查與最後決策權」的專業定位，透過一般提問與結構化六要素（R·C·G·T·C·O）提問的現場對照，讓每位教師親手完成首次生成與第二輪局部修訂。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>00:00–00:11（簡報 01–04）：</strong>開場說明只用免費文字平台與模擬資料；展示課前／課中／課後主線；舉手調查使用痛點；闡述五類助教角色與數學錯誤、私隱風險。</li>
                <li><strong>00:11–00:19（簡報 05–06）：</strong>現場貼入 A 一般提問與 B 結構化提問對照結果，拆解 Role、Context、Goal、Task、Constraints、Output 六要素。</li>
                <li><strong>00:19–00:25（簡報 07）：</strong>啟動 6 分鐘計時（2分寫提示詞、2分輸入AI、2分追問修訂），巡視提醒目標須「可觀察、可評量」。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 個人操作 6 分鐘）</span>
              <ol class="clean-list">
                <li>建立本地 Word 工作文件，選一個正在任教的數學課題填寫六要素。</li>
                <li>貼入免費 AI 平台取得初步教學方案。</li>
                <li>貼入第二輪修訂提示詞：要求指出目標、時間、數學準確性、獨立思考三項最需改善處並局部修訂。</li>
                <li>保存<strong>原提示詞、修訂提示詞及至少一項具體改進</strong>。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#1">🖥 投影簡報 P.01–07</a>
            <a class="tool-tag" href="{res_url('resources/03_print/A_regular/A01_學員手冊_開場.pdf')}" target="_blank" rel="noopener">📘 A01 學員手冊 p.3–4</a>
            <a class="tool-tag" href="prompts.html#P01">⚡ 開啟 P01 完整提示詞</a>
          </div>

          <div class="prompt">
            <div class="prompt-header">
              <span>P01 第二輪追問修訂提示詞（個人實作必用）</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('flow-p01-r2', this)">複製提示詞</button>
            </div>
            <pre id="flow-p01-r2">請根據原先的教學目標，檢視上文方案的課程適切性、數學準確性、課時及學生獨立思考機會。指出最需改善的三處，說明原因，只修訂有問題的部分。保留已核實的內容，並以「原內容／修訂內容／理由／待教師核實事項」列出差異。</pre>
          </div>

          <div class="out"><strong>最低交付成果：</strong>每位教師（30人）均保存個人原提示詞、修訂提示詞及一項差異說明。</div>
          <div class="check"><strong>檢核點：</strong>教師能說清年級、可觀察學習目標與課堂限制（無學生手機），而非只複製 AI 輸出；若遇平台限額，改用 12A p.2 紙本完成並與同桌互評。</div>
        </div>
      </section>

      <section class="block" id="phase-2">
        <div class="card">
          <div class="time-badge">00:25–01:15 ｜ 50 分鐘 ｜ 簡報 08–15 ｜ 手冊 p.5–6</div>
          <h2>模組 02｜從計算走向五層數學探究（實作 02）</h2>
          <p><strong>階段目的：</strong>區分「單純代入計算換故事」與真正的數學探究；以單車租借方案示範「觀察→猜想→建模→驗證→遷移」五層問題鏈與數形結合，再由六組針對各自課題完成 15–20 分鐘探究活動設計並由組員親自模擬試做。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>00:25–00:50（簡報 08–12）：</strong>對比 <code>y=2x+3</code> 代入題與單車租借方案（A: <code>y=20+10x</code>，B: <code>y=15x</code>，<code>0≤x≤8</code>）；推導交點 <code>(4,60)</code> 與分段選擇，展示基本費改 30 元後新交點 <code>(6,90)</code>；現場示範 P02。</li>
                <li><strong>00:50–00:53（簡報 13）：</strong><strong>準時派發 A03 共用指引與 A04–A09 六組專屬教材</strong>；確認每組 5 角色分工，提醒同一課題貫穿全程。</li>
                <li><strong>00:53–01:08（簡報 14）：</strong>啟動 15 分鐘計時，巡組優先檢查數學定義域、條件完整性及是否安排兩位組員試做。</li>
                <li><strong>01:08–01:15（簡報 15）：</strong>主持 3 分鐘組內自查、2 分鐘典型組分享試做卡點、2 分鐘導師點評。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 小組實作 15 分鐘＋評議 7 分鐘）</span>
              <ol class="clean-list">
                <li><strong>2 分鐘：</strong>閱讀本組案例（G01–G06），確認年級、先備知識與可觀察目標 O1–O3。</li>
                <li><strong>4 分鐘：</strong>貼入 P02 生成 15–20 分鐘五層探究活動紙（學生版）與教師指引。</li>
                <li><strong>5 分鐘：</strong><strong>組內兩位教師模擬學生實際解題計時</strong>，找出題意不清或跳步卡點。</li>
                <li><strong>4 分鐘：</strong>局部修訂問題、支架與答案，同時保存初稿與修訂稿。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#8">🖥 投影簡報 P.08–15</a>
            <a class="tool-tag" href="cases.html">📐 六組教材案例 G01–G06</a>
            <a class="tool-tag" href="{res_url('resources/02_participant/05_數學探究活動設計模板_V1.0.docx')}" download>⬇ 05 探究設計模板 DOCX</a>
            <a class="tool-tag" href="prompts.html#P02">⚡ 開啟 P02 完整提示詞</a>
          </div>

          <div class="out"><strong>最低交付成果：</strong>每組 1 份 15–20 分鐘五層探究活動紙（不含答案）＋ 教師指引（含完整答案與引導）＋ 兩人試做與人工修訂紀錄。</div>
          <div class="warn"><strong>常見錯誤與提醒：</strong>切勿讓 AI 在學生活動紙直接印出公式或答案；未完成試做或未獨立驗算的題目必須標記「待核」（未完成組可先聚焦 3 個核心問題）。</div>
        </div>
      </section>

      <section class="block" id="phase-3">
        <div class="card">
          <div class="time-badge">01:15–01:50 ｜ 35 分鐘 ｜ 簡報 16–20 ｜ 手冊 p.7–8</div>
          <h2>模組 03｜40 分鐘微型教案與認知分層工作紙（實作 03）</h2>
          <p><strong>階段目的：</strong>將已核實的探究活動放進一節完整的 40 分鐘課堂，並為同一學習目標設計 A（基礎支架）、B（自主建模／比較）、C（條件變化／推理解釋）三層不同認知要求的工作紙，透過跨組交換驗算確保數學品質。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>01:15–01:30（簡報 16–18）：</strong>講解五步備課與 <code>5＋5＋15＋8＋5＋2＝40</code> 分鐘結構（說明勘誤 E03：18分鐘探究＝15分鐘探究＋交流說理首3分鐘）；對照 G02 A1/B1/C1 說明「分層不是只改數字，亦不給學生貼固定能力標籤」。</li>
                <li><strong>01:30–01:45（簡報 19）：</strong>啟動 15 分鐘計時（2分共同目標、5分教案、5分每人出題、3分整合）。</li>
                <li><strong>01:45–01:50（簡報 20）：</strong>安排相鄰組交換至少一道題逐步獨立重算，記錄核查人姓名與修訂。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 小組實作 15 分鐘＋互核 5 分鐘）</span>
              <ol class="clean-list">
                <li>沿用 P02 已核實探究活動，以 P03 生成總長恰好 40 分鐘的微型教案。</li>
                <li><strong>每位組員至少貢獻一道分層題</strong>，小組先確保完成 A1、B1、C1 各至少一題（課堂 5 分鐘僅供學生按證據選做）。</li>
                <li>確認學生版與教師版（含知識點、完整解法、驗算與分步給分）分開保存。</li>
                <li>與相鄰組交換至少一題人工驗算，修正或刪除條件不充分的題目。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#16">🖥 投影簡報 P.16–20</a>
            <a class="tool-tag" href="{res_url('resources/02_participant/06_微型教案及分層工作紙模板_V1.0.docx')}" download>⬇ 06 微型教案及工作紙模板 DOCX</a>
            <a class="tool-tag" href="prompts.html#P03">⚡ 開啟 P03 完整提示詞</a>
          </div>

          <div class="out"><strong>最低交付成果：</strong>40 分鐘微型教案 ＋ A/B/C 各至少 1 題之學生工作紙與教師參考答案（含跨組驗算紀錄）。</div>
          <div class="warn"><strong>勘誤 E02 / E03 提醒：</strong>不要把 18 分鐘探究重複外加變成 45 分鐘；若 B1 評量獨立建模，學生版須遮蓋 A1 題幹已給的函數式；G02 C1 正式規準為 5 分（含平移與交點右移解釋）。</div>
        </div>
      </section>

      <section class="block" id="phase-break">
        <div class="card-strong">
          <div class="time-badge" style="background:var(--hi);">01:50–02:05 ｜ 15 分鐘 ｜ 簡報 21 ｜ 手冊 p.8</div>
          <h2>中場休息與本地存檔檢核（15 分鐘，準時復課）</h2>
          <p style="margin-bottom:8px;"><strong>離座前必做：</strong>將上半場 AI 對話、提示詞、探究活動、40 分鐘教案、分層工作紙與教師答案全部儲存至本地文件。導師同步檢查下半場網絡連線與 07 錯誤診所競賽卡（A10、A11），<strong>02:05 準時復課</strong>。</p>
        </div>
      </section>

      <section class="block" id="phase-4">
        <div class="card">
          <div class="time-badge">02:05–02:45 ｜ 40 分鐘 ｜ 簡報 22–30 ｜ 手冊 p.9–11</div>
          <h2>模組 04｜課中概念可視化與 AI 錯誤診所（競賽＋實作 04）</h2>
          <p><strong>階段目的：</strong>示範「教師課前用 AI 準備、課中學生無須手機仍能深度思考」的四種課中模式；透過 12 分鐘全班「AI 錯誤診所」競賽建立「定位錯誤 → 待驗證錯因假設 → 不給答案的引導 → 數學驗證／反例」四步診斷法，再應用於本組工作紙題目。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>02:05–02:17（簡報 22–24）：</strong>以一次函數 <code>y=kx+b (k≠0)</code> 兩組控制變量圖像示範觀察→比較→解釋→遷移提問。</li>
                <li><strong>02:17–02:29（簡報 25–28）：</strong><strong>派發 A10 計分表與 A11 挑戰卡（嚴禁派 A02！）</strong>；主持 C01 代數、C02 幾何、C03 概率三輪各 3 分鐘挑戰（15s獨立／45s討論／60s分享／60s初評）。</li>
                <li><strong>02:29–02:35（簡報 29）：</strong><strong>現在派發 A02 手冊解密頁（p.11, 16）</strong>，組間互核 /18 分；末 1–2 分鐘可收未曝光獨立短題 A22（M01）或另測。</li>
                <li><strong>02:35–02:45（簡報 30）：</strong>派發 A12 六組延伸卡作參照，啟動 10 分鐘實作 04 計時。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 競賽 12 分鐘＋解密 6 分鐘＋實作 10 分鐘）</span>
              <ol class="clean-list">
                <li><strong>全班競賽：</strong>完成 C01、C02、C03 診斷與計分（每題定位1＋錯因2＋引導2＋驗證1＝6分，共18分），解密後記錄一項修訂。</li>
                <li><strong>實作 04（10分鐘）：</strong>從本組分層工作紙選一道已核實正解的題目，貼入 P04 生成三種不同類型的「模擬錯誤」。</li>
                <li>人工核查每種錯誤的第一個錯誤步驟、待驗證錯因假設、驗證追問與不透露答案的引導問題，保存供模組 05 直接續用。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#22">🖥 投影簡報 P.22–30（含診所四段計時器）</a>
            <a class="tool-tag" href="cases.html#clinic">🏥 錯誤診所挑戰卡與線上計分台</a>
            <a class="tool-tag" href="prompts.html#P04">⚡ 開啟 P04 完整提示詞</a>
          </div>

          <div class="out"><strong>最低交付成果：</strong>18 分診所競賽互核紀錄 ＋ 本組一道題的三種模擬錯誤、可能錯因假設、引導提問與正確答案。</div>
          <div class="warn"><strong>派發與診斷底線：</strong>02:29 前切勿展開解密答案；所有模擬錯誤須明確標示「模擬錯誤」，不可把單一錯誤直接武斷等同於學生能力不足。</div>
        </div>
      </section>

      <section class="block" id="phase-5">
        <div class="card">
          <div class="time-badge">02:45–03:20 ｜ 35 分鐘 ｜ 簡報 31–36 ｜ 手冊 p.12–13</div>
          <h2>模組 05｜課後形成性評量、引導回饋與補救再評量（實作 05）</h2>
          <p><strong>階段目的：</strong>由批改對錯走向「收集作答 → 辨識證據 → 錯因假設 → 引導回饋 → 有支架補救 → 無支架再評量」完整閉環；嚴格區分可觀察證據與推測，並為新題建立獨立驗算的 3 分評分規準。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>02:45–03:06（簡報 31–34）：</strong>02:52 派發 A13 共同 S01–S05 作答；示範先肯定正確部分（如 S03 <code>x=4</code> 僅表達不完整，不能判不懂），對照一般評語與引導式回饋，並以 S02 示範 <strong>3 分規準補救題與無支架再評量題</strong>。</li>
                <li><strong>03:06–03:18（簡報 35）：</strong>03:06 派發 A14 六組專屬作答（備用）與 A15 診斷空白表；啟動 12 分鐘計時（2分選三份、4分P05、4分修訂、2分驗算）。</li>
                <li><strong>03:18–03:20（簡報 36）：</strong>主持相鄰組 2 分鐘快速互換一列，核查回饋與新題答案。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 小組實作 12 分鐘＋互評 2 分鐘）</span>
              <ol class="clean-list">
                <li>優先沿用本組 P04 已核實的三種模擬錯誤（或從材料 08 本組五份模擬作答選三份），絕不輸入真實學生個資。</li>
                <li>貼入 P05 建立三列學習診斷表：正誤證據、可能錯因（假設）、追問、一句不給答案的引導回饋。</li>
                <li>為每列設計一道<strong>有支架補救題</strong>與一道<strong>撤去支架的獨立再評量新題</strong>（不可原題直接重做），並人工驗算答案與 3 分規準。</li>
                <li>與相鄰組交換一列核查並記錄修訂。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#31">🖥 投影簡報 P.31–36</a>
            <a class="tool-tag" href="cases.html#responses">📝 S01–S05 及六組模擬作答庫（一鍵複製）</a>
            <a class="tool-tag" href="{res_url('resources/02_participant/08_模擬學生作答資料_學員版_V1.0.docx')}" download>⬇ 08 模擬作答與診斷模板 DOCX</a>
            <a class="tool-tag" href="prompts.html#P05">⚡ 開啟 P05 完整提示詞</a>
          </div>

          <div class="out"><strong>最低交付成果：</strong>三列完整學習診斷表 ＋ 6 道支援新題（補救×3、再評量×3）之完整解法、代入驗算與 3 分評分規準。</div>
          <div class="warn"><strong>勘誤 E01 強制口徑：</strong>正式 P05 支援題統一採 3 分規準（例如等價變形 1 分、求解 1 分、代入驗算 1 分），題幹須明確要求學生展示步驟與驗算！</div>
        </div>
      </section>

      <section class="block" id="phase-6">
        <div class="card">
          <div class="time-badge">03:20–04:00 ｜ 40 分鐘 ｜ 簡報 37–41 ｜ 手冊 p.14–15</div>
          <h2>模組 06｜資源包整合、三分鐘專業匯報、六維評議與個人離堂（實作 06）</h2>
          <p><strong>階段目的：</strong>將前五模組已核實成果整合成結構完整的六部分教學資源包（不重新生成覆寫），執行強制數學準確性放行檢核，以 3 分鐘五頁結構展示「教師專業判斷與人工修訂」，最後獨立完成 5 分鐘個人離堂能力檢核。</p>

          <div class="two-col">
            <div class="facilitator-box">
              <span class="role-tag role-facilitator">導師操作（Facilitator）</span>
              <ul class="clean-list">
                <li><strong>03:20–03:30（簡報 37）：</strong>派發 A19 數學核查表與 09 匯報模板；督導 3分整理索引、4分數學核查、3分試讀匯報。</li>
                <li><strong>03:30–03:48（簡報 38）：</strong>派發 A16 六維規準與 A17 互評表；啟動簡報台<strong>「3分鐘五段匯報計時器（30/60/45/30/15秒）」</strong>主持 G01–G06 依序匯報，導師持 B02 記錄證據。</li>
                <li><strong>03:48–03:52（簡報 39）：</strong>派發 A18 自評表（2分自評＋2分循環互評），彙整至 B03（有待核項不計正式總分）。</li>
                <li><strong>03:52–03:55（簡報 40）：</strong>總結「少而精、先保存、必核查、守私隱」與課後 14 日遷移要求。</li>
                <li><strong>03:55–04:00（簡報 41）：</strong>派發 A21 個人離堂表，啟動 5 分鐘計時，獨立作答收齊 30 份，派發 A23 兩星期遷移表。</li>
              </ul>
            </div>
            <div class="participant-box">
              <span class="role-tag role-participant">學員任務（Participant · 整合 10 分＋匯報 18 分＋評議 4 分＋離堂 5 分）</span>
              <ol class="clean-list">
                <li><strong>整合與核查（10分鐘）：</strong>用 P06 或材料 09 整理 01–06 六部分索引，逐項勾選 A19 數學準確性檢核表（未查完誠實標「待核」），填寫五頁匯報重點。</li>
                <li><strong>三分鐘匯報（18分鐘）：</strong>每組展示 30秒教學問題、60秒最有價值成果、45秒 AI 問題、30秒人工修訂、15秒下一課落地；聆聽時記錄觀察組可遷移做法。</li>
                <li><strong>自評與互評（4分鐘）：</strong>依 100 分六維量表完成本組自評與指定觀察組互評。</li>
                <li><strong>個人獨立離堂（最後5分鐘）：</strong>不用登入 AI、不由組員代答，獨立完成 E01–E04（含為<strong>新課題</strong>撰寫六要素提示詞及兩週實施計劃）。</li>
              </ol>
            </div>
          </div>

          <div class="tools">
            <a class="tool-tag" href="deck.html#37">🖥 投影簡報 P.37–41（含匯報五段計時器）</a>
            <a class="tool-tag" href="{res_url('resources/02_participant/09_小組成果展示模板_三分鐘匯報_V1.0.pptx')}" download>⬇ 09 三分鐘五頁匯報模板 PPTX</a>
            <a class="tool-tag" href="{res_url('resources/02_participant/09_小組成果展示模板_資源包整合及匯報指引_V1.0.docx')}" download>⬇ 09 資源包整合指引 DOCX</a>
            <a class="tool-tag" href="assessment.html">📊 線上六維評議試算與個人離堂表單</a>
            <a class="tool-tag" href="prompts.html#P06">⚡ 開啟 P06 完整提示詞</a>
          </div>

          <div class="out"><strong>最終交付成果：</strong>每組六部分微型教學資源包（附 A19 數學核查狀態）＋ 五頁三分鐘匯報 ＋ 30 份個人獨立離堂任務卷。</div>
          <div class="check"><strong>放行門檻檢核（勘誤 E04）：</strong>即使評議達 70 分以上，凡數學核查為「待核」或「未通過」者，必須於課後完成全量獨立重算與修正後方可投入真實學生課堂！</div>
        </div>
      </section>
    """

    html = render_page("workshop-flow.html", "240分鐘教學流程", hero, main_html, wide=True)
    (PROJECT_ROOT / "workshop-flow.html").write_text(html, encoding="utf-8")
    print("Generated workshop-flow.html successfully.")

if __name__ == "__main__":
    main()
