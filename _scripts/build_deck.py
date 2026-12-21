"""
Build deck.html: Complete 41-slide interactive live projection console for facilitators.
Preserves 100% of original 41 slide titles, timestamps, body content, speaker notes,
and operational guidance from 01_AI助教_中學數學教師工作坊_導師授課簡報.pptx & 01_240分鐘導師操作總指引.pdf.
"""
import json
from pathlib import Path
from site_common import COMMON_CSS, COMMON_JS, SESSION_MODAL_HTML, NAV_ITEMS, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

SVG_SLIDE_10 = """
<div class="svg-panel">
  <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
    <strong>單車租借費用比較圖（0 ≤ x ≤ 8 小時）</strong>
    <button type="button" class="btn btn-sm btn-secondary" onclick="toggleMigrateLine(this)">顯示遷移變式：A 基本費改 30 元</button>
  </div>
  <svg viewBox="0 0 560 300" style="width:100%;max-width:560px;height:auto;display:block;margin:0 auto;background:#FFFFFF;border:1px solid #CBD8DE;border-radius:8px;" role="img" aria-label="方案A與方案B費用函數交點圖">
    <!-- Grid -->
    <g stroke="#E5EEF2" stroke-width="1">
      <line x1="65" y1="30" x2="525" y2="30"/>
      <line x1="65" y1="82.5" x2="525" y2="82.5"/>
      <line x1="65" y1="135" x2="525" y2="135"/>
      <line x1="65" y1="187.5" x2="525" y2="187.5"/>
      <line x1="65" y1="240" x2="525" y2="240"/>
      <line x1="122.5" y1="30" x2="122.5" y2="240"/>
      <line x1="180" y1="30" x2="180" y2="240"/>
      <line x1="237.5" y1="30" x2="237.5" y2="240"/>
      <line x1="295" y1="30" x2="295" y2="240"/>
      <line x1="352.5" y1="30" x2="352.5" y2="240"/>
      <line x1="410" y1="30" x2="410" y2="240"/>
      <line x1="467.5" y1="30" x2="467.5" y2="240"/>
      <line x1="525" y1="30" x2="525" y2="240"/>
    </g>
    <!-- Axes -->
    <line x1="65" y1="240" x2="532" y2="240" stroke="#153344" stroke-width="2"/>
    <line x1="65" y1="240" x2="65" y2="22" stroke="#153344" stroke-width="2"/>
    <!-- Y labels: 0..120 (240 - y*1.75) -->
    <g fill="#4A606D" font-size="12" text-anchor="end">
      <text x="57" y="244">0</text>
      <text x="57" y="192">30</text>
      <text x="57" y="139">60</text>
      <text x="57" y="87">90</text>
      <text x="57" y="34">120</text>
    </g>
    <text x="18" y="135" fill="#153344" font-size="12" font-weight="bold" transform="rotate(-90 18,135)" text-anchor="middle">費用 y（元）</text>
    <!-- X labels: 0..8 (65 + x*57.5) -->
    <g fill="#4A606D" font-size="12" text-anchor="middle">
      <text x="65" y="258">0</text>
      <text x="122.5" y="258">1</text>
      <text x="180" y="258">2</text>
      <text x="237.5" y="258">3</text>
      <text x="295" y="258" font-weight="bold" fill="#007F83">4</text>
      <text x="352.5" y="258">5</text>
      <text x="410" y="258">6</text>
      <text x="467.5" y="258">7</text>
      <text x="525" y="258">8</text>
    </g>
    <text x="295" y="284" fill="#153344" font-size="12" font-weight="bold" text-anchor="middle">租借時間 x（小時）</text>
    <!-- Plan B: y = 15x -> (0,0)=(65,240) to (8,120)=(525,30) -->
    <line x1="65" y1="240" x2="525" y2="30" stroke="#153344" stroke-width="3" stroke-dasharray="7,5"/>
    <text x="480" y="42" fill="#153344" font-size="13" font-weight="bold">B：y = 15x</text>
    <!-- Plan A: y = 20 + 10x -> (0,20)=(65,205) to (8,100)=(525,65) -->
    <line x1="65" y1="205" x2="525" y2="65" stroke="#007F83" stroke-width="3.2"/>
    <text x="430" y="106" fill="#007F83" font-size="13" font-weight="bold">A：y = 20 + 10x</text>
    <!-- Intersection (4, 60) -> (295, 135) -->
    <line x1="295" y1="135" x2="295" y2="240" stroke="#007F83" stroke-width="1.5" stroke-dasharray="4,4"/>
    <line x1="65" y1="135" x2="295" y2="135" stroke="#007F83" stroke-width="1.5" stroke-dasharray="4,4"/>
    <circle cx="295" cy="135" r="6" fill="#C26C27" stroke="#FFFFFF" stroke-width="2"/>
    <text x="303" y="152" fill="#C26C27" font-size="13" font-weight="bold">交點 (4, 60)</text>
    <!-- Optional Migration Line: New A y = 30 + 10x -> (0,30)=(65,187.5) to (8,110)=(525,47.5); intersection (6,90)=(410,82.5) -->
    <g id="migrateLineGroup" style="display:none;">
      <line x1="65" y1="187.5" x2="525" y2="47.5" stroke="#C26C27" stroke-width="2.8"/>
      <circle cx="410" cy="82.5" r="6" fill="#B42318" stroke="#FFFFFF" stroke-width="2"/>
      <text x="325" y="75" fill="#B42318" font-size="12" font-weight="bold">新A：y=30+10x → (6, 90)</text>
    </g>
  </svg>
</div>
"""

SVG_SLIDE_23 = """
<div class="two-col" style="align-items:stretch;">
  <div class="svg-panel" style="background:#FFFFFF;border:1px solid var(--line);border-radius:10px;padding:12px;">
    <strong style="display:block;text-align:center;margin-bottom:6px;color:var(--brand);">左：固定 b = 0，比較 k = 1、2、−1</strong>
    <svg viewBox="0 0 280 240" style="width:100%;max-width:280px;height:auto;display:block;margin:0 auto;" role="img" aria-label="固定截距b=0比較不同斜率k">
      <g stroke="#E8EFF2" stroke-width="1">
        <line x1="20" y1="60" x2="260" y2="60"/><line x1="20" y1="90" x2="260" y2="90"/>
        <line x1="20" y1="150" x2="260" y2="150"/><line x1="20" y1="180" x2="260" y2="180"/>
        <line x1="80" y1="20" x2="80" y2="220"/><line x1="110" y1="20" x2="110" y2="220"/>
        <line x1="170" y1="20" x2="170" y2="220"/><line x1="200" y1="20" x2="200" y2="220"/>
      </g>
      <line x1="20" y1="120" x2="260" y2="120" stroke="#153344" stroke-width="1.8"/>
      <line x1="140" y1="220" x2="140" y2="20" stroke="#153344" stroke-width="1.8"/>
      <text x="252" y="114" font-size="12" fill="#153344">x</text>
      <text x="146" y="28" font-size="12" fill="#153344">y</text>
      <!-- scale: 1 unit = 30px, origin=(140,120) -->
      <!-- k=1: (-3,-3)=(50,210) to (3,3)=(230,30) -->
      <line x1="50" y1="210" x2="230" y2="30" stroke="#007F83" stroke-width="2.6"/>
      <text x="212" y="48" font-size="12" font-weight="bold" fill="#007F83">k = 1</text>
      <!-- k=2: (-1.6,-3.2)=(92,216) to (1.6,3.2)=(188,24) -->
      <line x1="92" y1="216" x2="188" y2="24" stroke="#1D6FA5" stroke-width="2.6"/>
      <text x="190" y="34" font-size="12" font-weight="bold" fill="#1D6FA5">k = 2</text>
      <!-- k=-1: (-3,3)=(50,30) to (3,-3)=(230,210) -->
      <line x1="50" y1="30" x2="230" y2="210" stroke="#C26C27" stroke-width="2.6" stroke-dasharray="6,4"/>
      <text x="54" y="48" font-size="12" font-weight="bold" fill="#C26C27">k = −1</text>
      <circle cx="140" cy="120" r="4.5" fill="#153344"/>
    </svg>
    <p class="muted" style="font-size:0.86rem;text-align:center;margin:6px 0 0;">三線同過原點 (0,0)；k 決定傾斜方向與陡峭度（k ≠ 0）</p>
  </div>
  <div class="svg-panel" style="background:#FFFFFF;border:1px solid var(--line);border-radius:10px;padding:12px;">
    <strong style="display:block;text-align:center;margin-bottom:6px;color:var(--brand);">右：固定 k = 1，比較 b = 0、2、−2</strong>
    <svg viewBox="0 0 280 240" style="width:100%;max-width:280px;height:auto;display:block;margin:0 auto;" role="img" aria-label="固定斜率k=1比較不同截距b">
      <g stroke="#E8EFF2" stroke-width="1">
        <line x1="20" y1="60" x2="260" y2="60"/><line x1="20" y1="90" x2="260" y2="90"/>
        <line x1="20" y1="150" x2="260" y2="150"/><line x1="20" y1="180" x2="260" y2="180"/>
        <line x1="80" y1="20" x2="80" y2="220"/><line x1="110" y1="20" x2="110" y2="220"/>
        <line x1="170" y1="20" x2="170" y2="220"/><line x1="200" y1="20" x2="200" y2="220"/>
      </g>
      <line x1="20" y1="120" x2="260" y2="120" stroke="#153344" stroke-width="1.8"/>
      <line x1="140" y1="220" x2="140" y2="20" stroke="#153344" stroke-width="1.8"/>
      <text x="252" y="114" font-size="12" fill="#153344">x</text>
      <text x="146" y="28" font-size="12" fill="#153344">y</text>
      <!-- b=2: y=x+2 -> (-3,-1)=(50,150) to (1.3,3.3)=(179,21) -->
      <line x1="50" y1="150" x2="179" y2="21" stroke="#1D6FA5" stroke-width="2.6"/>
      <text x="64" y="96" font-size="12" font-weight="bold" fill="#1D6FA5">b = 2</text>
      <!-- b=0: y=x -> (-3,-3)=(50,210) to (3,3)=(230,30) -->
      <line x1="50" y1="210" x2="230" y2="30" stroke="#007F83" stroke-width="2.6"/>
      <text x="195" y="54" font-size="12" font-weight="bold" fill="#007F83">b = 0</text>
      <!-- b=-2: y=x-2 -> (-1.3,-3.3)=(101,219) to (3,1)=(230,90) -->
      <line x1="101" y1="219" x2="230" y2="90" stroke="#C26C27" stroke-width="2.6" stroke-dasharray="6,4"/>
      <text x="190" y="154" font-size="12" font-weight="bold" fill="#C26C27">b = −2</text>
      <circle cx="140" cy="60" r="4" fill="#1D6FA5"/>
      <circle cx="140" cy="120" r="4" fill="#007F83"/>
      <circle cx="140" cy="180" r="4" fill="#C26C27"/>
    </svg>
    <p class="muted" style="font-size:0.86rem;text-align:center;margin:6px 0 0;">斜率 k 相同、截距 b 不同 → 三條平行且不重合直線</p>
  </div>
</div>
"""

