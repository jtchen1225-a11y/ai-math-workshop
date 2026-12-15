"""
Build assessment.html: Six-Dimension 100-Point Analytic Rubric Calculator (10),
Mandatory 7-Item Math Accuracy Gatekeeper (A19), and Fillable/Printable Individual Forms A, B, D (11).
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

EXTRA_CSS = """
.tab-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 16px;
}
.tab-btn {
  min-height: 42px;
  padding: 8px 16px;
  border-radius: 8px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--brand);
  font-family: inherit;
  font-size: 0.93rem;
  font-weight: 700;
  cursor: pointer;
}
.tab-btn.active {
  background: var(--key);
  color: #FFFFFF;
  border-color: var(--key);
}
.tab-pane {
  display: none;
}
.tab-pane.active {
  display: block;
}
.field-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 12px;
}
.f-group {
  margin-bottom: 12px;
}
.f-group label {
  display: block;
  font-weight: 700;
  font-size: 0.9rem;
  color: var(--brand);
  margin-bottom: 4px;
}
.f-group input[type="text"], .f-group select, .f-group textarea {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.95rem;
  background: #FFFFFF;
  color: var(--text);
}
@media (max-width: 640px) {
  .field-grid {
    grid-template-columns: 1fr;
  }
}
"""

def main():
    hero = f"""
      <span class="hero-eyebrow">ASSESSMENT &amp; EXIT REFLECTION · 材料 10 ＆ 11 線上互動版</span>
      <h1>六維度成果評估量表、數學強制核查與個人離堂表單</h1>
      <p class="lead">支援 03:48–03:52 小組自評／同儕循環互評／導師評分線上試算（嚴格執行勘誤 E04 待核與數學一票否決門檻），並提供報到前自評（表單 A）、03:55 個人獨立離堂任務（表單 B）及課後兩星期遷移紀錄（表單 D）線上填寫與匯出列印。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#rubric-calc">📊 100 分六維評議試算</a>
        <a class="btn btn-accent" href="#math-gate">🛡 A19 數學準確性放行檢核</a>
        <a class="btn btn-outline-light" href="#personal-forms">✍ 個人前評／離堂／遷移表單</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="rubric-calc">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 10 · 六維度分析式量表（100分）</span>
          <h2>小組教學資源包與三分鐘匯報評議試算器</h2>
          <p class="muted">循環互評順序：<code>G01 → G02 → G03 → G04 → G05 → G06 → G01</code>。三種評分（自評、互評、導師正式分）分列不混算；任一維度證據不足請選「待核」（此時依規準不出正式總分）。</p>
        </div>

        <div class="card">
          <div class="field-grid">
            <div class="f-group">
              <label for="rbRole">評議性質</label>
              <select id="rbRole">
                <option value="小組自評（A18）">小組自評（A18 · 本組形成性評議）</option>
                <option value="同儕互評（A17）">同儕互評（A17 · 指定觀察組評議）</option>
                <option value="導師正式評分（B02）">導師正式評分（B02 · 核實後正式分）</option>
              </select>
            </div>
            <div class="f-group">
              <label for="rbGroup">受評組別與課題</label>
              <select id="rbGroup">
                <option value="G01 一元一次方程">G01 第一組｜一元一次方程</option>
                <option value="G02 一次函數">G02 第二組｜一次函數</option>
                <option value="G03 二次函數">G03 第三組｜二次函數</option>
                <option value="G04 三角形全等">G04 第四組｜三角形全等</option>
                <option value="G05 統計與概率">G05 第五組｜統計與概率</option>
                <option value="G06 數列">G06 第六組｜數列</option>
              </select>
            </div>
          </div>

          <div class="tw">
            <table>
              <thead>
                <tr>
                  <th>評估維度與滿分</th>
                  <th>五級表現規準摘要（材料 10 p.2–3）</th>
                  <th style="width:150px;">整數評分／待核</th>
                </tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>01 數學準確性</strong><br><span class="muted">滿分 25 分</span></td>
                  <td>優秀 23–25（題目/答案/圖像/定義域/推理全對且獨立驗算）｜良好 20–22｜達標 18–19｜基本達標 15–17｜待改善 0–14（重大數學錯誤或缺核心解答）</td>
                  <td>
                    <input type="number" id="sc1" min="0" max="25" value="22" onchange="calcRubric()" style="width:72px;padding:6px;"> /25
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd1" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>02 課程與教學適切性</strong><br><span class="muted">滿分 20 分</span></td>
                  <td>優秀 18–20（O1–O3 可觀察且與先備知識、40分鐘流程、評量逐項對齊）｜良好 16–17｜達標 14–15｜基本達標 12–13｜待改善 0–11</td>
                  <td>
                    <input type="number" id="sc2" min="0" max="20" value="17" onchange="calcRubric()" style="width:72px;padding:6px;"> /20
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd2" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>03 探究與數學思維</strong><br><span class="muted">滿分 20 分</span></td>
                  <td>優秀 18–20（五層問題鏈自然遞進，獨立思考、建模、驗證及遷移齊備）｜良好 16–17｜達標 14–15｜基本達標 12–13｜待改善 0–11</td>
                  <td>
                    <input type="number" id="sc3" min="0" max="20" value="18" onchange="calcRubric()" style="width:72px;padding:6px;"> /20
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd3" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>04 AI 應用能力</strong><br><span class="muted">滿分 15 分</span></td>
                  <td>優秀 14–15（六要素清晰，保留真實原始輸出、多輪修訂與人工核查證據）｜良好 12–13｜達標 11｜基本達標 9–10｜待改善 0–8（僅模擬無實作或違私隱）</td>
                  <td>
                    <input type="number" id="sc4" min="0" max="15" value="12" onchange="calcRubric()" style="width:72px;padding:6px;"> /15
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd4" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>05 差異化與評量</strong><br><span class="muted">滿分 10 分</span></td>
                  <td>優秀 9–10（A/B/C 認知分層清晰；三列診斷含證據、追問、有支架補救與無支架再評量）｜良好 8｜達標 7｜基本達標 6（只改數字）｜待改善 0–5</td>
                  <td>
                    <input type="number" id="sc5" min="0" max="10" value="9" onchange="calcRubric()" style="width:72px;padding:6px;"> /10
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd5" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>06 課堂可行性</strong><br><span class="muted">滿分 10 分</span></td>
                  <td>優秀 9–10（40分鐘與15–20分鐘探究合理，紙本／投影齊備且有試做證據與備案）｜良好 8｜達標 7｜基本達標 6｜待改善 0–5</td>
                  <td>
                    <input type="number" id="sc6" min="0" max="10" value="8" onchange="calcRubric()" style="width:72px;padding:6px;"> /10
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd6" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>

          <div class="field-grid" style="margin-top:12px;">
            <div class="f-group">
              <label for="rbMathGate">數學強制核查門檻狀態（對應下方 A19 七項檢核）</label>
              <select id="rbMathGate" onchange="calcRubric()">
                <option value="待核">待核（尚有未完成全量驗算之題目／圖像，暫停課堂放行）</option>
                <option value="已通過">已通過（全部擬使用題目、答案、定義域與支援題均經獨立核實）</option>
                <option value="未通過">未通過（存在未修正數學錯誤，嚴禁直接投入課堂！）</option>
              </select>
            </div>
            <div class="f-group">
              <label for="rbKeep">值得保留的一項做法及最需修訂處</label>
              <input type="text" id="rbKeep" placeholder="例：五層遷移變式清晰；再評量第2題需補寫定義域">
            </div>
          </div>

          <div id="rubricResultBox" class="warn" style="font-size:1.02rem;margin-bottom:0;"></div>
        </div>
      </section>

      <section class="block" id="math-gate">
        <div class="section-head">
          <span class="section-kicker">MANDATORY GATEKEEPER · 材料 10 p.8（A19 數學核查表）</span>
          <h2>數學準確性強制放行機制（七項全通過方可給學生使用）</h2>
          <p class="muted">4 分鐘現場評議若僅完成抽查，請誠實保留「待核」狀態，於課後完成全量獨立重算後再放行（<a href="{res_url('resources/03_print/A_regular/A19_數學核查.pdf')}" target="_blank" rel="noopener">下載 A19 紙本核查表 PDF</a>）：</p>
        </div>
        <div class="checklist">
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>1. 原題條件與定義域完整合理</strong><span>變量、單位、適用範圍（如 0 ≤ x ≤ 8、0 &lt; x &lt; 10、n 為正整數）均明確無矛盾。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>2. 每題答案及評分點經獨立解題或代回核算</strong><span>教師親自重算，不以 AI 自我檢查代替人工驗算。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>3. 推理、幾何證明、反例與公式成立</strong><span>對應頂點次序、夾角理由、配方法符號及獨立事件假設嚴密無誤。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>4. 圖像、數值表與函數關係式一致</strong><span>坐標軸、單位、刻度及關鍵交點／頂點與代數解完全吻合。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>5. 刻意設計的模擬錯誤已清楚標示</strong><span>錯誤辨析卡明確標注「模擬錯誤」，且教師版另附正確解法。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>6. 學生版未誤載答案且版本同步</strong><span>學生工作紙不含答案（B1 獨立建模時已遮蓋 A1 公式）；局部修改已同步更新答案頁。</span></div></label>
          <label class="check-item"><input type="checkbox"><div class="check-body"><strong>7. P05 補救題與無支架再評量新題另行獨立核查</strong><span>新題條件充分、測量同一核心能力，且附 3 分規準解答。</span></div></label>
        </div>
      </section>

      <section class="block" id="personal-forms">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 11 · 個人學習反思與獨立能力檢核（T01–T30）</span>
          <h2>學員個人線上填寫區（支援一鍵下載提交檔或列印 A4）</h2>
          <p class="muted">完全對齊《11 個人學習反思表》與《11 電子表單題目配置》。請使用導師分配之學員編號（T01–T30），切勿輸入任何真實學生姓名或學號。</p>
        </div>

        <div class="tab-bar no-print">
          <button type="button" class="tab-btn active" onclick="switchFormTab('tabB', this)">表單 B｜03:55 五分鐘個人離堂任務（必交）</button>
          <button type="button" class="tab-btn" onclick="switchFormTab('tabA', this)">表單 A｜報到前 3 分鐘基線自評</button>
          <button type="button" class="tab-btn" onclick="switchFormTab('tabD', this)">表單 D｜課後 14 日教學遷移紀錄</button>
        </div>

        <!-- Form B: 5-min Exit Task -->
        <div id="tabB" class="tab-pane active card">
          <div class="time-badge">03:55–04:00 ｜ 5 分鐘個人獨立離堂任務（表單 B · 滿分 10 分）</div>
          <p class="muted"><strong>作答規則：</strong>不用登入 AI，不由組長或組員代答。第 E03 題的六要素提示詞<strong>必須面向另一個真實數學課題</strong>（不可照抄今日小組成果）。</p>
          <div class="field-grid">
            <div class="f-group"><label for="bId">學員編號（T01–T30）*</label><input type="text" id="bId" placeholder="例：T08"></div>
            <div class="f-group"><label for="bGrp">所屬組別（G01–G06）*</label><input type="text" id="bGrp" placeholder="例：G02"></div>
          </div>
          <div class="f-group"><label for="bE01">E01｜本次最有價值的一項可重用 AI 數學教學應用方法是甚麼？（約30秒）*</label><input type="text" id="bE01" placeholder="例：先用五層探究問題鏈生成初稿，再由兩位教師試做找卡點作局部修訂"></div>
          <div class="f-group"><label for="bE02">E02｜指出一項 AI 風險及對應的具體核查方式（約45秒）*</label><input type="text" id="bE02" placeholder="例：AI 常忽略實際定義域或配方符號出錯；必須由教師獨立重算並代回原式驗算"></div>
          <h3 style="margin-top:14px;">E03｜為「另一個真實數學課題」獨立設計六要素提示詞（約3分鐘 · 前7項達標核心）*</h3>
          <div class="field-grid">
            <div class="f-group"><label for="bR">角色 Role（AI 扮演甚麼教學角色？）</label><input type="text" id="bR" placeholder="例：具中學數學教學經驗的初三數學教師"></div>
            <div class="f-group"><label for="bC">情境 Context（年級、新課題及至少一項學情／先備知識）</label><input type="text" id="bC" placeholder="例：初三勾股定理應用；已懂直角三角形平方關係，但常混淆斜邊與直角邊"></div>
            <div class="f-group"><label for="bG">目標 Goal（學生可觀察、可評量的學習表現）</label><input type="text" id="bG" placeholder="例：能從摺疊與梯子情境辨識直角三角形、列式求未知邊長並檢驗合理性"></div>
            <div class="f-group"><label for="bT">任務 Task（AI 須完成的具體數學教學任務）</label><input type="text" id="bT" placeholder="例：設計15分鐘五層探究問題鏈及A/B/C三層各1題工作紙"></div>
            <div class="f-group"><label for="bL">限制 Constraints（課時、程度差異、無學生手機等限制）</label><input type="text" id="bL" placeholder="例：40分鐘課堂，課中不需學生用手機或AI，只用教學模擬數據"></div>
            <div class="f-group"><label for="bO">輸出 Output（指定格式、學生版與教師答案分開及驗算要求）</label><input type="text" id="bO" placeholder="例：以繁體中文表格輸出，學生版與教師完整解法驗算分開列示"></div>
          </div>
          <div class="f-group"><label for="bE04">E04｜未來兩星期內計劃實施的班級、課題、日期／週次、活動及紙本／投影安排（約45秒）*</label><textarea id="bE04" rows="2" placeholder="例：下週三於初三乙班實施勾股定理15分鐘紙本探究活動，配合黑板投影討論並收集離堂題"></textarea></div>
          <div class="f-group">
            <label><input type="checkbox" id="bE05"> E05｜我確認以上內容由本人獨立完成，未請 AI 或組員代答。</label>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="exportFormB()">⬇ 下載個人離堂任務文字檔 (.txt)</button>
            <button type="button" class="btn btn-secondary" onclick="window.print()">🖨 列印本頁交卷</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A21_個人離堂.pdf')}" target="_blank" rel="noopener">📄 開啟 A21 空白紙本 PDF</a>
          </div>
        </div>

        <!-- Form A: Pre-assessment -->
        <div id="tabA" class="tab-pane card">
          <div class="time-badge">報到前／報到時 ｜ 3 分鐘培訓前 AI 能力基線自評（表單 A · 不計入離堂分數）</div>
          <div class="field-grid">
            <div class="f-group"><label for="aId">學員編號（T01–T30）</label><input type="text" id="aId" placeholder="例：T08"></div>
            <div class="f-group"><label for="aTopic">現時任教年級／數學課題</label><input type="text" id="aTopic" placeholder="例：初二／一次函數"></div>
            <div class="f-group">
              <label for="aFreq">過去一個月使用生成式 AI 的頻率</label>
              <select id="aFreq"><option>0次</option><option>1–2次</option><option>3–7次</option><option>8次或以上</option></select>
            </div>
            <div class="f-group"><label for="aProb">希望解決的一個數學教學問題</label><input type="text" id="aProb" placeholder="例：如何快速設計真正有思維層次的探究工作紙"></div>
          </div>
          <p class="muted" style="font-size:0.9rem;">六項能力自評（1＝尚未掌握；2＝需大量協助；3＝可依模板完成；4＝可獨立完成；5＝可獨立完成並解釋、核查及調整）：</p>
          <div class="field-grid">
            <div class="f-group"><label>1. 根據年級、學情及目標撰寫結構化提示詞 (1–5)</label><select id="aS1"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>2. 運用 AI 設計具數學思維的探究活動 (1–5)</label><select id="aS2"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>3. 運用 AI 設計微型教案及分層工作紙 (1–5)</label><select id="aS3"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>4. 辨識 AI 數學錯誤並進行人工驗算 (1–5)</label><select id="aS4"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>5. 運用作答證據設計引導回饋及補救、再評量 (1–5)</label><select id="aS5"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>6. 保存、修訂及重用 AI 資源並保護個人資料 (1–5)</label><select id="aS6"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="exportFormA()">⬇ 下載培訓前自評紀錄 (.txt)</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A20_個人前評.pdf')}" target="_blank" rel="noopener">📄 開啟 A20 空白紙本 PDF</a>
          </div>
        </div>

        <!-- Form D: 2-Week Transfer -->
        <div id="tabD" class="tab-pane card">
          <div class="time-badge">培訓後 14 日內 ｜ 兩星期教學遷移紀錄（表單 D · 對應 P18）</div>
          <div class="field-grid">
            <div class="f-group"><label for="dId">學員編號（T01–T30）</label><input type="text" id="dId" placeholder="例：T08"></div>
            <div class="f-group">
              <label for="dStatus">D00｜實施狀態</label>
              <select id="dStatus" onchange="toggleFormDBranch()">
                <option value="done">已實施（填寫真實課堂案例與證據）</option>
                <option value="pending">尚未實施或延期（填寫原因與下一次安排）</option>
              </select>
            </div>
          </div>
          <div id="dBranchDone">
            <div class="f-group"><label for="dInfo">D01｜實際實施日期、班級、課題及資源版本</label><input type="text" id="dInfo" placeholder="例：2026-12-22｜初二乙｜一次函數方案比較｜V1.1經人工核查版"></div>
            <div class="f-group"><label for="dF01">F01｜使用的提示詞／材料編號、課堂環節及教師人工調整</label><textarea id="dF01" rows="2"></textarea></div>
            <div class="f-group"><label for="dF02">F02｜可核查的學習與教學證據檔名及實際課堂觀察（勿含可識別學生個資；模擬須標示）</label><textarea id="dF02" rows="2"></textarea></div>
            <div class="f-group"><label for="dF03">F03｜教學反思：哪些做法有效？哪些仍需改善？下一步如何調整？</label><textarea id="dF03" rows="2"></textarea></div>
          </div>
          <div id="dBranchPending" style="display:none;">
            <div class="f-group"><label for="dF04">F04｜尚未實施的原因及下一次預計實施安排</label><textarea id="dF04" rows="3"></textarea></div>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="exportFormD()">⬇ 下載兩星期教學遷移紀錄 (.txt)</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A23_兩星期遷移.pdf')}" target="_blank" rel="noopener">📄 開啟 A23 空白紙本 PDF</a>
          </div>
        </div>
      </section>
    """

    extra_js = """
    function calcRubric() {
      var maxes = [25, 20, 20, 15, 10, 10];
      var sum = 0;
      var hasPending = false;
      for (var i = 1; i <= 6; i++) {
        var inp = document.getElementById('sc' + i);
        var pd = document.getElementById('pd' + i).checked;
        inp.disabled = pd;
        if (pd) {
          hasPending = true;
        } else {
          var v = parseInt(inp.value, 10);
          if (isNaN(v) || v < 0) v = 0;
          if (v > maxes[i-1]) v = maxes[i-1];
          inp.value = v;
          sum += v;
        }
      }
      var gate = document.getElementById('rbMathGate').value;
      var box = document.getElementById('rubricResultBox');
      var lvl = '';
      if (hasPending) {
        lvl = '待核（有未核實維度，依勘誤 E04 暫不出具正式總分）';
      } else if (sum >= 90) lvl = '優秀（90–100）';
      else if (sum >= 80) lvl = '良好（80–89）';
      else if (sum >= 70) lvl = '達標（70–79）';
      else if (sum >= 60) lvl = '基本達標（60–69，仍需修訂）';
      else lvl = '待改善（0–59）';

      var gateMsg = '';
      if (gate === '已通過' && !hasPending && sum >= 70) {
        box.className = 'out';
        gateMsg = '✅ 數學強制核查已通過，且成果達標，確認課堂可行性後可投入教學。';
      } else if (gate === '未通過') {
        box.className = 'danger-box';
        gateMsg = '⛔ 數學核查「未通過」：發現未修正數學錯誤！依強制門檻一票阻止直接投入課堂，須立即修正並獨立重算。';
      } else {
        box.className = 'warn';
        gateMsg = '⚠️ 數學核查或評議處於「待核」狀態：高分不可抵銷數學核查，實際給學生使用前須完成全量獨立驗算簽核。';
      }
      box.innerHTML = '<strong>評議試算結果：' + (hasPending ? '暫不計正式總分（已填部分小計 ' + sum + '）' : (sum + ' / 100 分')) + ' ｜ 級別：' + lvl + '</strong><br>' + gateMsg;
    }

    function switchFormTab(tabId, btn) {
      document.querySelectorAll('.tab-pane').forEach(function(p) { p.classList.remove('active'); });
      document.querySelectorAll('.tab-btn').forEach(function(b) { b.classList.remove('active'); });
      document.getElementById(tabId).classList.add('active');
      btn.classList.add('active');
    }

    function toggleFormDBranch() {
      var st = document.getElementById('dStatus').value;
      document.getElementById('dBranchDone').style.display = (st === 'done') ? 'block' : 'none';
      document.getElementById('dBranchPending').style.display = (st === 'pending') ? 'block' : 'none';
    }

    function downloadTxt(filename, content) {
      var blob = new Blob([content], { type: 'text/plain;charset=utf-8' });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }

    function exportFormB() {
      var id = document.getElementById('bId').value.trim() || '未填編號';
      var grp = document.getElementById('bGrp').value.trim() || '未填組別';
      var txt = [
        '【AI助教：中學數學教師工作坊 V1.0｜表單B：5分鐘個人獨立離堂任務】',
        '學員編號：' + id + '　組別：' + grp,
        '獨立完成確認：' + (document.getElementById('bE05').checked ? '是（本人獨立完成）' : '未勾選'),
        '',
        'E01 最有價值的可重用AI教學應用方法：',
        document.getElementById('bE01').value,
        '',
        'E02 一項AI風險及具體核查方式：',
        document.getElementById('bE02').value,
        '',
        'E03 獨立設計六要素提示詞（面向另一個真實數學課題）：',
        '  [角色 Role] ' + document.getElementById('bR').value,
        '  [情境 Context] ' + document.getElementById('bC').value,
        '  [目標 Goal] ' + document.getElementById('bG').value,
        '  [任務 Task] ' + document.getElementById('bT').value,
        '  [限制 Constraints] ' + document.getElementById('bL').value,
        '  [輸出 Output] ' + document.getElementById('bO').value,
        '',
        'E04 兩星期內的真實課堂實施計劃：',
        document.getElementById('bE04').value
      ].join('\\n');
      downloadTxt('個人離堂任務_' + id + '_' + grp + '.txt', txt);
    }

    function exportFormA() {
      var id = document.getElementById('aId').value.trim() || '未填編號';
      var txt = [
        '【AI助教：中學數學教師工作坊 V1.0｜表單A：培訓前AI能力自評】',
        '學員編號：' + id,
        '任教年級／課題：' + document.getElementById('aTopic').value,
        '過去一個月使用頻率：' + document.getElementById('aFreq').value,
        '六項能力自評(1-5)：提示詞=' + document.getElementById('aS1').value + ', 探究=' + document.getElementById('aS2').value + ', 教案分層=' + document.getElementById('aS3').value + ', 數學驗算=' + document.getElementById('aS4').value + ', 診斷補救=' + document.getElementById('aS5').value + ', 保存私隱=' + document.getElementById('aS6').value,
        '希望解決的教學問題：' + document.getElementById('aProb').value
      ].join('\\n');
      downloadTxt('培訓前自評_' + id + '.txt', txt);
    }

    function exportFormD() {
      var id = document.getElementById('dId').value.trim() || '未填編號';
      var st = document.getElementById('dStatus').value;
      var txt = [
        '【AI助教：中學數學教師工作坊 V1.0｜表單D：兩星期教學遷移紀錄】',
        '學員編號：' + id,
        '實施狀態：' + (st === 'done' ? '已實施' : '尚未實施或延期'),
        st === 'done' ? ('D01 實施資訊：' + document.getElementById('dInfo').value + '\\nF01 活動與人工調整：' + document.getElementById('dF01').value + '\\nF02 可核查證據與觀察：' + document.getElementById('dF02').value + '\\nF03 教學反思：' + document.getElementById('dF03').value) : ('F04 未實施原因與安排：' + document.getElementById('dF04').value)
      ].join('\\n');
      downloadTxt('兩星期教學遷移_' + id + '.txt', txt);
    }

    window.addEventListener('DOMContentLoaded', calcRubric);
    """

    html = render_page("assessment.html", "評估量表與個人離堂表單", hero, main_html, extra_css=EXTRA_CSS, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "assessment.html").write_text(html, encoding="utf-8")
    print("Generated assessment.html successfully.")

if __name__ == "__main__":
    main()
