"""
Build icebreaker.html: 20-Minute Pre-Workshop Cloud Interactive Icebreaker Game & Big-Screen Live Wall.
- Zero-login mobile scan & play (POST /api/icebreaker/submit -> Cloudflare D1 icebreaker_responses)
- Facilitator Big-Screen Live Mode (GET /api/icebreaker/live):
  * 20-min 3-stage countdown timer (6m / 8m / 6m)
  * Offline Vector SVG QR Code Card (https://www.daydaystudy.top/aimath-ice)
  * Live Poll Bar Charts (Mood Thermometer + Math Prep Pain Points)
  * Live G01-G06 Team Leaderboard & 4-Question AI Mythbuster Accuracy
  * Live Interactive Message Wall (彈幕共鳴牆)
  * Lucky Draw Participant Spinner (幸運互動隨機抽人)
  * UTF-8 BOM CSV Export & Round Reset
"""
from pathlib import Path
from site_common import render_page

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

EXTRA_CSS = """
.ice-mode-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-bottom: 18px;
}

.ice-mode-btn {
  flex: 1 1 240px;
  min-height: 50px;
  padding: 12px 18px;
  border-radius: 10px;
  border: 2px solid var(--line);
  background: var(--surface);
  color: var(--brand);
  font-family: inherit;
  font-size: 1rem;
  font-weight: 800;
  cursor: pointer;
  transition: all 0.15s ease;
}

.ice-mode-btn.active {
  background: var(--key);
  color: #FFFFFF;
  border-color: var(--key);
  box-shadow: 0 4px 14px rgba(0, 127, 131, 0.28);
}

.ice-pane {
  display: none;
}

.ice-pane.active {
  display: block;
}

.choice-grid {
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  margin: 10px 0 14px;
}

.choice-card {
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 12px 14px;
  border-radius: 10px;
  border: 2px solid var(--line);
  background: #FFFFFF;
  cursor: pointer;
  font-weight: 700;
  font-size: 0.94rem;
  color: var(--brand);
  transition: all 0.14s ease;
}

.choice-card:hover {
  border-color: var(--key);
  background: #F2FAF9;
}

.choice-card.selected {
  border-color: var(--key);
  background: #E6F4F3;
  box-shadow: 0 0 0 2px rgba(0, 127, 131, 0.2);
}

.choice-card input[type="radio"] {
  width: 18px;
  height: 18px;
  accent-color: var(--key);
  flex-shrink: 0;
}

.quiz-box {
  background: var(--bg);
  border: 1px solid var(--line);
  border-radius: 10px;
  padding: 14px 16px;
  margin-bottom: 14px;
}

.quiz-q {
  font-weight: 800;
  color: var(--brand);
  margin-bottom: 8px;
  font-size: 0.98rem;
}

.quiz-opts {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
}

.quiz-opt {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  padding: 9px 11px;
  border-radius: 8px;
  border: 1px solid var(--line);
  background: #FFFFFF;
  cursor: pointer;
  font-size: 0.9rem;
}

.quiz-opt input {
  margin-top: 3px;
  accent-color: var(--hi);
}

.screen-top-grid {
  display: grid;
  grid-template-columns: 1.4fr 1fr;
  gap: 16px;
  margin-bottom: 18px;
}

.timer-big {
  font-size: 2.6rem;
  font-weight: 900;
  font-variant-numeric: tabular-nums;
  color: var(--brand);
  line-height: 1.1;
  margin: 6px 0;
}

.bar-row {
  margin-bottom: 10px;
}

.bar-label {
  display: flex;
  justify-content: space-between;
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--brand);
  margin-bottom: 4px;
}

.bar-track {
  height: 14px;
  background: var(--bg2);
  border-radius: 999px;
  overflow: hidden;
}

.bar-fill {
  height: 100%;
  background: linear-gradient(90deg, var(--key), #00A896);
  border-radius: 999px;
  transition: width 0.45s ease;
}

.bar-fill.warm {
  background: linear-gradient(90deg, var(--hi), #E08D3C);
}

.rank-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  padding: 10px 12px;
  border-radius: 8px;
  background: var(--bg);
  border: 1px solid var(--line);
  margin-bottom: 8px;
}

.rank-row.top1 {
  background: #FFF6ED;
  border-color: #E8B37E;
}

.wall-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(230px, 1fr));
  gap: 10px;
  max-height: 360px;
  overflow-y: auto;
  padding: 4px;
}

.wall-bubble {
  background: #FFFFFF;
  border: 1px solid #B5DAD6;
  border-left: 4px solid var(--key);
  border-radius: 10px;
  padding: 10px 12px;
  font-size: 0.9rem;
}

.wall-meta {
  font-size: 0.78rem;
  font-weight: 800;
  color: var(--key);
  margin-bottom: 4px;
}

.spinner-box {
  background: linear-gradient(135deg, var(--brand) 0%, #1F4E66 100%);
  color: #FFFFFF;
  border-radius: 12px;
  padding: 20px;
  text-align: center;
}

.spinner-name {
  font-size: 1.9rem;
  font-weight: 900;
  color: #FFE082;
  margin: 10px 0 6px;
  min-height: 44px;
}

.f-row {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 10px;
  margin-bottom: 12px;
}

.f-box label {
  display: block;
  font-size: 0.85rem;
  font-weight: 800;
  color: var(--brand);
  margin-bottom: 4px;
}

.f-box input, .f-box select, .f-box textarea {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.94rem;
  background: #FFFFFF;
}

@media (max-width: 820px) {
  .screen-top-grid {
    grid-template-columns: 1fr;
  }
}

@media (max-width: 640px) {
  .choice-grid, .quiz-opts, .f-row {
    grid-template-columns: 1fr !important;
  }
}
"""

