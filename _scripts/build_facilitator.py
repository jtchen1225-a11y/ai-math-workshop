"""
Build facilitator.html: Comprehensive Facilitator Command Center & Live Cloud Dashboard (導師操作主控台與即時統計看板).
Includes:
- Live Cloud Dashboard (GET /api/admin/dashboard) with Teacher Key auth & multi-session selector
- B03 Six-Group Summary Table (Clinic /18, Self A18, Peer A17, Facilitator B02 side-by-side + Mandatory Math Gate E04)
- B05 30-Participant Achievement Table (T01-T30 fixed denominator, M for missing) + B04 Interactive Rubric Grading Modal (POST /api/admin/grade)
- UTF-8 BOM CSV Export for Individual (T01-T30) and Group (G01-G06) records
- Instant Classroom QR Code Projection Modal (Offline SVG QRGen)
- Errata E01-E06, D-7 to D+14 Checklist, Staged Dispatch Timeline, Patrolling Guide, and Restricted Vault
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

EXTRA_CSS = """
.dash-toolbar {
  display: flex;
  flex-wrap: wrap;
  align-items: flex-end;
  gap: 12px;
}

.dash-field {
  display: flex;
  flex-direction: column;
  gap: 4px;
  min-width: 170px;
  flex: 1 1 180px;
}

.dash-field label {
  font-size: 0.84rem;
  font-weight: 800;
  color: var(--brand);
}

.dash-field input, .dash-field select {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.92rem;
  background: #FFFFFF;
}

.dash-kpi-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 14px;
  margin: 16px 0;
}

.kpi-num {
  font-size: 1.65rem;
  font-weight: 900;
  color: var(--brand);
  line-height: 1.2;
  margin: 4px 0 6px;
}

.kpi-sub {
  font-size: 0.85rem;
  color: var(--muted);
  line-height: 1.5;
}

.badge-m {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 800;
  background: var(--bg2);
  color: var(--muted);
}

.badge-ok {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 800;
  background: #E3F6EC;
  color: var(--success);
}

.badge-wait {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 800;
  background: #FFF1E0;
  color: var(--warning);
}

.badge-bad {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-size: 0.78rem;
  font-weight: 800;
  background: #FCE8E6;
  color: var(--danger);
}

.modal-wide {
  max-width: 860px;
}

.grade-sec {
  border-top: 1px solid var(--line);
  padding: 14px 0;
}

.grade-ans-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px 14px;
  background: var(--bg);
  border-radius: 8px;
  padding: 12px;
  margin: 8px 0 12px;
  font-size: 0.9rem;
}

.grade-ans-item strong {
  color: var(--brand);
  display: block;
  font-size: 0.82rem;
}

.grade-checks {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin: 10px 0;
}

.grade-cb-label {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  font-size: 0.88rem;
  padding: 7px 10px;
  background: var(--bg);
  border-radius: 7px;
  cursor: pointer;
}

.grade-cb-label input[type="checkbox"] {
  width: 18px;
  height: 18px;
  margin-top: 2px;
  accent-color: var(--key);
  flex-shrink: 0;
}

.qr-tab-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  margin-bottom: 14px;
}

.qr-tab-btn {
  border: 1px solid var(--line);
  background: var(--bg);
  color: var(--brand);
  border-radius: 7px;
  padding: 6px 11px;
  font-size: 0.84rem;
  font-weight: 700;
  cursor: pointer;
  font-family: inherit;
}

.qr-tab-btn.active {
  background: var(--key);
  color: #FFFFFF;
  border-color: var(--key);
}

