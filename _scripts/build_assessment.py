"""
Build assessment.html (V2.0 Cloud-Connected):
- Six-Dimension 100-Point Analytic Rubric Calculator + Live Cloud Submission (SELF A18 / PEER A17 / FACILITATOR B02)
- Mandatory 7-Item Math Accuracy Gatekeeper (A19)
- Four Participant Cloud Forms (11_電子表單題目配置_V1.0.docx):
  * Form B: 03:55 5-Min Individual Exit Task (E01-E05)
  * Form A: Pre-Workshop Baseline Self-Assessment (A01-A10)
  * Form C: Independent Math Error Identification Short Item (M01 - zero answer/score auto-disclosure, respects openFormC gate!)
  * Form D: 14-Day Post-Workshop Teaching Transfer Log (D00-F04 with branch)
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
  padding: 8px 15px;
  border-radius: 8px;
  border: 1px solid var(--line);
  background: var(--surface);
  color: var(--brand);
  font-family: inherit;
  font-size: 0.92rem;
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
.f-group input[type="text"], .f-group input[type="password"], .f-group select, .f-group textarea {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.95rem;
  background: #FFFFFF;
  color: var(--text);
}
.status-banner {
  padding: 11px 14px;
  border-radius: 8px;
  margin-top: 10px;
  font-weight: 700;
  font-size: 0.93rem;
  display: none;
}
@media (max-width: 640px) {
  .field-grid {
    grid-template-columns: 1fr;
  }
}
"""

def build_t_options() -> str:
    opts = ['<option value="">-- 請選擇學員編號 (T01–T30) --</option>']
    for i in range(1, 31):
        code = f"T{i:02d}"
        opts.append(f'<option value="{code}">{code}</option>')
    return "\n".join(opts)

def build_g_options(include_unassigned: bool = True) -> str:
    opts = []
    if include_unassigned:
        opts.append('<option value="待分配">待分配（報到前尚未分組）</option>')
    names = [
        ("G01", "G01 第一組｜一元一次方程"),
        ("G02", "G02 第二組｜一次函數"),
        ("G03", "G03 第三組｜二次函數"),
        ("G04", "G04 第四組｜三角形全等"),
        ("G05", "G05 第五組｜統計與概率"),
        ("G06", "G06 第六組｜數列"),
    ]
    for c, label in names:
        opts.append(f'<option value="{c}">{label}</option>')
    return "\n".join(opts)