SLIDES = [
    {
        "num": 1, "module": "01 AI協作", "time": "00:00–00:02", "mins": 2,
        "title": "AI 助教：中學數學課程設計與教學實踐",
        "subtitle": "教師專業發展工作坊 / 4 HOURS · 從真實教學問題出發，讓 AI 成為教師的課程設計與教學助理。",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><strong>30 位教師</strong><span>T01–T30 參與實作與獨立檢核</span></div>
          <div class="s-card"><strong>6 組協作</strong><span>每組 5 人 · 同一課題貫穿全程</span></div>
          <div class="s-card"><strong>免費 AI 平台</strong><span>純文字對話即可，無須付費或寫程式</span></div>
        </div>
        <div class="out"><strong>開場定位：</strong>AI 協助而非取代教師；課堂實施不需學生使用手機或 AI 帳號；全程只用模擬學生資料。</div>
        """,
        "notes": "時間：00:00–00:02（2分鐘）｜開場：說明本次培訓不教付費工具或程式設計；以免費文字對話功能為基礎。確認設備及分組；只收模擬資料。",
        "dispatch": "報到已完成：A20 個人前評（報到前收齊）、A01 學員手冊_開場（14頁，不含解密頁 A02）。"
    },
    {
        "num": 2, "module": "01 AI協作", "time": "00:02–00:05", "mins": 3,
        "title": "今天的任務：完成一套數學教學資源",
        "subtitle": "4小時｜225分鐘教學＋15分鐘休息｜六組各5人",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 課前</span><strong>備課與分層設計</strong><span>教學目標、40分鐘微型教案、A/B/C 分層工作紙</span></div>
          <div class="s-card"><span class="s-num">02 課中</span><strong>探究與思維引導</strong><span>數學探究、五層問題鏈、錯誤辨析</span></div>
          <div class="s-card"><span class="s-num">03 課後</span><strong>診斷與學習支援</strong><span>錯因診斷、引導回饋、補救與再評量</span></div>
        </div>
        """,
        "notes": "時間：00:02–00:05（3分鐘）｜說明六個模組及課前／課中／課後成果主線；提醒各組保留同一課題、同一本地工作文件。",
        "dispatch": "確認各組已建立本地 Word 工作文件保存提示詞與修訂紀錄。"
    },
    {
        "num": 3, "module": "01 AI協作", "time": "00:05–00:08", "mins": 3,
        "title": "先問自己：AI 幫了甚麼？",
        "subtitle": "互動投票｜從教學需要而非工具出發",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 備課省時？</span><strong>落地性檢視</strong><span>有沒有生成過看似完整、卻無法落地的教案？</span></div>
          <div class="s-card"><span class="s-num">02 數學正確？</span><strong>準確性風險</strong><span>有沒有遇過錯誤答案、缺少條件或不合理推理？</span></div>
          <div class="s-card"><span class="s-num">03 學生會學？</span><strong>思維深度</strong><span>活動是否真的促進理解、推理與獨立思考？</span></div>
        </div>
        """,
        "notes": "時間：00:05–00:08（3分鐘）｜請學員舉手調查：曾用 AI 寫教案、出題、做回饋？邀兩位分享一次使用困難或失敗經驗。記錄基線；強調 AI 生成不是學習成效證據。",
        "dispatch": "無新增派發（前評已於報到收集）。"
    },
    {
        "num": 4, "module": "01 AI協作", "time": "00:08–00:11", "mins": 3,
        "title": "AI 是助教，不是教學決策者",
        "subtitle": "五類工作可以由 AI 協助；教師保有最後決策權。",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 課程設計</span><strong>目標、流程與探究活動</strong></div>
          <div class="s-card"><span class="s-num">02 教材開發</span><strong>例題、變式、分層資源</strong></div>
          <div class="s-card"><span class="s-num">03 思維模擬</span><strong>可能錯誤與引導提問</strong></div>
          <div class="s-card"><span class="s-num">04 學習評量</span><strong>診斷、回饋與補救</strong></div>
          <div class="s-card"><span class="s-num">05 教研反思</span><strong>檢查、比較與修訂</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">06 教師主導</span><strong>核查數學；保護私隱；決定教法</strong></div>
        </div>
        """,
        "notes": "時間：00:08–00:11（3分鐘）｜講五種助教角色與數學風險。用例題說明：AI 可提供多個版本，但教師要自行獨立驗算、判斷適切性；不得上傳學生可識別個資。",
        "dispatch": "手冊對照：A01 第 3 頁。"
    },
    {
        "num": 5, "module": "01 AI協作", "time": "00:11–00:16", "mins": 5,
        "title": "同一個 AI，為甚麼結果不同？",
        "subtitle": "導師現場示範：把 A、B 分別貼入免費 AI 平台。",
        "body": """
        <div class="two-col">
          <div class="warn" style="margin:0;">
            <strong>A｜一般提問</strong>
            <p style="font-size:1.05rem;margin:8px 0;">「幫我設計一份一次函數教案。」</p>
            <span class="muted">缺少年級、已學知識、課時、學習困難與輸出要求。</span>
          </div>
          <div class="out" style="margin:0;">
            <strong>B｜結構化提問（初二｜40分鐘｜一次函數應用）</strong>
            <p style="margin:8px 0;">學生已懂基本圖像，但未理解斜率與截距。請設計3個可觀察目標、生活情境、5個探究問題、3種可能錯誤及離堂評量；以表格呈現，活動不需學生手機，另附參考答案。</p>
          </div>
        </div>
        """,
        "notes": "時間：00:11–00:16（5分鐘）｜先輸入A展示結果，再輸入B對照。請學員比較目標、學生程度、時間、活動與評量。若平台限額或斷網，切換材料 12A 第 2 頁預置初稿對照。",
        "dispatch": "可使用提示詞工具包 03 P01；離線應急見 12A p.2。"
    },
    {
        "num": 6, "module": "01 AI協作", "time": "00:16–00:19", "mins": 3,
        "title": "六要素提示詞：把教學要求說清楚",
        "subtitle": "Role · Context · Goal · Task · Constraints · Output",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">R · 角色 Role</span><strong>讓 AI 擔任誰？</strong><span>中學數學教師／教研員</span></div>
          <div class="s-card"><span class="s-num">C · 情境 Context</span><strong>教誰、教甚麼？</strong><span>年級、課題、學生已有知識</span></div>
          <div class="s-card"><span class="s-num">G · 目標 Goal</span><strong>學生學會甚麼？</strong><span>可觀察、可評量的學習成果</span></div>
          <div class="s-card"><span class="s-num">T · 任務 Task</span><strong>AI 要完成甚麼？</strong><span>探究活動、工作紙、評量</span></div>
          <div class="s-card"><span class="s-num">C · 限制 Constraints</span><strong>現實條件？</strong><span>40分鐘、能力差異、無手機</span></div>
          <div class="s-card"><span class="s-num">O · 輸出 Output</span><strong>交付甚麼？</strong><span>格式、教師答案、核查要求</span></div>
        </div>
        """,
        "notes": "時間：00:16–00:19（3分鐘）｜逐一對照上一頁 B；提醒不必背英文，關鍵是明確交代年級、目標、限制與核查要求。",
        "dispatch": "手冊對照：A01 第 3 頁下方六要素表。"
    },
    {
        "num": 7, "module": "01 AI協作", "time": "00:19–00:25", "mins": 6, "timer_preset": 360, "prompt_code": "P01",
        "title": "實作 01｜寫出提示詞，再修訂一次",
        "subtitle": "個人操作 6 分鐘（2分寫提示詞 ＋ 2分生成 ＋ 2分修訂）｜每人均需留下自己的提示詞。",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>步驟 1（2分鐘）：</strong>選一個正在教授的數學課題，寫出六要素提示詞。</li>
          <li><strong>步驟 2（2分鐘）：</strong>輸入免費 AI，檢視生成的初步教學方案。</li>
          <li><strong>步驟 3（2分鐘）：</strong>第二輪追問：指出三項最需改善的地方（目標、時間、數學準確性、獨立思考），只修訂有問題部分。</li>
          <li><strong>步驟 4：</strong>在本地文件保留<strong>原提示詞、修訂提示詞及至少一項具體改進</strong>。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>每人個人六要素提示詞 ＋ 一次修訂紀錄</div>
          <div class="check" style="margin:0;"><strong>驗收重點：</strong>能說明修改理由；不只複製 AI 結果。</div>
        </div>
        """,
        "notes": "時間：00:19–00:25（6分鐘）｜啟動6分鐘計時：2分鐘寫提示詞、2分鐘輸入AI、2分鐘第二輪修訂並記錄差異。若限額用紙本完成（12A p.2）並與同桌交換。",
        "dispatch": "手冊 A01 第 4 頁＋提示詞工具包 P01（可點上方按鈕複製 P01）。"
    },
    {
        "num": 8, "module": "02 課程與探究活動", "time": "00:25–00:30", "mins": 5,
        "title": "從「算出答案」到「探索數學」",
        "subtitle": "探究活動不是把練習題換一個生活故事。",
        "body": """
        <div class="two-col">
          <div class="s-card">
            <span class="s-num">一般練習</span>
            <strong style="font-size:1.2rem;">y = 2x + 3，當 x = 4 時，求 y。</strong>
            <span>答案：y = 11。主要檢視代入計算。</span>
          </div>
          <div class="s-card s-card-hi">
            <span class="s-num">數學探究</span>
            <strong style="font-size:1.2rem;">哪種單車租借方案更划算？</strong>
            <span>建立模型、比較方案、解釋交點，並在條件改變時重新作出有理據的判斷。</span>
          </div>
        </div>
        """,
        "notes": "時間：00:25–00:30（5分鐘）｜先請學員口答 y=2x+3 代入 x=4 得 11。提問：學生只會計算與真正理解函數關係有何不同？提醒不把換故事等同探究。",
        "dispatch": "手冊 A01 第 5 頁。"
    },
    {
        "num": 9, "module": "02 課程與探究活動", "time": "00:30–00:35", "mins": 5,
        "title": "案例：兩種單車租借方案",
        "subtitle": "教學模擬數據｜0 至 8 小時，按實際時數比例計費（A 確認租借後即收基本費）。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>收費項目</th><th>方案 A</th><th>方案 B</th></tr></thead>
            <tbody>
              <tr><td><strong>基本費用</strong></td><td>20 元</td><td>0 元</td></tr>
              <tr><td><strong>每小時費用</strong></td><td>10 元</td><td>15 元</td></tr>
              <tr><td><strong>函數模型（0 ≤ x ≤ 8）</strong></td><td><strong>y = 20 + 10x</strong></td><td><strong>y = 15x</strong></td></tr>
            </tbody>
          </table>
        </div>
        <div class="check"><strong>課堂思考：</strong>哪個方案較便宜？是否永遠如此？（請試算 1、4、6 小時的費用）</div>
        """,
        "notes": "時間：00:30–00:35（5分鐘）｜明確條件：x 為 0–8 小時，按比例收費，不考慮取整或附加費。請兩位學員口算 1、4、6 小時：A 為 30/60/80 元；B 為 15/60/90 元。",
        "dispatch": "手冊 A01 第 5 頁。"
    },
    {
        "num": 10, "module": "02 課程與探究活動", "time": "00:35–00:40", "mins": 5,
        "title": "數形結合：交點如何改變決策？",
        "subtitle": "請先猜想，再使用方程及圖像驗證。",
        "body": SVG_SLIDE_10 + """
        <div class="slide-grid-3" style="margin-top:10px;">
          <div class="s-card"><strong>不足 4 小時（0 ≤ x &lt; 4）</strong><span>方案 B 較便宜</span></div>
          <div class="s-card s-card-hi"><strong>恰好 4 小時（x = 4）</strong><span>交點 (4, 60)，兩方案同收 60 元</span></div>
          <div class="s-card"><strong>超過 4 小時（4 &lt; x ≤ 8）</strong><span>方案 A 較便宜</span></div>
        </div>
        """,
        "notes": "時間：00:35–00:40（5分鐘）｜請學員列 20+10x=15x，得 x=4，代入兩式均得 60。點擊右上角按鈕可展示遷移變式：若 A 基本費改 30 元，30+10x=15x → 新交點 (6, 90)。",
        "dispatch": "手冊 A01 第 5 頁圖像對照。"
    },
    {
        "num": 11, "module": "02 課程與探究活動", "time": "00:40–00:45", "mins": 5,
        "title": "五層探究問題鏈",
        "subtitle": "一次函數例：從具體數據推向一般化。",
        "body": """
        <div class="slide-flow-5">
          <div class="s-step"><span>01 觀察</span><strong>列出費用</strong><small>填 1、2、3 小時數據</small></div>
          <div class="s-step"><span>02 猜想</span><strong>哪個較划算？</strong><small>提出判斷與理由</small></div>
          <div class="s-step"><span>03 建模</span><strong>建立關係式</strong><small>解釋斜率與截距</small></div>
          <div class="s-step"><span>04 驗證</span><strong>求交點並解釋</strong><small>方程＋圖像分段決策</small></div>
          <div class="s-step"><span>05 遷移</span><strong>改變基本費</strong><small>改為 30 元重新決策</small></div>
        </div>
        <div class="warn"><strong>設計原則：</strong>先讓學生獨立思考，再提供支架；不能讓 AI 直接替學生回答。</div>
        """,
        "notes": "時間：00:40–00:45（5分鐘）｜請教師思考每一層學生需要做甚麼。提醒五層問題鏈是本工作坊的設計支架，可依課題微調，重點是由淺入深促進推理。",
        "dispatch": "手冊 A01 第 5 頁。"
    },
    {
        "num": 12, "module": "02 課程與探究活動", "time": "00:45–00:50", "mins": 5, "prompt_code": "P02",
        "title": "示範｜生成探究活動紙及教師指引",
        "subtitle": "AI 產出必須包括可驗證的數學答案。",
        "body": """
        <div class="s-card">
          <strong>示範提示詞重點（初二「一次函數的實際應用」15–20分鐘探究）：</strong>
          <ol class="clean-list">
            <li>生活情境與明確數學問題（列明數據、單位、定義域）</li>
            <li>觀察、猜想、建模、驗證、遷移五層問題鏈</li>
            <li>每題預期學習能力及三種可能錯誤</li>
            <li>不直接給答案的教師引導提問</li>
            <li>完整答案與驗證；不需學生手機。輸出：<strong>學生版活動紙 ＋ 教師指引</strong>。</li>
          </ol>
        </div>
        <div class="check"><strong>操作提醒：</strong>先看活動是否真的要求學生推理，再逐題檢查數學條件與答案。</div>
        """,
        "notes": "時間：00:45–00:50（5分鐘）｜在同一對話貼入 P02 示範提示詞，展示初稿，快速核查情境、問題層次、答案與時間；請學員指出一項需要人工修訂的地方。參考材料 05 G02 示範；離線用 12A p.3。",
        "dispatch": "材料 05 探究模板示範；準備下一頁派發材料 04 六組案例。"
    },
    {
        "num": 13, "module": "02 課程與探究活動", "time": "00:50–00:53", "mins": 3,
        "title": "六組任務分配",
        "subtitle": "每組 5 人；可用自己的教材替代示例，但課題全程保持一致。",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">G01 第1組（初一）</span><strong>一元一次方程</strong><span>文具套裝的未知價格｜建模與等式</span></div>
          <div class="s-card"><span class="s-num">G02 第2組（初二）</span><strong>一次函數</strong><span>單車租借方案｜變量關係與數形結合</span></div>
          <div class="s-card"><span class="s-num">G03 第3組（初三）</span><strong>二次函數</strong><span>20米圍欄花圃｜圖像性質與配方法最值</span></div>
          <div class="s-card"><span class="s-num">G04 第4組（初二）</span><strong>三角形全等</strong><span>校園間接測量｜SAS 幾何推理與證明</span></div>
          <div class="s-card"><span class="s-num">G05 第5組（初二）</span><strong>統計與概率</strong><span>攤位五區轉盤｜試驗頻率與理論概率</span></div>
          <div class="s-card"><span class="s-num">G06 第6組（初三/高一）</span><strong>數列</strong><span>火柴棒相連正方形｜結構規律與通項</span></div>
        </div>
        <div class="out"><strong>組內 5 角色（每模組輪換）：</strong>組長兼時間管理 · AI操作 · 課程設計 · 數學核查 · 紀錄及匯報</div>
        """,
        "notes": "時間：00:50–00:53（3分鐘）｜派發材料 04 組別案例（A03 共用指引每組1份 ＋ A04–A09 各組專屬教材每人1份）；確認分組課題與5角色分工。導師參考答案 B06 勿提前派發。",
        "dispatch": "📢 00:50 準時派發：A03 六組共用指引 ＋ A04～A09 各組專屬教材（或開啟「六組案例與診所」頁）。"
    },
    {
        "num": 14, "module": "02 課程與探究活動", "time": "00:53–01:08", "mins": 15, "timer_preset": 900, "prompt_code": "P02",
        "title": "實作 02｜設計一項數學探究活動",
        "subtitle": "小組實作 15 分鐘（2分情境 ＋ 4分生成 ＋ 5分兩人試做 ＋ 4分修訂）｜沿用同一課題。",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>設定目標（2分鐘）：</strong>依本組案例確認學生程度、課時、可觀察學習目標 O1–O3。</li>
          <li><strong>生成初稿（4分鐘）：</strong>使用 P02 五層問題鏈提示詞生成探究活動紙與教師指引。</li>
          <li><strong>模擬試做（5分鐘）：</strong>組內<strong>兩位教師模擬學生實際解題</strong>，計時並找出卡點。</li>
          <li><strong>人工修訂（4分鐘）：</strong>修改問題、支架與答案，同時保存初稿及修訂稿。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>15–20分鐘五層探究活動紙（學生版）＋ 教師指引（含答案）</div>
          <div class="check" style="margin:0;"><strong>驗收重點：</strong>有思考、推理或遷移；條件和答案經人工驗算。</div>
        </div>
        """,
        "notes": "時間：00:53–01:08（15分鐘）｜啟動15分鐘計時。導師巡組提問：「學生需要思考，還是照步驟算？」優先協助修正數學條件錯誤、定義域遺漏及不合理情境。",
        "dispatch": "材料 05 數學探究活動設計模板（數碼檔或紙本備援 E01）＋ 提示詞 P02。"
    },
    {
        "num": 15, "module": "02 課程與探究活動", "time": "01:08–01:15", "mins": 7, "timer_preset": 420,
        "title": "探究活動：快速同儕評議",
        "subtitle": "每組自查 3 分鐘 → 典型案例分享 2 分鐘 → 導師點評 2 分鐘",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 數學意義</span><strong>情境與數學目標一致嗎？</strong></div>
          <div class="s-card"><span class="s-num">02 問題層次</span><strong>五層是否真的由淺入深？</strong></div>
          <div class="s-card"><span class="s-num">03 參與機會</span><strong>學生有獨立思考與交流嗎？</strong></div>
          <div class="s-card"><span class="s-num">04 數學準確</span><strong>條件、解法、答案均核實？</strong></div>
          <div class="s-card"><span class="s-num">05 課堂可行</span><strong>能在 15–20 分鐘完成？</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">06 修訂證據</span><strong>至少記錄一項人工修改！</strong></div>
        </div>
        """,
        "notes": "時間：01:08–01:15（7分鐘）｜3分鐘組內依材料05第4頁清單自查；2分鐘邀一組分享試做發現的卡點與修訂；2分鐘導師總結。未試做或未驗算須標記「待核」；未完成組允許先縮成3個核心問題。",
        "dispatch": "手冊 A01 第 6 頁檢核清單。"
    },
    {
        "num": 16, "module": "03 課前備課", "time": "01:15–01:20", "mins": 5,
        "title": "AI 輔助備課：五個步驟",
        "subtitle": "將重複性工作交給 AI，保留教師的專業判斷。",
        "body": """
        <div class="slide-flow-5">
          <div class="s-step"><span>01 提供教材</span><strong>課程要求</strong><small>文字摘要與已學知識</small></div>
          <div class="s-step"><span>02 分析學情</span><strong>常見困難</strong><small>先備診斷與能力差異</small></div>
          <div class="s-step"><span>03 生成教案</span><strong>40分鐘流程</strong><small>把 P02 探究帶入全課</small></div>
          <div class="s-step"><span>04 分層資源</span><strong>A / B / C 三層</strong><small>基礎、應用、拓展</small></div>
          <div class="s-step"><span>05 人工核查</span><strong>驗算與調整</strong><small>學生版與答案分開</small></div>
        </div>
        """,
        "notes": "時間：01:15–01:20（5分鐘）｜提醒把前一模組已核實的探究成果直接帶入，不要重新生成。免費平台若不能上傳教材檔案，貼入簡短純文字摘要即可。",
        "dispatch": "手冊 A01 第 7 頁。"
    },
    {
        "num": 17, "module": "03 課前備課", "time": "01:20–01:25", "mins": 5,
        "title": "示範｜40分鐘微型教案",
        "subtitle": "一次函數：將探究活動放進完整課堂（5＋5＋15＋8＋5＋2＝40 分鐘）。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>教學環節</th><th>時間</th><th>教學活動與學習證據</th></tr></thead>
            <tbody>
              <tr><td><strong>1. 導入</strong></td><td>5 分鐘</td><td>比較兩種單車租借方案，學生預測並說理由</td></tr>
              <tr><td><strong>2. 知識回顧</strong></td><td>5 分鐘</td><td>以 y=2x+3 代入診斷，回顧斜率與截距</td></tr>
              <tr><td><strong>3. 數學探究</strong></td><td>15 分鐘</td><td>建模、畫圖、比較方案（Q1–Q4 及 Q5 起步）</td></tr>
              <tr><td><strong>4. 交流說理</strong></td><td>8 分鐘</td><td>首3分鐘完成 Q5 遷移（合共18分鐘探究），後5分鐘解釋交點意義</td></tr>
              <tr><td><strong>5. 分層練習</strong></td><td>5 分鐘</td><td>按課堂學習證據選做 A1、B1 或 C1（非全班做完三題）</td></tr>
              <tr><td><strong>6. 離堂評量</strong></td><td>2 分鐘</td><td>用一句話解釋交點 (4, 60) 的實際意義</td></tr>
            </tbody>
          </table>
        </div>
        """,
        "notes": "時間：01:20–01:25（5分鐘）｜【勘誤 E03 重點】說明材料05的18分鐘探究＝本課數學探究15分鐘＋交流說理首3分鐘（課堂第10–28分鐘），不要把18分鐘另外加到40分鐘外！",
        "dispatch": "材料 06 微型教案示範（第 6 頁）。"
    },
    {
        "num": 18, "module": "03 課前備課", "time": "01:25–01:30", "mins": 5,
        "title": "分層教學不只是改變數字大小",
        "subtitle": "共同學習目標：理解一次函數的實際應用（學生可按學習證據動態選擇支架）。",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card">
            <span class="s-num">Level A · 基礎鞏固（2分）</span>
            <strong>理解與計算（提供代入框架）</strong>
            <span>已知 y = 20 + 10x，計算 2 及 4 小時費用。（答：40 元、60 元）</span>
          </div>
          <div class="s-card">
            <span class="s-num">Level B · 應用提升（5分）</span>
            <strong>自主建模與比較（遮蓋 A 式）</strong>
            <span>建立兩方案函數式，求費用相等時間與費用並說明交點意義。（答：(4, 60)）</span>
          </div>
          <div class="s-card s-card-hi">
            <span class="s-num">Level C · 思維拓展（5分）</span>
            <strong>條件改變與遷移解釋</strong>
            <span>A 基本費增至 30 元，求新交點及 0–8 小時分段策略與平移理由。（答：(6, 90)）</span>
          </div>
        </div>
        """,
        "notes": "時間：01:25–01:30（5分鐘）｜強調避免給學生貼固定能力標籤。依【勘誤 E02】，正式 06 工作紙 C1 為 5 分規準：新式1、x=6得1、交點(6,90)1、完整三段決策1、A直線向上平移10元使交點右移2小時解釋1。",
        "dispatch": "手冊 A01 第 7 頁＋材料 06 第 8–11 頁。"
    },
    {
        "num": 19, "module": "03 課前備課", "time": "01:30–01:45", "mins": 15, "timer_preset": 900, "prompt_code": "P03",
        "title": "實作 03｜教案與分層工作紙",
        "subtitle": "小組實作 15 分鐘（2分目標 ＋ 5分教案 ＋ 5分每人出題 ＋ 3分整合）",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>沿用探究（2分鐘）：</strong>指定共同學習目標，沿用 P02 已核實探究活動與數學條件。</li>
          <li><strong>生成教案（5分鐘）：</strong>用 P03 生成總長恰好 40 分鐘的微型教案。</li>
          <li><strong>每人出題（5分鐘）：</strong>每位組員貢獻至少一道分層題，先確保 <strong>A／B／C 各至少一題</strong>（有餘力再擴至 3/3/2 題）。</li>
          <li><strong>分開保存（3分鐘）：</strong>學生版（不含答案）與教師版（含完整解法、驗算與評分）分開整理。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>40分鐘微型教案 ＋ A/B/C 分層工作紙初稿 ＋ 教師答案</div>
          <div class="check" style="margin:0;"><strong>驗收重點：</strong>同一目標；不同認知要求；逐題人工驗算。</div>
        </div>
        """,
        "notes": "時間：01:30–01:45（15分鐘）｜啟動15分鐘計時。導師巡組問：「三層題的認知要求有何差別？還是只改了數字？」提醒 B1 若考建模須遮蓋 A1 已給的公式。",
        "dispatch": "材料 06 微型教案及分層工作紙模板（數碼檔或紙本備援 E02）＋ 提示詞 P03。"
    },
    {
        "num": 20, "module": "03 課前備課", "time": "01:45–01:50", "mins": 5, "timer_preset": 300,
        "title": "課前資源核查｜用教師眼光看 AI",
        "subtitle": "相鄰組交換至少一題（5 分鐘），逐步獨立驗算數學內容及學習支架。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">01 目標一致</span><strong>題目是否對應共同教學目標？</strong></div>
          <div class="s-card"><span class="s-num">02 數學正確</span><strong>條件充分？定義域合理？答案唯一或合理開放？</strong></div>
          <div class="s-card"><span class="s-num">03 難度適切</span><strong>A/B/C 是否真的反映不同認知層次？</strong></div>
          <div class="s-card"><span class="s-num">04 教師可用</span><strong>學生版不含答案；教師版解法與給分清楚。</strong></div>
        </div>
        """,
        "notes": "時間：01:45–01:50（5分鐘）｜讓相鄰組互換至少一題獨立重算，保留核查人姓名及修訂版本；不合格題當場修正或刪除。提醒完整 A4 美化排版為課後項目。",
        "dispatch": "手冊 A01 第 8 頁同儕核查欄。"
    },
    {
        "num": 21, "module": "中場休息", "time": "01:50–02:05", "mins": 15, "timer_preset": 900,
        "title": "中場休息 15 分鐘",
        "subtitle": "請於相對時間 02:05 準時回到座位復課。",
        "body": """
        <div class="warn" style="font-size:1.08rem;">
          <strong>💾 休息前必做（先保存，再離座）：</strong>
          <ul class="clean-list">
            <li>將上半場的<strong>提示詞、探究活動、40分鐘微型教案、分層工作紙與教師答案</strong>保存到本地文件。</li>
            <li>下半場（模組 04–06）將繼續沿用<strong>同一課題及工作紙上已核實的一道題</strong>！</li>
          </ul>
        </div>
        """,
        "notes": "時間：01:50–02:05（15分鐘）｜嚴格計時15分鐘不延長，02:05準時復課。導師趁休息檢查網絡連線、檢視進度較慢的小組並備妥 07 遊戲卡（A10、A11）。",
        "dispatch": "導師預備下半場 02:17 派發之 A10 遊戲規則計分表與 A11 共同挑戰卡（A02 解密頁仍嚴禁派發！）。"
    },
    {
        "num": 22, "module": "04 課中教學", "time": "02:05–02:09", "mins": 4,
        "title": "課中應用：教師使用 AI，學生仍然思考",
        "subtitle": "學生無須登入 AI 或攜帶手機；課堂核心仍是學生解題與說理。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">01 概念可視化</span><strong>圖像、數值表與控制變量比較</strong></div>
          <div class="s-card"><span class="s-num">02 課堂提問</span><strong>從觀察、比較到解釋推理的問題鏈</strong></div>
          <div class="s-card"><span class="s-num">03 一題多解</span><strong>比較不同方法（如代數解 vs 圖解）及數學本質</strong></div>
          <div class="s-card"><span class="s-num">04 錯誤辨析</span><strong>預製模擬錯誤、引導學生定位與修正</strong></div>
        </div>
        """,
        "notes": "時間：02:05–02:09（4分鐘）｜介紹課中四種模式：所有示範圖像與辨析素材皆由教師課前用 AI 輔助準備並核查，課中透過黑板、投影或紙本實施。",
        "dispatch": "手冊 A01 第 9 頁。"
    },
    {
        "num": 23, "module": "04 課中教學", "time": "02:09–02:13", "mins": 4,
        "title": "概念可視化｜一次函數 y = kx + b（k ≠ 0）",
        "subtitle": "控制變量比較：先固定截距比較斜率，再固定斜率比較截距。",
        "body": SVG_SLIDE_23,
        "notes": "時間：02:09–02:13（4分鐘）｜在投影或黑板比較兩組直線；特別指出 k=0 時為常數函數 y=b，不是通常定義的一次函數。圖像觀察範圍 x∈[-3,3]。",
        "dispatch": "手冊 A01 第 9 頁圖像區（可搭配課後延伸提示詞 P09）。"
    },
    {
        "num": 24, "module": "04 課中教學", "time": "02:13–02:17", "mins": 4,
        "title": "從圖像生成課堂提問",
        "subtitle": "不追求炫目的動態軟件，重點是學生能否解釋數學關係。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">01 觀察</span><strong>哪幾條線有共同的 y 軸交點？</strong><span>（答：固定 b = 0 的三條線均交於原點 (0,0)）</span></div>
          <div class="s-card"><span class="s-num">02 比較</span><strong>當 k 由正變負時，圖像有甚麼變化？</strong><span>（答：由左低右高遞增，變為左高右低遞減）</span></div>
          <div class="s-card"><span class="s-num">03 解釋</span><strong>固定 k，為甚麼改變 b 會產生平行線？</strong><span>（答：每單位 x 的變化率相同，縱向平移 b 單位且不重合）</span></div>
          <div class="s-card s-card-hi"><span class="s-num">04 遷移</span><strong>設計兩條平行但不重合的直線，並說明理由。</strong><span>（例：y = x + 1 與 y = x − 2，斜率同為 1、截距不同）</span></div>
        </div>
        """,
        "notes": "時間：02:13–02:17（4分鐘）｜請學員先口頭作答，再討論如何追問學生驗證；強調不依賴現場互動軟件也能做高品質探究提問。",
        "dispatch": "手冊 A01 第 9 頁問題表。"
    },
    {
        "num": 25, "module": "04 課中教學", "time": "02:17–02:20", "mins": 3,
        "title": "AI 錯誤診所｜遊戲規則",
        "subtitle": "每組扮演數學診斷專家：找錯、說因、設計提問（三題共 18 分）。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">① 定位錯誤｜1 分</span><strong>精確找出第一個錯誤步驟或不充分推論。</strong></div>
          <div class="s-card"><span class="s-num">② 分析錯因｜2 分</span><strong>提出與作答證據相連的可能理解困難（保留假設語氣）。</strong></div>
          <div class="s-card"><span class="s-num">③ 引導問題｜2 分</span><strong>不直接公布答案，提供下一步思考線索促進修正。</strong></div>
          <div class="s-card"><span class="s-num">④ 反例或驗證｜1 分</span><strong>提供獨立計算、代回驗算或有效幾何反例。</strong></div>
        </div>
        <div class="warn"><strong>節奏（每題 3 分鐘）：</strong>15秒個人獨立判斷 → 45秒組內討論 → 60秒記錄與代表分享 → 60秒揭示重點與初評。</div>
        """,
        "notes": "時間：02:17–02:20（3分鐘）｜派發 07 遊戲卡（A10 規則計分表＋A11 C01–C03 共同挑戰卡）。聲明案例為預製教學模擬，非真實 AI 輸出。手冊解密頁 A02 暫不派發！",
        "dispatch": "📢 02:17 派發：A10 遊戲規則及計分 ＋ A11 共同挑戰及空白卡（嚴禁派發 A02 解密頁！）。"
    },
    {
        "num": 26, "module": "04 課中教學", "time": "02:20–02:23", "mins": 3, "clinic_timer": True,
        "title": "診所 01｜代數運算（C01）",
        "subtitle": "模擬錯誤｜請先獨立思考 15 秒，找出第一個錯誤步驟。",
        "body": """
        <div class="two-col">
          <div class="s-card">
            <span class="s-num">題目</span>
            <strong style="font-size:1.35rem;">2(x + 3) = 14，求 x。</strong>
          </div>
          <div class="warn" style="margin:0;">
            <span class="s-num">模擬錯誤解法（待診斷）</span>
            <p style="font-size:1.25rem;font-weight:700;margin:6px 0;">2x + 3 = 14<br>2x = 11<br>x = 5.5</p>
          </div>
        </div>
        <div class="check"><strong>小組任務（6分）：</strong>① 定位第一個錯誤（1分） · ② 可能錯因假設（2分） · ③ 不給答案的引導問題（2分） · ④ 代回驗算（1分）</div>
        <details class="gate"><summary>導師初評揭示（組員分享後點擊展開）</summary><div class="gate-body">
          <strong>關鍵揭示：</strong>首步展開常數項漏乘 2（應為 2x + 6 = 14，x = 4）。引導：「兩個 (x + 3) 合起來共有多少個 x 和多少個 3？」代回 2(4+3)=14，而 5.5 代回得 17≠14。
        </div></details>
        """,
        "notes": "時間：02:20–02:23（3分鐘）｜可點上方「啟動診所3分鐘四段計時」：15秒獨立、45秒討論、60秒記錄分享、60秒揭示初評。",
        "dispatch": "使用 A11 C01 卡及 A10 計分表（手冊 A01 第 10 頁）。"
    },
    {
        "num": 27, "module": "04 課中教學", "time": "02:23–02:26", "mins": 3, "clinic_timer": True,
        "title": "診所 02｜幾何推理（C02）",
        "subtitle": "模擬錯誤｜請判斷推論是否成立，並提出具體反例。",
        "body": """
        <div class="two-col" style="align-items:center;">
          <div class="warn" style="margin:0;">
            <span class="s-num">模擬錯誤說法（待診斷）</span>
            <p style="font-size:1.18rem;font-weight:700;margin:8px 0;">「三組對應角分別相等，所以根據 AAA 可判定兩個三角形全等。」</p>
          </div>
          <div style="background:#FFFFFF;border:1px solid var(--line);border-radius:10px;padding:12px;text-align:center;">
            <svg viewBox="0 0 280 120" style="width:100%;max-width:260px;height:auto;">
              <polygon points="20,100 80,100 20,55" fill="#E6F4F3" stroke="#007F83" stroke-width="2.5"/>
              <text x="45" y="115" font-size="11" fill="#153344">3, 4, 5</text>
              <polygon points="125,105 245,105 125,15" fill="#FFF6ED" stroke="#C26C27" stroke-width="2.5"/>
              <text x="175" y="117" font-size="11" fill="#153344">6, 8, 10（形狀相同，大小不同）</text>
            </svg>
          </div>
        </div>
        <div class="check"><strong>小組任務（6分）：</strong>① 定位錯誤推論（1分） · ② 可能錯因假設（2分） · ③ 引導問題（2分） · ④ 具體反例（1分）</div>
        <details class="gate"><summary>導師初評揭示（組員分享後點擊展開）</summary><div class="gate-body">
          <strong>關鍵揭示：</strong>AAA 只能判定<strong>相似</strong>，不保證全等。可能混淆形狀相同與大小相同。引導：「把三角形按比例放大兩倍，角度與邊長各如何改變？」反例：邊長 3, 4, 5 與 6, 8, 10 的直角三角形對應角相等但邊長不等。
        </div></details>
        """,
        "notes": "時間：02:23–02:26（3分鐘）｜同上四段節奏：15秒獨立、45秒討論、60秒分享、60秒初評。",
        "dispatch": "使用 A11 C02 卡及 A10 計分表。"
    },
    {
        "num": 28, "module": "04 課中教學", "time": "02:26–02:29", "mins": 3, "clinic_timer": True,
        "title": "診所 03｜概率概念（C03）",
        "subtitle": "模擬錯誤｜假設公平硬幣每次擲出結果相互獨立。",
        "body": """
        <div class="s-card" style="text-align:center;margin-bottom:12px;">
          <div style="display:flex;justify-content:center;gap:10px;flex-wrap:wrap;margin-bottom:8px;">
            <span class="coin-tag">正</span><span class="coin-tag">正</span><span class="coin-tag">正</span><span class="coin-tag">正</span><span class="coin-tag">正</span><span class="coin-tag coin-q">第6次 ?</span>
          </div>
          <strong>題目：前 5 次均為正面，第 6 次出現反面的概率是多少？</strong>
        </div>
        <div class="warn"><strong>模擬錯誤說法：</strong>「反面的概率會大於 50%，因為已經連續出現 5 次正面，下一次較容易出現反面。」</div>
        <details class="gate"><summary>導師初評揭示（組員分享後點擊展開）</summary><div class="gate-body">
          <strong>關鍵揭示：</strong>公平且每次獨立，第 6 次反面概率仍是 <strong>1/2（50%）</strong>。可能錯因：誤解獨立試驗或賭徒謬誤（以為短期結果必須平衡）。引導：「硬幣會記得前五次的結果嗎？先前結果有改變第 6 次的物理機制嗎？」
        </div></details>
        """,
        "notes": "時間：02:26–02:29（3分鐘）｜討論完畢進入 02:29 解密環節，此時才可派發 A02 手冊解密頁（第11、16頁）！",
        "dispatch": "使用 A11 C03 卡；02:29 結束後準備派發 A02。"
    },
    {
        "num": 29, "module": "04 課中教學", "time": "02:29–02:35", "mins": 6, "timer_preset": 360,
        "title": "診所解密｜由錯誤走向學生思維",
        "subtitle": "不要把一個錯誤直接等同於能力不足（三題總分 18 分互核）。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>挑戰案例</th><th>可能錯因（待驗證假設）</th><th>不直接給答案的引導與數學驗證</th></tr></thead>
            <tbody>
              <tr><td><strong>C01 代數</strong></td><td>未完整運用乘法分配律（或抄寫疏漏）</td><td>問：2個 (x+3) 共有多少個 3？正解 2x+6=14，x=4，代回驗算得 14。</td></tr>
              <tr><td><strong>C02 幾何</strong></td><td>混淆相似（同形）與全等（同形同大小）</td><td>問：按比例放大兩倍，角與邊如何變？反例：邊長 3,4,5 與 6,8,10。</td></tr>
              <tr><td><strong>C03 概率</strong></td><td>誤解獨立試驗（短期平衡／賭徒謬誤）</td><td>問：硬幣是否記得上次結果？公平獨立下 P(第6次反面)=1/2。</td></tr>
            </tbody>
          </table>
        </div>
        <div class="out"><strong>計分與重要提醒：</strong>組間互核確認 /18 分（遊戲回饋不代表個人能力評級）。末 1–2 分鐘可獨立收齊未曝光個人數學短題 M01（或另測）。</div>
        """,
        "notes": "時間：02:29–02:35（6分鐘）｜【派發節點】現在派發 A02 手冊解密及附錄（原手冊第11及16頁）！若在此刻施測 A22 個人數學短題 M01，必須使用未曝光同構題並先收卷再講解。",
        "dispatch": "📢 02:29 解密後派發：A02 手冊解密及附錄（p.11, 16）；選用收卷：A22 個人數學短題_裁剪。"
    },
    {
        "num": 30, "module": "04 課中教學", "time": "02:35–02:45", "mins": 10, "timer_preset": 600, "prompt_code": "P04",
        "title": "實作 04｜設計自己的錯誤診所",
        "subtitle": "小組實作 10 分鐘（2分選題 ＋ 4分生成三種錯誤 ＋ 4分核查與設計引導）",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>選題與獨立正解（2分鐘）：</strong>從本組分層工作紙選一道題（如 B1），教師先確認正確解法。</li>
          <li><strong>模擬三種錯誤（4分鐘）：</strong>貼入 P04，請 AI 模擬三種不同類型錯誤（概念／運算／推理或表達），清楚標記「模擬錯誤」。</li>
          <li><strong>區分證據與推測（4分鐘）：</strong>核查第一個錯誤步驟、可能錯因（假設）、驗證追問與不透露答案的引導提問。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>同一題的三種模擬錯誤 ＋ 可能錯因 ＋ 引導策略 ＋ 正確答案</div>
          <div class="check" style="margin:0;"><strong>驗收重點：</strong>明確標示模擬；可見證據與錯因推測分開；保存供 P05 續用。</div>
        </div>
        """,
        "notes": "時間：02:35–02:45（10分鐘）｜啟動10分鐘計時。派發 A12 六組延伸卡作參考備用（不必照抄卡上作答）。巡組問：「哪一步出錯？你如何確認學生的真正錯因？」",
        "dispatch": "📢 02:35 派發：A12 六組延伸卡（每組對應卡）＋ 提示詞 P04。"
    },
    {
        "num": 31, "module": "05 課後評量", "time": "02:45–02:52", "mins": 7,
        "title": "從批改作業，到診斷與再教學",
        "subtitle": "形成性評量循環：以學習證據決定下一步支援，不推斷學生固定能力。",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 收集作答</span><strong>保留實際解題步驟與原始證據</strong></div>
          <div class="s-card"><span class="s-num">02 辨識錯誤</span><strong>先肯定正確部分，再定位首個錯誤或不足</strong></div>
          <div class="s-card"><span class="s-num">03 判斷錯因</span><strong>提出待驗證的認知假設（非確診）</strong></div>
          <div class="s-card"><span class="s-num">04 提供回饋</span><strong>給出下一步思考方向，不直接給答案</strong></div>
          <div class="s-card"><span class="s-num">05 補救練習</span><strong>提供支架，對準同一具體學習困難</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">06 再次評量</span><strong>撤去支架，以同能力新題檢視是否改善</strong></div>
        </div>
        """,
        "notes": "時間：02:45–02:52（7分鐘）｜先問教師日常批改通常記錄甚麼，引導從「只打對錯」走向六步形成性評量循環。強調單次作答資料不足時不能定論。",
        "dispatch": "手冊 A01 第 12 頁；準備派發 A13 共同 S01–S05 作答。"
    },
    {
        "num": 32, "module": "05 課後評量", "time": "02:52–02:57", "mins": 5,
        "title": "案例｜五位模擬學生的作答（S01–S05）",
        "subtitle": "題目：方案 A 為 y = 20 + 10x、方案 B 為 y = 15x（0 ≤ x ≤ 8），求費用相同的時間並解釋。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>學生編號</th><th>模擬原始作答</th></tr></thead>
            <tbody>
              <tr><td><strong>S01</strong></td><td>20 + 10x = 15x，x = 4，兩方案均 60 元。</td></tr>
              <tr><td><strong>S02</strong></td><td>20 = 25x，x = 0.8。</td></tr>
              <tr><td><strong>S03</strong></td><td>x = 4。</td></tr>
              <tr><td><strong>S04</strong></td><td>20 + 10x = 0，x = −2。</td></tr>
              <tr><td><strong>S05</strong></td><td>B 沒有基本費，所以 B 永遠較便宜。</td></tr>
            </tbody>
          </table>
        </div>
        """,
        "notes": "時間：02:52–02:57（5分鐘）｜派發 A13（材料08第2頁），先讓學員自行觀察五份答案並肯定正確部分：S01完整正確；S02等式化簡錯；S03答案對但表達不完整；S04令A=0；S05只看截距。",
        "dispatch": "📢 02:52 派發：A13 共同 S01 至 S05 作答（每組1份）。"
    },
    {
        "num": 33, "module": "05 課後評量", "time": "02:57–03:02", "mins": 5,
        "title": "證據與推測：不要過度診斷",
        "subtitle": "AI 可提出錯因假設，教師須用進一步追問驗證。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>作答</th><th>可觀察的具體證據（事實）</th><th>可能錯因（待驗證假設）與追問</th></tr></thead>
            <tbody>
              <tr><td><strong>S02</strong></td><td>將等式化為 20 = 25x，得 x = 0.8</td><td>可能移項／等式運算困難或筆誤 → 追問：從原式到 20=25x 你對兩邊做了甚麼？</td></tr>
              <tr><td><strong>S03</strong></td><td>只寫 x = 4，無列式及情境解釋</td><td>表達未完整；<strong>未能判定是否不理解</strong> → 追問：4 代表甚麼單位？兩方案各收多少？</td></tr>
              <tr><td><strong>S04</strong></td><td>將方案 A 費用設為 20 + 10x = 0</td><td>可能誤解「費用相等」條件 → 追問：題意是 A 免費，還是 A 與 B 費用一樣？</td></tr>
              <tr><td><strong>S05</strong></td><td>以無基本費推斷所有時間皆較便宜</td><td>可能忽略每小時費率（斜率）影響 → 追問：每增加 1 小時，兩方案各增加多少元？</td></tr>
            </tbody>
          </table>
        </div>
        """,
        "notes": "時間：02:57–03:02（5分鐘）｜重點示範 S03 不一定不懂，只是省略書寫，不能判為全錯或不懂概念；不把 AI 診斷當成學生能力確診。",
        "dispatch": "手冊 A01 第 12 頁。"
    },
    {
        "num": 34, "module": "05 課後評量", "time": "03:02–03:06", "mins": 4,
        "title": "示範｜由一般評語改為引導式回饋與三分支援題",
        "subtitle": "讓學生知道下一步如何思考，並以「有支架補救 → 無支架再評量」檢視改善。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>一般評語（無行動方向）</th><th>具針對性的引導式回饋（不直接洩露答案）</th></tr></thead>
            <tbody>
              <tr><td>計算錯誤，重做。</td><td><strong>等式兩邊同時減去 10x 後，剩下甚麼？</strong></td></tr>
              <tr><td>答案不完整。</td><td><strong>x = 4 代表甚麼？此時兩方案的費用各是多少？</strong></td></tr>
              <tr><td>不理解題意。</td><td><strong>兩方案費用相同，應該是哪兩個量相等？</strong></td></tr>
              <tr><td>結論錯誤。</td><td><strong>比較租借 2 及 6 小時的費用，原判斷還成立嗎？</strong></td></tr>
            </tbody>
          </table>
        </div>
        <div class="out"><strong>【勘誤 E01 統一規準】S02 支援題（每題 3 分＝等價化簡 1＋求解 1＋代入驗算 1）：</strong><br>
        • <strong>補救題（有支架）：</strong>解 12 + 3x = 7x（提示兩邊同減 3x 並代回驗算）→ x = 3，兩邊均 21。<br>
        • <strong>再評量（無支架）：</strong>解 18 + 4x = 10x，並代回驗算 → x = 3，兩邊均 30。</div>
        """,
        "notes": "時間：03:02–03:06（4分鐘）｜【勘誤 E01 強制口徑】正式 P05 支援題統一採材料 08 導師版 3 分規準（化簡1、求解1、代入驗算1），題幹須明示驗算！手冊附錄舊2分僅作簡化例。",
        "dispatch": "準備派發 A14 六組專屬作答及 A15 學習診斷空白表。"
    },
    {
        "num": 35, "module": "05 課後評量", "time": "03:06–03:18", "mins": 12, "timer_preset": 720, "prompt_code": "P05",
        "title": "實作 05｜診斷、補救與再評量",
        "subtitle": "小組實作 12 分鐘（2分選三份作答 ＋ 4分 P05 生成 ＋ 4分人工修訂 ＋ 2分獨立驗算）",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>選取三份模擬作答（2分鐘）：</strong>優先沿用本組 P04 的三種模擬錯誤（或從材料 08 本組專屬五份作答選三份），不輸入真實學生個資。</li>
          <li><strong>建立三列診斷（4分鐘）：</strong>貼入 P05，區分具體錯誤證據、可能錯因（標明假設）與驗證追問。</li>
          <li><strong>設計回饋與兩道新題（4分鐘）：</strong>每列各寫一句引導回饋、一題<strong>有支架補救題</strong>、一題<strong>無支架獨立再評量新題</strong>（不可原題直接重做）。</li>
          <li><strong>人工驗算與 3 分規準（2分鐘）：</strong>逐題核對新題條件、解答及 3 分評分標準。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>三列學習診斷表 ＋ 補救與再評量參考答案（含 3 分規準）</div>
          <div class="check" style="margin:0;"><strong>驗收重點：</strong>回饋不直接給答案；錯因不武斷定論；新題已獨立驗算。</div>
        </div>
        """,
        "notes": "時間：03:06–03:18（12分鐘）｜啟動12分鐘計時。派發 A14（每組取本組專屬作答頁）及 A15 診斷空白表。導師巡組問：「補救與再評量是否對準同一困難，且撤去了支架？」",
        "dispatch": "📢 03:06 派發：A14 六組專屬作答（逐組派發對應頁）＋ A15 學習診斷空白表 ＋ 提示詞 P05。"
    },
    {
        "num": 36, "module": "05 課後評量", "time": "03:18–03:20", "mins": 2, "timer_preset": 120,
        "title": "評量核查｜能否真正改善學習？",
        "subtitle": "相鄰組快速互評 2 分鐘：交換核查一列回饋、補救與再評量新題。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">01 證據充分</span><strong>有引用具體作答步驟，而非空泛評語？</strong></div>
          <div class="s-card"><span class="s-num">02 回饋有效</span><strong>學生看完知道下一步如何思考，且未洩露答案？</strong></div>
          <div class="s-card"><span class="s-num">03 補救對準</span><strong>有支架補救題確實處理同一學習困難？</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">04 再評量獨立</span><strong>無支架新題能檢驗改善，且教師已人工驗算答案？</strong></div>
        </div>
        """,
        "notes": "時間：03:18–03:20（2分鐘）｜兩分鐘快速交換一列核查並記錄人工修訂；強調未核實的新題不能直接給學生使用。",
        "dispatch": "手冊 A01 第 13 頁互評欄。"
    },
    {
        "num": 37, "module": "06 整合與成果分享", "time": "03:20–03:30", "mins": 10, "timer_preset": 600, "prompt_code": "P06",
        "title": "實作 06｜把前五個模組整合成資源包",
        "subtitle": "小組整合 10 分鐘（3分整理索引 ＋ 4分數學強制核查 ＋ 3分準備五頁匯報）｜不要重新生成全部內容！",
        "body": """
        <div class="slide-grid-3">
          <div class="s-card"><span class="s-num">01 課程設計</span><strong>3項可觀察目標 ＋ 40分鐘流程</strong></div>
          <div class="s-card"><span class="s-num">02 探究活動</span><strong>15–20分鐘五層問題 ＋ 教師指引答案</strong></div>
          <div class="s-card"><span class="s-num">03 分層工作紙</span><strong>A/B/C 各至少1題（學生版與答案分開）</strong></div>
          <div class="s-card"><span class="s-num">04 錯誤辨析</span><strong>三種模擬錯誤 ＋ 錯因假設與引導</strong></div>
          <div class="s-card"><span class="s-num">05 學習診斷</span><strong>三列回饋、補救、再評量及3分規準答案</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">06 提示詞與修訂</span><strong>原提示詞、修訂提示詞 ＋ 真實人工修改紀錄</strong></div>
        </div>
        <div class="warn"><strong>強制要求：</strong>完成 A19 數學準確性放行檢核表；未完成或未驗算處誠實標記「待核」，不得讓 AI 覆寫已核查正確的條件與答案。</div>
        """,
        "notes": "時間：03:20–03:30（10分鐘）｜啟動10分鐘計時。派發材料 09 匯報模板（或 E03）及 A19 數學核查表（材料10第8頁）。3分整理索引、4分數學核查、3分填五頁匯報重點並分配講者。",
        "dispatch": "📢 03:20 派發：A19 數學核查表 ＋ 材料 09 三分鐘匯報 PPTX / 整合指引 DOCX（或紙本 E03）＋ 提示詞 P06。"
    },
    {
        "num": 38, "module": "06 整合與成果分享", "time": "03:30–03:48", "mins": 18, "pitch_timer": True,
        "title": "六組成果分享｜每組嚴格 3 分鐘（180 秒）",
        "subtitle": "重點不是朗讀教案，而是展示教師的專業判斷與人工修訂證據。",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>五頁匯報段落</th><th>嚴格時限</th><th>核心回答問題</th></tr></thead>
            <tbody>
              <tr><td><strong>1. 教學問題</strong></td><td><strong>30 秒</strong>（0:00–0:30）</td><td>原本希望解決學生甚麼具體學習困難與共同目標？</td></tr>
              <tr><td><strong>2. 最有價值成果</strong></td><td><strong>60 秒</strong>（0:30–1:30）</td><td>AI 協助完成了哪項促進數學思維的核心設計？</td></tr>
              <tr><td><strong>3. AI 的問題</strong></td><td><strong>45 秒</strong>（1:30–2:15）</td><td>初稿有甚麼數學、認知層次或直接給答案的問題不能直用？</td></tr>
              <tr><td><strong>4. 人工修訂與核查</strong></td><td><strong>30 秒</strong>（2:15–2:45）</td><td>教師實際如何修改、獨立驗算及仍待核實哪些項目？</td></tr>
              <tr><td><strong>5. 下一課落地</strong></td><td><strong>15 秒</strong>（2:45–3:00）</td><td>如何在無學生 AI/手機條件下實施並收集一項學習證據？</td></tr>
            </tbody>
          </table>
        </div>
        <div class="out"><strong>出場時序：</strong>03:30 G01 · 03:33 G02 · 03:36 G03 · 03:39 G04 · 03:42 G05 · 03:45 G06（循環觀察：G01→G02→G03→G04→G05→G06→G01）</div>
        """,
        "notes": "時間：03:30–03:48（18分鐘）｜03:30 派發 A16 六維評估規準與 A17 同儕互評表；導師持 B02 同步記錄證據。點擊上方「啟動 3 分鐘五段匯報計時器」逐組嚴格控時！",
        "dispatch": "📢 03:30 派發：A16 六維評估規準 ＋ A17 同儕互評表（導師使用 B02 小組評分表）。"
    },
    {
        "num": 39, "module": "06 整合與成果分享", "time": "03:48–03:52", "mins": 4, "timer_preset": 240,
        "title": "成果評議｜教學質量比形式更重要",
        "subtitle": "2 分鐘本組自評 ＋ 2 分鐘指定觀察組互評｜六維度 100 分量表",
        "body": """
        <div class="tw">
          <table>
            <thead><tr><th>評估維度</th><th>配分</th><th>可觀察證據重點</th></tr></thead>
            <tbody>
              <tr><td><strong>01 數學準確性（獨立強制門檻）</strong></td><td><strong>25 分</strong></td><td>條件、定義域、答案、圖像、推理正確，有獨立驗算證據</td></tr>
              <tr><td><strong>02 課程與教學適切性</strong></td><td><strong>20 分</strong></td><td>可觀察目標、學生程度及 40 分鐘課時逐項對齊</td></tr>
              <tr><td><strong>03 探究與數學思維</strong></td><td><strong>20 分</strong></td><td>五層問題鏈遞進，有獨立思考、推理、驗證與遷移</td></tr>
              <tr><td><strong>04 AI 應用能力</strong></td><td><strong>15 分</strong></td><td>六要素提示詞、多輪修訂與真實人工修改紀錄</td></tr>
              <tr><td><strong>05 差異化與評量</strong></td><td><strong>10 分</strong></td><td>A/B/C 認知分層支架、三列診斷、補救與無支架再評量</td></tr>
              <tr><td><strong>06 課堂可行性</strong></td><td><strong>10 分</strong></td><td>紙本／投影即可實施，不依賴學生手機或 AI</td></tr>
            </tbody>
          </table>
        </div>
        <div class="danger-box"><strong>【勘誤 E04 強制門檻】</strong>90+ 優秀、80–89 良好、70–79 達標、60–69 基本達標；<strong>有待核項目時不出正式總分；任何未修正數學錯誤或待核項一票阻止直接投入課堂！</strong></div>
        """,
        "notes": "時間：03:48–03:52（4分鐘）｜03:48 派發 A18 小組自評表。三種評分（自評、互評、導師正式分）分列於 B03 六組總表，不混算平均。",
        "dispatch": "📢 03:48 派發：A18 小組自評表（導師彙整於 B03 六組總表）。"
    },
    {
        "num": 40, "module": "06 整合與成果分享", "time": "03:52–03:55", "mins": 3,
        "title": "導師總結｜免費 AI 的可持續使用方式",
        "subtitle": "能獨立完成、能檢查、能重用，比追逐更多新工具重要。",
        "body": """
        <div class="grid-2">
          <div class="s-card"><span class="s-num">01 少而精</span><strong>聚焦一個真實課題，用結構化六要素提示詞多輪局部修訂</strong></div>
          <div class="s-card"><span class="s-num">02 先保存</span><strong>即時把提示詞、初稿與人工修訂複製到本地文件留存版本</strong></div>
          <div class="s-card s-card-hi"><span class="s-num">03 必核查</span><strong>教師親自獨立解題驗算、對照課程要求；未核不放行</strong></div>
          <div class="s-card"><span class="s-num">04 守私隱</span><strong>公共平台只用模擬資料；依學校政策處理真實學生作答</strong></div>
        </div>
        <div class="check"><strong>課後延伸：</strong>兩星期內實施一節真實課堂並提交教學遷移紀錄（材料 11 表單 D）；若今日採離線模式，復網後須補做一次真實平台生成與修訂存證。</div>
        """,
        "notes": "時間：03:52–03:55（3分鐘）｜總結專業判斷與免費平台應對底線（無法上傳用純文字、額度不足同題精簡提問或離線案例）。提醒未完成全量數學核查前不得直接發給學生。",
        "dispatch": "準備 03:55 派發 A21 個人離堂任務表（或開啟線上表單 B）。"
    },
    {
        "num": 41, "module": "06 整合與成果分享", "time": "03:55–04:00", "mins": 5, "timer_preset": 300,
        "title": "個人離堂任務｜檢視獨立能力",
        "subtitle": "最後 5 分鐘（30秒 ＋ 45秒 ＋ 3分鐘 ＋ 45秒）｜每位教師獨立完成，不用登入 AI、不由組員代答。",
        "body": """
        <ol class="clean-list" style="font-size:1.05rem;">
          <li><strong>E01 最有價值方法（30秒）：</strong>寫下一項可重用的 AI 數學教學應用方法。</li>
          <li><strong>E02 風險與核查（45秒）：</strong>指出一項 AI 風險及對應的具體人工核查方式（如獨立驗算）。</li>
          <li><strong>E03 獨立六要素提示詞（3分鐘）：</strong>為<strong>另一個真實數學課題</strong>（不可照抄本組成果）獨立寫出包含 Role、Context、Goal、Task、Constraints、Output 的提示詞。</li>
          <li><strong>E04 兩星期課堂計劃（45秒）：</strong>寫下未來兩星期計劃實施的班級、課題、活動與紙本／投影安排。</li>
        </ol>
        <div class="two-col">
          <div class="out" style="margin:0;"><strong>交付成果：</strong>收齊 30 份個人獨立離堂紀錄（T01–T30）</div>
          <div class="check" style="margin:0;"><strong>達標規準：</strong>提示詞前 7 項滿分（7/7）達標；綜合 ≥8/10 達標（M01 數學短題 2 分另計）。</div>
        </div>
        """,
        "notes": "時間：03:55–04:00（5分鐘）｜啟動最後5分鐘計時！派發 A21 個人離堂表（或請學員在「評估與離堂」頁填寫列印／匯出），收齊 30 份；離場前派發 A23 兩星期遷移表供課後 14 日內提交。",
        "dispatch": "📢 03:55 派發並收齊：A21 個人離堂（30份）；課後帶走：A23 兩星期遷移紀錄表。"
    },
]