@media (max-width: 980px) {
  .dash-kpi-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 640px) {
  .dash-kpi-grid, .grade-ans-grid, .grade-checks {
    grid-template-columns: 1fr !important;
  }
}
"""

def main():
    hero = f"""
      <span class="hero-eyebrow">FACILITATOR COMMAND CENTER · 導師與助教專用主控台</span>
      <h1>導師操作主控台：雲端收件看板、線上評閱與 240 分鐘派發管制</h1>
      <p class="lead">即時整合 Cloudflare D1 雲端收件統計（T01–T30 個人四表單與 G01–G06 六組評議／錯誤診所計分）、B04 線上逐題評閱與 CSV 匯出，並收錄《04 版本驗收報告及勘誤 E01–E06》與分時抽頁派發時間軸。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="deck.html">▶ 開啟 41 頁授課簡報投影台</a>
        <a class="btn btn-accent" href="#live-dashboard">📊 雲端收件與統計看板</a>
        <button type="button" class="btn btn-outline-light" onclick="openFacQrModal()">📱 投影課堂掃碼 QR</button>
        <button type="button" class="btn btn-outline-light" onclick="openSessionModal()">⚙️ 場次與表單設定</button>
        <a class="btn btn-outline-light" href="{res_url('resources/00_admin/01_240分鐘導師操作總指引.pdf')}" target="_blank" rel="noopener">📄 240 分鐘總指引 PDF</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="live-dashboard">
        <div class="section-head">
          <span class="section-kicker">LIVE CLOUD DASHBOARD · 30 人與 6 組即時收件、B04 線上評閱與 CSV 匯出</span>
          <h2>📊 雲端即時收件與培訓成效統計看板（對齊 B03 · B04 · B05 正式規格）</h2>
          <p class="muted">輸入導師通行碼即可載入雲端資料庫。系統自動按 <code>(場次代碼, 學員編號, 表單)</code> 取最新一筆去重並保留舊版紀錄；未提交者一律標示 <code>M</code>（缺交不當 0 分），所有達標率固定以 30 人／6 組為分母。</p>
        </div>

        <div class="card" style="margin-bottom:16px;">
          <div class="dash-toolbar">
            <div class="dash-field">
              <label for="dashKey">🔑 導師通行碼（預設：cdsj5 或 2026）</label>
              <input type="password" id="dashKey" placeholder="輸入導師通行碼解鎖看板">
            </div>
            <div class="dash-field">
              <label for="dashSession">🗂️ 查詢場次代碼</label>
              <select id="dashSession" onchange="loadDashboard(true)">
                <option value="">目前活動場次（自動同步）</option>
              </select>
            </div>
            <div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
              <button type="button" class="btn btn-sm btn-primary" onclick="loadDashboard(false)">🔄 載入／更新統計</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="openSessionModal()">⚙️ 場次設定</button>
              <button type="button" class="btn btn-sm btn-secondary" onclick="openFacQrModal()">📱 課堂 QR</button>
              <label style="font-size:0.85rem;font-weight:700;color:var(--brand);display:inline-flex;align-items:center;gap:5px;cursor:pointer;padding:4px 6px;">
                <input type="checkbox" id="dashAuto" onchange="toggleAutoRefresh()"> 每 15 秒自動更新
              </label>
            </div>
          </div>
          <div id="dashStatus" style="margin-top:10px;font-size:0.88rem;color:var(--muted);">🔒 請輸入導師通行碼並點擊「載入／更新統計」以檢視即時收件與評閱數據。</div>
        </div>

        <div class="dash-kpi-grid">
          <div class="card">
            <span class="role-tag role-participant">個人四表單收件進度（分母 30）</span>
            <div class="kpi-num" id="kpiFormsMain">— / 30</div>
            <div class="kpi-sub" id="kpiFormsSub">前評 A：— ｜ 離堂 B：—<br>短題 C(M01)：— ｜ 遷移 D：—</div>
          </div>
          <div class="card">
            <span class="role-tag role-facilitator">B05 提示詞與離堂綜合達標</span>
            <div class="kpi-num" id="kpiPromptMain">— / 30</div>
            <div class="kpi-sub" id="kpiPromptSub">提示詞 7/7 獨立達標（目標 ≥27/30=90%）<br>個人綜合 ≥8/10 達標：— / 30</div>
          </div>
          <div class="card">
            <span class="role-tag role-restricted">B05 數學短題 M01 與遷移</span>
            <div class="kpi-num" id="kpiMathMain">— / 30</div>
            <div class="kpi-sub" id="kpiMathSub">短題 M01 獨立 2/2 達標（目標 ≥24/30=80%）<br>課後 14 日已實施遷移：— / 30（目標 ≥15）</div>
          </div>
          <div class="card">
            <span class="role-tag role-facilitator">B03 六組評議與強制核查</span>
            <div class="kpi-num" id="kpiGroupMain">— / 6 組</div>
            <div class="kpi-sub" id="kpiGroupSub">導師正式分 ≥70 且數學核查已通過（目標 ≥5/6）<br>診所：— ｜ 自評：— ｜ 互評：— ｜ 導師：—</div>
          </div>
        </div>

        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:12px;" class="no-print">
          <div style="display:flex;flex-wrap:wrap;gap:8px;">
            <button type="button" class="btn btn-sm btn-secondary" onclick="exportParticipantsCsv()">⬇ 匯出 T01–T30 個人收件與評閱總表 (.csv)</button>
            <button type="button" class="btn btn-sm btn-secondary" onclick="exportGroupsCsv()">⬇ 匯出 G01–G06 六組評議與診所總表 B03 (.csv)</button>
          </div>
          <a class="btn btn-sm btn-secondary" href="assessment.html#rubric-calc">前往填寫 B02 導師小組評分 →</a>
        </div>

        <h3 style="margin-top:18px;">一、B03 六組成果評分與錯誤診所總表（自評／互評／導師正式分分列不混算）</h3>
        <div class="tw">
          <table>
            <thead>
              <tr>
                <th style="width:155px;">組別與課題</th>
                <th style="width:105px;">錯誤診所 /18</th>
                <th style="width:125px;">小組自評 (A18)</th>
                <th style="width:140px;">同儕互評 (A17)</th>
                <th style="width:155px;">導師正式分 (B02)</th>
                <th style="width:125px;">數學強制核查</th>
                <th>質性回饋摘要（保留優勢／最需修訂）</th>
              </tr>
            </thead>
            <tbody id="b03Tbody">
              <tr><td colspan="7" class="muted">尚未載入雲端資料（請於上方輸入導師通行碼後點擊載入）。</td></tr>
            </tbody>
          </table>
        </div>

        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-top:22px;margin-bottom:8px;">
          <h3 style="margin:0;">二、B05 三十人達標統計總表（T01–T30）與 B04 線上逐題評閱</h3>
          <div style="display:flex;flex-wrap:wrap;gap:8px;" class="no-print">
            <select id="pFilter" onchange="renderParticipantsTable()" style="padding:6px 10px;border:1px solid var(--line);border-radius:7px;font-family:inherit;font-size:0.86rem;">
              <option value="ALL">顯示全部 30 人（T01–T30）</option>
              <option value="UNGRADED">僅顯示已交待評閱（B 或 C 未評）</option>
              <option value="SUBMITTED">僅顯示已提交任一表單</option>
              <option value="MISSING_B">僅顯示未交離堂任務 B（缺交 M）</option>
            </select>
            <select id="gFilter" onchange="renderParticipantsTable()" style="padding:6px 10px;border:1px solid var(--line);border-radius:7px;font-family:inherit;font-size:0.86rem;">
              <option value="ALL">全部組別</option>
              <option value="G01">G01 方程</option>
              <option value="G02">G02 一次函數</option>
              <option value="G03">G03 二次函數</option>
              <option value="G04">G04 全等</option>
              <option value="G05">G05 概率</option>
              <option value="G06">G06 數列</option>
            </select>
          </div>
        </div>
        <div class="tw">
          <table>
            <thead>
              <tr>
                <th style="width:66px;">編號</th>
                <th style="width:74px;">組別</th>
                <th>前評 A</th>
                <th>離堂 B</th>
                <th>獨立</th>
                <th>前7項 /7</th>
                <th>風險 /1</th>
                <th>離堂 /10</th>
                <th>短題 M01 /2</th>
                <th>課後遷移 D</th>
                <th>達標判定</th>
                <th style="width:118px;">操作</th>
              </tr>
            </thead>
            <tbody id="b05Tbody">
              <tr><td colspan="12" class="muted">尚未載入雲端資料（請於上方輸入導師通行碼後點擊載入）。</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="block" id="errata-priority">
        <div class="section-head">
          <span class="section-kicker">STEP 0 · 先讀勘誤與執行優先口徑</span>
          <h2>跨文件統一執行規則（E01–E06）</h2>
          <p class="muted">原件採不覆寫策略；正式授課、評分與派發一律以《04 版本驗收報告及勘誤》第 2 頁下列六項口徑為最高準則：</p>
        </div>
        <div class="grid-2">
          <div class="card">
            <span class="role-tag role-restricted">E01 · P05 支援題統一 3 分規準</span>
            <h3>補救與再評量題必須明示「代入驗算」</h3>
            <p class="muted">手冊附錄 p.16 舊 2 分僅作簡化例；工作坊正式 P05 支援題統一採《08 導師版》<strong>3 分規準：等價變形 1 分、求解 1 分、代入驗算 1 分</strong>，題幹須明示驗算。</p>
          </div>
          <div class="card">
            <span class="role-tag role-restricted">E02 · 正式 06 工作紙 C1 五分規準</span>
            <h3>G02 C1 基本費改 30 元採五點給分</h3>
            <p class="muted">正式 06 工作紙 C1（5分）：新函數式 1 分、x=6 得 1 分、費用 90 元及交點 (6,90) 1 分、0–8 小時完整三段決策 1 分、A 直線向上平移 10 元使交點右移 2 小時解釋 1 分（12B p.5 分段 2 分為簡化離線題）。</p>
          </div>
          <div class="card">
            <span class="role-tag role-facilitator">E03 · 18 分鐘探究與 40 分鐘教案銜接</span>
            <h3>切勿把 18 分鐘重複加在 40 分鐘之外</h3>
            <p class="muted">40 分鐘微型教案為 <code>5＋5＋15＋8＋5＋2＝40</code> 分鐘；《05 探究模板》的 18 分鐘探究 ＝ 課堂第 10–25 分鐘（探究 15 分鐘）＋ 第 25–28 分鐘（交流說理首 3 分鐘續做 Q5），第 28–33 分鐘全班交流。</p>
          </div>
          <div class="card">
            <span class="role-tag role-restricted">E04 · 數學強制核查一票否決門檻</span>
            <h3>待核不出正式總分；未核不放行</h3>
            <p class="muted">匯報現場抽查與同儕評分不代表全量數學放行；任一維度有「待核」項時不出具正式總分。數學未通過或待核的資源<strong>一律不得直接投入學生課堂</strong>。</p>
          </div>
          <div class="card">
            <span class="role-tag role-restricted">E05 · 解密頁與獨立短題抽頁管制</span>
            <h3>02:29 前嚴禁派發 A02；M01 須未曝光</h3>
            <p class="muted">切勿將整個 ZIP 或完整手冊提前發給學員！報到只發 <strong>A01（14頁）</strong>，<strong>02:29 解密後</strong>才發 <strong>A02（第 11、16 頁）</strong>。獨立數學短題 M01 收卷前勿公開；若已曝光須換等價新題。</p>
          </div>
          <div class="card">
            <span class="role-tag role-facilitator">E06 · 區分同情境變式題數值</span>
            <h3>各依題幹獨立核對</h3>
            <p class="muted">同一核心情境在不同材料可有不同延伸數值（例如 G03 Level A 在材料 04 取 x=4 面積 24，在材料 12 取 x=2 面積 16）；共同 S01–S05 與 G02-S01–S05 為不同試卷，各依題幹給分。</p>
          </div>
        </div>
      </section>

      <section class="block" id="prep-checklist">
        <div class="section-head">
          <span class="section-kicker">BEFORE TRAINING · 培訓前七天準備與現場放行</span>
          <h2>D−7 至 D+14 準備與演練簽核清單（點擊自動記憶進度）</h2>
          <p class="muted">責任分工：主辦聯絡人＝場地、通知、時數確認；導師＝教材、演練與授課；助教（建議 1 人，未設時由六組組長分擔）＝登入測試、計時、分時派發、收件。</p>
        </div>
        <div class="checklist" id="d7Checklist">
          <label class="check-item"><input type="checkbox" data-key="d7">
            <div class="check-body"><strong>D−7｜確認場次與時數口徑（主辦／導師）</strong><span>書面確認日期、30人編組、4小時含15分鐘休息（實際教學225分鐘；若主辦要求240分鐘淨教學須另行核准增時，不可把休息報作教學）。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d6">
            <div class="check-body"><strong>D−6｜核對 19 份原件與離線備份（導師）</strong><span>核對 19 份原件與封版勘誤；本機與隨身碟 USB 各備妥一套離線副本。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d5">
            <div class="check-body"><strong>D−5｜發送學員通知與場地平台實測（主辦／助教）</strong><span>通知學員自備筆電、充電器、免費 AI 帳號及一份無學生個資的真實數學教材摘要；實測場地網絡可登入至少一個免費 AI 平台。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d4">
            <div class="check-body"><strong>D−4｜編定 T01–T30 與 G01–G06 名單（助教）</strong><span>完成 30 人與 6 組編組；測試投影機、每桌延長線插座、Wi-Fi 及本地 Office。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d3">
            <div class="check-body"><strong>D−3｜確認評估表單與場次設定（導師／助教）</strong><span>於上方「⚙️ 場次設定」設定本次場次代碼與主辦名稱（亦可備妥紙本 A20–A23 作離線雙重保障）。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d2">
            <div class="check-body"><strong>D−2｜按印刷總表分組裝袋與隔離受限件（助教）</strong><span>常規 507 張＋紙本備援 42 張＋應急 79 張（共 628 張）；每組袋按時段分裝，A02 解密頁、B 類導師評估答案及 D01 嚴格隔離保存。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d1">
            <div class="check-body"><strong>D−1｜計時器完整走查 41 頁簡報（導師）</strong><span>實測 P01–P06 時間銜接、錯誤診所 12 分鐘競賽、六組各 3 分鐘匯報及關網 2 分鐘切換紙本應急流程。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d0">
            <div class="check-body"><strong>D 日報到前｜場地就緒、收齊前評與計時歸零（全體）</strong><span>確認 6 組桌位、電源、直尺紙筆；報到前掃碼完成表單 A（或 A20 紙本，約 3 分鐘，不佔 240 分鐘）；派發 A01 開場手冊；簡報台總時鐘設為 00:00。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d14">
            <div class="check-body"><strong>D+14 課後追蹤｜收集兩星期真實課堂遷移與復網補驗（導師）</strong><span>於本看板檢視並匯出表單 D 真實課堂實施紀錄（目標 15/30 人）；若當日為全離線模式，另收學員復網後真實平台生成與修訂存證。</span></div>
          </label>
        </div>
      </section>

      <section class="block" id="dispatch-schedule">
        <div class="section-head">
          <span class="section-kicker">STAGED DISPATCH · 分時派發與抽頁管制時間軸</span>
          <h2>240 分鐘分時派發總表（嚴禁整包一次發給學員）</h2>
          <p class="muted">點擊右側連結可直接開啟或下載對應預先抽頁 PDF / 可編輯模板：</p>
        </div>
        <div class="tw">
          <table>
            <thead>
              <tr><th>派發時點</th><th>編號與材料名稱</th><th>對象／建議份數</th><th>操作要點與直接下載</th></tr>
            </thead>
            <tbody>
              <tr>
                <td><strong>報到前</strong></td>
                <td><strong>A20</strong> 個人前評（線上表單 A）</td>
                <td>每人 1 份（30人）</td>
                <td>約 3 分鐘完成基線自評並收齊 · <a href="assessment.html?tab=tabA#personal-forms">線上表單 A</a> · <a href="{res_url('resources/03_print/A_regular/A20_個人前評.pdf')}" target="_blank" rel="noopener">A20 PDF</a></td>
              </tr>
              <tr>
                <td><strong>報到時</strong></td>
                <td><strong>A01</strong> 學員手冊_開場</td>
                <td>每人 1 份（30份雙面）</td>
                <td>已抽除第 11、16 解密頁 · <a href="{res_url('resources/03_print/A_regular/A01_學員手冊_開場.pdf')}" target="_blank" rel="noopener">開啟 A01 PDF</a> ｜ <a href="{res_url('resources/02_participant/03_AI數學教學提示詞工具包_V1.0.docx')}" download>下載 03 提示詞工具包 DOCX</a></td>
              </tr>
              <tr>
                <td><strong>00:50</strong></td>
                <td><strong>A03</strong> 六組共用指引 ＋ <strong>A04–A09</strong> 各組專屬教材</td>
                <td>A03 每組1份；G01–G06 每人1份</td>
                <td>確認組別課題與 5 角色分工 · <a href="{res_url('resources/03_print/A_regular/A03_六組共用指引.pdf')}" target="_blank" rel="noopener">A03</a> · <a href="{res_url('resources/03_print/A_regular/A04_G01_專屬教材.pdf')}" target="_blank" rel="noopener">G01</a> · <a href="{res_url('resources/03_print/A_regular/A05_G02_專屬教材.pdf')}" target="_blank" rel="noopener">G02</a> · <a href="{res_url('resources/03_print/A_regular/A06_G03_專屬教材.pdf')}" target="_blank" rel="noopener">G03</a> · <a href="{res_url('resources/03_print/A_regular/A07_G04_專屬教材.pdf')}" target="_blank" rel="noopener">G04</a> · <a href="{res_url('resources/03_print/A_regular/A08_G05_專屬教材.pdf')}" target="_blank" rel="noopener">G05</a> · <a href="{res_url('resources/03_print/A_regular/A09_G06_專屬教材.pdf')}" target="_blank" rel="noopener">G06</a></td>
              </tr>
              <tr>
                <td><strong>00:53</strong></td>
                <td><strong>05</strong> 數學探究活動設計模板（備援 <strong>E01</strong>）</td>
                <td>每組數碼檔（或紙本6份）</td>
                <td>實作 02 使用 · <a href="{res_url('resources/02_participant/05_數學探究活動設計模板_V1.0.docx')}" download>下載 05 DOCX</a> · <a href="{res_url('resources/03_print/E_paper_backup/E01_探究空白模板.pdf')}" target="_blank" rel="noopener">備援 E01 PDF</a></td>
              </tr>
              <tr>
                <td><strong>01:30</strong></td>
                <td><strong>06</strong> 微型教案及分層工作紙模板（備援 <strong>E02</strong>）</td>
                <td>每組數碼檔（或紙本6份）</td>
                <td>實作 03 使用 · <a href="{res_url('resources/02_participant/06_微型教案及分層工作紙模板_V1.0.docx')}" download>下載 06 DOCX</a> · <a href="{res_url('resources/03_print/E_paper_backup/E02_微型教案工作紙空白.pdf')}" target="_blank" rel="noopener">備援 E02 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:17</strong></td>
                <td><strong>A10</strong> 遊戲規則及計分 ＋ <strong>A11</strong> 共同挑戰及空白卡</td>
                <td>每組各 1 套（單面）</td>
                <td>錯誤診所競賽開始（<strong>暫勿派 A02！</strong>） · <a href="cases.html#clinic">線上計分台</a> · <a href="{res_url('resources/03_print/A_regular/A10_遊戲規則及計分.pdf')}" target="_blank" rel="noopener">A10 PDF</a> · <a href="{res_url('resources/03_print/A_regular/A11_共同挑戰及空白卡.pdf')}" target="_blank" rel="noopener">A11 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:29 後</strong></td>
                <td><strong>A02</strong> 手冊解密及附錄（原手冊 p.11, 16）</td>
                <td>每人 1 份（30份雙面）</td>
                <td>三題討論完畢解密後才派發 · <a href="{res_url('resources/03_print/A_regular/A02_手冊解密及附錄.pdf')}" target="_blank" rel="noopener">開啟 A02 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:33 / 另測</strong></td>
                <td><strong>A22</strong> 個人數學短題_裁剪（線上表單 C · M01）</td>
                <td>8 張裁成 32 卡（每人1小張）</td>
                <td>1–2 分鐘獨立作答即收卷，勿先公開答案 · <a href="assessment.html?tab=tabC#personal-forms">線上表單 C</a> · <a href="{res_url('resources/03_print/A_regular/A22_個人數學短題_裁剪.pdf')}" target="_blank" rel="noopener">A22 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:35</strong></td>
                <td><strong>A12</strong> 六組延伸卡</td>
                <td>1 套單面裁開分給六組</td>
                <td>實作 04 參考備用 · <a href="{res_url('resources/03_print/A_regular/A12_六組延伸卡.pdf')}" target="_blank" rel="noopener">開啟 A12 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:52</strong></td>
                <td><strong>A13</strong> 共同 S01 至 S05 作答</td>
                <td>每組 1 份（6張單面）</td>
                <td>模組 05 共同案例分析 · <a href="{res_url('resources/03_print/A_regular/A13_共同S01至S05作答.pdf')}" target="_blank" rel="noopener">開啟 A13 PDF</a></td>
              </tr>
              <tr>
                <td><strong>03:06</strong></td>
                <td><strong>A14</strong> 六組專屬作答 ＋ <strong>A15</strong> 學習診斷空白表</td>
                <td>A14 逐組派對應頁；A15 每組1份</td>
                <td>實作 05 建立三列診斷 · <a href="{res_url('resources/03_print/A_regular/A14_六組專屬作答_逐組派發.pdf')}" target="_blank" rel="noopener">A14 PDF</a> · <a href="{res_url('resources/03_print/A_regular/A15_學習診斷空白表.pdf')}" target="_blank" rel="noopener">A15 PDF</a> · <a href="{res_url('resources/02_participant/08_模擬學生作答資料_學員版_V1.0.docx')}" download>08 學員版 DOCX</a></td>
              </tr>
              <tr>
                <td><strong>03:20</strong></td>
                <td><strong>A19</strong> 數學核查表 ＋ <strong>09</strong> 匯報與整合模板（備援 <strong>E03</strong>）</td>
                <td>每組各 1 份</td>
                <td>實作 06 六部分整合與強制數學核查 · <a href="{res_url('resources/03_print/A_regular/A19_數學核查.pdf')}" target="_blank" rel="noopener">A19 PDF</a> · <a href="{res_url('resources/02_participant/09_小組成果展示模板_三分鐘匯報_V1.0.pptx')}" download>09 匯報 PPTX</a> · <a href="{res_url('resources/02_participant/09_小組成果展示模板_資源包整合及匯報指引_V1.0.docx')}" download>09 指引 DOCX</a></td>
              </tr>
              <tr>
                <td><strong>03:30</strong></td>
                <td><strong>A16</strong> 六維評估規準 ＋ <strong>A17</strong> 同儕互評表</td>
                <td>每組各 1 份（導師持 B02）</td>
                <td>六組三分鐘匯報與循環觀察 · <a href="assessment.html#rubric-calc">線上六維度評議</a> · <a href="{res_url('resources/03_print/A_regular/A16_六維評估規準.pdf')}" target="_blank" rel="noopener">A16 PDF</a> · <a href="{res_url('resources/03_print/A_regular/A17_同儕互評.pdf')}" target="_blank" rel="noopener">A17 PDF</a></td>
              </tr>
              <tr>
                <td><strong>03:48</strong></td>
                <td><strong>A18</strong> 小組自評表</td>
                <td>每組 1 份（導師彙整 B03）</td>
                <td>2 分鐘自評＋2 分鐘互評 · <a href="assessment.html#rubric-calc">線上提交自評/互評</a> · <a href="{res_url('resources/03_print/A_regular/A18_小組自評.pdf')}" target="_blank" rel="noopener">A18 PDF</a></td>
              </tr>
              <tr>
                <td><strong>03:55</strong></td>
                <td><strong>A21</strong> 個人離堂任務表（線上表單 B）</td>
                <td>每人 1 份（30人）</td>
                <td>5 分鐘獨立完成並當場收齊 30 份 · <a href="assessment.html?tab=tabB#personal-forms">線上表單 B</a> · <a href="{res_url('resources/03_print/A_regular/A21_個人離堂.pdf')}" target="_blank" rel="noopener">A21 PDF</a></td>
              </tr>
              <tr>
                <td><strong>離堂／課後</strong></td>
                <td><strong>A23</strong> 兩星期教學遷移紀錄表（線上表單 D）</td>
                <td>每人 1 份（30人）</td>
                <td>培訓後 14 日內提交真實課堂案例 · <a href="assessment.html?tab=tabD#personal-forms">線上表單 D</a> · <a href="{res_url('resources/03_print/A_regular/A23_兩星期遷移.pdf')}" target="_blank" rel="noopener">A23 PDF</a></td>
              </tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="block" id="patrolling-guide">
        <div class="section-head">
          <span class="section-kicker">FACILITATION &amp; COACHING · 實作巡組提問與查核點</span>
          <h2>六大模組導師巡組指南（材料 04 導師版 p.1）</h2>
        </div>
        <div class="tw">
          <table>
            <thead>
              <tr><th>模組與實作時段</th><th>導師巡組關鍵提問</th><th>必查交付證據與常見介入點</th></tr>
            </thead>
            <tbody>
              <tr><td><strong>P01</strong>｜00:19–00:25（個人6分）</td><td>「學生的真正可觀察學習目標是甚麼？」</td><td>每人保留原提示詞、第二輪修訂提示詞及至少一項修改理由；糾正籠統寫「理解／掌握」。</td></tr>
              <tr><td><strong>P02</strong>｜00:53–01:08（小組15分）</td><td>「這題需要學生推理猜想，還是只是照步驟算？」</td><td>五層問題鏈、兩位組員模擬試做計時卡點與修訂稿；優先修正定義域遺漏（如 0&lt;x&lt;10、0≤x≤8）與條件矛盾。</td></tr>
              <tr><td><strong>P03</strong>｜01:30–01:45（小組15分）</td><td>「A、B、C 三層題的認知要求有何差別？」</td><td>40分鐘教案（總和必為40）、A/B/C 各至少1題且學生版與答案分開；糾正「三層都是代入只改數字」或 B 題未遮蓋 A 題公式。</td></tr>
              <tr><td><strong>P04</strong>｜02:35–02:45（小組10分）</td><td>「第一個錯誤在哪一步？你如何驗證錯因假設？」</td><td>本組一道題的三種不同模擬錯誤、待驗證錯因假設、不透露答案的引導提問及正解驗算。</td></tr>
              <tr><td><strong>P05</strong>｜03:06–03:18（小組12分）</td><td>「補救題與再評量題是否對準同一困難且撤去支架？」</td><td>三列診斷表；確認再評量不是「原題重做」，且新題附有獨立驗算與 3 分規準（化簡1、求解1、驗算1）。</td></tr>
              <tr><td><strong>P06</strong>｜03:20–03:30（小組10分）</td><td>「教師實際修改了哪裏？有沒有未核實項目？」</td><td>六部分索引、A19 數學強制核查狀態（通過／待核／未通過）；提醒切勿讓 AI 重新生成覆寫已核實的條件與答案。</td></tr>
            </tbody>
          </table>
        </div>
      </section>

      <section class="block" id="restricted-vault">
        <div class="section-head">
          <span class="section-kicker">RESTRICTED FACILITATOR VAULT · 導師受限參考答案與評閱冊</span>
          <h2>導師專用答案、評估全冊與獨立短題核查（學員實作前勿公開）</h2>
        </div>

        <details class="gate restricted">
          <summary>🔒 展開導師受限檔案庫（B01–B08、D01、04/07/08/10/11/12B 導師原件）</summary>
          <div class="gate-body">
            <div class="warn"><strong>派發管制提醒：</strong>以下檔案含完整參考答案、遊戲解密、評閱規準與統計表，僅供導師與授權評閱人使用，切勿在對應實作與收卷前投影或傳送給學員。</div>
            <div class="grid-2">
              <div>
                <h3>導師專用原件（01 / 04 / 05）</h3>
                <ul class="clean-list">
                  <li><a href="{res_url('resources/01_facilitator/04_六組數學教材案例_導師參考答案及核查指引_V1.0.pdf')}" target="_blank" rel="noopener">04 六組數學教材案例_導師參考答案及核查指引 PDF（8頁）</a></li>
                  <li><a href="{res_url('resources/01_facilitator/07_AI錯誤診所遊戲卡_導師解密版_V1.0.pdf')}" target="_blank" rel="noopener">07 AI錯誤診所遊戲卡_導師解密版 PDF（6頁）</a></li>
                  <li><a href="{res_url('resources/01_facilitator/08_模擬學生作答資料_導師參考答案_V1.0.docx')}" download>08 模擬學生作答資料_導師參考答案 DOCX（35份作答＋70道支援題）</a></li>
                  <li><a href="{res_url('resources/04_assessment/10_教學成果評估量表_V1.0.pdf')}" target="_blank" rel="noopener">10 教學成果評估量表全冊 PDF（11頁）</a></li>
                  <li><a href="{res_url('resources/04_assessment/11_個人學習反思表_V1.0.pdf')}" target="_blank" rel="noopener">11 個人學習反思表完整冊 PDF（含 p.5–8 導師評閱統計）</a> · <a href="{res_url('resources/04_assessment/11_個人學習反思表_V1.0.docx')}" download>DOCX</a></li>
                  <li><a href="{res_url('resources/04_assessment/11_電子表單題目配置_V1.0.docx')}" download>11 電子表單題目配置規格 DOCX（表單 A/B/C/D）</a></li>
                  <li><a href="{res_url('resources/05_emergency/facilitator/12_離線AI生成案例_導師應急指引_V1.0.pdf')}" target="_blank" rel="noopener">12B 離線AI生成案例_導師應急指引與解密全冊 PDF（13頁）</a></li>
                </ul>
              </div>
              <div>
                <h3>預抽頁導師印刷包（03/B ＆ 03/D）</h3>
                <ul class="clean-list">
                  <li><a href="{res_url('resources/03_print/B_restricted/B01_導師評估全冊.pdf')}" target="_blank" rel="noopener">B01 導師評估全冊 PDF</a></li>
                  <li><a href="{res_url('resources/03_print/B_restricted/B02_導師小組評分.pdf')}" target="_blank" rel="noopener">B02 導師小組評分表（印 6 份匯報時用）</a></li>
                  <li><a href="{res_url('resources/03_print/B_restricted/B03_六組總表.pdf')}" target="_blank" rel="noopener">B03 六組成果評分總表（自評／互評／正式分分列）</a></li>
                  <li><a href="{res_url('resources/03_print/B_restricted/B04_個人評閱.pdf')}" target="_blank" rel="noopener">B04 個人離堂評閱表（印 30 份收卷後用）</a></li>
                  <li><a href="{res_url('resources/03_print/B_restricted/B05_三十人統計及成效.pdf')}" target="_blank" rel="noopener">B05 三十人達標統計及培訓成效表（T01–T30）</a></li>
                  <li><a href="{res_url('resources/03_print/B_restricted/B06_六組案例答案.pdf')}" target="_blank" rel="noopener">B06 六組案例答案 PDF</a> · <a href="{res_url('resources/03_print/B_restricted/B07_遊戲解密.pdf')}" target="_blank" rel="noopener">B07 遊戲解密 PDF</a> · <a href="{res_url('resources/03_print/B_restricted/B08_模擬作答參考答案.pdf')}" target="_blank" rel="noopener">B08 模擬作答答案 PDF</a></li>
                  <li><a href="{res_url('resources/03_print/D_emergency_facilitator/D01_離線導師應急全冊.pdf')}" target="_blank" rel="noopener">D01 離線導師應急全冊 PDF</a></li>
                </ul>
              </div>
            </div>
          </div>
        </details>

        <details class="gate restricted">
          <summary>🔒 展開個人數學錯誤辨識短題（M01）評閱規準與未曝光等價備用題（收卷前勿投影！）</summary>
          <div class="gate-body">
            <p><strong>施測規範（材料 10 p.10 ＆ 材料 11 p.3、p.5）：</strong>每位學員獨立作答 1–2 分鐘（可於 02:33 解密後收卷或另行施測，不擠佔最後 5 分鐘離堂任務）。收卷前嚴禁展示答案，不啟用表單自動判分；共 2 分，2/2 方為達標（目標 80%＝24/30 人），與離堂 10 分分開計算。</p>
            <div class="out">
              <strong>正式短題 M01（A22 裁剪卡）：</strong>某模擬作答 <code>3(x + 2) = 21 → 3x + 2 = 21</code>。<br>
              • <strong>(1) 指出第一個錯誤（1分）：</strong>括號展開時漏將常數項 2 乘以 3（未完整運用分配律）。<br>
              • <strong>(2) 正確解及代入原式驗算（1分）：</strong><code>3x + 6 = 21 → 3x = 15 → x = 5</code>；代回原式左邊 <code>3(5 + 2) = 3 × 7 = 21</code> 等於右邊（或先兩邊同除以 3 得 <code>x + 2 = 7 → x = 5</code> 並代回驗算）。
            </div>
            <div class="check">
              <strong>【勘誤 E05 備用等價新題】（若 M01 已提前曝光，請改用下列任一已驗算同構題）：</strong><br>
              • <strong>備用題 M01-Alt1：</strong>某模擬作答 <code>4(x + 2) = 28 → 4x + 2 = 28</code> → 定位漏乘常數項 2（1分）；正解 <code>4x + 8 = 28 → x = 5</code>，代回 <code>4(5 + 2) = 28</code>（1分）。<br>
              • <strong>備用題 M01-Alt2：</strong>某模擬作答 <code>3(x + 4) = 27 → 3x + 4 = 27</code> → 定位漏乘常數項 4（1分）；正解 <code>3x + 12 = 27 → x = 5</code>，代回 <code>3(5 + 4) = 27</code>（1分）。
            </div>
          </div>
        </details>
      </section>

      <!-- B04 Individual Inspection & Rubric Grading Modal -->
      <div class="modal-backdrop" id="gradeModal" role="dialog" aria-modal="true" aria-labelledby="gradeModalTitle">
        <div class="modal-card modal-wide">
          <div class="modal-head">
            <div>
              <h3 id="gradeModalTitle" style="margin:0;">📝 B04 學員作答查閱與逐項評閱</h3>
              <span class="muted" id="gradeModalSub" style="font-size:0.85rem;"></span>
            </div>
            <div style="display:flex;align-items:center;gap:6px;">
              <button type="button" class="modal-close" onclick="stepGradeParticipant(-1)">◀ 上一位</button>
              <button type="button" class="modal-close" onclick="stepGradeParticipant(1)">下一位 ▶</button>
              <button type="button" class="modal-close" onclick="closeGradeModal()">✕ 關閉</button>
            </div>
          </div>
          <div id="gradeModalBody"></div>
        </div>
      </div>

      <!-- Classroom QR Dispatch Modal -->
      <div class="modal-backdrop" id="facQrModal" role="dialog" aria-modal="true" aria-labelledby="facQrTitle">
        <div class="modal-card" style="max-width:620px;text-align:center;">
          <div class="modal-head">
            <h3 id="facQrTitle" style="margin:0;">📱 課堂分時掃碼派發（純離線向量 SVG QR）</h3>
            <button type="button" class="modal-close" onclick="closeFacQrModal()">✕ 關閉</button>
          </div>
          <div class="qr-tab-list" id="facQrTabs"></div>
          <div id="facQrStageTitle" style="font-size:1.15rem;font-weight:800;color:var(--brand);margin-bottom:4px;"></div>
          <div id="facQrStageDesc" class="muted" style="font-size:0.88rem;margin-bottom:10px;"></div>
          <div id="facQrSvgBox" style="display:inline-block;padding:12px;background:#FFFFFF;border:2px solid var(--brand);border-radius:12px;"></div>
          <div style="margin-top:10px;font-size:0.86rem;word-break:break-all;">
            <a id="facQrLink" href="#" target="_blank" rel="noopener"></a>
          </div>
        </div>
      </div>
    """

    extra_js = """
    var GROUP_TOPICS = {
      'G01': 'G01 一元一次方程',
      'G02': 'G02 一次函數',
      'G03': 'G03 二次函數',
      'G04': 'G04 三角形全等',
      'G05': 'G05 統計與概率',
      'G06': 'G06 數列與規律'
    };

    var QR_TARGETS = [
      { label: '報到前評 A', title: '報到前 3 分鐘｜表單 A 培訓前能力自評', desc: '請選擇您的學員編號 T01–T30 填寫基線自評（不計分）', path: '/assessment.html?tab=tabA#personal-forms' },
      { label: '工作坊首頁', title: '線上工作坊總覽首頁', desc: '查閱今日 240 分鐘模組進度與數位教材入口', path: '/index.html' },
      { label: '提示詞包 P01–P06', title: '材料 03｜六要素提示詞工具包', desc: '一鍵複製 P01–P06 結構化提示詞模板進行實作', path: '/prompts.html' },
      { label: '六組案例與診所', title: '材料 04・07・08｜六組教材案例與錯誤診所', desc: '查閱 G01–G06 專屬教材、提交錯誤診所計分與複製模擬作答', path: '/cases.html' },
      { label: '短題 M01 (表單C)', title: '材料 11｜表單 C 個人數學錯誤辨識短題 (M01)', desc: '1–2 分鐘個人獨立作答，完成後即提交（不公開答案）', path: '/assessment.html?tab=tabC#personal-forms' },
      { label: '六維度評議', title: '材料 10｜小組三分鐘匯報六維度評議（A17/A18/B02）', desc: '提交小組自評與指定觀察組同儕互評至導師總表', path: '/assessment.html#rubric-calc' },
      { label: '03:55 離堂任務 B', title: '03:55–04:00｜表單 B 五分鐘個人獨立離堂任務', desc: '全體 30 位教師獨立完成六要素提示詞與兩星期實施計劃', path: '/assessment.html?tab=tabB#personal-forms' },
      { label: '課後 14 日遷移 D', title: 'D+14 課後追蹤｜表單 D 兩星期真實課堂遷移紀錄', desc: '培訓後 14 日內回傳一次真實課堂試用反思', path: '/assessment.html?tab=tabD#personal-forms' }
    ];

    var dashData = null;
    var dashTimer = null;
    var currentModalPid = 'T01';

    function escHtml(s) {
      return String(s == null ? '' : s)
        .replace(/&/g, '&amp;')
        .replace(/</g, '&lt;')
        .replace(/>/g, '&gt;')
        .replace(/"/g, '&quot;');
    }

    function parseIndepLetter(raw) {
      var s = String(raw || '').trim().toUpperCase();
      if (s.indexOf('Y') === 0) return 'Y';
      if (s.indexOf('N') === 0) return 'N';
      if (s.indexOf('P') === 0) return 'P';
      return 'Y';
    }

    function scoreLevel(sc, pending) {
      if (pending || sc == null) return '待核';
      if (sc >= 90) return '優秀';
      if (sc >= 80) return '良好';
      if (sc >= 70) return '達標';
      if (sc >= 60) return '基本達標';
      return '待改善';
    }

    function evalFormBStats(subB) {
      if (!subB) return null;
      var g = subB.grading || {};
      var graded = Boolean(subB.gradedAt) || typeof g.total10 === 'number';
      if (!graded) return { graded: false };
      var indep = g.indep || parseIndepLetter((subB.payload || {}).E05);
      var first7 = Number(g.r||0) + Number(g.c||0) + Number(g.g||0) + Number(g.t||0) + Number(g.l||0) + Number(g.o||0) + Number(g.goalFit||0);
      var risk = Number(g.risk||0);
      var method = Number(g.method||0);
      var plan = Number(g.plan||0);
      var total10 = first7 + risk + method + plan;
      var promptPass = (indep === 'Y' && first7 === 7);
      var overallPass = (indep === 'Y' && first7 === 7 && risk === 1 && total10 >= 8);
      return {
        graded: true,
        indep: indep,
        first7: first7,
        risk: risk,
        method: method,
        plan: plan,
        total10: total10,
        promptPass: promptPass,
        overallPass: overallPass,
        raw: g
      };
    }

    function evalFormCStats(subC) {
      if (!subC) return null;
      var g = subC.grading || {};
      var graded = Boolean(subC.gradedAt) || typeof g.total2 === 'number';
      if (!graded) return { graded: false };
      var indep = g.indep || parseIndepLetter((subC.payload || {}).M02);
      var m01a = Number(g.m01a||0);
      var m01b = Number(g.m01b||0);
      var total2 = m01a + m01b;
      var mathPass = (indep === 'Y' && total2 === 2);
      return {
        graded: true,
        indep: indep,
        m01a: m01a,
        m01b: m01b,
        total2: total2,
        mathPass: mathPass,
        raw: g
      };
    }

    function getParticipantMap() {
      var map = {};
      for (var i = 1; i <= 30; i++) {
        var pid = 'T' + (i < 10 ? '0' + i : i);
        map[pid] = { pid: pid, group: '—', FORM_A: null, FORM_B: null, FORM_C: null, FORM_D: null };
      }
      if (!dashData || !dashData.participantSubmissions) return map;
      dashData.participantSubmissions.forEach(function(sub) {
        if (!map[sub.participantId]) return;
        map[sub.participantId][sub.formType] = sub;
      });
      Object.keys(map).forEach(function(pid) {
        var r = map[pid];
        var g = (r.FORM_B && r.FORM_B.groupCode) || (r.FORM_C && r.FORM_C.groupCode) || (r.FORM_A && r.FORM_A.groupCode) || (r.FORM_D && r.FORM_D.groupCode) || '—';
        r.group = g;
      });
      return map;
    }

    function getGroupMap() {
      var gmap = {};
      ['G01', 'G02', 'G03', 'G04', 'G05', 'G06'].forEach(function(gid) {
        gmap[gid] = { gid: gid, CLINIC: null, SELF: null, PEER: [], FACILITATOR: null };
      });
      if (!dashData || !dashData.groupEvaluations) return gmap;
      dashData.groupEvaluations.forEach(function(ev) {
        if (!gmap[ev.targetGroup]) return;
        if (ev.evalType === 'PEER') {
          gmap[ev.targetGroup].PEER.push(ev);
        } else {
          gmap[ev.targetGroup][ev.evalType] = ev;
        }
      });
      return gmap;
    }

    function loadDashboard(useSelectedSession) {
      var key = document.getElementById('dashKey').value.trim();
      var st = document.getElementById('dashStatus');
      if (!key) {
        st.innerHTML = '<span style="color:var(--danger);font-weight:700;">⚠️ 請先輸入導師通行碼（如 cdsj5 或 2026）。</span>';
        return;
      }
      var sel = document.getElementById('dashSession').value;
      var q = (useSelectedSession && sel) ? ('?session=' + encodeURIComponent(sel)) : (sel ? ('?session=' + encodeURIComponent(sel)) : '');
      st.innerHTML = '⏳ 正在向雲端 D1 資料庫讀取最新收件與評閱紀錄...';
      aimathApi('/api/admin/dashboard' + q, {
        method: 'GET',
        headers: { 'X-Teacher-Key': key }
      }).then(function(r) { return r.json(); }).then(function(d) {
        if (!d.ok) {
          st.innerHTML = '<span style="color:var(--danger);font-weight:700;">❌ ' + escHtml(d.error || '讀取失敗') + '</span>';
          return;
        }
        localStorage.setItem('aimath_teacher_key', key);
        dashData = d;
        populateSessionDropdown(d.sessions || [], d.queriedSession);
        renderDashboardAll();
        st.innerHTML = '<span style="color:var(--success);font-weight:700;">✅ 已同步雲端場次【' + escHtml(d.queriedSession) + '】</span> ｜ 最後更新：' + new Date().toLocaleTimeString();
      }).catch(function(err) {
        st.innerHTML = '<span style="color:var(--danger);font-weight:700;">❌ 網路連線異常：' + escHtml(err.message) + '</span>';
      });
    }

    function populateSessionDropdown(sessions, current) {
      var sel = document.getElementById('dashSession');
      var list = sessions.slice();
      if (current && list.indexOf(current) === -1) list.unshift(current);
      sel.innerHTML = list.map(function(code) {
        var s = (code === current) ? ' selected' : '';
        return '<option value="' + escHtml(code) + '"' + s + '>' + escHtml(code) + '</option>';
      }).join('');
    }

    function toggleAutoRefresh() {
      if (dashTimer) {
        clearInterval(dashTimer);
        dashTimer = null;
      }
      if (document.getElementById('dashAuto').checked) {
        dashTimer = setInterval(function() {
          if (document.getElementById('dashKey').value.trim()) loadDashboard(true);
        }, 15000);
      }
    }

    function renderDashboardAll() {
      var pmap = getParticipantMap();
      var gmap = getGroupMap();

      var aCnt = 0, bCnt = 0, cCnt = 0, dCnt = 0, dDoneCnt = 0;
      var bGradedCnt = 0, cGradedCnt = 0;
      var promptPassCnt = 0, overallPassCnt = 0, mathPassCnt = 0;

      Object.keys(pmap).forEach(function(pid) {
        var r = pmap[pid];
        if (r.FORM_A) aCnt++;
        if (r.FORM_B) {
          bCnt++;
          var bs = evalFormBStats(r.FORM_B);
          if (bs && bs.graded) {
            bGradedCnt++;
            if (bs.promptPass) promptPassCnt++;
            if (bs.overallPass) overallPassCnt++;
          }
        }
        if (r.FORM_C) {
          cCnt++;
          var cs = evalFormCStats(r.FORM_C);
          if (cs && cs.graded) {
            cGradedCnt++;
            if (cs.mathPass) mathPassCnt++;
          }
        }
        if (r.FORM_D) {
          dCnt++;
          if ((r.FORM_D.payload || {}).D00_status === '已實施') dDoneCnt++;
        }
      });

      var clinicCnt = 0, selfCnt = 0, peerCnt = 0, facCnt = 0, groupPassCnt = 0;
      Object.keys(gmap).forEach(function(gid) {
        var g = gmap[gid];
        if (g.CLINIC) clinicCnt++;
        if (g.SELF) selfCnt++;
        if (g.PEER.length > 0) peerCnt++;
        if (g.FACILITATOR) {
          facCnt++;
          if (!g.FACILITATOR.hasPending && Number(g.FACILITATOR.totalScore) >= 70 && g.FACILITATOR.mathGate === '已通過') {
            groupPassCnt++;
          }
        }
      });

      var pct = function(n, den) { return ((n / den) * 100).toFixed(1) + '%'; };

      document.getElementById('kpiFormsMain').innerText = bCnt + ' / 30 離堂收件';
      document.getElementById('kpiFormsSub').innerHTML =
        '前評 A：<strong>' + aCnt + '/30</strong>（M:' + (30 - aCnt) + '）｜離堂 B：<strong>' + bCnt + '/30</strong>（已評 ' + bGradedCnt + '）<br>' +
        '短題 C：<strong>' + cCnt + '/30</strong>（已評 ' + cGradedCnt + '）｜遷移 D：<strong>' + dCnt + '/30</strong>';

      document.getElementById('kpiPromptMain').innerText = promptPassCnt + ' / 30 (' + pct(promptPassCnt, 30) + ')';
      document.getElementById('kpiPromptSub').innerHTML =
        '提示詞 7/7 獨立達標（目標 ≥27/30=90%）<br>' +
        '個人綜合 ≥8/10 達標：<strong>' + overallPassCnt + ' / 30</strong> (' + pct(overallPassCnt, 30) + ')';

      document.getElementById('kpiMathMain').innerText = mathPassCnt + ' / 30 (' + pct(mathPassCnt, 30) + ')';
      document.getElementById('kpiMathSub').innerHTML =
        '短題 M01 獨立 2/2 達標（目標 ≥24/30=80%）<br>' +
        '課後 14 日已實施遷移：<strong>' + dDoneCnt + ' / 30</strong> (' + pct(dDoneCnt, 30) + ')';

      document.getElementById('kpiGroupMain').innerText = groupPassCnt + ' / 6 組放行';
      document.getElementById('kpiGroupSub').innerHTML =
        '正式分 ≥70 且數學核查通過（目標 ≥5/6）<br>' +
        '診所 <strong>' + clinicCnt + '</strong> ｜ 自評 <strong>' + selfCnt + '</strong> ｜ 互評 <strong>' + peerCnt + '</strong> ｜ 導師 <strong>' + facCnt + '</strong>';

      renderGroupsTable(gmap);
      renderParticipantsTable();
    }

    function fmtGroupEvalCell(ev, showEvaluator) {
      if (!ev) return '<span class="badge-m">未提交</span>';
      var who = (showEvaluator && ev.evaluatorGroup) ? ' <span class="muted" style="font-size:0.8rem;">(由' + escHtml(ev.evaluatorGroup) + ')</span>' : '';
      if (ev.hasPending || ev.totalScore == null) {
        return '<span class="badge-wait">待核（不出總分）</span>' + who;
      }
      var lvl = scoreLevel(ev.totalScore, false);
      var cls = ev.totalScore >= 70 ? 'badge-ok' : 'badge-bad';
      return '<strong>' + ev.totalScore + '</strong> / 100 <span class="' + cls + '">' + lvl + '</span>' + who;
    }

    function renderGroupsTable(gmap) {
      var rows = [];
      ['G01', 'G02', 'G03', 'G04', 'G05', 'G06'].forEach(function(gid) {
        var g = gmap[gid];
        var clinicHtml = '<span class="badge-m">未提交</span>';
        if (g.CLINIC) {
          var sc = g.CLINIC.scores || {};
          clinicHtml = '<strong>' + (g.CLINIC.totalScore != null ? g.CLINIC.totalScore : 0) + ' / 18</strong>' +
            '<div class="muted" style="font-size:0.78rem;">(' + [sc.c01||0, sc.c02||0, sc.c03||0].join('+') + ')</div>';
        }
        var peerHtml = g.PEER.length === 0
          ? '<span class="badge-m">未提交</span>'
          : g.PEER.map(function(p) { return fmtGroupEvalCell(p, true); }).join('<br>');

        var gateSource = g.FACILITATOR || g.SELF || (g.PEER[0] || null);
        var gateVal = gateSource ? gateSource.mathGate : '—';
        var gateHtml = '<span class="badge-m">—</span>';
        if (gateVal === '已通過') gateHtml = '<span class="badge-ok">✓ 已通過</span>';
        else if (gateVal === '未通過') gateHtml = '<span class="badge-bad">⛔ 未通過</span>';
        else if (gateVal === '待核') gateHtml = '<span class="badge-wait">⏳ 待核</span>';

        var notesArr = [];
        [g.FACILITATOR, g.PEER[0], g.SELF].forEach(function(src) {
          if (!src || !src.notes) return;
          var tag = src.evalType === 'FACILITATOR' ? '導師' : (src.evalType === 'PEER' ? ('互評' + (src.evaluatorGroup||'')) : '自評');
          if (src.notes.keep) notesArr.push('<strong>[' + escHtml(tag) + '保留]</strong> ' + escHtml(src.notes.keep));
          if (src.notes.fix) notesArr.push('<strong>[' + escHtml(tag) + '修訂]</strong> ' + escHtml(src.notes.fix));
        });

        rows.push(
          '<tr>' +
            '<td><strong>' + escHtml(GROUP_TOPICS[gid]) + '</strong></td>' +
            '<td>' + clinicHtml + '</td>' +
            '<td>' + fmtGroupEvalCell(g.SELF, false) + '</td>' +
            '<td>' + peerHtml + '</td>' +
            '<td>' + fmtGroupEvalCell(g.FACILITATOR, false) + '</td>' +
            '<td>' + gateHtml + '</td>' +
            '<td style="font-size:0.85rem;">' + (notesArr.length ? notesArr.slice(0, 3).join('<br>') : '<span class="muted">—</span>') + '</td>' +
          '</tr>'
        );
      });
      document.getElementById('b03Tbody').innerHTML = rows.join('');
    }

    function renderParticipantsTable() {
      if (!dashData) return;
      var pmap = getParticipantMap();
      var pf = document.getElementById('pFilter').value;
      var gf = document.getElementById('gFilter').value;
      var rows = [];

      Object.keys(pmap).forEach(function(pid) {
        var r = pmap[pid];
        var bs = evalFormBStats(r.FORM_B);
        var cs = evalFormCStats(r.FORM_C);
        var hasAny = Boolean(r.FORM_A || r.FORM_B || r.FORM_C || r.FORM_D);
        var hasUngraded = (r.FORM_B && (!bs || !bs.graded)) || (r.FORM_C && (!cs || !cs.graded));

        if (pf === 'UNGRADED' && !hasUngraded) return;
        if (pf === 'SUBMITTED' && !hasAny) return;
        if (pf === 'MISSING_B' && r.FORM_B) return;
        if (gf !== 'ALL' && r.group !== gf) return;

        var cellA = '<span class="badge-m">M</span>';
        if (r.FORM_A) {
          var pa = r.FORM_A.payload || {};
          var avgA = ((Number(pa.A04_prompt||0) + Number(pa.A05_inquiry||0) + Number(pa.A06_lesson||0) + Number(pa.A07_mathCheck||0) + Number(pa.A08_diagnosis||0) + Number(pa.A09_privacy||0)) / 6).toFixed(1);
          cellA = '<span class="badge-ok">已交</span> <span class="muted" style="font-size:0.8rem;">均' + avgA + '</span>';
        }

        var cellB = '<span class="badge-m">M</span>';
        var cellIndep = '—', cellF7 = '—', cellRisk = '—', cellTot10 = '—';
        if (r.FORM_B) {
          if (bs && bs.graded) {
            cellB = '<span class="badge-ok">已評閱</span>';
            cellIndep = '<strong>' + escHtml(bs.indep) + '</strong>';
            cellF7 = bs.first7 + ' / 7';
            cellRisk = bs.risk + ' / 1';
            cellTot10 = '<strong>' + bs.total10 + ' / 10</strong>';
          } else {
            cellB = '<span class="badge-wait">待評閱</span>';
            cellIndep = escHtml(parseIndepLetter((r.FORM_B.payload || {}).E05));
          }
        }

        var cellC = '<span class="badge-m">M</span>';
        if (r.FORM_C) {
          if (cs && cs.graded) {
            cellC = '<strong>' + cs.total2 + ' / 2</strong> (' + escHtml(cs.indep) + ')';
          } else {
            cellC = '<span class="badge-wait">待評閱</span>';
          }
        }

        var cellD = '<span class="badge-m">M</span>';
        if (r.FORM_D) {
          var stD = (r.FORM_D.payload || {}).D00_status;
          cellD = stD === '已實施' ? '<span class="badge-ok">已實施</span>' : '<span class="badge-wait">延期/未施</span>';
        }

        var flags = [];
        if (bs && bs.graded) {
          flags.push(bs.promptPass ? '<span class="badge-ok">提示詞✓</span>' : '<span class="badge-bad">提示詞✗</span>');
          flags.push(bs.overallPass ? '<span class="badge-ok">綜合✓</span>' : '<span class="badge-bad">綜合✗</span>');
        }
        if (cs && cs.graded) {
          flags.push(cs.mathPass ? '<span class="badge-ok">M01✓</span>' : '<span class="badge-bad">M01✗</span>');
        }

        rows.push(
          '<tr>' +
            '<td><strong>' + pid + '</strong></td>' +
            '<td>' + escHtml(r.group) + '</td>' +
            '<td>' + cellA + '</td>' +
            '<td>' + cellB + '</td>' +
            '<td>' + cellIndep + '</td>' +
            '<td>' + cellF7 + '</td>' +
            '<td>' + cellRisk + '</td>' +
            '<td>' + cellTot10 + '</td>' +
            '<td>' + cellC + '</td>' +
            '<td>' + cellD + '</td>' +
            '<td>' + (flags.length ? flags.join(' ') : '<span class="muted">—</span>') + '</td>' +
            '<td><button type="button" class="btn btn-sm ' + (hasUngraded ? 'btn-accent' : 'btn-secondary') + '" onclick="openGradeModal(\\'' + pid + '\\')">📝 查閱／評閱</button></td>' +
          '</tr>'
        );
      });

      if (rows.length === 0) {
        rows.push('<tr><td colspan="12" class="muted">目前篩選條件下無符合的學員紀錄。</td></tr>');
      }
      document.getElementById('b05Tbody').innerHTML = rows.join('');
    }

    function openGradeModal(pid) {
      if (!dashData) return;
      currentModalPid = pid;
      var pmap = getParticipantMap();
      var r = pmap[pid];
      if (!r) return;

      document.getElementById('gradeModalTitle').innerText = '📝 B04 作答查閱與逐項評閱｜學員 ' + pid + '（組別：' + r.group + '）';
      document.getElementById('gradeModalSub').innerText = '場次：' + (dashData.queriedSession || '') + ' ｜ 可使用右上角「上一位／下一位」快速連續批閱 30 份試卷';

      var html = [];

      // 1. Form B Section
      if (!r.FORM_B) {
        html.push('<div class="grade-sec"><strong>【表單 B｜03:55 個人離堂任務（滿分 10 分）】</strong> <span class="badge-m">M 尚未提交</span></div>');
      } else {
        var pb = r.FORM_B.payload || {};
        var gb = r.FORM_B.grading || {};
        var hasGb = Boolean(r.FORM_B.gradedAt) || typeof gb.total10 === 'number';
        var indepB = gb.indep || parseIndepLetter(pb.E05);
        var cbAttr = function(k) { return gb[k] ? ' checked' : ''; };

        html.push(
          '<div class="grade-sec">' +
            '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;">' +
              '<strong>【表單 B｜03:55 個人獨立離堂任務（B04 滿分 10 分）】</strong>' +
              '<span class="muted" style="font-size:0.82rem;">提交時間：' + escHtml(new Date(r.FORM_B.submittedAt).toLocaleString()) + ' ｜ 自報獨立：' + escHtml(pb.E05 || 'Y') + '</span>' +
            '</div>' +
            '<div class="grade-ans-grid">' +
              '<div class="grade-ans-item"><strong>[R 角色]</strong>' + escHtml(pb.E03R) + '</div>' +
              '<div class="grade-ans-item"><strong>[C 情境]</strong>' + escHtml(pb.E03C) + '</div>' +
              '<div class="grade-ans-item"><strong>[G 可觀察學習目標]</strong>' + escHtml(pb.E03G) + '</div>' +
              '<div class="grade-ans-item"><strong>[T 具體任務]</strong>' + escHtml(pb.E03T) + '</div>' +
              '<div class="grade-ans-item"><strong>[L 限制條件]</strong>' + escHtml(pb.E03L) + '</div>' +
              '<div class="grade-ans-item"><strong>[O 輸出格式]</strong>' + escHtml(pb.E03O) + '</div>' +
              '<div class="grade-ans-item"><strong>[E01 可重用 AI 教學方法]</strong>' + escHtml(pb.E01) + '</div>' +
              '<div class="grade-ans-item"><strong>[E02 風險與具體核查方式]</strong>' + escHtml(pb.E02) + '</div>' +
              '<div class="grade-ans-item" style="grid-column:1 / -1;"><strong>[E04 兩星期內真實課堂實施計劃]</strong>' + escHtml(pb.E04) + '</div>' +
            '</div>' +
            '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:6px;">' +
              '<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;">' +
                '<label style="font-size:0.88rem;font-weight:800;color:var(--brand);">導師核定獨立完成：</label>' +
                '<select id="gbIndep" onchange="previewGradeB()" style="padding:5px 8px;border:1px solid var(--line);border-radius:6px;font-family:inherit;">' +
                  '<option value="Y"' + (indepB === 'Y' ? ' selected' : '') + '>Y（個人獨立完成）</option>' +
                  '<option value="P"' + (indepB === 'P' ? ' selected' : '') + '>P（曾獲部分提示協助）</option>' +
                  '<option value="N"' + (indepB === 'N' ? ' selected' : '') + '>N（非獨立完成）</option>' +
                '</select>' +
              '</div>' +
              '<div style="display:flex;gap:6px;flex-wrap:wrap;">' +
                '<button type="button" class="modal-close" onclick="quickCheckB(\\'ALL10\\')">全選 10 項</button>' +
                '<button type="button" class="modal-close" onclick="quickCheckB(\\'FIRST7\\')">全選前 7 項</button>' +
                '<button type="button" class="modal-close" onclick="quickCheckB(\\'NONE\\')">清空</button>' +
              '</div>' +
            '</div>' +
            '<div class="grade-checks">' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_r" onchange="previewGradeB()"' + cbAttr('r') + '> <span>1. <strong>角色 R</strong> 明確適切 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_c" onchange="previewGradeB()"' + cbAttr('c') + '> <span>2. <strong>情境 C</strong> 含年級/課題/先備 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_g" onchange="previewGradeB()"' + cbAttr('g') + '> <span>3. <strong>目標 G</strong> 為可觀察學生表現 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_t" onchange="previewGradeB()"' + cbAttr('t') + '> <span>4. <strong>任務 T</strong> 指令具體可執行 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_l" onchange="previewGradeB()"' + cbAttr('l') + '> <span>5. <strong>限制 L</strong> 含範圍/防洩答案邊界 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_o" onchange="previewGradeB()"' + cbAttr('o') + '> <span>6. <strong>輸出 O</strong> 結構與規格清晰 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_goalFit" onchange="previewGradeB()"' + cbAttr('goalFit') + '> <span>7. <strong>目標適切性</strong> 對準數學概念與推理 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_risk" onchange="previewGradeB()"' + cbAttr('risk') + '> <span>8. <strong>風險與核查 E02</strong> 具獨立驗算方法 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_method" onchange="previewGradeB()"' + cbAttr('method') + '> <span>9. <strong>學習方法 E01</strong> 具體可重用 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gb_plan" onchange="previewGradeB()"' + cbAttr('plan') + '> <span>10. <strong>應用計劃 E04</strong> 含班級課題與檢核 (1分)</span></label>' +
            '</div>' +
            '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;margin-top:8px;">' +
              '<input type="text" id="gbNote" value="' + escHtml(gb.note || '') + '" placeholder="評閱備註（選填）" style="flex:1 1 220px;padding:7px 10px;border:1px solid var(--line);border-radius:7px;font-family:inherit;">' +
              '<button type="button" class="btn btn-sm btn-primary" onclick="saveGradeB(' + r.FORM_B.id + ', this)">💾 儲存表單 B 評閱 (' + (hasGb ? '已評' : '未評') + ')</button>' +
            '</div>' +
            '<div id="gbPreview" style="margin-top:8px;font-size:0.88rem;font-weight:700;color:var(--brand);"></div>' +
          '</div>'
        );
      }

      // 2. Form C (M01) Section
      if (!r.FORM_C) {
        html.push('<div class="grade-sec"><strong>【表單 C｜獨立數學錯誤辨識短題 M01（滿分 2 分，不混入 10 分）】</strong> <span class="badge-m">M 尚未提交</span></div>');
      } else {
        var pc = r.FORM_C.payload || {};
        var gc = r.FORM_C.grading || {};
        var hasGc = Boolean(r.FORM_C.gradedAt) || typeof gc.total2 === 'number';
        var indepC = gc.indep || parseIndepLetter(pc.M02);
        html.push(
          '<div class="grade-sec">' +
            '<div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;">' +
              '<strong>【表單 C｜獨立數學短題 M01：3(x+2)=21 → 3x+2=21（滿分 2 分）】</strong>' +
              '<span class="muted" style="font-size:0.82rem;">提交時間：' + escHtml(new Date(r.FORM_C.submittedAt).toLocaleString()) + ' ｜ 自報獨立：' + escHtml(pc.M02 || 'Y') + '</span>' +
            '</div>' +
            '<div class="grade-ans-grid">' +
              '<div class="grade-ans-item"><strong>(1) M01A 指出第一個錯誤</strong>' + escHtml(pc.M01A) + '</div>' +
              '<div class="grade-ans-item"><strong>(2) M01B 正確解與代入原式驗算</strong>' + escHtml(pc.M01B) + '</div>' +
            '</div>' +
            '<div style="display:flex;align-items:center;gap:8px;flex-wrap:wrap;margin-bottom:6px;">' +
              '<label style="font-size:0.88rem;font-weight:800;color:var(--brand);">導師核定獨立完成：</label>' +
              '<select id="gcIndep" onchange="previewGradeC()" style="padding:5px 8px;border:1px solid var(--line);border-radius:6px;font-family:inherit;">' +
                '<option value="Y"' + (indepC === 'Y' ? ' selected' : '') + '>Y（個人獨立完成）</option>' +
                '<option value="P"' + (indepC === 'P' ? ' selected' : '') + '>P（曾獲部分提示協助）</option>' +
                '<option value="N"' + (indepC === 'N' ? ' selected' : '') + '>N（非獨立完成）</option>' +
              '</select>' +
            '</div>' +
            '<div class="grade-checks">' +
              '<label class="grade-cb-label"><input type="checkbox" id="gc_a" onchange="previewGradeC()"' + (gc.m01a ? ' checked' : '') + '> <span>1. <strong>M01A 定位首個錯誤</strong>：漏將常數項 2 乘以 3 (1分)</span></label>' +
              '<label class="grade-cb-label"><input type="checkbox" id="gc_b" onchange="previewGradeC()"' + (gc.m01b ? ' checked' : '') + '> <span>2. <strong>M01B 正確解並代回驗算</strong>：x = 5 且代回 3(5+2)=21 (1分)</span></label>' +
            '</div>' +
            '<div style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;justify-content:space-between;margin-top:8px;">' +
              '<input type="text" id="gcNote" value="' + escHtml(gc.note || '') + '" placeholder="M01 評閱備註（選填）" style="flex:1 1 220px;padding:7px 10px;border:1px solid var(--line);border-radius:7px;font-family:inherit;">' +
              '<button type="button" class="btn btn-sm btn-primary" onclick="saveGradeC(' + r.FORM_C.id + ', this)">💾 儲存短題 M01 評閱 (' + (hasGc ? '已評' : '未評') + ')</button>' +
            '</div>' +
            '<div id="gcPreview" style="margin-top:8px;font-size:0.88rem;font-weight:700;color:var(--brand);"></div>' +
          '</div>'
        );
      }

      // 3. Form A & Form D Read-only Summary
      var adHtml = '<div class="grade-sec"><strong>【表單 A 報到前評 ＆ 表單 D 兩星期教學遷移】</strong><div class="grade-ans-grid">';
      if (r.FORM_A) {
        var pa = r.FORM_A.payload || {};
        adHtml += '<div class="grade-ans-item"><strong>表單 A｜基線自評（已交）</strong>任教：' + escHtml(pa.A01_topic) + '｜頻率：' + escHtml(pa.A02_freq) + '<br>六項自評：[' + [pa.A04_prompt, pa.A05_inquiry, pa.A06_lesson, pa.A07_mathCheck, pa.A08_diagnosis, pa.A09_privacy].join(', ') + ']<br>待解問題：' + escHtml(pa.A10_problem) + '</div>';
      } else {
        adHtml += '<div class="grade-ans-item"><strong>表單 A｜基線自評</strong><span class="badge-m">M 未提交</span></div>';
      }
      if (r.FORM_D) {
        var pd = r.FORM_D.payload || {};
        adHtml += '<div class="grade-ans-item"><strong>表單 D｜課後 14 日遷移（' + escHtml(pd.D00_status) + '）</strong>' +
          (pd.D00_status === '已實施'
            ? ('課堂：' + escHtml(pd.D01_info) + '<br>活動與調整：' + escHtml(pd.F01_activity) + '<br>證據與反思：' + escHtml(pd.F02B_evidence) + ' / ' + escHtml(pd.F03_reflection))
            : ('原因與預計安排：' + escHtml(pd.F04_reason))) +
          '</div>';
      } else {
        adHtml += '<div class="grade-ans-item"><strong>表單 D｜課後 14 日遷移</strong><span class="badge-m">M 未提交</span></div>';
      }
      adHtml += '</div></div>';
      html.push(adHtml);

      document.getElementById('gradeModalBody').innerHTML = html.join('');
      document.getElementById('gradeModal').classList.add('open');
      if (r.FORM_B) previewGradeB();
      if (r.FORM_C) previewGradeC();
    }

    function closeGradeModal() {
      document.getElementById('gradeModal').classList.remove('open');
    }

    function stepGradeParticipant(delta) {
      var n = parseInt(currentModalPid.replace('T', ''), 10) || 1;
      n += delta;
      if (n < 1) n = 30;
      if (n > 30) n = 1;
      var nextPid = 'T' + (n < 10 ? '0' + n : n);
      openGradeModal(nextPid);
    }

    function quickCheckB(mode) {
      var keys7 = ['r', 'c', 'g', 't', 'l', 'o', 'goalFit'];
      var keysAll = keys7.concat(['risk', 'method', 'plan']);
      keysAll.forEach(function(k) {
        var el = document.getElementById('gb_' + k);
        if (!el) return;
        if (mode === 'ALL10') el.checked = true;
        else if (mode === 'FIRST7') el.checked = (keys7.indexOf(k) !== -1);
        else el.checked = false;
      });
      previewGradeB();
    }

    function collectGradeB() {
      var indep = document.getElementById('gbIndep').value;
      var g = {
        indep: indep,
        r: document.getElementById('gb_r').checked ? 1 : 0,
        c: document.getElementById('gb_c').checked ? 1 : 0,
        g: document.getElementById('gb_g').checked ? 1 : 0,
        t: document.getElementById('gb_t').checked ? 1 : 0,
        l: document.getElementById('gb_l').checked ? 1 : 0,
        o: document.getElementById('gb_o').checked ? 1 : 0,
        goalFit: document.getElementById('gb_goalFit').checked ? 1 : 0,
        risk: document.getElementById('gb_risk').checked ? 1 : 0,
        method: document.getElementById('gb_method').checked ? 1 : 0,
        plan: document.getElementById('gb_plan').checked ? 1 : 0,
        note: document.getElementById('gbNote').value.trim()
      };
      g.first7 = g.r + g.c + g.g + g.t + g.l + g.o + g.goalFit;
      g.total10 = g.first7 + g.risk + g.method + g.plan;
      g.promptPass = (indep === 'Y' && g.first7 === 7);
      g.overallPass = (indep === 'Y' && g.first7 === 7 && g.risk === 1 && g.total10 >= 8);
      return g;
    }

    function previewGradeB() {
      var el = document.getElementById('gbPreview');
      if (!el) return;
      var g = collectGradeB();
      el.innerHTML = '即時試算：前 7 項 <strong>' + g.first7 + '/7</strong> ｜ 風險 <strong>' + g.risk + '/1</strong> ｜ 離堂總分 <strong>' + g.total10 + '/10</strong> ｜ ' +
        '提示詞達標：' + (g.promptPass ? '<span style="color:var(--success);">✓ 達標</span>' : '<span style="color:var(--danger);">✗ 未達標</span>') + ' ｜ ' +
        '個人綜合達標：' + (g.overallPass ? '<span style="color:var(--success);">✓ 達標</span>' : '<span style="color:var(--danger);">✗ 未達標</span>');
    }

    function saveGradeB(subId, btn) {
      var key = document.getElementById('dashKey').value.trim();
      var g = collectGradeB();
      btn.disabled = true;
      btn.innerText = '⏳ 儲存中...';
      aimathApi('/api/admin/grade', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-Teacher-Key': key },
        body: JSON.stringify({ submissionId: subId, grading: g })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        if (!d.ok) {
          btn.innerText = '❌ 儲存失敗';
          return;
        }
        btn.innerText = '✅ 已儲存表單 B 評閱';
        updateLocalGradingCache(subId, g, d.gradedAt);
        renderDashboardAll();
      }).catch(function() {
        btn.disabled = false;
        btn.innerText = '❌ 連線失敗';
      });
    }

    function collectGradeC() {
      var indep = document.getElementById('gcIndep').value;
      var m01a = document.getElementById('gc_a').checked ? 1 : 0;
      var m01b = document.getElementById('gc_b').checked ? 1 : 0;
      var total2 = m01a + m01b;
      return {
        indep: indep,
        m01a: m01a,
        m01b: m01b,
        total2: total2,
        mathPass: (indep === 'Y' && total2 === 2),
        note: document.getElementById('gcNote').value.trim()
      };
    }

    function previewGradeC() {
      var el = document.getElementById('gcPreview');
      if (!el) return;
      var g = collectGradeC();
      el.innerHTML = '即時試算：M01 得分 <strong>' + g.total2 + ' / 2</strong> ｜ 數學錯誤辨識達標（獨立 Y 且 2/2）：' +
        (g.mathPass ? '<span style="color:var(--success);">✓ 達標</span>' : '<span style="color:var(--danger);">✗ 未達標</span>');
    }

    function saveGradeC(subId, btn) {
      var key = document.getElementById('dashKey').value.trim();
      var g = collectGradeC();
      btn.disabled = true;
      btn.innerText = '⏳ 儲存中...';
      aimathApi('/api/admin/grade', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', 'X-Teacher-Key': key },
        body: JSON.stringify({ submissionId: subId, grading: g })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        if (!d.ok) {
          btn.innerText = '❌ 儲存失敗';
          return;
        }
        btn.innerText = '✅ 已儲存 M01 評閱';
        updateLocalGradingCache(subId, g, d.gradedAt);
        renderDashboardAll();
      }).catch(function() {
        btn.disabled = false;
        btn.innerText = '❌ 連線失敗';
      });
    }

    function updateLocalGradingCache(subId, grading, gradedAt) {
      if (!dashData || !dashData.participantSubmissions) return;
      dashData.participantSubmissions.forEach(function(s) {
        if (s.id === subId) {
          s.grading = grading;
          s.gradedAt = gradedAt;
        }
      });
    }

    function csvCell(v) {
      var s = String(v == null ? '' : v);
      if (/[",\\r\\n]/.test(s)) {
        return '"' + s.replace(/"/g, '""') + '"';
      }
      return s;
    }

    function downloadCsv(filename, rows) {
      var csv = '\\uFEFF' + rows.map(function(r) { return r.map(csvCell).join(','); }).join('\\r\\n');
      var blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
      var a = document.createElement('a');
      a.href = URL.createObjectURL(blob);
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      document.body.removeChild(a);
    }

    function exportParticipantsCsv() {
      if (!dashData) {
        alert('請先輸入導師通行碼並載入看板數據後再匯出 CSV。');
        return;
      }
      var pmap = getParticipantMap();
      var scode = dashData.queriedSession || 'session';
      var rows = [[
        '場次代碼', '學員編號', '組別',
        '表單A狀態', 'A01任教課題', 'A02使用頻率', 'A04_A09六項自評均值', 'A10希望解決問題',
        '表單B狀態', 'B核定獨立', '前7項小計(/7)', '風險與核查(/1)', '學習方法(/1)', '應用計劃(/1)', '離堂總分(/10)', '提示詞達標', '個人綜合達標',
        'E01方法', 'E02風險核查', 'E03_R角色', 'E03_C情境', 'E03_G目標', 'E03_T任務', 'E03_L限制', 'E03_O輸出', 'E04兩星期計劃',
        '表單C(M01)狀態', 'C核定獨立', 'M01A定位(/1)', 'M01B求解驗算(/1)', 'M01總分(/2)', '數學辨識達標', 'M01A作答', 'M01B作答',
        '表單D遷移狀態', 'D實施課堂資訊', 'D活動與反思或延期原因'
      ]];

      Object.keys(pmap).forEach(function(pid) {
        var r = pmap[pid];
        var pa = r.FORM_A ? (r.FORM_A.payload || {}) : null;
        var avgA = pa ? ((Number(pa.A04_prompt||0)+Number(pa.A05_inquiry||0)+Number(pa.A06_lesson||0)+Number(pa.A07_mathCheck||0)+Number(pa.A08_diagnosis||0)+Number(pa.A09_privacy||0))/6).toFixed(2) : 'M';

        var pb = r.FORM_B ? (r.FORM_B.payload || {}) : null;
        var bs = evalFormBStats(r.FORM_B);
        var bSt = !r.FORM_B ? 'M' : (bs && bs.graded ? '已評閱' : '已交待評');

        var pc = r.FORM_C ? (r.FORM_C.payload || {}) : null;
        var cs = evalFormCStats(r.FORM_C);
        var cSt = !r.FORM_C ? 'M' : (cs && cs.graded ? '已評閱' : '已交待評');

        var pd = r.FORM_D ? (r.FORM_D.payload || {}) : null;

        rows.push([
          scode, pid, r.group,
          pa ? '已提交' : 'M', pa ? pa.A01_topic : 'M', pa ? pa.A02_freq : 'M', avgA, pa ? pa.A10_problem : 'M',
          bSt,
          bs && bs.graded ? bs.indep : (pb ? parseIndepLetter(pb.E05) : 'M'),
          bs && bs.graded ? bs.first7 : 'M',
          bs && bs.graded ? bs.risk : 'M',
          bs && bs.graded ? bs.method : 'M',
          bs && bs.graded ? bs.plan : 'M',
          bs && bs.graded ? bs.total10 : 'M',
          bs && bs.graded ? (bs.promptPass ? '達標' : '未達標') : 'M',
          bs && bs.graded ? (bs.overallPass ? '達標' : '未達標') : 'M',
          pb ? pb.E01 : 'M', pb ? pb.E02 : 'M', pb ? pb.E03R : 'M', pb ? pb.E03C : 'M', pb ? pb.E03G : 'M', pb ? pb.E03T : 'M', pb ? pb.E03L : 'M', pb ? pb.E03O : 'M', pb ? pb.E04 : 'M',
          cSt,
          cs && cs.graded ? cs.indep : (pc ? parseIndepLetter(pc.M02) : 'M'),
          cs && cs.graded ? cs.m01a : 'M',
          cs && cs.graded ? cs.m01b : 'M',
          cs && cs.graded ? cs.total2 : 'M',
          cs && cs.graded ? (cs.mathPass ? '達標' : '未達標') : 'M',
          pc ? pc.M01A : 'M', pc ? pc.M01B : 'M',
          pd ? pd.D00_status : 'M',
          pd ? (pd.D01_info || '') : 'M',
          pd ? (pd.D00_status === '已實施' ? ((pd.F01_activity||'') + ' | ' + (pd.F03_reflection||'')) : (pd.F04_reason||'')) : 'M'
        ]);
      });

      downloadCsv('B05_三十人收件與評閱總表_' + scode + '.csv', rows);
    }

    function exportGroupsCsv() {
      if (!dashData) {
        alert('請先輸入導師通行碼並載入看板數據後再匯出 CSV。');
        return;
      }
      var gmap = getGroupMap();
      var scode = dashData.queriedSession || 'session';
      var rows = [[
        '場次代碼', '組別', '課題',
        '錯誤診所總分(/18)', '診所明細(C01/C02/C03)',
        '小組自評A18(/100)', '同儕互評A17(/100)', '導師正式分B02(/100)', '導師評定等級', '數學強制核查狀態',
        '保留優勢摘要', '最需修訂建議摘要'
      ]];

      ['G01', 'G02', 'G03', 'G04', 'G05', 'G06'].forEach(function(gid) {
        var g = gmap[gid];
        var clSc = g.CLINIC ? (g.CLINIC.scores || {}) : null;
        var selfTxt = !g.SELF ? 'M' : (g.SELF.hasPending ? '待核' : g.SELF.totalScore);
        var peerTxt = g.PEER.length === 0 ? 'M' : g.PEER.map(function(p) {
          return (p.hasPending ? '待核' : p.totalScore) + '(由' + (p.evaluatorGroup||'') + ')';
        }).join('; ');
        var facTxt = !g.FACILITATOR ? 'M' : (g.FACILITATOR.hasPending ? '待核' : g.FACILITATOR.totalScore);
        var facLvl = !g.FACILITATOR ? 'M' : scoreLevel(g.FACILITATOR.totalScore, g.FACILITATOR.hasPending);
        var gateSrc = g.FACILITATOR || g.SELF || g.PEER[0];
        var noteSrc = g.FACILITATOR || g.PEER[0] || g.SELF;

        rows.push([
          scode, gid, GROUP_TOPICS[gid],
          g.CLINIC ? g.CLINIC.totalScore : 'M',
          clSc ? ([clSc.c01||0, clSc.c02||0, clSc.c03||0].join('/')) : 'M',
          selfTxt, peerTxt, facTxt, facLvl,
          gateSrc ? gateSrc.mathGate : 'M',
          noteSrc && noteSrc.notes ? (noteSrc.notes.keep || '') : '',
          noteSrc && noteSrc.notes ? (noteSrc.notes.fix || '') : ''
        ]);
      });

      downloadCsv('B03_六組成果評分與診所總表_' + scode + '.csv', rows);
    }

    function getPublicSiteOrigin() {
      if (window.location.protocol === 'http:' || window.location.protocol === 'https:') {
        return window.location.origin + window.location.pathname.replace(/\\/[^\\/]*$/, '');
      }
      return 'https://ai-math-workshop.daydaystudy.workers.dev';
    }

    function openFacQrModal(idx) {
      var tabsEl = document.getElementById('facQrTabs');
      tabsEl.innerHTML = QR_TARGETS.map(function(t, i) {
        return '<button type="button" class="qr-tab-btn" id="fqrTab' + i + '" onclick="selectFacQr(' + i + ')">' + escHtml(t.label) + '</button>';
      }).join('');
      selectFacQr(typeof idx === 'number' ? idx : 0);
      document.getElementById('facQrModal').classList.add('open');
    }

    function selectFacQr(idx) {
      var t = QR_TARGETS[idx] || QR_TARGETS[0];
      document.querySelectorAll('#facQrTabs .qr-tab-btn').forEach(function(b, i) {
        b.classList.toggle('active', i === idx);
      });
      var fullUrl = getPublicSiteOrigin() + t.path;
      document.getElementById('facQrStageTitle').innerText = t.title;
      document.getElementById('facQrStageDesc').innerText = t.desc;
      document.getElementById('facQrSvgBox').innerHTML = window.QRGen ? window.QRGen.toSVG(fullUrl, 250) : '';
      var lnk = document.getElementById('facQrLink');
      lnk.href = fullUrl;
      lnk.innerText = fullUrl;
    }

    function closeFacQrModal() {
      document.getElementById('facQrModal').classList.remove('open');
    }

    window.addEventListener('DOMContentLoaded', function() {
      var boxes = document.querySelectorAll('#d7Checklist input[type="checkbox"]');
      boxes.forEach(function(cb) {
        var k = 'aimath_prep_' + cb.getAttribute('data-key');
        if (localStorage.getItem(k) === '1') cb.checked = true;
        cb.addEventListener('change', function() {
          localStorage.setItem(k, cb.checked ? '1' : '0');
        });
      });

      var savedKey = localStorage.getItem('aimath_teacher_key') || '';
      if (savedKey) {
        document.getElementById('dashKey').value = savedKey;
        loadDashboard(false);
      }
    });
    """

    html = render_page("facilitator.html", "導師操作主控台與雲端統計看板", hero, main_html, extra_css=EXTRA_CSS, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "facilitator.html").write_text(html, encoding="utf-8")
    print("Generated cloud-enabled facilitator.html successfully.")

if __name__ == "__main__":
    main()