def main():
    t_opts = build_t_options()
    g_opts_all = build_g_options(True)
    g_opts_only = build_g_options(False)

    hero = """
      <span class="hero-eyebrow">CLOUD ASSESSMENT &amp; FORMS · 材料 10 ＆ 11 雲端即時收件版</span>
      <h1>線上即時評議收件、數學強制核查與個人表單（A / B / C / D）</h1>
      <p class="lead">零登入即填！學員與各組提交後即時寫入 Cloudflare D1 雲端資料庫並同步至「導師主控與看板」（同時保留本機文字檔下載與 A4 列印備援）。嚴格遵循《11 電子表單題目配置》不公開正解與不自動判分規範。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#personal-forms">✍ 個人表單 (前評 A / 離堂 B / 短題 C / 遷移 D)</a>
        <a class="btn btn-accent" href="#rubric-calc">📊 六維度 100 分小組評議提交</a>
        <a class="btn btn-outline-light" href="#math-gate">🛡 A19 數學準確性放行檢核</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="personal-forms">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 11 CLOUD FORMS · 學員個人線上收件區（T01–T30）</span>
          <h2>個人學習反思與獨立能力檢核（直接線上提交至導師看板）</h2>
          <p class="muted">請先選擇導師分配之<strong>學員編號（T01–T30）</strong>與<strong>組別（G01–G06）</strong>；系統以「學員編號＋表單類型」自動保留最新有效提交，絕不收集任何真實學生姓名或個資。</p>
        </div>

        <div class="card-strong" style="margin-bottom:16px;">
          <div class="field-grid" style="margin-bottom:0;">
            <div class="f-group" style="margin-bottom:0;">
              <label for="sharedPid">👤 我的學員編號（必填，全頁共用自動記憶）*</label>
              <select id="sharedPid" onchange="saveIdentity()">
                {t_opts}
              </select>
            </div>
            <div class="f-group" style="margin-bottom:0;">
              <label for="sharedGid">👥 我的所屬組別（培訓前未分組可選「待分配」）*</label>
              <select id="sharedGid" onchange="saveIdentity()">
                {g_opts_all}
              </select>
            </div>
          </div>
        </div>

        <div class="tab-bar no-print">
          <button type="button" class="tab-btn active" data-tab="tabB" onclick="switchFormTab('tabB', this)">表單 B｜03:55 五分鐘個人離堂（必交）</button>
          <button type="button" class="tab-btn" data-tab="tabA" onclick="switchFormTab('tabA', this)">表單 A｜報到前 3 分鐘基線自評</button>
          <button type="button" class="tab-btn" data-tab="tabC" onclick="switchFormTab('tabC', this)">表單 C｜獨立數學錯誤辨識短題 (M01)</button>
          <button type="button" class="tab-btn" data-tab="tabD" onclick="switchFormTab('tabD', this)">表單 D｜課後 14 日教學遷移紀錄</button>
        </div>

        <!-- Form B: 5-min Exit Task -->
        <div id="tabB" class="tab-pane active card">
          <div class="time-badge">03:55–04:00 ｜ 表單 B：5 分鐘個人獨立離堂任務（滿分 10 分 · 導師後台評閱）</div>
          <p class="muted"><strong>作答規則：</strong>不用登入 AI，不由組長或組員代答。第 E03 題的六要素提示詞<strong>必須面向另一個真實數學課題</strong>（不可照抄今日小組成果）。</p>
          <div class="f-group"><label for="bE01">E01｜本次最有價值的一項可重用 AI 數學教學應用方法是甚麼？（約30秒）*</label><input type="text" id="bE01" placeholder="例：先用五層探究問題鏈生成初稿，再由兩位教師試做找卡點作局部修訂"></div>
          <div class="f-group"><label for="bE02">E02｜指出一項 AI 風險及對應的具體核查方式（約45秒）*</label><input type="text" id="bE02" placeholder="例：AI 常忽略實際定義域或配方符號出錯；必須由教師獨立重算並代回原式驗算"></div>
          <h3 style="margin-top:14px;">E03｜為「另一個真實數學課題」獨立設計六要素提示詞（約3分鐘 · 前7項達標核心）*</h3>
          <div class="field-grid">
            <div class="f-group"><label for="bR">角色 Role（AI 須扮演甚麼教學角色？）*</label><input type="text" id="bR" placeholder="例：具中學數學教學經驗的初三數學教師"></div>
            <div class="f-group"><label for="bC">情境 Context（年級、新課題及至少一項學情／先備知識）*</label><input type="text" id="bC" placeholder="例：初三勾股定理應用；已懂直角三角形平方關係，但常混淆斜邊與直角邊"></div>
            <div class="f-group"><label for="bG">目標 Goal（學生可觀察、可評量的學習目標）*</label><input type="text" id="bG" placeholder="例：能從梯子情境辨識直角三角形、列式求未知邊長並檢驗合理性"></div>
            <div class="f-group"><label for="bT">任務 Task（AI 須完成的數學教學任務）*</label><input type="text" id="bT" placeholder="例：設計15分鐘五層探究問題鏈及A/B/C三層各1題工作紙"></div>
            <div class="f-group"><label for="bL">限制 Constraints（課時、學生程度或無手機等具體限制）*</label><input type="text" id="bL" placeholder="例：40分鐘課堂，課中不需學生用手機或AI，只用教學模擬數據"></div>
            <div class="f-group"><label for="bO">輸出 Output（指定成果或格式，學生版與答案分開）*</label><input type="text" id="bO" placeholder="例：以繁體中文表格輸出，學生版與教師完整解法驗算分開列示"></div>
          </div>
          <div class="f-group"><label for="bE04">E04｜兩星期內計劃實施的班級、課題、日期／週次、活動及可行安排（約45秒）*</label><textarea id="bE04" rows="2" placeholder="例：下週三於初三乙班實施勾股定理15分鐘紙本探究活動，配合黑板投影討論並收集離堂題"></textarea></div>
          <div class="f-group">
            <label for="bE05">E05｜獨立完成確認聲明*</label>
            <select id="bE05">
              <option value="是">是 — 我確認以上內容為本人獨立完成，未請 AI 或組員代答</option>
              <option value="否">否（有他人或 AI 協助）</option>
            </select>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="submitFormB(this)">☁️ 線上提交個人離堂任務</button>
            <button type="button" class="btn btn-secondary" onclick="exportFormB()">⬇ 下載本機備份 (.txt)</button>
            <button type="button" class="btn btn-secondary" onclick="window.print()">🖨 列印本頁</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A21_個人離堂.pdf')}" target="_blank" rel="noopener">📄 A21 紙本 PDF</a>
          </div>
          <div id="msgFormB" class="status-banner"></div>
        </div>

        <!-- Form A: Pre-assessment -->
        <div id="tabA" class="tab-pane card">
          <div class="time-badge">報到前／報到時 ｜ 表單 A：3 分鐘培訓前 AI 能力基線自評（不計入離堂分數）</div>
          <div class="field-grid">
            <div class="f-group"><label for="aTopic">A01｜現時任教年級／數學課題*</label><input type="text" id="aTopic" placeholder="例：初二／一次函數"></div>
            <div class="f-group">
              <label for="aFreq">A02｜過去一個月使用生成式 AI 的頻率*</label>
              <select id="aFreq"><option value="0次">0次</option><option value="1–2次">1–2次</option><option value="3–7次">3–7次</option><option value="8次或以上">8次或以上</option></select>
            </div>
          </div>
          <div class="f-group">
            <label>A03｜曾使用 AI 處理的任務（可複選）*</label>
            <div style="display:flex;flex-wrap:wrap;gap:12px;background:var(--bg);padding:10px 12px;border-radius:8px;border:1px solid var(--line);">
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="尚未使用"> 尚未使用</label>
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="備課"> 備課</label>
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="探究活動"> 探究活動</label>
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="命題或工作紙"> 命題或工作紙</label>
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="錯因分析／回饋"> 錯因分析／回饋</label>
              <label style="font-weight:500;margin:0;"><input type="checkbox" class="a03-cb" value="其他"> 其他</label>
            </div>
          </div>
          <p class="muted" style="font-size:0.9rem;">A04–A09｜六項能力自評（1＝尚未掌握；2＝需大量協助；3＝可依模板完成；4＝可獨立完成；5＝可獨立完成並解釋、核查及調整）：</p>
          <div class="field-grid">
            <div class="f-group"><label>1. 根據年級、學情及目標撰寫結構化提示詞 (1–5)</label><select id="aS1"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>2. 運用 AI 設計具數學思維的探究活動 (1–5)</label><select id="aS2"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>3. 運用 AI 設計微型教案及分層工作紙 (1–5)</label><select id="aS3"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>4. 辨識 AI 數學錯誤並進行人工驗算 (1–5)</label><select id="aS4"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>5. 運用作答證據設計引導回饋及補救、再評量 (1–5)</label><select id="aS5"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
            <div class="f-group"><label>6. 保存、修訂及重用 AI 資源並保護個人資料 (1–5)</label><select id="aS6"><option>1</option><option>2</option><option selected>3</option><option>4</option><option>5</option></select></div>
          </div>
          <div class="f-group"><label for="aProb">A10｜希望解決的一個數學教學問題*</label><textarea id="aProb" rows="2" placeholder="例：如何快速設計真正有思維層次的探究工作紙，而非只改數字"></textarea></div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="submitFormA(this)">☁️ 線上提交培訓前自評</button>
            <button type="button" class="btn btn-secondary" onclick="exportFormA()">⬇ 下載本機備份 (.txt)</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A20_個人前評.pdf')}" target="_blank" rel="noopener">📄 A20 紙本 PDF</a>
          </div>
          <div id="msgFormA" class="status-banner"></div>
        </div>

        <!-- Form C: Independent Math Short Item M01 -->
        <div id="tabC" class="tab-pane card">
          <div class="time-badge">02:33 解密後或另行施測 ｜ 表單 C：個人獨立數學錯誤辨識短題（M01 · 另記 2 分）</div>
          <div id="formCClosedNotice" class="warn" style="display:none;"><strong>🔒 導師目前尚未開放表單 C（獨立數學短題）：</strong>請等候導師於課堂指定時點開放後再作答。</div>
          <div id="formCOpenBody">
            <p class="muted"><strong>施測規則：</strong>約 1–2 分鐘獨立完成，不計入最後 5 分鐘離堂任務。答題期間不顯示參考答案、不自動判分，收卷後由導師統一核閱。</p>
            <div class="warn" style="font-size:1.1rem;">
              <strong>共用題幹（模擬作答）：</strong><br>
              <code>3(x + 2) = 21 → 3x + 2 = 21</code>
            </div>
            <div class="f-group"><label for="cM01A">M01A｜(1) 指出第一個錯誤：*</label><input type="text" id="cM01A" placeholder="請指出上述步驟中第一個出錯的地方"></div>
            <div class="f-group"><label for="cM01B">M01B｜(2) 寫出正確解及代入原式驗算過程：*</label><textarea id="cM01B" rows="2" placeholder="請寫出正確化簡、x 的解，並代回原方程左邊驗算"></textarea></div>
            <div class="f-group">
              <label for="cM02">M02｜獨立作答聲明*</label>
              <select id="cM02">
                <option value="是">是 — 我確認本短題由本人獨立完成</option>
                <option value="否">否</option>
              </select>
            </div>
            <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
              <button type="button" class="btn btn-primary" onclick="submitFormC(this)">☁️ 線上提交獨立數學短題</button>
            </div>
          </div>
          <div id="msgFormC" class="status-banner"></div>
        </div>

        <!-- Form D: 2-Week Transfer -->
        <div id="tabD" class="tab-pane card">
          <div class="time-badge">培訓後 14 日內 ｜ 表單 D：兩星期教學遷移紀錄（對應 P18）</div>
          <div class="f-group">
            <label for="dStatus">D00｜實施狀態*</label>
            <select id="dStatus" onchange="toggleFormDBranch()">
              <option value="done">已實施（填寫真實課堂案例與可核查證據）</option>
              <option value="pending">尚未實施或延期（填寫原因與下一次安排）</option>
            </select>
          </div>
          <div id="dBranchDone">
            <div class="f-group"><label for="dInfo">D01｜實際實施日期、班級、課題及資源版本*</label><input type="text" id="dInfo" placeholder="例：2026-12-28｜初二乙｜一次函數方案比較｜V1.1人工核查放行版"></div>
            <div class="f-group"><label for="dF01">F01｜使用的提示詞／材料編號、課堂環節及教師人工調整*</label><textarea id="dF01" rows="2"></textarea></div>
            <div class="f-group"><label for="dF02A">F02A｜證據編號／檔名及類型（教案、工作紙、匿名學習證據等）*</label><input type="text" id="dF02A" placeholder="例：G02_初二乙_工作紙V1.1.docx（教案＋工作紙＋匿名離堂統計）"></div>
            <div class="f-group"><label for="dF02B">F02B｜實際觀察、作答表現或教師核查結果（勿含可識別學生個資；若為模擬須標示）*</label><textarea id="dF02B" rows="2"></textarea></div>
            <div class="f-group"><label for="dF03">F03｜哪些做法有效、哪些仍需改善、下一步調整*</label><textarea id="dF03" rows="2"></textarea></div>
          </div>
          <div id="dBranchPending" style="display:none;">
            <div class="f-group"><label for="dF04">F04｜尚未實施的原因及下一次預計實施安排*</label><textarea id="dF04" rows="3"></textarea></div>
          </div>
          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="submitFormD(this)">☁️ 線上提交兩星期教學遷移紀錄</button>
            <button type="button" class="btn btn-secondary" onclick="exportFormD()">⬇ 下載本機備份 (.txt)</button>
            <a class="btn btn-secondary" href="{res_url('resources/03_print/A_regular/A23_兩星期遷移.pdf')}" target="_blank" rel="noopener">📄 A23 紙本 PDF</a>
          </div>
          <div id="msgFormD" class="status-banner"></div>
        </div>
      </section>

      <section class="block" id="rubric-calc">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 10 CLOUD RUBRIC · 六維度分析式量表（100分）</span>
          <h2>小組教學資源包與三分鐘匯報評議（支援雲端回傳至六組總表 B03）</h2>
          <p class="muted">循環互評順序：<code>G01 → G02 → G03 → G04 → G05 → G06 → G01</code>。三種評分（自評、互評、導師正式分）在導師看板分列呈現不混算；任一維度證據不足請勾選「待核」（依勘誤 E04 不出正式總分）。</p>
        </div>

        <div class="card">
          <div class="grid-3" style="margin-bottom:12px;">
            <div class="f-group" style="margin-bottom:0;">
              <label for="rbEvalType">評議類型</label>
              <select id="rbEvalType" onchange="onEvalTypeChange()">
                <option value="SELF">小組自評（A18 · 本組形成性評議）</option>
                <option value="PEER">同儕互評（A17 · 指定觀察組評議）</option>
                <option value="FACILITATOR">導師正式評分（B02 · 需導師通行碼）</option>
              </select>
            </div>
            <div class="f-group" style="margin-bottom:0;">
              <label for="rbTargetGroup">受評組別</label>
              <select id="rbTargetGroup">
                {g_opts_only}
              </select>
            </div>
            <div class="f-group" id="rbEvaluatorWrap" style="margin-bottom:0;display:none;">
              <label for="rbEvaluatorGroup">評議組別（你們這一組）</label>
              <select id="rbEvaluatorGroup">
                {g_opts_only}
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
                  <td>優秀 23–25（題目/答案/圖像/定義域/推理全對且獨立驗算）｜良好 20–22｜達標 18–19｜基本達標 15–17｜待改善 0–14</td>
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
                  <td>優秀 14–15（六要素清晰，保留真實原始輸出、多輪修訂與人工核查證據）｜良好 12–13｜達標 11｜基本達標 9–10｜待改善 0–8</td>
                  <td>
                    <input type="number" id="sc4" min="0" max="15" value="12" onchange="calcRubric()" style="width:72px;padding:6px;"> /15
                    <label style="display:block;font-size:0.84rem;margin-top:4px;"><input type="checkbox" id="pd4" onchange="calcRubric()"> 待核</label>
                  </td>
                </tr>
                <tr>
                  <td><strong>05 差異化與評量</strong><br><span class="muted">滿分 10 分</span></td>
                  <td>優秀 9–10（A/B/C 認知分層清晰；三列診斷含證據、追問、有支架補救與無支架再評量）｜良好 8｜達標 7｜基本達標 6｜待改善 0–5</td>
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
              <label for="rbKeep">值得保留的一項做法及理由</label>
              <input type="text" id="rbKeep" placeholder="例：五層探究遷移條件設計能凸顯斜率與截距差異">
            </div>
            <div class="f-group">
              <label for="rbFix">最需要修訂的一項問題及建議</label>
              <input type="text" id="rbFix" placeholder="例：再評量第2題需補明定義域與代入驗算要求">
            </div>
            <div class="f-group">
              <label for="rbTransfer">可遷移至其他課題的做法（互評選填）</label>
              <input type="text" id="rbTransfer" placeholder="例：B1獨立建模時遮蓋A1公式的防洩題設計">
            </div>
          </div>

          <div class="f-group" id="rbKeyWrap" style="display:none;">
            <label for="rbTeacherKey">導師通行碼（提交 B02 導師正式評分必填）*</label>
            <input type="password" id="rbTeacherKey" placeholder="請輸入導師通行碼（如 cdsj5 或 2026）">
          </div>

          <div id="rubricResultBox" class="warn" style="font-size:1.02rem;margin-bottom:12px;"></div>

          <div style="display:flex;flex-wrap:wrap;gap:10px;" class="no-print">
            <button type="button" class="btn btn-primary" onclick="submitGroupRubric(this)">☁️ 線上提交評議至導師六組總表</button>
          </div>
          <div id="msgRubric" class="status-banner"></div>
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
    """

    extra_js = """
    var lastRubricState = { scores: {}, hasPending: false, totalScore: 0 };

    function showBanner(elId, ok, htmlMsg) {
      var el = document.getElementById(elId);
      if (!el) return;
      el.style.display = 'block';
      el.style.background = ok ? '#EFFAF5' : '#FDF2F2';
      el.style.border = '1px solid ' + (ok ? '#B7E1CD' : '#F3C3C0');
      el.style.color = ok ? '#18754B' : '#B42318';
      el.innerHTML = htmlMsg;
    }

    function saveIdentity() {
      var pid = document.getElementById('sharedPid').value;
      var gid = document.getElementById('sharedGid').value;
      if (pid) localStorage.setItem('aimath_pid', pid);
      if (gid) localStorage.setItem('aimath_gid', gid);
    }

    function getIdentityOrAlert(bannerId) {
      var pid = document.getElementById('sharedPid').value;
      var gid = document.getElementById('sharedGid').value || '待分配';
      if (!pid) {
        showBanner(bannerId, false, '⚠️ 請先於上方選擇您的「學員編號（T01–T30）」！');
        document.getElementById('sharedPid').focus();
        return null;
      }
      saveIdentity();
      return { participantId: pid, groupCode: gid };
    }

    function submitCloudForm(formType, payload, btn, bannerId) {
      var ident = getIdentityOrAlert(bannerId);
      if (!ident) return;
      var oldTxt = btn.innerText;
      btn.disabled = true;
      btn.innerText = '⏳ 正在傳送至雲端...';
      aimathApi('/api/forms/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          participantId: ident.participantId,
          groupCode: ident.groupCode,
          formType: formType,
          payload: payload
        })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        if (!d.ok) {
          showBanner(bannerId, false, '❌ 提交失敗：' + (d.error || '請稍後再試'));
          return;
        }
        showBanner(bannerId, true, '✅ 已成功提交至雲端！（學員編號：' + d.participantId + ' ｜ 組別：' + d.groupCode + ' ｜ 紀錄編號 #' + d.id + ' ｜ 時間：' + new Date(d.submittedAt).toLocaleTimeString() + '）');
      }).catch(function(err) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        showBanner(bannerId, false, '❌ 網路連線異常（請先點擊旁邊「下載本機備份」保存）：' + err.message);
      });
    }

    function submitFormB(btn) {
      var payload = {
        E01: document.getElementById('bE01').value.trim(),
        E02: document.getElementById('bE02').value.trim(),
        E03R: document.getElementById('bR').value.trim(),
        E03C: document.getElementById('bC').value.trim(),
        E03G: document.getElementById('bG').value.trim(),
        E03T: document.getElementById('bT').value.trim(),
        E03L: document.getElementById('bL').value.trim(),
        E03O: document.getElementById('bO').value.trim(),
        E04: document.getElementById('bE04').value.trim(),
        E05: document.getElementById('bE05').value
      };
      if (!payload.E01 || !payload.E02 || !payload.E03R || !payload.E03C || !payload.E03G || !payload.E03T || !payload.E03L || !payload.E03O || !payload.E04) {
        showBanner('msgFormB', false, '⚠️ 表單 B 所有欄位（E01–E04 六要素提示詞與實施計劃）均為必填，請補充完整後再提交。');
        return;
      }
      submitCloudForm('FORM_B', payload, btn, 'msgFormB');
    }

    function submitFormA(btn) {
      var tasks = [];
      document.querySelectorAll('.a03-cb:checked').forEach(function(cb) { tasks.push(cb.value); });
      var payload = {
        A01_topic: document.getElementById('aTopic').value.trim(),
        A02_freq: document.getElementById('aFreq').value,
        A03_tasks: tasks,
        A04_prompt: Number(document.getElementById('aS1').value),
        A05_inquiry: Number(document.getElementById('aS2').value),
        A06_lesson: Number(document.getElementById('aS3').value),
        A07_mathCheck: Number(document.getElementById('aS4').value),
        A08_diagnosis: Number(document.getElementById('aS5').value),
        A09_privacy: Number(document.getElementById('aS6').value),
        A10_problem: document.getElementById('aProb').value.trim()
      };
      if (!payload.A01_topic || tasks.length === 0 || !payload.A10_problem) {
        showBanner('msgFormA', false, '⚠️ 請填寫任教年級／課題、勾選至少一項曾處理任務並填寫希望解決的教學問題。');
        return;
      }
      submitCloudForm('FORM_A', payload, btn, 'msgFormA');
    }

    function submitFormC(btn) {
      var payload = {
        M01A: document.getElementById('cM01A').value.trim(),
        M01B: document.getElementById('cM01B').value.trim(),
        M02: document.getElementById('cM02').value
      };
      if (!payload.M01A || !payload.M01B) {
        showBanner('msgFormC', false, '⚠️ 請完整填寫 (1) 第一個錯誤 及 (2) 正確解與代入驗算過程。');
        return;
      }
      submitCloudForm('FORM_C', payload, btn, 'msgFormC');
    }

    function submitFormD(btn) {
      var st = document.getElementById('dStatus').value;
      var payload = { D00_status: st === 'done' ? '已實施' : '尚未實施或延期' };
      if (st === 'done') {
        payload.D01_info = document.getElementById('dInfo').value.trim();
        payload.F01_activity = document.getElementById('dF01').value.trim();
        payload.F02A_files = document.getElementById('dF02A').value.trim();
        payload.F02B_evidence = document.getElementById('dF02B').value.trim();
        payload.F03_reflection = document.getElementById('dF03').value.trim();
        if (!payload.D01_info || !payload.F01_activity || !payload.F02A_files || !payload.F02B_evidence || !payload.F03_reflection) {
          showBanner('msgFormD', false, '⚠️ 已實施分支之 D01–F03 欄位均為必填。');
          return;
        }
      } else {
        payload.F04_reason = document.getElementById('dF04').value.trim();
        if (!payload.F04_reason) {
          showBanner('msgFormD', false, '⚠️ 請填寫 F04 尚未實施的原因及下一次預計安排。');
          return;
        }
      }
      submitCloudForm('FORM_D', payload, btn, 'msgFormD');
    }

    function onEvalTypeChange() {
      var t = document.getElementById('rbEvalType').value;
      document.getElementById('rbEvaluatorWrap').style.display = (t === 'PEER') ? 'block' : 'none';
      document.getElementById('rbKeyWrap').style.display = (t === 'FACILITATOR') ? 'block' : 'none';
      if (t === 'FACILITATOR') {
        var savedKey = localStorage.getItem('aimath_teacher_key') || '';
        if (savedKey) document.getElementById('rbTeacherKey').value = savedKey;
      }
    }

    function calcRubric() {
      var maxes = [25, 20, 20, 15, 10, 10];
      var keys = ['d1_math', 'd2_curr', 'd3_inq', 'd4_ai', 'd5_diff', 'd6_feas'];
      var sum = 0;
      var hasPending = false;
      var scObj = {};
      for (var i = 1; i <= 6; i++) {
        var inp = document.getElementById('sc' + i);
        var pd = document.getElementById('pd' + i).checked;
        inp.disabled = pd;
        if (pd) {
          hasPending = true;
          scObj[keys[i-1]] = '待核';
        } else {
          var v = parseInt(inp.value, 10);
          if (isNaN(v) || v < 0) v = 0;
          if (v > maxes[i-1]) v = maxes[i-1];
          inp.value = v;
          sum += v;
          scObj[keys[i-1]] = v;
        }
      }
      lastRubricState = { scores: scObj, hasPending: hasPending, totalScore: hasPending ? null : sum };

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

    function submitGroupRubric(btn) {
      calcRubric();
      var evalType = document.getElementById('rbEvalType').value;
      var targetGroup = document.getElementById('rbTargetGroup').value;
      var evaluatorGroup = evalType === 'PEER' ? document.getElementById('rbEvaluatorGroup').value : (evalType === 'SELF' ? targetGroup : '導師');
      if (evalType === 'PEER' && evaluatorGroup === targetGroup) {
        showBanner('msgRubric', false, '⚠️ 同儕互評請選擇「指定觀察組」（受評組別不可與評議組別相同；若要評本組請改選「小組自評」）。');
        return;
      }
      var headers = { 'Content-Type': 'application/json' };
      if (evalType === 'FACILITATOR') {
        var tKey = document.getElementById('rbTeacherKey').value.trim();
        if (!tKey) {
          showBanner('msgRubric', false, '⚠️ 提交導師正式評分（B02）請輸入導師通行碼。');
          return;
        }
        headers['X-Teacher-Key'] = tKey;
        localStorage.setItem('aimath_teacher_key', tKey);
      }
      var oldTxt = btn.innerText;
      btn.disabled = true;
      btn.innerText = '⏳ 正在提交評議...';
      aimathApi('/api/groups/submit', {
        method: 'POST',
        headers: headers,
        body: JSON.stringify({
          evalType: evalType,
          targetGroup: targetGroup,
          evaluatorGroup: evaluatorGroup,
          scores: lastRubricState.scores,
          hasPending: lastRubricState.hasPending,
          totalScore: lastRubricState.totalScore,
          mathGate: document.getElementById('rbMathGate').value,
          notes: {
            keep: document.getElementById('rbKeep').value.trim(),
            fix: document.getElementById('rbFix').value.trim(),
            transfer: document.getElementById('rbTransfer').value.trim()
          }
        })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        if (!d.ok) {
          showBanner('msgRubric', false, '❌ 提交失敗：' + (d.error || '請確認通行碼或網路狀態'));
          return;
        }
        showBanner('msgRubric', true, '✅ 已成功提交【' + targetGroup + '】之評議紀錄至導師六組總表（B03）！');
      }).catch(function(err) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        showBanner('msgRubric', false, '❌ 連線失敗：' + err.message);
      });
    }

    function switchFormTab(tabId, btn) {
      document.querySelectorAll('.tab-pane').forEach(function(p) { p.classList.remove('active'); });
      document.querySelectorAll('.tab-btn').forEach(function(b) { b.classList.remove('active'); });
      var pane = document.getElementById(tabId);
      if (pane) pane.classList.add('active');
      if (btn) {
        btn.classList.add('active');
      } else {
        var matchBtn = document.querySelector('.tab-btn[data-tab="' + tabId + '"]');
        if (matchBtn) matchBtn.classList.add('active');
      }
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
      var id = document.getElementById('sharedPid').value || '未選編號';
      var grp = document.getElementById('sharedGid').value || '待分配';
      var txt = [
        '【AI助教：中學數學教師工作坊 V1.0｜表單B：5分鐘個人獨立離堂任務】',
        '學員編號：' + id + '　組別：' + grp + '　獨立完成：' + document.getElementById('bE05').value,
        '',
        'E01 最有價值的可重用AI教學應用方法：' + document.getElementById('bE01').value,
        'E02 一項AI風險及具體核查方式：' + document.getElementById('bE02').value,
        'E03 獨立設計六要素提示詞：',
        '  [角色 Role] ' + document.getElementById('bR').value,
        '  [情境 Context] ' + document.getElementById('bC').value,
        '  [目標 Goal] ' + document.getElementById('bG').value,
        '  [任務 Task] ' + document.getElementById('bT').value,
        '  [限制 Constraints] ' + document.getElementById('bL').value,
        '  [輸出 Output] ' + document.getElementById('bO').value,
        'E04 兩星期內的真實課堂實施計劃：' + document.getElementById('bE04').value
      ].join('\\n');
      downloadTxt('個人離堂任務_' + id + '_' + grp + '.txt', txt);
    }

    function exportFormA() {
      var id = document.getElementById('sharedPid').value || '未選編號';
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
      var id = document.getElementById('sharedPid').value || '未選編號';
      var st = document.getElementById('dStatus').value;
      var txt = [
        '【AI助教：中學數學教師工作坊 V1.0｜表單D：兩星期教學遷移紀錄】',
        '學員編號：' + id,
        '實施狀態：' + (st === 'done' ? '已實施' : '尚未實施或延期'),
        st === 'done' ? ('D01 實施資訊：' + document.getElementById('dInfo').value + '\\nF01 活動與人工調整：' + document.getElementById('dF01').value + '\\nF02A 證據檔名：' + document.getElementById('dF02A').value + '\\nF02B 課堂觀察：' + document.getElementById('dF02B').value + '\\nF03 教學反思：' + document.getElementById('dF03').value) : ('F04 未實施原因與安排：' + document.getElementById('dF04').value)
      ].join('\\n');
      downloadTxt('兩星期教學遷移_' + id + '.txt', txt);
    }

    window.addEventListener('aimath:session', function(ev) {
      var s = ev.detail || {};
      var closed = s.openFormC === false;
      document.getElementById('formCClosedNotice').style.display = closed ? 'block' : 'none';
      document.getElementById('formCOpenBody').style.display = closed ? 'none' : 'block';
    });

    window.addEventListener('DOMContentLoaded', function() {
      calcRubric();
      var savedPid = localStorage.getItem('aimath_pid') || '';
      var savedGid = localStorage.getItem('aimath_gid') || '';
      if (savedPid) document.getElementById('sharedPid').value = savedPid;
      if (savedGid) document.getElementById('sharedGid').value = savedGid;

      var params = new URLSearchParams(window.location.search);
      var tab = params.get('tab');
      if (tab && document.getElementById(tab)) {
        switchFormTab(tab, null);
      }
    });
    """

    html = render_page("assessment.html", "線上表單收件與六維度評估量表", hero, main_html, extra_css=EXTRA_CSS, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "assessment.html").write_text(html, encoding="utf-8")
    print("Generated cloud-enabled assessment.html successfully.")

if __name__ == "__main__":
    main()