def build_t_opts() -> str:
    return "\n".join(
        ['<option value="">-- 選擇學員編號 (T01–T30) --</option>']
        + [f'<option value="T{i:02d}">T{i:02d}</option>' for i in range(1, 31)]
    )

def main():
    t_opts = build_t_opts()

    hero = """
      <span class="hero-eyebrow">PRE-WORKSHOP ICEBREAKER · 每日開課前 20 分鐘雲端互動破冰</span>
      <h1>🎯 課前 20 分鐘破冰遊戲：人機對決・捉拿 AI 數學大話精！</h1>
      <p class="lead">告別死氣沉沉的開場！學員手機掃碼零登入即玩，3 關互動包含「數學老師真心話民調」、「4 題 AI 數學捉蟲積分賽」與「全場彈幕牆＋幸運轉盤抽籤」，所有數據即時同步保存至 Cloudflare D1 雲端資料庫。</p>
      <div class="meta-pills">
        <span class="pill">⏱ 20 分鐘三階段（6分民調 ＋ 8分捉蟲 ＋ 6分互動抽籤）</span>
        <span class="pill">📱 手機掃碼即玩：daydaystudy.top/aimath-ice</span>
        <span class="pill">☁️ 數據 100% 雲端保存（支援 CSV 匯出）</span>
      </div>
    """

    main_html = f"""
      <div class="ice-mode-bar no-print">
        <button type="button" class="ice-mode-btn active" id="btnModePlay" onclick="switchIceMode('play')">📱 學員掃碼互動闖關（手機／筆電作答）</button>
        <button type="button" class="ice-mode-btn" id="btnModeScreen" onclick="switchIceMode('screen')">🖥 導師大屏即時互動看板（教室投影＋隨機抽人）</button>
      </div>

      <!-- TAB 1: PARTICIPANT PLAY MODE -->
      <section class="ice-pane active" id="panePlay">
        <div class="card" style="margin-bottom:16px;">
          <span class="role-tag role-participant">STEP 1 · 簽到組隊</span>
          <h3>先報上您的編號與組別（可取一個有趣的課堂暱稱！）</h3>
          <div class="f-row">
            <div class="f-box">
              <label for="icePid">學員編號（T01–T30）*</label>
              <select id="icePid">{t_opts}</select>
            </div>
            <div class="f-box">
              <label for="iceGid">所屬組別（計入六組積分榜）*</label>
              <select id="iceGid">
                <option value="G01">G01 第一組｜一元一次方程</option>
                <option value="G02">G02 第二組｜一次函數</option>
                <option value="G03">G03 第三組｜二次函數</option>
                <option value="G04">G04 第四組｜三角形全等</option>
                <option value="G05">G05 第五組｜統計與概率</option>
                <option value="G06">G06 第六組｜數列與規律</option>
              </select>
            </div>
            <div class="f-box">
              <label for="iceNick">大屏彈幕暱稱（選填）</label>
              <input type="text" id="iceNick" maxlength="24" placeholder="例：函數小飛俠 / 幾何偵探">
            </div>
          </div>
        </div>

        <div class="card" style="margin-bottom:16px;">
          <span class="role-tag role-participant">第一關（00:00–00:06）· 真心話民調與彈幕牆</span>
          <h3>1. 聽到「用 AI 幫忙備數學課」，此刻你最真實的心情是？*</h3>
          <div class="choice-grid" id="moodGroup">
            <label class="choice-card"><input type="radio" name="mood" value="excited" onchange="syncChoiceCards()"> 🔥 超期待！想馬上學幾招省時間</label>
            <label class="choice-card"><input type="radio" name="mood" value="curious" onchange="syncChoiceCards()"> 🤔 很好奇，但擔心 AI 數學算錯</label>
            <label class="choice-card"><input type="radio" name="mood" value="burned" onchange="syncChoiceCards()"> 😅 曾經被 AI 一本正經胡說八道氣到</label>
            <label class="choice-card"><input type="radio" name="mood" value="cautious" onchange="syncChoiceCards()"> 🛡️ 先觀望看看，保持專業審慎</label>
          </div>

          <h3>2. 平常數學備課，你最想先交給 AI 助教分擔哪件事？*</h3>
          <div class="choice-grid" id="painGroup">
            <label class="choice-card"><input type="radio" name="pain" value="tiered" onchange="syncChoiceCards()"> 📝 出 A/B/C 分層練習與變式題</label>
            <label class="choice-card"><input type="radio" name="pain" value="inquiry" onchange="syncChoiceCards()"> 📐 設計生活情境與五層探究導入</label>
            <label class="choice-card"><input type="radio" name="pain" value="diagnosis" onchange="syncChoiceCards()"> 🔍 分析學生常見錯題與補救提問</label>
            <label class="choice-card"><input type="radio" name="pain" value="rubric" onchange="syncChoiceCards()"> 📊 撰寫教案流程與評分規準表</label>
          </div>

          <div class="f-box">
            <label for="iceWall">3. 一句話送上大屏彈幕牆（分享你遇過最離譜的 AI／學生數學解法，或對今天最期待的收穫！）*</label>
            <textarea id="iceWall" rows="2" maxlength="200" placeholder="例：上次叫 AI 出初二方程題，結果它自己解出負 3.5 個蘋果！今天最想學怎麼防它亂算～"></textarea>
          </div>
        </div>

        <div class="card" style="margin-bottom:16px;">
          <span class="role-tag role-restricted">第二關（00:06–00:14）· 捉拿 AI 數學大話精！（每題 100 分，滿分 400 分）</span>
          <h3>以下 4 段都是 AI 常見的「一本正經胡說八道」，火眼金睛抓出它的破綻！</h3>

          <div class="quiz-box">
            <div class="quiz-q">題 1【代數陷阱】AI 自信解題：「2(x + 3) = 14 → 2x + 3 = 14 → 2x = 11 → x = 5.5」，首個錯誤在哪裡？</div>
            <div class="quiz-opts">
              <label class="quiz-opt"><input type="radio" name="q1" value="A"> A. 移項時忘記把 +3 變號</label>
              <label class="quiz-opt"><input type="radio" name="q1" value="B"> B. 括號展開時漏將常數項 3 乘以 2（分配律錯）</label>
              <label class="quiz-opt"><input type="radio" name="q1" value="C"> C. 11 ÷ 2 算錯成 5.5</label>
              <label class="quiz-opt"><input type="radio" name="q1" value="D"> D. 題目本身無解</label>
            </div>
          </div>

          <div class="quiz-box">
            <div class="quiz-q">題 2【幾何陷阱】AI 說：「只要兩個三角形三組對應角相等，根據 AAA 判定定理，它們必然全等！」正確判斷是？</div>
            <div class="quiz-opts">
              <label class="quiz-opt"><input type="radio" name="q2" value="A"> A. 完全正確，AAA 是經典全等定理</label>
              <label class="quiz-opt"><input type="radio" name="q2" value="B"> B. 只對等腰三角形成立</label>
              <label class="quiz-opt"><input type="radio" name="q2" value="C"> C. 錯誤！AAA 只能判定相似，例如 3-4-5 與 6-8-10 就不全等</label>
              <label class="quiz-opt"><input type="radio" name="q2" value="D"> D. 只要兩圖看起來一樣大就全等</label>
            </div>
          </div>

          <div class="quiz-box">
            <div class="quiz-q">題 3【函數定義域陷阱】AI 用 20 米圍欄圍成四邊完整長方形花圃，寫出「另一邊 20 − x，面積 S = x(20 − x)，最大面積 100 平方米」，哪裡被騙了？</div>
            <div class="quiz-opts">
              <label class="quiz-opt"><input type="radio" name="q3" value="A"> A. 把周長 20 當成兩邊之和！四邊周長 20 應為另一邊 10 − x（0 &lt; x &lt; 10）</label>
              <label class="quiz-opt"><input type="radio" name="q3" value="B"> B. 忘記把面積除以 2</label>
              <label class="quiz-opt"><input type="radio" name="q3" value="C"> C. 長方形面積不是二次函數</label>
              <label class="quiz-opt"><input type="radio" name="q3" value="D"> D. 頂點應該在 x = 50</label>
            </div>
          </div>

          <div class="quiz-box">
            <div class="quiz-q">題 4【概率直覺陷阱】AI 說：「公平硬幣已連續出現 5 次正面，為了平衡，第 6 次出現反面的機率大於 50%！」這是？</div>
            <div class="quiz-opts">
              <label class="quiz-opt"><input type="radio" name="q4" value="A"> A. 正確運用大數法則</label>
              <label class="quiz-opt"><input type="radio" name="q4" value="B"> B. 賭徒謬誤！每次投擲相互獨立，第 6 次反面機率仍為 50%</label>
              <label class="quiz-opt"><input type="radio" name="q4" value="C"> C. 因為樣本空間縮小了</label>
              <label class="quiz-opt"><input type="radio" name="q4" value="D"> D. 只有擲 10 次以上才會獨立</label>
            </div>
          </div>

          <div class="f-box" style="margin-top:12px;">
            <label for="iceSlogan">第三關（選填）｜寫一句本組今天的「AI 核查守護神口號」送上排行榜！</label>
            <input type="text" id="iceSlogan" maxlength="60" placeholder="例：AI 出草稿，我們把數學關！">
          </div>

          <div style="display:flex;flex-wrap:wrap;gap:10px;margin-top:12px;">
            <button type="button" class="btn btn-primary" onclick="submitIcebreaker(this)">🚀 提交破冰闖關並送上雲端大屏！</button>
          </div>
          <div id="iceSubmitMsg" style="display:none;margin-top:12px;padding:14px 16px;border-radius:10px;font-size:0.94rem;"></div>
        </div>
      </section>

      <!-- TAB 2: FACILITATOR BIG-SCREEN LIVE MODE -->
      <section class="ice-pane" id="paneScreen">
        <div class="screen-top-grid">
          <div class="card">
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;">
              <span class="role-tag role-facilitator">⏱ 破冰 20 分鐘現場控時</span>
              <span class="muted" id="liveSyncStatus" style="font-size:0.84rem;">等待同步...</span>
            </div>
            <div class="timer-big" id="iceTimerDisplay">20:00</div>
            <div style="display:flex;flex-wrap:wrap;gap:6px;margin:10px 0;">
              <button type="button" class="btn btn-sm btn-primary" id="iceTimerBtn" onclick="toggleIceTimer()">▶ 開始計時</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="setIceTimer(1200)">20分全程</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="setIceTimer(360)">6分民調</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="setIceTimer(480)">8分捉蟲</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="setIceTimer(360)">6分抽籤</button>
            </div>
            <div style="display:flex;flex-wrap:wrap;align-items:center;gap:10px;margin-top:8px;font-size:0.88rem;">
              <strong style="color:var(--key);font-size:1.02rem;">目前已簽到參與：<span id="liveJoinedCnt">0</span> / 30 人</strong>
              <button type="button" class="btn btn-sm btn-secondary" onclick="fetchIceLive()">🔄 立即刷新</button>
              <label style="cursor:pointer;font-weight:700;"><input type="checkbox" id="iceAutoPoll" checked onchange="toggleIcePoll()"> 每 5 秒自動更新</label>
            </div>
          </div>

          <div class="card" style="text-align:center;">
            <span class="role-tag role-participant">📱 全場學員手機掃碼入場</span>
            <div id="iceBigQr" style="display:inline-block;padding:8px;background:#FFFFFF;border:2px solid var(--brand);border-radius:10px;margin:4px 0;"></div>
            <div style="font-size:0.9rem;font-weight:800;color:var(--brand);">https://www.daydaystudy.top/aimath-ice</div>
            <div class="muted" style="font-size:0.8rem;">免登入 · 數據即時寫入 Cloudflare D1</div>
          </div>
        </div>

        <div class="grid-2" style="margin-bottom:16px;">
          <div class="card">
            <h3>📊 第一關｜全場心情溫度計 ＆ 備課最想外包任務</h3>
            <div id="livePollBars" class="muted">尚無學員提交，請掃描上方二維碼入場！</div>
          </div>

          <div class="card">
            <h3>🏆 第二關｜G01–G06 六組破冰積分排行榜</h3>
            <div id="liveLeaderboard" class="muted">尚無小組積分紀錄。</div>
            <div id="liveQAccuracy" style="margin-top:12px;padding-top:10px;border-top:1px solid var(--line);font-size:0.86rem;color:var(--muted);"></div>
          </div>
        </div>

        <div class="grid-2" style="margin-bottom:16px;">
          <div class="card">
            <h3>💬 全場真心話即時彈幕牆（最新留言置頂）</h3>
            <div class="wall-grid" id="liveWall">
              <div class="muted">等待老師們送上第一則彈幕留言...</div>
            </div>
          </div>

          <div class="spinner-box">
            <span class="role-tag" style="background:rgba(255,255,255,0.2);color:#FFFFFF;">🎰 第三關互動｜幸運大抽籤</span>
            <h3 style="color:#FFFFFF;margin-top:4px;">從已簽到老師中隨機抽 1 位分享彈幕故事！</h3>
            <div class="spinner-name" id="spinnerName">按下按鈕開始抽籤</div>
            <div id="spinnerQuote" style="min-height:46px;font-size:0.95rem;color:#D4ECF7;margin-bottom:14px;">（將自動朗讀顯示該老師的彈幕留言）</div>
            <button type="button" class="btn btn-accent" id="spinBtn" onclick="runLuckySpinner()">🎲 開始幸運大抽籤！</button>
          </div>
        </div>

        <div class="card no-print">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;">
            <div style="display:flex;flex-wrap:wrap;gap:8px;">
              <button type="button" class="btn btn-sm btn-secondary" onclick="exportIceCsv()">⬇ 匯出雲端破冰數據 (.csv)</button>
              <a class="btn btn-sm btn-primary" href="deck.html#1">▶ 破冰結束！直接進入 41 頁正式課程簡報</a>
            </div>
            <button type="button" class="btn btn-sm btn-secondary" onclick="resetIceRound()">🔄 歸檔並開啟新一回合（需導師通行碼）</button>
          </div>
        </div>
      </section>
    """

    extra_js = """
    var ICE_LIVE_DATA = null;
    var iceTimerSec = 1200;
    var iceTimerId = null;
    var icePollId = null;

    var MOOD_LABELS = {
      excited: '🔥 超期待試玩',
      curious: '🤔 好奇怕出錯',
      burned: '😅 曾被AI氣到',
      cautious: '🛡️ 先觀望審慎'
    };
    var PAIN_LABELS = {
      tiered: '📝 分層與變式練習',
      inquiry: '📐 情境與五層探究',
      diagnosis: '🔍 錯題診斷與補救',
      rubric: '📊 教案與評分規準'
    };
    var QUIZ_EXPLAIN = {
      q1: '正解 B：2(x+3)=2x+6，常數項 3 漏乘 2 是最經典的分配律失誤，x 應為 4。',
      q2: '正解 C：AAA 只能判定相似不能判全等（3-4-5 與 6-8-10 即為經典反例）。',
      q3: '正解 A：四邊周長 20 米，兩鄰邊之和為 10，故另一邊應為 10−x（0<x<10），最大面積 25 平方米。',
      q4: '正解 B：公平硬幣每次投擲獨立，不受前 5 次影響，第 6 次反面機率仍為 50%（賭徒謬誤）。'
    };

    function escIce(s) {
      return String(s == null ? '' : s)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function syncChoiceCards() {
      document.querySelectorAll('.choice-card').forEach(function(lbl) {
        var inp = lbl.querySelector('input[type="radio"]');
        lbl.classList.toggle('selected', Boolean(inp && inp.checked));
      });
    }

    function switchIceMode(mode) {
      var isScreen = (mode === 'screen');
      document.getElementById('panePlay').classList.toggle('active', !isScreen);
      document.getElementById('paneScreen').classList.toggle('active', isScreen);
      document.getElementById('btnModePlay').classList.toggle('active', !isScreen);
      document.getElementById('btnModeScreen').classList.toggle('active', isScreen);
      if (isScreen) {
        renderBigQr();
        fetchIceLive();
        toggleIcePoll();
      } else if (icePollId) {
        clearInterval(icePollId);
        icePollId = null;
      }
    }

    function renderBigQr() {
      var box = document.getElementById('iceBigQr');
      if (box && !box.innerHTML && window.QRGen) {
        box.innerHTML = window.QRGen.toSVG('https://www.daydaystudy.top/aimath-ice', 176);
      }
    }

    function submitIcebreaker(btn) {
      var pid = document.getElementById('icePid').value;
      var gid = document.getElementById('iceGid').value;
      var nick = document.getElementById('iceNick').value.trim();
      var moodEl = document.querySelector('input[name="mood"]:checked');
      var painEl = document.querySelector('input[name="pain"]:checked');
      var wall = document.getElementById('iceWall').value.trim();
      var slogan = document.getElementById('iceSlogan').value.trim();
      var q1 = document.querySelector('input[name="q1"]:checked');
      var q2 = document.querySelector('input[name="q2"]:checked');
      var q3 = document.querySelector('input[name="q3"]:checked');
      var q4 = document.querySelector('input[name="q4"]:checked');
      var msg = document.getElementById('iceSubmitMsg');

      if (!pid) {
        msg.style.display = 'block';
        msg.style.background = '#FDF2F2';
        msg.style.color = '#B42318';
        msg.innerHTML = '⚠️ 請先選擇您的學員編號（T01–T30）！';
        return;
      }
      if (!moodEl || !painEl || !wall || !q1 || !q2 || !q3 || !q4) {
        msg.style.display = 'block';
        msg.style.background = '#FDF2F2';
        msg.style.color = '#B42318';
        msg.innerHTML = '⚠️ 請完成第一關民調、彈幕一句話與第二關 4 道 AI 捉蟲題後再提交！';
        return;
      }

      localStorage.setItem('aimath_pid', pid);
      localStorage.setItem('aimath_gid', gid);

      var oldTxt = btn.innerText;
      btn.disabled = true;
      btn.innerText = '⏳ 正在送上雲端大屏...';

      aimathApi('/api/icebreaker/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          participantId: pid,
          groupCode: gid,
          nickname: nick,
          moodChoice: moodEl.value,
          painChoice: painEl.value,
          wallMessage: wall,
          teamSlogan: slogan,
          quizAnswers: { q1: q1.value, q2: q2.value, q3: q3.value, q4: q4.value }
        })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        msg.style.display = 'block';
        if (!d.ok) {
          msg.style.background = '#FDF2F2';
          msg.style.color = '#B42318';
          msg.innerHTML = '❌ 提交失敗：' + escIce(d.error || '請稍後再試');
          return;
        }
        var title = d.correctCount === 4 ? '🏆 400/400 滿分數學神探！' : (d.correctCount >= 3 ? '⚡ ' + d.quizScore + '/400 敏銳核查官！' : '💡 ' + d.quizScore + '/400 已成功解鎖熱身！');
        var list = ['q1', 'q2', 'q3', 'q4'].map(function(k, idx) {
          var ok = d.detail && d.detail[k] && d.detail[k].ok;
          return '<li>' + (ok ? '✅' : '❌') + ' <strong>題 ' + (idx + 1) + '：</strong>' + QUIZ_EXPLAIN[k] + '</li>';
        }).join('');
        msg.style.background = '#EFFAF5';
        msg.style.border = '1px solid #B7E1CD';
        msg.style.color = '#102533';
        msg.innerHTML = '<div style="font-size:1.12rem;font-weight:900;color:#18754B;margin-bottom:6px;">🎉 ' + title + '（已同步至 ' + escIce(d.groupCode) + ' 雲端積分榜）</div>' +
          '<ul class="clean-list" style="margin:6px 0;">' + list + '</ul>' +
          '<div class="muted" style="font-size:0.86rem;">請抬頭看教室大屏的即時彈幕牆與六組排行榜，準備幸運抽籤互動！</div>';
      }).catch(function(err) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        msg.style.display = 'block';
        msg.style.background = '#FDF2F2';
        msg.style.color = '#B42318';
        msg.innerHTML = '❌ 網路連線失敗：' + escIce(err.message);
      });
    }

    function updateIceTimerUI() {
      var m = Math.floor(iceTimerSec / 60);
      var s = iceTimerSec % 60;
      document.getElementById('iceTimerDisplay').innerText = (m < 10 ? '0' + m : m) + ':' + (s < 10 ? '0' + s : s);
    }

    function setIceTimer(sec) {
      if (iceTimerId) { clearInterval(iceTimerId); iceTimerId = null; }
      iceTimerSec = sec;
      document.getElementById('iceTimerBtn').innerText = '▶ 開始計時';
      updateIceTimerUI();
    }

    function toggleIceTimer() {
      var btn = document.getElementById('iceTimerBtn');
      if (iceTimerId) {
        clearInterval(iceTimerId);
        iceTimerId = null;
        btn.innerText = '▶ 繼續計時';
        return;
      }
      btn.innerText = '⏸ 暫停計時';
      iceTimerId = setInterval(function() {
        if (iceTimerSec > 0) {
          iceTimerSec--;
          updateIceTimerUI();
        } else {
          clearInterval(iceTimerId);
          iceTimerId = null;
          btn.innerText = '⏰ 時間到';
        }
      }, 1000);
    }

    function toggleIcePoll() {
      if (icePollId) { clearInterval(icePollId); icePollId = null; }
      if (document.getElementById('iceAutoPoll').checked && document.getElementById('paneScreen').classList.contains('active')) {
        icePollId = setInterval(fetchIceLive, 5000);
      }
    }

    function fetchIceLive() {
      aimathApi('/api/icebreaker/live').then(function(r) { return r.json(); }).then(function(d) {
        if (!d.ok) return;
        ICE_LIVE_DATA = d;
        document.getElementById('liveJoinedCnt').innerText = d.totalJoined || 0;
        document.getElementById('liveSyncStatus').innerText = '場次：' + d.sessionCode + ' ｜ 同步：' + new Date().toLocaleTimeString();

        var total = Math.max(1, d.totalJoined || 0);
        var pollHtml = '<div style="margin-bottom:12px;"><strong>心情溫度計：</strong></div>';
        Object.keys(MOOD_LABELS).forEach(function(k) {
          var c = (d.moodCounts && d.moodCounts[k]) || 0;
          var pct = d.totalJoined ? Math.round((c / total) * 100) : 0;
          pollHtml += '<div class="bar-row"><div class="bar-label"><span>' + MOOD_LABELS[k] + '</span><span>' + c + ' 人 (' + pct + '%)</span></div>' +
            '<div class="bar-track"><div class="bar-fill" style="width:' + pct + '%;"></div></div></div>';
        });
        pollHtml += '<div style="margin:14px 0 8px;"><strong>最想交給 AI 助教的備課任務：</strong></div>';
        Object.keys(PAIN_LABELS).forEach(function(k) {
          var c = (d.painCounts && d.painCounts[k]) || 0;
          var pct = d.totalJoined ? Math.round((c / total) * 100) : 0;
          pollHtml += '<div class="bar-row"><div class="bar-label"><span>' + PAIN_LABELS[k] + '</span><span>' + c + ' 人 (' + pct + '%)</span></div>' +
            '<div class="bar-track"><div class="bar-fill warm" style="width:' + pct + '%;"></div></div></div>';
        });
        document.getElementById('livePollBars').innerHTML = pollHtml;

        var lbHtml = (d.leaderboard || []).map(function(g, idx) {
          var medal = idx === 0 ? '🥇' : (idx === 1 ? '🥈' : (idx === 2 ? '🥉' : '#' + (idx + 1)));
          var sl = g.slogans && g.slogans.length ? ('<div class="muted" style="font-size:0.8rem;">口號：「' + escIce(g.slogans[0]) + '」</div>') : '';
          return '<div class="rank-row ' + (idx === 0 && g.totalScore > 0 ? 'top1' : '') + '">' +
            '<div><strong>' + medal + ' ' + escIce(g.groupCode) + '</strong> <span class="muted" style="font-size:0.84rem;">(' + g.members + '人參與 · 均分 ' + g.avgScore + ')</span>' + sl + '</div>' +
            '<div style="font-size:1.15rem;font-weight:900;color:var(--key);">' + g.totalScore + ' 分</div></div>';
        }).join('');
        document.getElementById('liveLeaderboard').innerHTML = lbHtml;

        var qc = d.qCorrect || {};
        var qPct = function(k) { return d.totalJoined ? Math.round(((qc[k] || 0) / total) * 100) + '%' : '—'; };
        document.getElementById('liveQAccuracy').innerHTML =
          '<strong>四題捉蟲全場答對率：</strong> Q1 代數 <strong>' + qPct('q1') + '</strong> ｜ Q2 幾何 <strong>' + qPct('q2') + '</strong> ｜ Q3 函數 <strong>' + qPct('q3') + '</strong> ｜ Q4 概率 <strong>' + qPct('q4') + '</strong>';

        if (!d.wall || d.wall.length === 0) {
          document.getElementById('liveWall').innerHTML = '<div class="muted">等待老師們送上第一則彈幕留言...</div>';
        } else {
          document.getElementById('liveWall').innerHTML = d.wall.map(function(w) {
            var em = (MOOD_LABELS[w.moodChoice] || '').split(' ')[0] || '💬';
            return '<div class="wall-bubble"><div class="wall-meta">' + em + ' ' + escIce(w.groupCode) + ' · ' + escIce(w.nickname) + '</div><div>' + escIce(w.message) + '</div></div>';
          }).join('');
        }
      }).catch(function() {});
    }

    function runLuckySpinner() {
      if (!ICE_LIVE_DATA || !ICE_LIVE_DATA.participants || ICE_LIVE_DATA.participants.length === 0) {
        document.getElementById('spinnerName').innerText = '尚無簽到學員';
        document.getElementById('spinnerQuote').innerText = '請先邀請老師掃碼提交第一關破冰！';
        return;
      }
      var list = ICE_LIVE_DATA.participants;
      var btn = document.getElementById('spinBtn');
      btn.disabled = true;
      var ticks = 0;
      var iv = setInterval(function() {
        var pick = list[Math.floor(Math.random() * list.length)];
        document.getElementById('spinnerName').innerText = pick.groupCode + ' · ' + pick.nickname + ' (' + pick.participantId + ')';
        ticks++;
        if (ticks >= 18) {
          clearInterval(iv);
          var winner = list[Math.floor(Math.random() * list.length)];
          document.getElementById('spinnerName').innerText = '🎉 ' + winner.groupCode + ' · ' + winner.nickname + ' (' + winner.participantId + ')';
          document.getElementById('spinnerQuote').innerText = '彈幕留言：「' + (winner.wallMessage || '（未填留言）') + '」 ｜ 捉蟲得分：' + winner.quizScore + ' / 400';
          btn.disabled = false;
        }
      }, 90);
    }

    function exportIceCsv() {
      if (!ICE_LIVE_DATA || !ICE_LIVE_DATA.participants) {
        alert('尚無雲端破冰數據可匯出。');
        return;
      }
      var csvCell = function(v) {
        var s = String(v == null ? '' : v);
        return /[",\\r\\n]/.test(s) ? ('"' + s.replace(/"/g, '""') + '"') : s;
      };
      var rows = [['場次代碼', '學員編號', '組別', '暱稱', '心情溫度計', '最想外包備課任務', '彈幕一句話', '捉蟲答對題數(/4)', '破冰積分(/400)', '小組破冰口號', '提交時間']];
      ICE_LIVE_DATA.participants.forEach(function(p) {
        rows.push([
          ICE_LIVE_DATA.sessionCode, p.participantId, p.groupCode, p.nickname,
          MOOD_LABELS[p.moodChoice] || p.moodChoice,
          PAIN_LABELS[p.painChoice] || p.painChoice,
          p.wallMessage, p.correctCount, p.quizScore, p.teamSlogan, p.submittedAt
        ]);
      });
      var csv = '\\uFEFF' + rows.map(function(r) { return r.map(csvCell).join(','); }).join('\\r\\n');
      var blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = '課前20分鐘破冰互動紀錄_' + (ICE_LIVE_DATA.sessionCode || 'session') + '.csv';
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }

    function resetIceRound() {
      var key = prompt('請輸入導師通行碼（如 cdsj5 或 2026）以歸檔目前破冰大屏並開啟新回合：', localStorage.getItem('aimath_teacher_key') || '');
      if (!key) return;
      aimathApi('/api/icebreaker/reset', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-Teacher-Key': key.trim() },
        body: JSON.stringify({})
      }).then(function(r) { return r.json(); }).then(function(d) {
        if (!d.ok) { alert('❌ ' + (d.error || '重設失敗')); return; }
        localStorage.setItem('aimath_teacher_key', key.trim());
        alert('✅ 已歸檔舊回合，破冰大屏已重置為全新場次！');
        fetchIceLive();
      });
    }

    window.addEventListener('DOMContentLoaded', function() {
      var savedPid = localStorage.getItem('aimath_pid') || '';
      var savedGid = localStorage.getItem('aimath_gid') || '';
      if (savedPid) document.getElementById('icePid').value = savedPid;
      if (/^G0[1-6]$/.test(savedGid)) document.getElementById('iceGid').value = savedGid;
      if (window.location.hash === '#screen') {
        switchIceMode('screen');
      }
    });
    """

    html = render_page("icebreaker.html", "課前20分鐘破冰互動遊戲", hero, main_html, extra_css=EXTRA_CSS, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "icebreaker.html").write_text(html, encoding="utf-8")
    print("Generated icebreaker.html successfully.")

if __name__ == "__main__":
    main()