DECK_EXTRA_CSS = """
.deck-shell {
  background: var(--surface);
  border: 2px solid var(--brand);
  border-radius: 14px;
  overflow: hidden;
  box-shadow: 0 8px 28px rgba(16, 37, 51, 0.10);
  margin-bottom: 24px;
}

.deck-shell:fullscreen, .deck-shell:-webkit-full-screen {
  border-radius: 0;
  border: none;
  display: flex;
  flex-direction: column;
  height: 100vh;
  width: 100vw;
  background: #F4F7F8;
  overflow-y: auto;
}

.deck-topbar {
  background: var(--brand);
  color: var(--inverse-text);
  padding: 10px 16px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  border-bottom: 3px solid var(--key);
}

.deck-controls {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.deck-select {
  min-height: 38px;
  padding: 6px 10px;
  border-radius: 6px;
  border: 1px solid rgba(255,255,255,0.3);
  background: #0D2230;
  color: #FFFFFF;
  font-family: inherit;
  font-size: 0.9rem;
  max-width: 280px;
}

.deck-btn {
  min-height: 38px;
  padding: 6px 12px;
  border-radius: 6px;
  border: 1px solid rgba(255,255,255,0.28);
  background: rgba(255,255,255,0.1);
  color: #FFFFFF;
  font-family: inherit;
  font-size: 0.88rem;
  font-weight: 700;
  cursor: pointer;
}

.deck-btn:hover {
  background: var(--key);
  border-color: var(--key);
}

.deck-btn-primary {
  background: var(--key);
  border-color: var(--key);
}

.deck-stage {
  position: relative;
  padding: 28px 32px;
  min-height: 460px;
  background: linear-gradient(180deg, #FFFFFF 0%, #F7FAFB 100%);
  flex: 1;
}

.deck-stage.laser-mode {
  cursor: none;
}

#annotCanvas {
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  z-index: 25;
  pointer-events: none;
}

#annotCanvas.drawing-active {
  pointer-events: auto;
  touch-action: none;
  cursor: crosshair;
}

#laserDot {
  position: absolute;
  width: 18px;
  height: 18px;
  margin-left: -9px;
  margin-top: -9px;
  border-radius: 50%;
  background: radial-gradient(circle, #FF2A2A 25%, rgba(255, 0, 0, 0.45) 70%, rgba(255, 0, 0, 0) 100%);
  box-shadow: 0 0 14px 5px rgba(255, 30, 30, 0.72);
  pointer-events: none;
  z-index: 30;
  display: none;
}

.deck-btn.active-tool {
  background: var(--hi);
  border-color: var(--hi);
  color: #FFFFFF;
}

.color-dot {
  width: 22px;
  height: 22px;
  border-radius: 50%;
  border: 2px solid rgba(255,255,255,0.65);
  cursor: pointer;
  padding: 0;
}

.color-dot.selected {
  border-color: #FFFFFF;
  box-shadow: 0 0 0 2px var(--hi);
}

.master-clock-bar {
  background: #0F2736;
  color: #E2EEF3;
  padding: 7px 16px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-size: 0.86rem;
  border-bottom: 1px solid rgba(255,255,255,0.14);
}

.master-clock-val {
  font-weight: 900;
  font-variant-numeric: tabular-nums;
  color: #8FDECF;
  font-size: 1rem;
  padding: 2px 8px;
  background: rgba(255,255,255,0.08);
  border-radius: 5px;
}

.pace-pill {
  display: inline-block;
  padding: 2px 9px;
  border-radius: 999px;
  font-weight: 700;
  font-size: 0.8rem;
  background: rgba(255,255,255,0.12);
}

.qr-overlay {
  position: fixed;
  inset: 0;
  z-index: 950;
  background: rgba(12, 28, 38, 0.82);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 18px;
  overflow-y: auto;
}

.qr-overlay.open {
  display: flex;
}

.qr-dialog {
  background: #FFFFFF;
  color: var(--text);
  border-radius: 16px;
  border: 3px solid var(--key);
  max-width: 720px;
  width: 100%;
  padding: 22px 24px;
  text-align: center;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.45);
  max-height: 94vh;
  overflow-y: auto;
}

.qr-tabs {
  display: flex;
  flex-wrap: wrap;
  justify-content: center;
  gap: 6px;
  margin-bottom: 14px;
}

.qr-tab {
  padding: 6px 11px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: var(--bg);
  color: var(--brand);
  font-size: 0.83rem;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
}

.qr-tab.active {
  background: var(--key);
  color: #FFFFFF;
  border-color: var(--key);
}

.slide-meta-bar {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  margin-bottom: 14px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--bg2);
}

.slide-mod-badge {
  background: var(--surface-strong);
  color: var(--key);
  border: 1px solid #A8D5D1;
  font-weight: 800;
  font-size: 0.88rem;
  padding: 4px 12px;
  border-radius: 999px;
}

.slide-time-tag {
  background: var(--brand);
  color: #FFFFFF;
  font-weight: 800;
  font-size: 0.9rem;
  padding: 4px 12px;
  border-radius: 6px;
}

.slide-title {
  font-size: 1.95rem;
  line-height: 1.28;
  color: var(--brand);
  margin: 0 0 6px;
}

.slide-subtitle {
  font-size: 1.06rem;
  color: var(--muted);
  margin: 0 0 18px;
  font-weight: 600;
}

.slide-body {
  font-size: 1.03rem;
}

.slide-grid-3 {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  margin: 12px 0;
}

.slide-flow-5 {
  display: grid;
  grid-template-columns: repeat(5, 1fr);
  gap: 10px;
  margin: 14px 0;
}

.s-step {
  background: #FFFFFF;
  border: 1px solid var(--line);
  border-top: 4px solid var(--key);
  border-radius: 10px;
  padding: 12px 10px;
}

.s-step span {
  display: block;
  font-size: 0.78rem;
  font-weight: 800;
  color: var(--key);
}

.s-step strong {
  display: block;
  font-size: 1rem;
  color: var(--brand);
  margin: 3px 0;
}

.s-step small {
  display: block;
  font-size: 0.84rem;
  color: var(--muted);
}

.s-card {
  background: #FFFFFF;
  border: 1px solid var(--line);
  border-left: 4px solid var(--key);
  border-radius: 10px;
  padding: 14px 16px;
}

.s-card-hi {
  border-left-color: var(--hi);
  background: #FFFBF6;
}

.s-card .s-num {
  display: block;
  font-size: 0.8rem;
  font-weight: 800;
  color: var(--key);
  margin-bottom: 3px;
}

.s-card-hi .s-num {
  color: var(--hi);
}

.s-card strong {
  display: block;
  color: var(--brand);
  font-size: 1.04rem;
  margin-bottom: 4px;
}

.s-card span {
  display: block;
  color: var(--muted);
  font-size: 0.92rem;
}

.coin-tag {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: var(--surface-strong);
  border: 2px solid var(--key);
  color: var(--brand);
  font-weight: 800;
}

.coin-q {
  width: auto;
  padding: 0 14px;
  border-radius: 999px;
  background: #FFF6ED;
  border-color: var(--hi);
  color: var(--hi);
}

/* Timer Widget Bar */
.timer-strip {
  background: var(--bg2);
  border-top: 1px solid var(--line);
  padding: 10px 18px;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
}

.timer-display {
  font-size: 1.35rem;
  font-weight: 900;
  font-variant-numeric: tabular-nums;
  color: var(--brand);
  background: #FFFFFF;
  border: 1px solid var(--line);
  padding: 4px 14px;
  border-radius: 8px;
  min-width: 110px;
  text-align: center;
}

.timer-display.urgent {
  background: #FDF2F2;
  color: var(--danger);
  border-color: var(--danger);
}

.stage-pill {
  display: inline-block;
  background: var(--brand);
  color: #FFFFFF;
  font-size: 0.86rem;
  font-weight: 700;
  padding: 4px 10px;
  border-radius: 6px;
}

/* Speaker Notes & Dispatch Drawer */
.notes-drawer {
  background: #102533;
  color: #E6F0F5;
  padding: 16px 22px;
  border-top: 3px solid var(--hi);
}

.notes-drawer.hidden {
  display: none;
}

.notes-grid {
  display: grid;
  grid-template-columns: 1.5fr 1fr;
  gap: 16px;
}

.progress-track {
  height: 5px;
  background: #D5E1E5;
  width: 100%;
}

.progress-bar {
  height: 100%;
  background: var(--key);
  width: 2.4%;
  transition: width 0.2s ease;
}

@media (max-width: 860px) {
  .slide-grid-3 {
    grid-template-columns: 1fr 1fr;
  }
  .slide-flow-5 {
    grid-template-columns: 1fr 1fr;
  }
  .notes-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .deck-stage {
    padding: 18px 16px;
    min-height: auto;
  }
  .slide-title {
    font-size: 1.42rem;
  }
  .slide-grid-3, .slide-flow-5 {
    grid-template-columns: 1fr !important;
  }
  .deck-select {
    max-width: 100%;
    width: 100%;
  }
}
"""

