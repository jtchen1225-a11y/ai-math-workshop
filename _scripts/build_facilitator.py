"""
Build facilitator.html: Comprehensive Facilitator Command Center (導師操作主控台).
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

def main():
    hero = f"""
      <span class="hero-eyebrow">FACILITATOR COMMAND CENTER · 導師與助教專用</span>
      <h1>導師操作主控台：240 分鐘執行、分時派發與核查</h1>
      <p class="lead">整合發行包《04 版本驗收報告及勘誤》、《01 導師操作總指引》、《02 培訓前七天準備清單》與《03 印刷派發總表》。開課前請先核對本頁優先口徑，授課時直接開啟 41 頁投影簡報台。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="deck.html">▶ 開啟 41 頁授課簡報投影台</a>
        <a class="btn btn-accent" href="#dispatch-schedule">📦 查看分時派發管制時間軸</a>
        <a class="btn btn-outline-light" href="{res_url('resources/00_admin/01_240分鐘導師操作總指引.pdf')}" target="_blank" rel="noopener">📄 下載 240 分鐘總指引 PDF</a>
      </div>
    """

    main_html = f"""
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
            <div class="check-body"><strong>D−3｜確認評估表單方式（導師／助教）</strong><span>決定採用紙本（A20–A23）或依《11 電子表單題目配置》建妥四份不公開答案之線上表單並完成試填。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d2">
            <div class="check-body"><strong>D−2｜按印刷總表分組裝袋與隔離受限件（助教）</strong><span>常規 507 張＋紙本備援 42 張＋應急 79 張（共 628 張）；每組袋按時段分裝，A02 解密頁、B 類導師評估答案及 D01 嚴格隔離保存。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d1">
            <div class="check-body"><strong>D−1｜計時器完整走查 41 頁簡報（導師）</strong><span>實測 P01–P06 時間銜接、錯誤診所 12 分鐘競賽、六組各 3 分鐘匯報及關網 2 分鐘切換紙本應急流程。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d0">
            <div class="check-body"><strong>D 日報到前｜場地就緒、收齊前評與計時歸零（全體）</strong><span>確認 6 組桌位、電源、直尺紙筆；報到前完成並收齊 A20 個人前評（約 3 分鐘，不佔 240 分鐘）；派發 A01 開場手冊；相對計時設為 00:00。</span></div>
          </label>
          <label class="check-item"><input type="checkbox" data-key="d14">
            <div class="check-body"><strong>D+14 課後追蹤｜收集兩星期真實課堂遷移與復網補驗（導師）</strong><span>收集 A23／表單 D 真實課堂實施紀錄（目標 15/30 人）；若當日為全離線模式，另收學員復網後真實平台生成與修訂存證。</span></div>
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
                <td><strong>A20</strong> 個人前評</td>
                <td>每人 1 份（30張單面）</td>
                <td>約 3 分鐘完成基線自評並收齊 · <a href="{res_url('resources/03_print/A_regular/A20_個人前評.pdf')}" target="_blank" rel="noopener">開啟 A20 PDF</a></td>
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
                <td>錯誤診所競賽開始（<strong>暫勿派 A02！</strong>） · <a href="{res_url('resources/03_print/A_regular/A10_遊戲規則及計分.pdf')}" target="_blank" rel="noopener">A10 PDF</a> · <a href="{res_url('resources/03_print/A_regular/A11_共同挑戰及空白卡.pdf')}" target="_blank" rel="noopener">A11 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:29 後</strong></td>
                <td><strong>A02</strong> 手冊解密及附錄（原手冊 p.11, 16）</td>
                <td>每人 1 份（30份雙面）</td>
                <td>三題討論完畢解密後才派發 · <a href="{res_url('resources/03_print/A_regular/A02_手冊解密及附錄.pdf')}" target="_blank" rel="noopener">開啟 A02 PDF</a></td>
              </tr>
              <tr>
                <td><strong>02:33 / 另測</strong></td>
                <td><strong>A22</strong> 個人數學短題_裁剪（M01）</td>
                <td>8 張裁成 32 卡（每人1小張）</td>
                <td>1–2 分鐘獨立作答即收卷，勿先公開答案 · <a href="{res_url('resources/03_print/A_regular/A22_個人數學短題_裁剪.pdf')}" target="_blank" rel="noopener">導師開啟 A22 PDF</a></td>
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
                <td>六組三分鐘匯報與循環觀察 · <a href="{res_url('resources/03_print/A_regular/A16_六維評估規準.pdf')}" target="_blank" rel="noopener">A16 PDF</a> · <a href="{res_url('resources/03_print/A_regular/A17_同儕互評.pdf')}" target="_blank" rel="noopener">A17 PDF</a></td>
              </tr>
              <tr>
                <td><strong>03:48</strong></td>
                <td><strong>A18</strong> 小組自評表</td>
                <td>每組 1 份（導師彙整 B03）</td>
                <td>2 分鐘自評＋2 分鐘互評 · <a href="{res_url('resources/03_print/A_regular/A18_小組自評.pdf')}" target="_blank" rel="noopener">A18 PDF</a></td>
              </tr>
              <tr>
                <td><strong>03:55</strong></td>
                <td><strong>A21</strong> 個人離堂任務表</td>
                <td>每人 1 份（30張單面）</td>
                <td>5 分鐘獨立完成並當場收齊 30 份 · <a href="{res_url('resources/03_print/A_regular/A21_個人離堂.pdf')}" target="_blank" rel="noopener">A21 PDF</a></td>
              </tr>
              <tr>
                <td><strong>離堂／課後</strong></td>
                <td><strong>A23</strong> 兩星期教學遷移紀錄表</td>
                <td>每人 1 份（30張單面）</td>
                <td>培訓後 14 日內提交真實課堂案例 · <a href="{res_url('resources/03_print/A_regular/A23_兩星期遷移.pdf')}" target="_blank" rel="noopener">A23 PDF</a></td>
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
    """

    extra_js = """
    (function() {
      var boxes = document.querySelectorAll('#d7Checklist input[type="checkbox"]');
      boxes.forEach(function(cb) {
        var k = 'aimath_prep_' + cb.getAttribute('data-key');
        if (localStorage.getItem(k) === '1') cb.checked = true;
        cb.addEventListener('change', function() {
          localStorage.setItem(k, cb.checked ? '1' : '0');
        });
      });
    })();
    """

    html = render_page("facilitator.html", "導師操作主控台", hero, main_html, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "facilitator.html").write_text(html, encoding="utf-8")
    print("Generated facilitator.html successfully.")

if __name__ == "__main__":
    main()
