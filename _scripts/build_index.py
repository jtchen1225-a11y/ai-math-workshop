"""
Build index.html: Workshop Overview Homepage following training-workshop-site-scaffold Section 7 & 9.
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

def main():
    hero = f"""
      <span class="hero-eyebrow">教師專業發展工作坊 · V1.0 線上完整版</span>
      <h1>AI 助教：中學數學課程設計與教學實踐</h1>
      <p class="lead">從真實數學教學問題出發，讓免費文字對話 AI 成為教師的課程設計與教學助理——教師始終保有數學核查與教學決策權，課堂實施不需學生使用手機或 AI 帳號。</p>
      <div class="meta-pills">
        <span class="pill">⏱ 240 分鐘（225 分鐘教學＋15 分鐘休息）</span>
        <span class="pill">👥 30 位中學數學教師 · 6 組協作（每組 5 人）</span>
        <span class="pill">💬 免費 AI 平台適用（純文字對話）</span>
        <span class="pill">🔒 只用模擬作答・嚴守學生私隱</span>
      </div>
      <div class="hero-actions">
        <a class="btn btn-primary" href="deck.html">▶ 導師直接開課：41 頁授課簡報台</a>
        <a class="btn btn-accent" href="icebreaker.html">🎯 20 分鐘課前破冰遊戲（掃碼互動）</a>
        <a class="btn btn-outline-light" href="assessment.html">📝 學員線上表單與評議</a>
        <a class="btn btn-outline-light" href="facilitator.html">📊 導師主控台與雲端看板</a>
      </div>
    """

    main_html = f"""
      <section class="block">
        <div class="section-head">
          <span class="section-kicker">AT A GLANCE · 五個核心問題快速定位</span>
          <h2>一分鐘看懂本工作坊</h2>
        </div>
        <div class="grid">
          <div class="card">
            <h3>1. 這場培訓做甚麼？</h3>
            <p class="muted">以<strong>同一個真實中學數學課題</strong>貫穿課前備課、課中探究與錯誤辨析、課後錯因診斷與補救再評量，親手完成可檢驗、可修訂的教學資源初稿。</p>
          </div>
          <div class="card">
            <h3>2. 適合誰參加與授課？</h3>
            <p class="muted">面向<strong>中學數學教師（初一至高一銜接，30 人分 6 組）</strong>及教研帶領導師。無須付費 AI 訂閱、無須安裝軟體或學習程式設計。</p>
          </div>
          <div class="card">
            <h3>3. 完成後能做到甚麼？</h3>
            <p class="muted">獨立撰寫<strong>六要素提示詞</strong>並作多輪局部修訂、設計<strong>五層探究問題鏈</strong>與<strong>認知分層工作紙</strong>、區分作答證據與錯因假設並執行<strong>人工數學驗算</strong>。</p>
          </div>
          <div class="card">
            <h3>4. 現場實際產出甚麼？</h3>
            <p class="muted"><strong>每人 1 份</strong>原提示詞與修訂紀錄＋獨立離堂方案；<strong>每組 1 套</strong>六部分微型教學資源包及 3 分鐘五頁專業判斷匯報。</p>
          </div>
        </div>
      </section>

      <section class="block">
        <div class="section-head">
          <span class="section-kicker">TANGIBLE OUTPUTS · 你會帶走的具體成果</span>
          <h2>工作坊結束時，每位教師與小組實際完成的交付物</h2>
        </div>
        <div class="two-col">
          <div class="out" style="margin:0;">
            <span class="role-tag role-participant">個人必交成果（每位教師 T01–T30）</span>
            <ul class="clean-list">
              <li><strong>P01 個人六要素提示詞＋第二輪修訂紀錄：</strong>包含至少一項具體改進與修改理由。</li>
              <li><strong>P03 個人分層題貢獻：</strong>每人至少為小組分層工作紙貢獻並驗算一道題目。</li>
              <li><strong>個人獨立離堂任務（5分鐘）：</strong>為另一個真實數學課題獨立寫出六要素提示詞、風險核查方式與兩星期內課堂實施計劃（另附獨立數學錯誤辨識短題）。</li>
            </ul>
          </div>
          <div class="out" style="margin:0;">
            <span class="role-tag role-participant">小組六部分微型教學資源包（G01–G06 各一套）</span>
            <ol class="clean-list">
              <li><strong>01 課程設計：</strong>3 項可觀察學習目標 ＋ 40 分鐘微型教案流程。</li>
              <li><strong>02 探究活動：</strong>15–20 分鐘五層問題鏈（學生版活動紙＋教師指引與試做修訂）。</li>
              <li><strong>03 分層工作紙：</strong>A 基礎／B 應用／C 拓展各至少 1 題（學生版與教師答案分開）。</li>
              <li><strong>04 錯誤辨析：</strong>本組一道題的三種模擬錯誤、可能錯因假設與引導提問。</li>
              <li><strong>05 學習診斷：</strong>三列診斷表（引導回饋、有支架補救題、無支架再評量新題與 3 分規準答案）。</li>
              <li><strong>06 修訂與核查紀錄：</strong>提示詞版本差異、真實人工修改證據與數學準確性檢核狀態。</li>
            </ol>
          </div>
        </div>
      </section>

      <section class="block">
        <div class="section-head">
          <span class="section-kicker">TRAINING MAP · 教學法主線</span>
          <h2>六模組學習遞進路線（同一課題貫穿全程）</h2>
          <p class="muted">本工作坊不追求一次生成完美長文，而是練習「結構化提問 → 模擬學生試做 → 局部精準修訂 → 獨立數學驗算」的專業協作循環：</p>
        </div>
        <div class="flow-map">
          <div class="flow-step">
            <span class="step-num">模組 01 · 25分鐘</span>
            <div class="step-title">六要素建構</div>
            <p class="step-desc">對照一般與結構化提問，完成個人 P01 生成與首次修訂。</p>
          </div>
          <div class="flow-step">
            <span class="step-num">模組 02 · 50分鐘</span>
            <div class="step-title">五層探究與試做</div>
            <p class="step-desc">觀察→猜想→建模→驗證→遷移；兩位組員模擬試做找卡點。</p>
          </div>
          <div class="flow-step">
            <span class="step-num">模組 03 · 35分鐘</span>
            <div class="step-title">微型教案與分層</div>
            <p class="step-desc">納入 40 分鐘課堂，設計 A/B/C 不同認知層次題並跨組驗算。</p>
          </div>
          <div class="flow-step">
            <span class="step-num">模組 04 · 40分鐘</span>
            <div class="step-title">課中與錯誤診所</div>
            <p class="step-desc">18 分診所競賽辨析，再為本組題目設計三種模擬錯誤與引導。</p>
          </div>
          <div class="flow-step">
            <span class="step-num">模組 05 · 35分鐘</span>
            <div class="step-title">證據診斷與補救</div>
            <p class="step-desc">區分作答證據與推測，建立引導回饋、有支架補救與無支架新題。</p>
          </div>
          <div class="flow-step">
            <span class="step-num">模組 06 · 40分鐘</span>
            <div class="step-title">核查匯報與遷移</div>
            <p class="step-desc">整合六部分索引、強制數學核查、3 分鐘專業判斷匯報與個人離堂。</p>
          </div>
        </div>
      </section>

      <section class="block" id="timeline">
        <div class="section-head">
          <span class="section-kicker">SESSION TIMELINE · 唯一時間基準（對齊 01 簡報 41 頁）</span>
          <h2>240 分鐘完整時程與材料對應總表</h2>
        </div>
        <div class="tw">
          <table>
            <thead>
              <tr>
                <th>相對時段</th>
                <th>時長</th>
                <th>模組／核心活動</th>
                <th>簡報頁</th>
                <th>手冊頁</th>
                <th>提示詞／配套材料</th>
                <th>最低交付成果</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>00:00–00:25</strong></td>
                <td>25 分</td>
                <td><strong>01 AI協作與提示詞</strong>（示範19分＋個人實作6分）</td>
                <td><a href="deck.html#1">01–07</a></td>
                <td>p.3–4</td>
                <td><a href="prompts.html#P01">P01</a> · A01手冊</td>
                <td>每人六要素提示詞＋一次修訂及差異</td>
              </tr>
              <tr>
                <td><strong>00:25–01:15</strong></td>
                <td>50 分</td>
                <td><strong>02 課程與探究活動</strong>（單車案例25分＋分組3分＋實作15分＋評議7分）</td>
                <td><a href="deck.html#8">08–15</a></td>
                <td>p.5–6</td>
                <td><a href="prompts.html#P02">P02</a> · <a href="cases.html">04案例</a> · 05模板</td>
                <td>15–20分鐘五層探究紙、兩人試做及教師答案</td>
              </tr>
              <tr>
                <td><strong>01:15–01:50</strong></td>
                <td>35 分</td>
                <td><strong>03 課前備課與分層資源</strong>（示範15分＋實作15分＋互換驗算5分）</td>
                <td><a href="deck.html#16">16–20</a></td>
                <td>p.7–8</td>
                <td><a href="prompts.html#P03">P03</a> · 06教案工作紙模板</td>
                <td>40分鐘微型教案；A/B/C各至少1題與教師答案</td>
              </tr>
              <tr style="background:#FFFBF5;">
                <td><strong>01:50–02:05</strong></td>
                <td>15 分</td>
                <td><strong>中場休息及保存成果</strong>（準時 02:05 復課，不延長）</td>
                <td><a href="deck.html#21">21</a></td>
                <td>p.8</td>
                <td>本地 Word 文件存檔</td>
                <td>保存上半場對話與已核實初稿／修訂稿</td>
              </tr>
              <tr>
                <td><strong>02:05–02:45</strong></td>
                <td>40 分</td>
                <td><strong>04 課中教學與思維</strong>（可視化12分＋診所競賽12分＋解密6分＋實作10分）</td>
                <td><a href="deck.html#22">22–30</a></td>
                <td>p.9–11</td>
                <td><a href="prompts.html#P04">P04</a> · <a href="cases.html#clinic">07診所卡</a> · 02:29派A02</td>
                <td>18分競賽互核；本組題三種模擬錯誤與引導</td>
              </tr>
              <tr>
                <td><strong>02:45–03:20</strong></td>
                <td>35 分</td>
                <td><strong>05 課後評量與回饋</strong>（共同S01–S05示範21分＋實作12分＋互評2分）</td>
                <td><a href="deck.html#31">31–36</a></td>
                <td>p.12–13</td>
                <td><a href="prompts.html#P05">P05</a> · <a href="cases.html#responses">08模擬作答</a></td>
                <td>三列診斷表、引導回饋、補救與再評量（3分規準）</td>
              </tr>
              <tr>
                <td><strong>03:20–04:00</strong></td>
                <td>40 分</td>
                <td><strong>06 整合、匯報評議與個人離堂</strong>（整合10分＋匯報18分＋評議4分＋總結3分＋離堂5分）</td>
                <td><a href="deck.html#37">37–41</a></td>
                <td>p.14–15</td>
                <td><a href="prompts.html#P06">P06</a> · 09匯報 · <a href="assessment.html">10量表/11離堂</a></td>
                <td>六部分資源包、3分鐘匯報、30份個人獨立離堂</td>
              </tr>
            </tbody>
          </table>
        </div>
        <p class="muted" style="font-size:0.88rem;">時間檢核：25 ＋ 50 ＋ 35 ＋ 15（休息）＋ 40 ＋ 35 ＋ 40 ＝ <strong>240 分鐘</strong>（225 分鐘實際教學＋15 分鐘中場休息，與簡報 41 頁逐頁時標 100% 吻合）。</p>
      </section>

      <section class="block" id="groups">
        <div class="section-head">
          <span class="section-kicker">SIX GROUP CASES · 六組協作數學課題入口</span>
          <h2>點選組別直接開啟專屬教材案例、錯誤卡與模擬作答</h2>
          <p class="muted">每組 5 人輪換五種角色：組長兼時間管理、AI操作、課程設計、數學核查、紀錄及匯報。亦可使用本校真實教材替換，惟全程須維持同一課題：</p>
        </div>
        <div class="grid-3">
          <a class="card" href="cases.html#G01" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G01 · 第一組（建議初一）</span>
            <h3>一元一次方程</h3>
            <p class="muted" style="margin:0;">文具套裝的未知價格：<code>2(x + 3) = 14</code> 生活建模、分配律與等式性質驗算。</p>
          </a>
          <a class="card" href="cases.html#G02" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G02 · 第二組（建議初二・全場示範）</span>
            <h3>一次函數</h3>
            <p class="muted" style="margin:0;">哪種單車租借方案更划算？<code>y=20+10x</code> 與 <code>y=15x</code> 數形結合、交點與分段決策。</p>
          </a>
          <a class="card" href="cases.html#G03" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G03 · 第三組（建議初三）</span>
            <h3>二次函數</h3>
            <p class="muted" style="margin:0;">20 米圍欄能圍出多大的花圃？<code>S = x(10−x)</code> 實際定義域與配方法求最值。</p>
          </a>
          <a class="card" href="cases.html#G04" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G04 · 第四組（建議初二）</span>
            <h3>三角形全等</h3>
            <p class="muted" style="margin:0;">利用全等推算不便直接測量的距離：對頂角、對應頂點次序與 SAS 幾何證明。</p>
          </a>
          <a class="card" href="cases.html#G05" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G05 · 第五組（建議初二）</span>
            <h3>統計與概率</h3>
            <p class="muted" style="margin:0;">攤位五區轉盤：40 次模擬試驗相對頻率與等可能扇區理論概率的辨析。</p>
          </a>
          <a class="card" href="cases.html#G06" style="text-decoration:none;color:inherit;">
            <span class="role-tag role-participant">G06 · 第六組（初三／高一銜接）</span>
            <h3>數列與規律探索</h3>
            <p class="muted" style="margin:0;">火柴棒相連正方形：共享邊結構論證 <code>aₙ = 3n + 1</code>、整數上限與多邊形遷移。</p>
          </a>
        </div>
      </section>

      <section class="block">
        <div class="section-head">
          <span class="section-kicker">ESSENTIAL RESOURCES · 常用核心入口</span>
          <h2>開始前準備與常用材料快速開啟</h2>
        </div>
        <div class="grid-2">
          <div class="card">
            <h3>學員課堂常備入口</h3>
            <div class="tools">
              <a class="tool-tag" href="{res_url('resources/03_print/A_regular/A01_學員手冊_開場.pdf')}" target="_blank" rel="noopener">📘 A01 學員培訓手冊（開場版）</a>
              <a class="tool-tag" href="prompts.html">⚡ P01–P18 提示詞一鍵複製</a>
              <a class="tool-tag" href="cases.html">📐 六組案例與模擬作答</a>
              <a class="tool-tag" href="{res_url('resources/02_participant/05_數學探究活動設計模板_V1.0.docx')}" download>⬇ 05 探究模板 DOCX</a>
              <a class="tool-tag" href="{res_url('resources/02_participant/06_微型教案及分層工作紙模板_V1.0.docx')}" download>⬇ 06 教案工作紙 DOCX</a>
              <a class="tool-tag" href="{res_url('resources/02_participant/09_小組成果展示模板_三分鐘匯報_V1.0.pptx')}" download>⬇ 09 三分鐘匯報 PPTX</a>
            </div>
          </div>
          <div class="card">
            <h3>導師授課與應急入口</h3>
            <div class="tools">
              <a class="tool-tag" href="deck.html">🖥 41頁線上投影簡報台</a>
              <a class="tool-tag" href="facilitator.html">🧭 導師主控台（含勘誤與派發）</a>
              <a class="tool-tag" href="assessment.html">📊 六維 100 分評議與離堂表單</a>
              <a class="tool-tag" href="troubleshooting.html">🛠 斷網 2 分鐘離線預置初稿（12A）</a>
              <a class="tool-tag" href="resources.html">🗂 全部 69 份發行包檔案下載</a>
            </div>
          </div>
        </div>
      </section>

      <section class="block">
        <div class="section-head">
          <span class="section-kicker">COMPLETION &amp; NEXT STEP · 完成檢核與課後遷移</span>
          <h2>工作坊完成標準與可持續使用四原則</h2>
        </div>
        <div class="checklist">
          <div class="check-item">
            <span class="check-mark">1</span>
            <div class="check-body"><strong>少而精（聚焦真實課題與多輪修訂）</strong><span>選定一個課題用六要素提示詞逐步深化，不重新生成已核實正確的數學條件與答案。</span></div>
          </div>
          <div class="check-item">
            <span class="check-mark">2</span>
            <div class="check-body"><strong>先保存（完整保留初稿與人工修改證據）</strong><span>每輪提示詞、AI 初稿、組員試做卡點與教師人工修訂即時存入本地文件，形成可追溯版本。</span></div>
          </div>
          <div class="check-item">
            <span class="check-mark">3</span>
            <div class="check-body"><strong>必核查（數學準確性為獨立一票否決門檻）</strong><span>所有題目條件、定義域、解法、圖像與評分均經教師獨立重算；有待核或未修正數學錯誤的版本絕不直接投入學生課堂。</span></div>
          </div>
          <div class="check-item">
            <span class="check-mark">4</span>
            <div class="check-body"><strong>守私隱與兩星期課堂遷移（D+14）</strong><span>公共 AI 平台只輸入可分享教材與模擬學生作答；課後 14 日內於真實課堂（無須學生用 AI 或手機）實施一次並提交教學遷移反思。</span></div>
          </div>
        </div>
      </section>
    """

    html = render_page("index.html", "工作坊總覽", hero, main_html, wide=True)
    (PROJECT_ROOT / "index.html").write_text(html, encoding="utf-8")
    print("Generated index.html successfully.")

if __name__ == "__main__":
    main()