CORE_PROMPTS_SHORT = {
    "P01": "你是一名具中學數學教學經驗的教師。\n我任教【年級】，準備教授【課題】，課時【40】分鐘。學生已掌握【已有知識】，但可能遇到【理解困難】。本課期望學生能【學習目標】。\n請設計：①三項可觀察、可評量的學習目標；②一個有數學意義的生活情境；③五個由淺入深的探究問題；④三種可能的學生錯誤；⑤一項離堂評量。\n以表格列出時間、教師活動、學生任務、學習證據。活動須符合學生程度、設備及課時，不需學生使用手機。另附正確答案及必要的推導；如有缺少的資訊，列明假設及待核實事項。",
    "P02": "你是一名中學數學探究式學習設計專家。根據【年級、課題、已有知識、目標及教材摘要】，設計一項15至20分鐘數學探究活動。\n1. 創設有數學意義的情境，列明數據、單位、定義域或適用條件；若是虛構數據，標示為教學模擬。\n2. 設計觀察、猜想、建模、驗證、遷移五層問題鏈，每層列出學生任務及預期數學能力；先讓學生獨立思考，再交流。\n3. 預測三種可能錯誤，為每種設計不直接透露答案的教師引導問題。\n4. 輸出學生活動紙（不附答案）、教師指引（含時間、支架、完整解法與驗證）。不需學生使用手機或AI。\n5. 檢查每個問題是否對準學習目標，是否真的要求學生推理，而非僅代入計算。若條件不足，列明待核實處。",
    "P03": "你是一名中學數學教師及差異化教學設計專家。請沿用已完成的【數學探究活動及教師指引】，設計40分鐘微型教案和A4分層工作紙初稿。\n教案：列出可觀察學習目標、已有知識、重難點、各環節分鐘數、教師活動、學生任務及形成性評量，總時間必須為40分鐘；保留探究及交流說理時間。\n工作紙：A基礎鞏固、B應用提升、C思維拓展，各至少一題；如時間及額度足夠，再擴展至A三題、B三題、C兩題。A提供必要支架；B要求建模或應用；C要求推理、概括或遷移。三層對準同一學習目標，不只是改變數字。\n分別輸出學生版及教師版。教師版逐題列知識點、預期能力、答案、完整解法及驗算。保留已核實的數學條件，不要求學生使用手機。",
    "P04": "你是一名中學數學教師，協助設計課堂錯誤辨析活動。\n題目：【貼上本組工作紙一道題】。已由教師核實的正確解法：【貼上】。學習目標：【貼上】。\n請設計三種不同且合理的模擬錯誤解法，例如概念、運算、策略、推理或表達問題（選最符合本題的三類）。每種必須清楚標記為「模擬錯誤」，呈現學生作答步驟或說法。\n以表格列出：作答、第一個可觀察的錯誤或不足、可能認知困難（假設）、教師可用的驗證提問、不直接公布答案的引導問題及修正策略。另附正確解法、代入驗算或反例。學生版與教師解密版分開。",
    "P05": "你是一名中學數學教師及形成性評量設計助理。\n題目及學習目標：【貼上】。教師已核實的答案及解法：【貼上】。三份模擬學生作答：【貼上】。\n請為每份作答建立一列學習診斷表：①正誤及具體作答證據；②錯誤類型；③可能錯因（明確標為假設）；④需要進一步追問的問題；⑤一句不直接公布答案的引導式回饋；⑥一道對準相同困難的補救題（有支架）；⑦一道不直接重複原題、撤去支架且能獨立檢查改善的再評量題（明示須代入驗算）。\n另附所有新題的教師參考答案、完整解法及3分評分標準。不可使用真實學生個資，不推斷學生整體能力。",
    "P06": "你是一名資深中學數學教研員。以下是本組已完成的同一課題成果：【貼上教案、探究活動、分層工作紙、錯誤辨析、診斷與補救】。\n請按以下六部分整理索引及必要的銜接：01課程設計；02探究活動；03分層工作紙；04錯誤辨析；05學習診斷；06原提示詞、修訂提示詞與人工修改紀錄。\n不要重新生成已核實材料，不擅自改變條件或答案。先列出重複、矛盾、缺項、未核實處及修訂建議。\n最後輸出三分鐘匯報提綱：原教學問題30秒、最有價值成果60秒、AI問題45秒、人工修訂30秒、課堂應用15秒。"
}

def main():
    pptx_url = res_url("resources/01_facilitator/01_AI助教_中學數學教師工作坊_導師授課簡報.pptx")
    guide_url = res_url("resources/00_admin/01_240分鐘導師操作總指引.pdf")

    nav_links = []
    for href, label in NAV_ITEMS:
        cls = "nav-link active" if href == "deck.html" else "nav-link"
        aria = ' aria-current="page"' if href == "deck.html" else ""
        nav_links.append(f'<a class="{cls}" href="{href}"{aria}>{label}</a>')
    nav_html = "\n      ".join(nav_links)

    options_html = []
    for s in SLIDES:
        options_html.append(f'<option value="{s["num"] - 1}">P.{s["num"]:02d}｜{s["time"]}｜{s["title"]}</option>')
    select_options = "\n            ".join(options_html)

    slides_json = json.dumps(SLIDES, ensure_ascii=False)
    prompts_json = json.dumps(CORE_PROMPTS_SHORT, ensure_ascii=False)

    html = f"""<!DOCTYPE html>
<html lang="zh-Hant">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>41頁線上授課簡報投影台｜AI 助教：中學數學教師工作坊 V1.0</title>
  <style>{COMMON_CSS}
{DECK_EXTRA_CSS}
  </style>
</head>
<body>
  <nav class="site-nav" aria-label="主導覽列">
    <div class="nav-container">
      <a class="nav-brand" href="index.html">📐 AI 助教・中學數學工作坊</a>
      {nav_html}
    </div>
  </nav>
{SESSION_MODAL_HTML}
  <main style="padding:18px 0 48px;">
    <div class="wrap-wide">
      <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-bottom:12px;">
        <div>
          <span class="section-kicker" id="deckOrganizerKicker">LIVE PROJECTION DECK · 材料 01 完整 41 頁線上版</span>
          <h1 style="margin:0;font-size:1.52rem;color:var(--brand);">導師線上授課簡報投影台（全場總時鐘 · 雷射畫筆 · QR 掃碼派發）</h1>
        </div>
        <div style="display:flex;flex-wrap:wrap;gap:8px;">
          <a class="btn btn-sm btn-secondary" href="{pptx_url}" download>⬇ 下載原版 41 頁 PPTX</a>
          <a class="btn btn-sm btn-secondary" href="{guide_url}" target="_blank" rel="noopener">📄 240分鐘操作總指引 PDF</a>
        </div>
      </div>

      <div class="deck-shell" id="deckShell">
        <div class="deck-topbar">
          <div class="deck-controls">
            <button type="button" class="deck-btn" onclick="prevSlide()" title="上一頁 (←)">◀ 上一頁</button>
            <select id="slideSelect" class="deck-select" aria-label="選擇簡報頁碼" onchange="goToSlide(parseInt(this.value,10))">
              {select_options}
            </select>
            <button type="button" class="deck-btn deck-btn-primary" onclick="nextSlide()" title="下一頁 (→)">下一頁 ▶</button>
          </div>
          <div class="deck-controls">
            <button type="button" class="deck-btn" onclick="openQrModal()" title="彈出當前環節 QR Code (Q)" style="background:#007F83;border-color:#8FDECF;">📱 投影 QR 派發</button>
            <button type="button" class="deck-btn" id="laserBtn" onclick="toggleLaser()" title="雷射筆 (L)">🔴 雷射筆</button>
            <button type="button" class="deck-btn" id="penBtn" onclick="togglePen()" title="畫筆標註 (P)">✏️ 畫筆</button>
            <span id="penColors" style="display:none;align-items:center;gap:5px;">
              <button type="button" class="color-dot selected" style="background:#007F83;" onclick="setPenColor('#007F83', this)" title="青綠畫筆" aria-label="青綠畫筆"></button>
              <button type="button" class="color-dot" style="background:#C26C27;" onclick="setPenColor('#C26C27', this)" title="橘琥珀畫筆" aria-label="橘琥珀畫筆"></button>
              <button type="button" class="color-dot" style="background:#B42318;" onclick="setPenColor('#B42318', this)" title="紅色畫筆" aria-label="紅色畫筆"></button>
              <button type="button" class="deck-btn" onclick="clearAnnotations()" title="清除畫筆筆跡 (C)">🧹 清除</button>
            </span>
            <button type="button" class="deck-btn" id="promptCopyBtn" style="display:none;" onclick="copySlidePrompt()">📋 複製提示詞</button>
            <button type="button" class="deck-btn" onclick="toggleNotes()" id="notesToggleBtn" title="開關導師講稿 (N)">🗒 講稿 (開)</button>
            <button type="button" class="deck-btn" onclick="toggleFullScreen()" title="全螢幕投影 (F)">⛶ 全螢幕</button>
          </div>
        </div>

        <div class="master-clock-bar">
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
            <span>⏱ <strong>240分鐘全場總時鐘：</strong></span>
            <span class="master-clock-val" id="masterClockDisplay">00:00:00</span>
            <span style="opacity:0.75;">/ 04:00:00</span>
            <span class="pace-pill" id="masterPacePill">尚未啟動全場計時</span>
          </div>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;">
            <button type="button" class="deck-btn" style="min-height:30px;padding:3px 10px;font-size:0.8rem;" id="masterStartBtn" onclick="toggleMasterClock()">▶ 啟動全場計時</button>
            <button type="button" class="deck-btn" style="min-height:30px;padding:3px 10px;font-size:0.8rem;" onclick="calibrateMasterToSlide()" title="將全場總時鐘對齊至本頁標準起始分鐘">🎯 校準至本頁起點</button>
            <button type="button" class="deck-btn" style="min-height:30px;padding:3px 10px;font-size:0.8rem;" onclick="resetMasterClock()">↺ 歸零</button>
          </div>
        </div>

        <div class="progress-track"><div class="progress-bar" id="deckProgress"></div></div>

        <div class="deck-stage" id="deckStage">
          <canvas id="annotCanvas"></canvas>
          <div id="laserDot"></div>
          <div class="slide-meta-bar">
            <div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
              <span class="slide-mod-badge" id="sModule">01 AI協作</span>
              <span class="muted" style="font-weight:700;font-size:0.9rem;" id="sCounter">第 01 / 41 頁</span>
            </div>
            <span class="slide-time-tag" id="sTime">00:00–00:02 ｜ 2 分鐘</span>
          </div>
          <h2 class="slide-title" id="sTitle"></h2>
          <p class="slide-subtitle" id="sSubtitle"></p>
          <div class="slide-body" id="sBody"></div>
        </div>

        <!-- QR Code Dispatch Overlay inside #deckShell so it works seamlessly in Fullscreen mode! -->
        <div class="qr-overlay" id="qrOverlay" onclick="if(event.target===this)closeQrModal()">
          <div class="qr-dialog">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
              <span class="role-tag role-participant" style="margin:0;font-size:0.85rem;">📱 課堂掃碼即開・免登入分時派發</span>
              <button type="button" class="modal-close" onclick="closeQrModal()">✕ 關閉 (Esc)</button>
            </div>
            <div class="qr-tabs" id="qrTabs"></div>
            <h2 id="qrTitle" style="margin:4px 0 6px;font-size:1.45rem;color:var(--brand);"></h2>
            <p id="qrDesc" class="muted" style="margin:0 0 14px;font-size:0.95rem;"></p>
            <div id="qrSvgBox" style="margin:0 auto 12px;"></div>
            <div style="background:var(--bg);border:1px solid var(--line);border-radius:8px;padding:8px 12px;display:inline-flex;flex-wrap:wrap;align-items:center;justify-content:center;gap:10px;max-width:100%;">
              <a id="qrLinkText" href="#" target="_blank" rel="noopener" style="font-weight:800;font-size:1rem;word-break:break-all;"></a>
              <button type="button" class="btn btn-sm btn-primary" onclick="copyQrUrl(this)">複製連結</button>
            </div>
          </div>
        </div>

        <div class="timer-strip">
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
            <span class="timer-display" id="timerDisplay">02:00</span>
            <span class="stage-pill" id="timerStageLabel">本頁建議時長</span>
            <button type="button" class="btn btn-sm btn-primary" onclick="startPauseTimer()" id="timerStartBtn">▶ 開始計時</button>
            <button type="button" class="btn btn-sm btn-secondary" onclick="resetSlideTimer()">↺ 重設本頁時間</button>
          </div>
          <div style="display:flex;flex-wrap:wrap;align-items:center;gap:6px;" id="specialTimerControls">
            <button type="button" class="btn btn-sm btn-accent" id="clinicTimerBtn" style="display:none;" onclick="startClinicStages()">🏥 啟動診所3分鐘四段計時 (15/45/60/60s)</button>
            <button type="button" class="btn btn-sm btn-accent" id="pitchTimerBtn" style="display:none;" onclick="startPitchStages()">🎤 啟動匯報3分鐘五段計時 (30/60/45/30/15s)</button>
          </div>
        </div>

        <div class="notes-drawer" id="notesDrawer">
          <div class="notes-grid">
            <div>
              <strong style="color:#8FDECF;display:block;margin-bottom:4px;">🎙 導師講稿與巡組操作重點（對齊 01 簡報備忘及操作總指引）</strong>
              <div id="sNotes" style="font-size:0.94rem;line-height:1.6;"></div>
            </div>
            <div>
              <strong style="color:#FFD29D;display:block;margin-bottom:4px;">📦 本頁材料派發與管制提醒</strong>
              <div id="sDispatch" style="font-size:0.93rem;line-height:1.6;"></div>
            </div>
          </div>
        </div>
      </div>

      <div class="card">
        <h3>快捷鍵與課堂投影小貼士</h3>
        <div class="tools">
          <span class="tool-tag">⬅ / ➡ 左右方向鍵翻頁</span>
          <span class="tool-tag">Q 鍵：彈出當前環節 QR Code 掃碼派發</span>
          <span class="tool-tag">L 鍵：開啟／關閉紅點雷射筆</span>
          <span class="tool-tag">P 鍵：開啟／關閉三色白板畫筆（C 鍵清除筆跡）</span>
          <span class="tool-tag">F 鍵：切換全螢幕投影</span>
          <span class="tool-tag">N 鍵：隱藏／顯示底部導師講稿</span>
          <span class="tool-tag">空白鍵：啟動／暫停本頁倒數計時</span>
        </div>
        <p class="muted" style="margin:6px 0 0;font-size:0.9rem;">提示：網址支援錨點跳轉（例如 <code>deck.html#14</code> 可直達實作 02 第 14 頁；<code>deck.html#38</code> 直達六組三分鐘匯報計時頁）。</p>
      </div>
    </div>
  </main>

  <footer class="site-footer">
    <div class="wrap-wide">
      <div><strong>AI 助教：中學數學課程設計與教學實踐（V1.0 線上工作坊版）</strong></div>
      <div class="footer-meta">時間基準：以本簡報 41 頁逐頁時標（00:00–04:00，含 01:50–02:05 休息 15 分鐘）為唯一正式場次時間基準。</div>
    </div>
  </footer>

  <script>{COMMON_JS}
  var SLIDES = {slides_json};
  var CORE_PROMPTS = {prompts_json};
  var currentIdx = 0;
  var timerSeconds = 120;
  var timerInterval = null;
  var stageQueue = [];
  var currentStageName = "本頁建議時長";

  function formatTime(sec) {{
    var m = Math.floor(Math.abs(sec) / 60);
    var s = Math.abs(sec) % 60;
    return (m < 10 ? "0" + m : m) + ":" + (s < 10 ? "0" + s : s);
  }}

  function stopTimer() {{
    if (timerInterval) {{
      clearInterval(timerInterval);
      timerInterval = null;
    }}
    document.getElementById("timerStartBtn").innerText = "▶ 開始計時";
  }}

  function updateTimerUI() {{
    var disp = document.getElementById("timerDisplay");
    disp.innerText = formatTime(timerSeconds);
    if (timerSeconds <= 15) {{
      disp.classList.add("urgent");
    }} else {{
      disp.classList.remove("urgent");
    }}
    document.getElementById("timerStageLabel").innerText = currentStageName;
  }}

  function startPauseTimer() {{
    if (timerInterval) {{
      stopTimer();
      return;
    }}
    document.getElementById("timerStartBtn").innerText = "⏸ 暫停";
    timerInterval = setInterval(function() {{
      if (timerSeconds > 0) {{
        timerSeconds--;
        updateTimerUI();
      }} else if (stageQueue.length > 0) {{
        var nextSt = stageQueue.shift();
        timerSeconds = nextSt.sec;
        currentStageName = nextSt.label;
        updateTimerUI();
      }} else {{
        stopTimer();
        currentStageName = "⏰ 時間到！";
        updateTimerUI();
      }}
    }}, 1000);
  }}

  function resetSlideTimer() {{
    stopTimer();
    stageQueue = [];
    var s = SLIDES[currentIdx];
    timerSeconds = s.timer_preset ? s.timer_preset : (s.mins * 60);
    currentStageName = "本頁建議時長 (" + s.mins + "分鐘)";
    updateTimerUI();
  }}

  function startClinicStages() {{
    stopTimer();
    stageQueue = [
      {{ sec: 45, label: "診所 2/4：組內討論 (45秒)" }},
      {{ sec: 60, label: "診所 3/4：記錄與代表分享 (60秒)" }},
      {{ sec: 60, label: "診所 4/4：導師揭示重點與初評 (60秒)" }}
    ];
    timerSeconds = 15;
    currentStageName = "診所 1/4：個人獨立思考 (15秒)";
    updateTimerUI();
    startPauseTimer();
  }}

  function startPitchStages() {{
    stopTimer();
    stageQueue = [
      {{ sec: 60, label: "匯報 2/5：最有價值AI成果 (60秒)" }},
      {{ sec: 45, label: "匯報 3/5：AI初稿問題 (45秒)" }},
      {{ sec: 30, label: "匯報 4/5：教師人工修訂與驗算 (30秒)" }},
      {{ sec: 15, label: "匯報 5/5：下一節課落地應用 (15秒)" }}
    ];
    timerSeconds = 30;
    currentStageName = "匯報 1/5：原本教學問題 (30秒)";
    updateTimerUI();
    startPauseTimer();
  }}

  function renderSlide(idx) {{
    if (idx < 0) idx = 0;
    if (idx >= SLIDES.length) idx = SLIDES.length - 1;
    currentIdx = idx;
    var s = SLIDES[idx];
    document.getElementById("slideSelect").value = String(idx);
    document.getElementById("sModule").innerText = s.module;
    document.getElementById("sCounter").innerText = "第 " + (s.num < 10 ? "0" + s.num : s.num) + " / 41 頁";
    document.getElementById("sTime").innerText = s.time + " ｜ " + s.mins + " 分鐘";
    document.getElementById("sTitle").innerText = s.title;
    document.getElementById("sSubtitle").innerText = s.subtitle;
    document.getElementById("sBody").innerHTML = s.body;
    document.getElementById("sNotes").innerText = s.notes;
    document.getElementById("sDispatch").innerText = s.dispatch;
    document.getElementById("deckProgress").style.width = ((s.num / SLIDES.length) * 100).toFixed(1) + "%";

    var pBtn = document.getElementById("promptCopyBtn");
    if (s.prompt_code) {{
      pBtn.style.display = "inline-block";
      pBtn.innerText = "📋 複製 " + s.prompt_code + " 提示詞";
    }} else {{
      pBtn.style.display = "none";
    }}

    document.getElementById("clinicTimerBtn").style.display = s.clinic_timer ? "inline-flex" : "none";
    document.getElementById("pitchTimerBtn").style.display = s.pitch_timer ? "inline-flex" : "none";

    history.replaceState(null, "", "#" + s.num);
    clearAnnotations();
    resetSlideTimer();
    updateMasterClockUI();
  }}

  // --- 1. Master 240-Minute Workshop Clock ---
  var masterElapsedSec = 0;
  var masterRunning = false;
  var masterLastTick = 0;
  var masterTimerId = null;

  function loadMasterClockState() {{
    try {{
      var raw = localStorage.getItem("aimath_master_clock_v2");
      if (raw) {{
        var st = JSON.parse(raw);
        masterElapsedSec = Number(st.elapsed || 0);
        if (st.running && st.lastTs) {{
          masterElapsedSec += Math.max(0, Math.floor((Date.now() - st.lastTs) / 1000));
          startMasterInterval();
        }}
      }}
    }} catch (_) {{}}
    updateMasterClockUI();
  }}

  function saveMasterClockState() {{
    try {{
      localStorage.setItem("aimath_master_clock_v2", JSON.stringify({{
        elapsed: masterElapsedSec,
        running: masterRunning,
        lastTs: Date.now()
      }}));
    }} catch (_) {{}}
  }}

  function formatHMS(sec) {{
    var h = Math.floor(sec / 3600);
    var m = Math.floor((sec % 3600) / 60);
    var s = sec % 60;
    return (h < 10 ? "0" + h : h) + ":" + (m < 10 ? "0" + m : m) + ":" + (s < 10 ? "0" + s : s);
  }}

  function parseSlideWindow(timeStr) {{
    var parts = timeStr.split("–");
    function toSec(hm) {{
      var sp = hm.split(":");
      return (parseInt(sp[0], 10) * 60 + parseInt(sp[1], 10)) * 60;
    }}
    return [toSec(parts[0]), toSec(parts[1])];
  }}

  function updateMasterClockUI() {{
    var disp = document.getElementById("masterClockDisplay");
    var pill = document.getElementById("masterPacePill");
    var btn = document.getElementById("masterStartBtn");
    if (!disp) return;
    disp.innerText = formatHMS(masterElapsedSec);
    btn.innerText = masterRunning ? "⏸ 暫停全場" : "▶ 啟動全場計時";

    if (!masterRunning && masterElapsedSec === 0) {{
      pill.innerText = "尚未啟動全場計時";
      pill.style.background = "rgba(255,255,255,0.12)";
      return;
    }}
    var win = parseSlideWindow(SLIDES[currentIdx].time);
    var startSec = win[0], endSec = win[1];
    if (masterElapsedSec >= startSec - 120 && masterElapsedSec <= endSec + 120) {{
      pill.innerText = "🟢 進度準時（本頁標準 " + SLIDES[currentIdx].time + "）";
      pill.style.background = "rgba(24, 117, 75, 0.7)";
    }} else if (masterElapsedSec > endSec + 120) {{
      var lagMin = Math.round((masterElapsedSec - endSec) / 60);
      pill.innerText = "🟡 較本頁時標慢約 " + lagMin + " 分鐘";
      pill.style.background = "rgba(184, 93, 25, 0.78)";
    }} else {{
      var aheadMin = Math.round((startSec - masterElapsedSec) / 60);
      pill.innerText = "🔵 較本頁時標超前約 " + aheadMin + " 分鐘";
      pill.style.background = "rgba(29, 111, 165, 0.75)";
    }}
  }}

  function startMasterInterval() {{
    if (masterTimerId) clearInterval(masterTimerId);
    masterRunning = true;
    masterLastTick = Date.now();
    masterTimerId = setInterval(function() {{
      var now = Date.now();
      var delta = Math.floor((now - masterLastTick) / 1000);
      if (delta >= 1) {{
        masterElapsedSec += delta;
        masterLastTick += delta * 1000;
        saveMasterClockState();
        updateMasterClockUI();
      }}
    }}, 1000);
  }}

  function toggleMasterClock() {{
    if (masterRunning) {{
      clearInterval(masterTimerId);
      masterTimerId = null;
      masterRunning = false;
      saveMasterClockState();
      updateMasterClockUI();
    }} else {{
      startMasterInterval();
      saveMasterClockState();
      updateMasterClockUI();
    }}
  }}

  function calibrateMasterToSlide() {{
    var win = parseSlideWindow(SLIDES[currentIdx].time);
    masterElapsedSec = win[0];
    masterLastTick = Date.now();
    saveMasterClockState();
    updateMasterClockUI();
  }}

  function resetMasterClock() {{
    if (masterTimerId) clearInterval(masterTimerId);
    masterTimerId = null;
    masterRunning = false;
    masterElapsedSec = 0;
    saveMasterClockState();
    updateMasterClockUI();
  }}

  // --- 2. Laser Pointer & Whiteboard Drawing Canvas ---
  var laserActive = false;
  var penActive = false;
  var penColor = "#007F83";
  var isDrawing = false;
  var lastPt = null;

  function resizeAnnotCanvas() {{
    var stage = document.getElementById("deckStage");
    var cvs = document.getElementById("annotCanvas");
    if (!stage || !cvs) return;
    var rect = stage.getBoundingClientRect();
    var dpr = window.devicePixelRatio || 1;
    cvs.width = Math.max(1, Math.floor(rect.width * dpr));
    cvs.height = Math.max(1, Math.floor(stage.scrollHeight * dpr));
    var ctx = cvs.getContext("2d");
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }}

  function clearAnnotations() {{
    var cvs = document.getElementById("annotCanvas");
    if (!cvs) return;
    resizeAnnotCanvas();
    var ctx = cvs.getContext("2d");
    ctx.clearRect(0, 0, cvs.width, cvs.height);
  }}

  function toggleLaser() {{
    laserActive = !laserActive;
    if (laserActive && penActive) togglePen();
    document.getElementById("laserBtn").classList.toggle("active-tool", laserActive);
    document.getElementById("deckStage").classList.toggle("laser-mode", laserActive);
    if (!laserActive) document.getElementById("laserDot").style.display = "none";
  }}

  function togglePen() {{
    penActive = !penActive;
    if (penActive && laserActive) toggleLaser();
    document.getElementById("penBtn").classList.toggle("active-tool", penActive);
    document.getElementById("penColors").style.display = penActive ? "inline-flex" : "none";
    var cvs = document.getElementById("annotCanvas");
    if (penActive) {{
      resizeAnnotCanvas();
      cvs.classList.add("drawing-active");
    }} else {{
      cvs.classList.remove("drawing-active");
    }}
  }}

  function setPenColor(col, btn) {{
    penColor = col;
    document.querySelectorAll(".color-dot").forEach(function(d) {{ d.classList.remove("selected"); }});
    btn.classList.add("selected");
  }}

  function initStagePointerEvents() {{
    var stage = document.getElementById("deckStage");
    var dot = document.getElementById("laserDot");
    var cvs = document.getElementById("annotCanvas");

    stage.addEventListener("pointermove", function(e) {{
      if (!laserActive) return;
      var r = stage.getBoundingClientRect();
      dot.style.display = "block";
      dot.style.left = (e.clientX - r.left) + "px";
      dot.style.top = (e.clientY - r.top + stage.scrollTop) + "px";
    }});
    stage.addEventListener("pointerleave", function() {{
      if (laserActive) dot.style.display = "none";
    }});

    cvs.addEventListener("pointerdown", function(e) {{
      if (!penActive) return;
      e.preventDefault();
      cvs.setPointerCapture(e.pointerId);
      isDrawing = true;
      var r = cvs.getBoundingClientRect();
      lastPt = {{ x: e.clientX - r.left, y: e.clientY - r.top }};
    }});
    cvs.addEventListener("pointermove", function(e) {{
      if (!penActive || !isDrawing || !lastPt) return;
      e.preventDefault();
      var r = cvs.getBoundingClientRect();
      var pt = {{ x: e.clientX - r.left, y: e.clientY - r.top }};
      var ctx = cvs.getContext("2d");
      ctx.strokeStyle = penColor;
      ctx.lineWidth = 3.5;
      ctx.lineCap = "round";
      ctx.lineJoin = "round";
      ctx.beginPath();
      ctx.moveTo(lastPt.x, lastPt.y);
      ctx.lineTo(pt.x, pt.y);
      ctx.stroke();
      lastPt = pt;
    }});
    function endDraw() {{ isDrawing = false; lastPt = null; }}
    cvs.addEventListener("pointerup", endDraw);
    cvs.addEventListener("pointercancel", endDraw);
    window.addEventListener("resize", function() {{ if (penActive) resizeAnnotCanvas(); }});
  }}

  // --- 3. Context-Aware Classroom QR Code Dispatch Modal ---
  function sitePageUrl(relPath) {{
    var base = window.AIMATH_API_BASE || window.location.origin;
    if (window.location.protocol === "file:") base = "https://ai-math-workshop.daydaystudy.workers.dev";
    else if (window.location.hostname.endsWith("github.io")) base = "https://jtchen1225-a11y.github.io/ai-math-workshop";
    return base.replace(/\\/$/, "") + "/" + relPath;
  }}

  var QR_TARGETS = [
    {{ id: "icebreaker", label: "🎯 20分破冰遊戲", title: "開課前 20 分鐘｜人機對決・捉拿 AI 數學大話精", desc: "手機掃碼零登入參加真心話民調、4 題 AI 捉蟲積分賽與彈幕牆（數據全存雲端）", getUrl: function() {{ return "https://www.daydaystudy.top/aimath-ice"; }} }},
    {{ id: "home", label: "🏠 工作坊主站", title: "AI 助教：中學數學工作坊線上主站", desc: "手機／筆電掃碼直接開啟完整流程、提示詞與教材（短網址：daydaystudy.top/aimath）", getUrl: function() {{ return "https://www.daydaystudy.top/aimath"; }} }},
    {{ id: "formA", label: "📋 表單A 報到前評", title: "表單 A｜培訓前 3 分鐘 AI 能力基線自評", desc: "請選擇您的學員編號（T01–T30），報到時獨立完成並直接線上提交", getUrl: function() {{ return sitePageUrl("assessment.html?tab=tabA#personal-forms"); }} }},
    {{ id: "prompts", label: "⚡ P01–P18 提示詞", title: "AI 數學教學提示詞工具包（一鍵複製）", desc: "內建 G01–G06 六組情境一鍵套用器及 P01–P06 雙輪修訂提示詞", getUrl: function() {{ return sitePageUrl("prompts.html"); }} }},
    {{ id: "cases", label: "📐 六組教材案例", title: "G01–G06 六組專屬數學教材與模擬作答", desc: "00:50 分組實作起點：點選本組代號查閱情境、圖解與五層探究種子", getUrl: function() {{ return sitePageUrl("cases.html#group-cases"); }} }},
    {{ id: "clinic", label: "🏥 錯誤診所計分", title: "模組 04｜AI 錯誤診所 C01–C03 競賽與計分台", desc: "02:17 全班挑戰：每組線上填寫 1+2+2+1 計分並同步傳送至導師看板", getUrl: function() {{ return sitePageUrl("cases.html#clinic"); }} }},
    {{ id: "formC", label: "🧮 表單C 數學短題", title: "表單 C｜個人獨立數學錯誤辨識短題（M01）", desc: "1–2 分鐘個人獨立作答線上交卷（答題期間不公開答案）", getUrl: function() {{ return sitePageUrl("assessment.html?tab=tabC#personal-forms"); }} }},
    {{ id: "rubric", label: "📊 六維自評與互評", title: "模組 06｜100 分六維度小組自評／同儕循環互評", desc: "03:48 評議：完成本組自評與指定觀察組互評並線上提交至六組總表", getUrl: function() {{ return sitePageUrl("assessment.html#rubric-calc"); }} }},
    {{ id: "formB", label: "✍️ 表單B 個人離堂", title: "表單 B｜最後 5 分鐘個人獨立離堂任務（必交）", desc: "03:55–04:00 每位教師獨立填寫新課題六要素提示詞與兩週課堂計劃", getUrl: function() {{ return sitePageUrl("assessment.html?tab=tabB#personal-forms"); }} }}
  ];
  var currentQrUrl = "";

  function recommendedQrIdForSlide(slideNum) {{
    if (slideNum <= 3) return "formA";
    if (slideNum >= 5 && slideNum <= 7) return "prompts";
    if (slideNum === 13 || slideNum === 14) return "cases";
    if (slideNum === 19 || slideNum === 30 || slideNum === 35 || slideNum === 37) return "prompts";
    if (slideNum >= 25 && slideNum <= 28) return "clinic";
    if (slideNum === 29) return "formC";
    if (slideNum === 38 || slideNum === 39) return "rubric";
    if (slideNum >= 40) return "formB";
    return "home";
  }}

  function selectQrTarget(id) {{
    var item = QR_TARGETS.find(function(x) {{ return x.id === id; }}) || QR_TARGETS[0];
    currentQrUrl = item.getUrl();
    document.getElementById("qrTitle").innerText = item.title;
    document.getElementById("qrDesc").innerText = item.desc;
    document.getElementById("qrSvgBox").innerHTML = QRGen.toSVG(currentQrUrl, 260);
    var lnk = document.getElementById("qrLinkText");
    lnk.href = currentQrUrl;
    lnk.innerText = currentQrUrl;
    document.querySelectorAll(".qr-tab").forEach(function(b) {{
      b.classList.toggle("active", b.getAttribute("data-qrid") === item.id);
    }});
  }}

  function openQrModal() {{
    var tabsBox = document.getElementById("qrTabs");
    if (!tabsBox.innerHTML) {{
      tabsBox.innerHTML = QR_TARGETS.map(function(t) {{
        return '<button type="button" class="qr-tab" data-qrid="' + t.id + '" onclick="selectQrTarget(\\'' + t.id + '\\')">' + t.label + '</button>';
      }}).join("");
    }}
    var recId = recommendedQrIdForSlide(SLIDES[currentIdx].num);
    selectQrTarget(recId);
    document.getElementById("qrOverlay").classList.add("open");
  }}

  function closeQrModal() {{
    document.getElementById("qrOverlay").classList.remove("open");
  }}

  function copyQrUrl(btn) {{
    if (!currentQrUrl) return;
    navigator.clipboard.writeText(currentQrUrl).then(function() {{
      var old = btn.innerText;
      btn.innerText = "✓ 已複製";
      setTimeout(function() {{ btn.innerText = old; }}, 1600);
    }});
  }}

  function prevSlide() {{ renderSlide(currentIdx - 1); }}
  function nextSlide() {{ renderSlide(currentIdx + 1); }}
  function goToSlide(idx) {{ renderSlide(idx); }}

  function toggleNotes() {{
    var dr = document.getElementById("notesDrawer");
    var btn = document.getElementById("notesToggleBtn");
    dr.classList.toggle("hidden");
    btn.innerText = dr.classList.contains("hidden") ? "🗒 導師講稿與派發 (關)" : "🗒 導師講稿與派發 (開)";
  }}

  function toggleFullScreen() {{
    var shell = document.getElementById("deckShell");
    if (!document.fullscreenElement) {{
      if (shell.requestFullscreen) shell.requestFullscreen();
    }} else {{
      if (document.exitFullscreen) document.exitFullscreen();
    }}
  }}

  function copySlidePrompt() {{
    var s = SLIDES[currentIdx];
    if (!s.prompt_code || !CORE_PROMPTS[s.prompt_code]) return;
    var btn = document.getElementById("promptCopyBtn");
    navigator.clipboard.writeText(CORE_PROMPTS[s.prompt_code]).then(function() {{
      btn.innerText = "✓ 已複製 " + s.prompt_code;
      setTimeout(function() {{ btn.innerText = "📋 複製 " + s.prompt_code + " 提示詞"; }}, 1800);
    }});
  }}

  function toggleMigrateLine(btn) {{
    var g = document.getElementById("migrateLineGroup");
    if (!g) return;
    if (g.style.display === "none") {{
      g.style.display = "block";
      btn.innerText = "隱藏遷移變式：A 基本費改 30 元";
    }} else {{
      g.style.display = "none";
      btn.innerText = "顯示遷移變式：A 基本費改 30 元";
    }}
  }}

  document.addEventListener("keydown", function(e) {{
    if (e.key === "Escape") {{ closeQrModal(); closeSessionModal(); return; }}
    if (e.target && (e.target.tagName === "SELECT" || e.target.tagName === "INPUT" || e.target.tagName === "TEXTAREA")) return;
    if (e.key === "ArrowRight" || e.key === "PageDown") {{ e.preventDefault(); nextSlide(); }}
    else if (e.key === "ArrowLeft" || e.key === "PageUp") {{ e.preventDefault(); prevSlide(); }}
    else if (e.key === "n" || e.key === "N") {{ e.preventDefault(); toggleNotes(); }}
    else if (e.key === "f" || e.key === "F") {{ e.preventDefault(); toggleFullScreen(); }}
    else if (e.key === "q" || e.key === "Q") {{ e.preventDefault(); openQrModal(); }}
    else if (e.key === "l" || e.key === "L") {{ e.preventDefault(); toggleLaser(); }}
    else if (e.key === "p" || e.key === "P") {{ e.preventDefault(); togglePen(); }}
    else if (e.key === "c" || e.key === "C") {{ e.preventDefault(); clearAnnotations(); }}
    else if (e.key === " ") {{ e.preventDefault(); startPauseTimer(); }}
  }});

  window.addEventListener("aimath:session", function(ev) {{
    var s = ev.detail || {{}};
    var kicker = document.getElementById("deckOrganizerKicker");
    if (kicker && s.organizerName) {{
      kicker.innerText = s.organizerName + (s.workshopDate ? " · " + s.workshopDate : "") + " · 41頁授課簡報";
    }}
  }});

  window.addEventListener("DOMContentLoaded", function() {{
    initStagePointerEvents();
    loadMasterClockState();
    var hash = window.location.hash.replace("#", "");
    var n = parseInt(hash, 10);
    if (!isNaN(n) && n >= 1 && n <= SLIDES.length) {{
      renderSlide(n - 1);
    }} else {{
      renderSlide(0);
    }}
  }});
  </script>
</body>
</html>
"""
    (PROJECT_ROOT / "deck.html").write_text(html, encoding="utf-8")
    print("Generated deck.html successfully.")

if __name__ == "__main__":
    main()
