"""
Build cases.html: Six Group Math Cases (04), AI Error Clinic Cards & 18-pt Scoreboard (07),
and 35 Simulated Student Responses with P05 Copy & Gated Facilitator Answers (08).
"""
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

SVG_G01 = """
<svg viewBox="0 0 320 96" style="width:100%;max-width:300px;height:auto;display:block;margin:8px 0;" role="img" aria-label="兩套文具合計14元示意圖">
  <rect x="6" y="10" width="136" height="58" rx="8" fill="#E6F4F3" stroke="#007F83" stroke-width="2"/>
  <text x="74" y="34" text-anchor="middle" font-size="13" font-weight="bold" fill="#153344">第 1 套文具</text>
  <text x="74" y="54" text-anchor="middle" font-size="12" fill="#007F83">筆記簿 x 元 ＋ 筆 3 元</text>
  <rect x="156" y="10" width="136" height="58" rx="8" fill="#E6F4F3" stroke="#007F83" stroke-width="2"/>
  <text x="224" y="34" text-anchor="middle" font-size="13" font-weight="bold" fill="#153344">第 2 套文具</text>
  <text x="224" y="54" text-anchor="middle" font-size="12" fill="#007F83">筆記簿 x 元 ＋ 筆 3 元</text>
  <text x="149" y="88" text-anchor="middle" font-size="13" font-weight="bold" fill="#C26C27">兩套合計 ＝ 14 元（x ≥ 0）</text>
</svg>
"""

SVG_G03 = """
<svg viewBox="0 0 260 115" style="width:100%;max-width:240px;height:auto;display:block;margin:8px 0;" role="img" aria-label="四邊共20米長方形花圃示意圖">
  <rect x="45" y="22" width="165" height="68" fill="#EFFAF5" stroke="#007F83" stroke-width="2.5"/>
  <text x="127" y="16" text-anchor="middle" font-size="12" font-weight="bold" fill="#153344">另一邊 (10 − x) 米</text>
  <text x="24" y="60" text-anchor="middle" font-size="12" font-weight="bold" fill="#007F83">x 米</text>
  <text x="127" y="60" text-anchor="middle" font-size="12" fill="#4A606D">四邊圍欄共 20 米</text>
  <text x="127" y="107" text-anchor="middle" font-size="11" fill="#667983">示意圖（非按比例 · 不靠牆）</text>
</svg>
"""

SVG_G04 = """
<svg viewBox="0 0 280 140" style="width:100%;max-width:260px;height:auto;display:block;margin:8px 0;" role="img" aria-label="相交直線測量距離全等三角形示意圖">
  <!-- O=(140,70), A=(45,30), C=(235,110), B=(55,110), D=(225,30) -->
  <line x1="45" y1="30" x2="235" y2="110" stroke="#153344" stroke-width="2"/>
  <line x1="55" y1="110" x2="225" y2="30" stroke="#153344" stroke-width="2"/>
  <line x1="45" y1="30" x2="55" y2="110" stroke="#007F83" stroke-width="2.8"/>
  <line x1="235" y1="110" x2="225" y2="30" stroke="#C26C27" stroke-width="2.8" stroke-dasharray="5,4"/>
  <circle cx="140" cy="70" r="4" fill="#153344"/>
  <text x="33" y="28" font-size="13" font-weight="bold" fill="#153344">A</text>
  <text x="41" y="122" font-size="13" font-weight="bold" fill="#153344">B</text>
  <text x="241" y="118" font-size="13" font-weight="bold" fill="#153344">C</text>
  <text x="231" y="28" font-size="13" font-weight="bold" fill="#153344">D</text>
  <text x="136" y="58" font-size="13" font-weight="bold" fill="#153344">O</text>
  <text x="18" y="74" font-size="12" font-weight="bold" fill="#007F83">5米</text>
  <text x="238" y="74" font-size="12" font-weight="bold" fill="#C26C27">CD=?</text>
  <text x="90" y="45" font-size="11" fill="#4A606D">4米</text>
  <text x="182" y="99" font-size="11" fill="#4A606D">4米</text>
  <text x="92" y="102" font-size="11" fill="#4A606D">3米</text>
  <text x="176" y="45" font-size="11" fill="#4A606D">3米</text>
  <text x="140" y="134" text-anchor="middle" font-size="11" fill="#667983">示意圖（非按比例，勿量圖取值）</text>
</svg>
"""

SVG_G05 = """
<svg viewBox="0 0 220 145" style="width:100%;max-width:210px;height:auto;display:block;margin:8px 0;" role="img" aria-label="五個等面積扇區轉盤示意圖">
  <circle cx="110" cy="68" r="56" fill="#E8F4FA" stroke="#153344" stroke-width="2"/>
  <!-- 5 sectors: 72 deg each from -90 deg -->
  <line x1="110" y1="68" x2="110" y2="12" stroke="#153344" stroke-width="1.6"/>
  <line x1="110" y1="68" x2="163.3" y2="50.7" stroke="#153344" stroke-width="1.6"/>
  <line x1="110" y1="68" x2="142.9" y2="113.3" stroke="#153344" stroke-width="1.6"/>
  <line x1="110" y1="68" x2="77.1" y2="113.3" stroke="#153344" stroke-width="1.6"/>
  <line x1="110" y1="68" x2="56.7" y2="50.7" stroke="#153344" stroke-width="1.6"/>
  <text x="128" y="45" font-size="12" font-weight="bold" fill="#1D6FA5">藍</text>
  <text x="137" y="82" font-size="12" font-weight="bold" fill="#1D6FA5">藍</text>
  <text x="110" y="106" text-anchor="middle" font-size="12" font-weight="bold" fill="#B42318">紅</text>
  <text x="82" y="82" text-anchor="middle" font-size="12" font-weight="bold" fill="#B42318">紅</text>
  <text x="90" y="45" text-anchor="middle" font-size="12" font-weight="bold" fill="#18754B">綠</text>
  <text x="110" y="138" text-anchor="middle" font-size="11" fill="#4A606D">5個等面積扇區（藍2・紅2・綠1）</text>
</svg>
"""

SVG_G06 = """
<svg viewBox="0 0 300 92" style="width:100%;max-width:290px;height:auto;display:block;margin:8px 0;" role="img" aria-label="單行相連火柴棒正方形序列示意圖">
  <!-- n=1 -->
  <rect x="14" y="18" width="36" height="36" fill="none" stroke="#007F83" stroke-width="3"/>
  <text x="32" y="74" text-anchor="middle" font-size="11" fill="#153344">n=1 (4根)</text>
  <!-- n=2 -->
  <rect x="76" y="18" width="36" height="36" fill="none" stroke="#007F83" stroke-width="3"/>
  <rect x="112" y="18" width="36" height="36" fill="none" stroke="#C26C27" stroke-width="3"/>
  <line x1="112" y1="18" x2="112" y2="54" stroke="#153344" stroke-width="3.5"/>
  <text x="112" y="74" text-anchor="middle" font-size="11" fill="#153344">n=2 (7根)</text>
  <!-- n=3 -->
  <rect x="174" y="18" width="36" height="36" fill="none" stroke="#007F83" stroke-width="3"/>
  <rect x="210" y="18" width="36" height="36" fill="none" stroke="#C26C27" stroke-width="3"/>
  <rect x="246" y="18" width="36" height="36" fill="none" stroke="#007F83" stroke-width="3"/>
  <text x="228" y="74" text-anchor="middle" font-size="11" fill="#153344">n=3 (10根)</text>
</svg>
"""

CASES = [
    {
        "id": "G01", "name": "G01 第一組｜一元一次方程", "sub": "文具套裝的未知價格（建議初一 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A04_G01_專屬教材.pdf",
        "prior": "整數與有理數運算、代數式、等式性質；能用字母表示未知量。先備診斷：解 3x + 2 = 17 並代入驗算。",
        "diff": "把每套價格與總價混淆；括號展開時漏乘常數項；求得未知數後不代回情境。",
        "goals": ["O1 能用未知數表示單套與兩套的價格，建立一元一次方程。", "O2 能運用等式性質或分配律求解並代入原式驗算。", "O3 能解釋解的實際意義，並處理價格條件改變的情況。"],
        "context": "學校義賣預備兩套完全相同的文具，每套包含一本筆記簿和一支 3 元的筆。兩套合共 14 元，不設折扣或其他費用。設每本筆記簿售價為 x 元，x 為非負數。觀察表：計算 x = 2、4、6 元時兩套總價。",
        "svg": SVG_G01,
        "seeds": "觀察：x=2,4,6 時兩套各需多少元？｜猜想：哪個價格符合14元？｜建模：用 x 表示一套及兩套價格建方程｜驗證：先求單套／先展開兩種思路求解並代回｜遷移：筆價改為 4 元但總價仍 14 元，筆記簿價格如何變？",
        "tiers": "A：以「每套價格＝總價÷套數」支架練習建式及驗算｜B：改三套相同文具及新總價自行建式求解｜C：比較筆價或套數變化對未知價格的影響並說理。",
        "check_note": "核查底線：等式兩邊同時進行相同運算；括號內每一項均須被乘；解須符合非負價格條件。",
        "ans": "先備題 x=5（3×5+2=17）。觀察：10、14、18元；建模 2(x+3)=14 → x=4 元，代回 2(4+3)=14；遷移筆價 4 元時 2(x+4)=14 → x=3 元（每本少1元；若筆價超過7元則無非負解）。分層示例：A 兩套含2元筆共12元→x=4；B 三套含3元筆共24元→3(x+3)=24，x=5。",
        "responses_task": "列方程，求筆記簿單價，並代回原情境驗算。",
        "responses": [
            ("G01-S01", "2(x+3)=14，x+3=7，x=4元；2(4+3)=14元。"),
            ("G01-S02", "2(x+3)=14 → 2x+3=14 → 2x=11 → x=5.5元。"),
            ("G01-S03", "2(x+3)=14 → x+3=14 → x=11元。"),
            ("G01-S04", "14÷2=7，所以每本筆記簿7元。"),
            ("G01-S05", "2(x+3)=14，x=4元。")
        ],
        "resp_ans": "原題3分（方程1、單價及單位1、代回驗算1）。S01 正確3/3；S02 展開漏乘3（1/3），補救 2(x+2)=12（x=4），再評量 3(x+2)=21（x=5）；S03 只除左邊（1/3），補救 4(x+1)=20（x=4），再評量 3(x+4)=27（x=5）；S04 把單套價7元當簿價（0/3），補救 2套18元筆3元（簿6元），再評量 3套24元筆2元（簿6元）；S05 解對缺驗算（2/3）。"
    },
    {
        "id": "G02", "name": "G02 第二組｜一次函數（全場示範案例）", "sub": "哪種單車租借方案更划算？（建議初二 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A05_G02_專屬教材.pdf",
        "prior": "一次函數基本概念、坐標及圖像、代入計算、一元一次方程。先備診斷：y = 2x + 3，求 x = 4 時的 y。",
        "diff": "不理解斜率及截距的實際意義；只看基本費；把圖像交點理解成其中一式等於零。",
        "goals": ["O1 能由收費規則建立兩個一次函數，解釋固定費和每小時費率。", "O2 能以代數及圖像比較兩種方案並解釋交點。", "O3 能在基本費改變時重新作出有理據的租借決策。"],
        "context": "戶外活動單車租借：A 基本費 20 元、每小時 10 元（y = 20 + 10x）；B 無基本費、每小時 15 元（y = 15x）。定義域 0 ≤ x ≤ 8 小時，按實際時數比例計費，A 確認租借後即收基本費。觀察表：計算 1、2、3 小時兩方案費用。",
        "svg": "",
        "seeds": "觀察：列 1、2、3 小時兩方案費用｜猜想：租借越長哪方案更划算？｜建模：建立兩函數並說明斜率與截距｜驗證：求相等時間與費用，畫圖驗證並分段說明選擇｜遷移：A 基本費增至 30 元，交點與決策如何改變？",
        "tiers": "A1（2分）：給代入框架求 A 方案 2、4 小時費用｜B1（5分）：遮蓋 A 式，由規則建模求交點並解釋意義｜C1（5分）：A 基本費增至 30 元，在 0–8 小時內分析新交點、三段策略及平移理由。",
        "check_note": "核查底線：0 ≤ x ≤ 8 是模型適用範圍；交點須同時滿足兩式；x=0 僅代表模型下確認租借後的值，非未租車也要付費。",
        "ans": "先備題 y=11。觀察 A：30,40,50 元；B：15,30,45 元。驗證 20+10x=15x → x=4，均 60 元，交點(4,60)；0≤x<4 選B，x=4 同費，4<x≤8 選A。遷移 C1：新A y=30+10x，交點(6,90)，0≤x<6 選B，x=6 同費，6<x≤8 選A（A直線向上平移10元、斜率不變，交點右移2小時，按勘誤 E02 採5分規準）。",
        "responses_task": "建立兩個費用函數；求相等時間及費用；說明何時各方案較便宜（0 ≤ x ≤ 8）。",
        "responses": [
            ("G02-S01", "A=20+10x，B=15x；20=5x，x=4，均60元。0≤x<4選B，4<x≤8選A，4小時同價。"),
            ("G02-S02", "A=20x+10，B=15x；20x+10=15x，所以x=−2，沒有同價時間。"),
            ("G02-S03", "A=20+10x，B=15x；20+10x=15x → 20=25x → x=0.8。"),
            ("G02-S04", "A=20+10x，B=15x；x=4，均60元；B沒有基本費，所以其他時間都應選B。"),
            ("G02-S05", "A=20+10x，B=15x；x=4，均60元；x<4選B，x>4選A（所有實數）。")
        ],
        "resp_ans": "原題6分。S01 正確6/6；S02 交換基本費與費率（1/6），補救基本費12每小時4寫式求0,2時（y=12+4x；12,20元），再評量基本費18每小時5求0,3時（18,33元）；S03 移項錯（2/6），補救 12+3x=7x（x=3），再評量 18+4x=10x（x=3）；S04 長時決策錯（5/6），比較2與6小時反例；S05 未限制定義域 0≤x≤8（4/6）。"
    },
    {
        "id": "G03", "name": "G03 第三組｜二次函數", "sub": "20米圍欄能圍出多大的花圃？（建議初三 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A06_G03_專屬教材.pdf",
        "prior": "長方形周長與面積、代數式乘法、二次函數圖像與頂點；已學配方法。先備診斷：把 y = −x² + 6x 改寫為頂點式並指出最大值。",
        "diff": "把周長當成兩邊之和（20−x）；忽略實際定義域（0 < x < 10）；配方常數項符號錯誤。",
        "goals": ["O1 能由固定周長建立面積二次函數並寫出定義域。", "O2 能用數值表、圖像或配方法找出頂點及最大面積。", "O3 能解釋固定周長下正方形面積最大的原因並遷移。"],
        "context": "使用 20 米圍欄圍成四邊完整的長方形花圃（不靠牆、無缺口）。設一邊為 x 米，兩邊必須為正實數。觀察表：計算 x = 2、4、5、6、8 米時的另一邊與面積。",
        "svg": SVG_G03,
        "seeds": "觀察：填 x=2,4,5,6,8 的另一邊及面積｜猜想：何時面積最大及數值對稱性｜建模：建立面積 S 與 x 關係式及實際定義域｜驗證：配方法與圖像驗證最大面積並解釋頂點｜遷移：圍欄改為 24 米，最大面積與邊長如何變？",
        "tiers": "A：提供周長等式與數值表，求指定邊長（如 x=4）面積｜B：自行建立面積函數與定義域，配方法求最大值及邊長｜C：改變圍欄長度（24米或一般周長 P>0），解釋最大面積與周長關係。",
        "check_note": "核查底線：實際定義域 0 < x < 10 不含退化長方形（x=0 或 10）；頂點須在定義域內；面積單位為平方米。",
        "ans": "先備題 y=9−(x−3)²，x=3 最大 9。觀察另一邊 8,6,5,4,2 米，面積 16,24,25,24,16 平方米。建模 S=x(10−x)=−x²+10x=25−(x−5)²（0<x<10），x=5 時最大 25 平方米。遷移 24 米：S=36−(x−6)²（0<x<12），最大 36 平方米；一般周長 P>0 最大面積 P²/16（邊長 P/4）。",
        "responses_task": "建立面積函數 S，寫出實際定義域，利用配方法求最大面積及邊長。",
        "responses": [
            ("G03-S01", "另一邊10−x，S=−x²+10x=25−(x−5)²，0<x<10。最大25平方米，兩邊各5米。"),
            ("G03-S02", "另一邊20−x，S=x(20−x)=100−(x−10)²；0<x<20，最大100平方米，兩邊10米。"),
            ("G03-S03", "另一邊10−x，S=25−(x−5)²；x可為任意實數。最大25平方米，兩邊5米。"),
            ("G03-S04", "另一邊10−x，0<x<10；S=−x²+10x=−(x−5)²−25，最大−25平方米，兩邊5米。"),
            ("G03-S05", "另一邊10−x，S=−x²+10x，0<x<10；從表看到x=5最大25平方米，兩邊5米。")
        ],
        "resp_ans": "原題5分。S01 正確5/5；S02 把周長當兩邊和（0/5），補救周長16一邊3求另一邊5面積15，再評量周長28一邊6求另一邊8面積48；S03 忽略正邊長定義域（4/5），補救周長16寫 0<x<8，再評量周長28寫 0<x<14；S04 配方常數符號錯（3/5），補救 −x²+8x=16−(x−4)²，再評量 −x²+12x=36−(x−6)²；S05 僅列表未用配方法證明全域最大（4/5）。"
    },
    {
        "id": "G04", "name": "G04 第四組｜三角形全等", "sub": "利用全等推算不便直接測量的距離（建議初二 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A07_G04_專屬教材.pdf",
        "prior": "對頂角相等、三角形對應邊角、SSS／SAS／ASA 等全等判定。先備診斷：兩直線相交一角為 68°，求其對頂角。",
        "diff": "對應頂點順序混亂（誤寫 △AOB≅△DOC）；把圖形外觀或 AAA 當作全等證據；只寫兩邊相等漏寫夾角。",
        "goals": ["O1 能從情境及示意圖整理已知邊、角與對應關係。", "O2 能選用 SAS 判定三角形全等，按邏輯順序書寫證明。", "O3 能解釋全等在測量中的作用，辨認條件不足的反例。"],
        "context": "校園平面測量欲求線段 CD。選取點 O 令 A、O、C 共線（O 在 A、C 間）且 B、O、D 共線（O 在 B、D 間），兩直線不重合。已知 AO=CO=4 米，BO=DO=3 米，AB=5 米。圖僅示意，勿量圖取值。",
        "svg": SVG_G04,
        "seeds": "觀察：標示兩組相等線段與對應頂點 A↔__、O↔__、B↔__｜猜想：CD 與 AB 關係，圖像外觀足夠嗎？｜建模：由兩直線相交找相等夾角｜驗證：寫 SAS 證明並求 CD｜遷移：只把 CO 改為 5 米，原證明仍成立嗎？",
        "tiers": "A：提供對應邊、角及證明填空練習 SAS｜B：由原測量情境獨立證明全等並推算距離｜C：改變一個條件（CO=5米）判斷全等是否成立，並用反例支持 AAA 不充分。",
        "check_note": "核查底線：必須寫明對頂角、夾角、SAS 及正確對應次序 △AOB ≅ △COD；勿從示意圖直接推斷直角。",
        "ans": "先備題 68°（對頂角相等）。對應 A↔C、O↔O、B↔D；AO=CO、∠AOB=∠COD（對頂角）、BO=DO → △AOB≅△COD（SAS），故 CD=AB=5 米。遷移：CO=5 時 AO≠CO，原 SAS 失效（若用 3,4,5 勾股逆定理知原夾角 90°，則實際 CD=√34 米 ≠ 5 米）。",
        "responses_task": "寫出全等證明，求 CD 的長度（不得從圖形外觀推斷角度）。",
        "responses": [
            ("G04-S01", "AO=CO，BO=DO（已知）；∠AOB=∠COD（對頂角）；△AOB≅△COD（SAS），CD=AB=5米。"),
            ("G04-S02", "兩個三角形三組對應角相等，所以AAA全等，CD=5米。"),
            ("G04-S03", "AO=CO，BO=DO，所以△AOB≅△COD，CD=AB=5米。"),
            ("G04-S04", "AO=CO，BO=DO，∠AOB=∠COD（對頂角）；△AOB≅△DOC（SAS），所以CD=AB=5米。"),
            ("G04-S05", "CD=5米，因為圖上AB和CD看起來一樣長。")
        ],
        "resp_ans": "原題4分。S01 正確4/4；S02 AAA誤判全等（1/4），反例邊長 3,4,5 與 6,8,10（再評量 2,3,4 與 4,6,8）；S03 缺對頂角夾角與 SAS 依據（2/4）；S04 對應頂點順序錯寫 △DOC（3/4），追問 AO 對應 CO 還是 DO；S05 以圖形外觀代替證明（1/4）。"
    },
    {
        "id": "G05", "name": "G05 第五組｜統計與概率", "sub": "攤位轉盤：試驗數據與公平機會（建議初二 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A08_G05_專屬教材.pdf",
        "prior": "頻數、頻率、分數與百分比；等可能事件的理論概率。先備診斷：25 次有效試驗出現 10 次，求相對頻率。",
        "diff": "把頻數當概率；認為一次有限試驗頻率必須等於理論概率；忽略轉盤等可能及獨立假設。",
        "goals": ["O1 能由模擬試驗頻數計算相對頻率，並由等面積扇區計算理論概率。", "O2 能區分理論概率與試驗頻率，解釋有限試驗的差異。", "O3 能根據理論與數據比較兩種獎勵規則，並說明模型條件。"],
        "context": "公平轉盤共 5 個等面積扇區：藍 2 區、紅 2 區、綠 1 區；每次轉動相互獨立，壓線重轉不計。40 次有效模擬試驗：藍 20 次、紅 12 次、綠 8 次。規則 A：轉到藍獲獎；規則 B：轉到紅獲獎。",
        "svg": SVG_G05,
        "seeds": "觀察：計算三色相對頻率並檢查總和｜猜想：單看40次數據哪規則似較易獲獎？｜建模：由等面積扇區求理論概率，A、B 是否等機會？｜驗證：頻率與理論不同是否足以證明不公平？｜遷移：改為藍3、紅1、綠1，兩規則如何變？",
        "tiers": "A：提供頻率公式求三色相對頻率｜B：由扇區求理論概率並比較 A、B 規則｜C：改變扇區分配（3,1,1），區分模型預測與有限試驗波動證據。",
        "check_note": "核查底線：頻率與理論概率不等同；單憑 40 次隨機波動不能證明轉盤不公平；獨立試驗不因歷史結果短期強制平衡。",
        "ans": "先備題 10/25=0.4（40%）。觀察相對頻率：藍 20/40=0.5、紅 12/40=0.3、綠 8/40=0.2（和=1）。理論概率：藍 2/5=0.4、紅 2/5=0.4、綠 1/5=0.2，A 與 B 理論等機會。遷移（藍3紅1綠1）：A=3/5、B=1/5，A 較高（差 0.4）。",
        "responses_task": "求藍色相對頻率及理論概率，比較 A 與 B 的理論獲獎機會；若前 5 次皆紅，求下次藍色概率並說明理由。",
        "responses": [
            ("G05-S01", "藍頻率20/40=1/2，理論2/5；紅亦2/5，所以A、B等機會；下次藍2/5，因每次獨立。"),
            ("G05-S02", "藍出現20次，所以藍相對頻率=20；理論2/5。A、B均2/5；下次藍2/5，因獨立。"),
            ("G05-S03", "藍頻率20/40=1/2，所以藍理論概率一定1/2；紅頻率12/40=0.3，所以A理論上較有利。下次藍1/2，因獨立。"),
            ("G05-S04", "藍頻率1/2，理論2/5，A、B均2/5。前5次全紅，所以第6次藍的概率一定大於2/5。"),
            ("G05-S05", "藍頻率1/2，理論2/5；A、B都公平；下次藍2/5。")
        ],
        "resp_ans": "原題5分。S01 正確5/5；S02 把頻數20當相對頻率（4/5），補救 20÷40，再評量 30次紅9次求頻率 0.3（30%）；S03 把試驗頻率當理論概率（2/5）；S04 賭徒謬誤誤解獨立性（3/5），下次藍仍 2/5；S05 數值對但缺比較與獨立性說理（3/5）。"
    },
    {
        "id": "G06", "name": "G06 第六組｜數列與規律探索", "sub": "火柴棒拼圖：從圖形規律走向通項（初三／高一銜接 · 40分鐘）",
        "pdf": "resources/03_print/A_regular/A09_G06_專屬教材.pdf",
        "prior": "整數運算、代數式、用字母表示規律；知道項、項數及等差意思。先備診斷：數列 5、8、11、14… 每次加 3，第 6 項是多少？",
        "diff": "忽略相鄰圖形共用一邊（誤寫 4n）；把新增次數當 n（誤寫 4+3n）；火柴上限問題任意四捨五入進位。",
        "goals": ["O1 能由圖形構造建立數列並指出每增加一個正方形的增量。", "O2 能用兩種計數方法推導第 n 項，解釋公式而非只猜數。", "O3 能利用通項解決火柴數量限制及新圖形的遷移問題。"],
        "context": "用等長火柴棒拼成單行相連的單位正方形。第一個需 4 根；之後每個與前一個恰好共用一條完整邊（無其他重合、不分叉）。設 n 為正方形個數（正整數），aₙ 為所需總根數。",
        "svg": SVG_G06,
        "seeds": "觀察：畫 1 至 4 個相連正方形填根數｜猜想：每新增一個需幾根？解釋共用邊｜建模：用「首個＋新增」及「水平＋垂直」兩法建通項｜驗證：兩式等價，31 根全用完可拼幾個？｜遷移：42 根最多拼幾個、剩幾根？（選做：相連正六邊形通項）",
        "tiers": "A：提供前兩圖數出第 3、4 項與固定增量｜B：推導通項並由 31 根反求個數｜C：42 根上限整數限制求解，並概括相連正六邊形新規律。",
        "check_note": "核查底線：圖形固定為單行共邊；n 為正整數；通項非前 n 項和；上限問題不可四捨五入進位。",
        "ans": "先備題 5+(6−1)×3=20。觀察 a₁=4, a₂=7, a₃=10, a₄=13（增量 3）。建模：4+3(n−1)=3n+1，或水平 2n ＋ 垂直 (n+1) ＝ 3n+1。驗證 31=3n+1 → n=10。遷移：3n+1≤42 → n≤13.67，最多 13 個（用 40 根、剩 2 根；14 個需 43 根不足）；單行共一邊正六邊形通項 bₙ=6+5(n−1)=5n+1。",
        "responses_task": "推導 aₙ，說明固定增量。若有 42 根，最多拼幾個正方形？剩幾根？",
        "responses": [
            ("G06-S01", "首個4根，每增加一個共用一邊，只加3根。aₙ=4+3(n−1)=3n+1。3n+1≤42，最多13個，用40根剩2根。"),
            ("G06-S02", "每個正方形4根，所以aₙ=4n。42÷4=10餘2，最多10個剩2根。"),
            ("G06-S03", "第一個4根，之後每個加3根，aₙ=4+3n。42≥4+3n，所以最多12個，剩2根。"),
            ("G06-S04", "首個4根，以後每次加3根，aₙ=3n+1；42=3n+1，n=13.67，取14個。"),
            ("G06-S05", "aₙ=3n+1。42≥3n+1，最多13個，剩2根。")
        ],
        "resp_ans": "原題4分。S01 正確4/4；S02 重複算共用邊 4n（0/4），補救畫3個共邊方形（10根），再評量5個（16根）；S03 多加一次增量 4+3n（1/4），提示代 n=1 檢驗；S04 四捨五入取14個違反42根上限（2/4），再評量 50 根最多 16 個用 49 根剩 1 根；S05 答案對但缺結構增量推導（3/4）。"
    }
]

def render_cases_html() -> str:
    out = []
    for c in CASES:
        cid = c["id"]
        goals_li = "".join(f"<li>{g}</li>" for g in c["goals"])
        resp_rows = "".join(f"<tr><td><strong>{rid}</strong></td><td>{rtxt}</td></tr>" for rid, rtxt in c["responses"])
        copy_text = f"【{c['name']}｜P05 評量任務】{c['responses_task']}\n" + "\n".join(f"{rid}：{rtxt}" for rid, rtxt in c["responses"])

        out.append(f"""
        <div class="card" id="{cid}" style="margin-bottom:20px;">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
            <div>
              <span class="role-tag role-participant">{cid} 專屬教材與模擬作答</span>
              <h3 style="margin:0;">{c["name"]} — {c["sub"]}</h3>
            </div>
            <a class="btn btn-sm btn-secondary" href="{res_url(c['pdf'])}" target="_blank" rel="noopener">📄 開啟 {cid} 雙頁教材 PDF</a>
          </div>

          <div class="two-col">
            <div>
              <p><strong>先備知識與診斷：</strong>{c["prior"]}</p>
              <p><strong>常見困難（待驗證假設）：</strong>{c["diff"]}</p>
              <strong>可觀察學習目標（O1–O3）：</strong>
              <ul class="clean-list">{goals_li}</ul>
            </div>
            <div>
              <p><strong>教學情境與數學條件（教學模擬）：</strong>{c["context"]}</p>
              {c["svg"]}
            </div>
          </div>

          <div class="facilitator-box" style="margin-top:10px;">
            <strong>P02 五層探究問題種子：</strong>{c["seeds"]}<br>
            <strong>P03 分層工作紙方向：</strong>{c["tiers"]}
          </div>
          <div class="check"><strong>P06 數學核查底線：</strong>{c["check_note"]}</div>

          <div style="margin-top:14px;">
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;">
              <strong>材料 08｜{cid} 專屬五份模擬學生作答（評量任務：{c["responses_task"]}）</strong>
              <button type="button" class="btn btn-sm btn-primary" onclick="copyTextFromId('resp-copy-{cid}', this)">📋 一鍵複製本組題幹與五份模擬作答（供 P05 選用）</button>
            </div>
            <pre id="resp-copy-{cid}" style="display:none;">{copy_text}</pre>
            <div class="tw">
              <table>
                <thead><tr><th style="width:120px;">作答編號</th><th>模擬學生原始作答（實作時選三份建立三列診斷）</th></tr></thead>
                <tbody>{resp_rows}</tbody>
              </table>
            </div>
          </div>

          <details class="gate restricted">
            <summary>🔒 導師核查專用｜展開 {cid} 教材參考答案與模擬作答 3 分規準診斷（實作前勿展開）</summary>
            <div class="gate-body">
              <p><strong>【04B 探究與分層參考答案】</strong>{c["ans"]}</p>
              <p style="margin:0;"><strong>【08B 五份模擬作答診斷與支援新題】</strong>{c["resp_ans"]}</p>
            </div>
          </details>
        </div>
        """)
    return "\n".join(out)

def main():
    hero = f"""
      <span class="hero-eyebrow">GROUP CASES &amp; ERROR CLINIC · 材料 04 · 07 · 08 線上整合工作台</span>
      <h1>六組數學教材案例、AI 錯誤診所與 35 份模擬學生作答</h1>
      <p class="lead">各組教師可直接在此查閱 G01–G06 專屬教材條件與圖解、進行模組四「AI 錯誤診所」18 分競賽計分，並一鍵複製模組五模擬學生作答貼入 P05。導師解密答案預設折疊防劇透。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#G01">G01 方程</a>
        <a class="btn btn-primary" href="#G02">G02 一次函數</a>
        <a class="btn btn-primary" href="#G03">G03 二次函數</a>
        <a class="btn btn-primary" href="#G04">G04 全等</a>
        <a class="btn btn-primary" href="#G05">G05 概率</a>
        <a class="btn btn-primary" href="#G06">G06 數列</a>
        <a class="btn btn-accent" href="#clinic">🏥 AI 錯誤診所競賽</a>
        <a class="btn btn-outline-light" href="#responses">📝 共同 S01–S05 作答</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="group-cases">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 04 &amp; 08 · 六組專屬教材案例與模擬作答（00:50 派發，貫穿 P02–P06）</span>
          <h2>G01–G06 六組數學教材案例工作區</h2>
          <p class="muted">每組 5 人沿用同一案例完成 P02 探究、P03 教案分層、P04 錯誤辨析、P05 學習診斷與 P06 資源包整合（完整學員版 PDF：<a href="{res_url('resources/02_participant/04_六組數學教材案例_學員版_V1.0.pdf')}" target="_blank" rel="noopener">開啟 04 六組教材學員版</a>）。</p>
        </div>
        {render_cases_html()}
      </section>

      <section class="block" id="clinic">
        <div class="section-head">
          <span class="section-kicker">MATERIAL 07 · 模組 04 全班競賽（02:17–02:35）</span>
          <h2>AI 錯誤診所：三項全班共同挑戰（共 18 分）與小組線上計分表</h2>
          <p class="muted">計分規準（每題 6 分）：① 定位首個錯誤（1分） · ② 有證據的可能錯因假設（2分） · ③ 不直接給答案的引導問題（2分） · ④ 有效反例或代回驗證（1分）。所有案例均為預製教學模擬。</p>
        </div>

        <div class="grid-3" style="margin-bottom:16px;">
          <div class="card">
            <div class="time-badge">C01 ｜ 代數運算（02:20–02:23）</div>
            <h3>解方程 2(x + 3) = 14，求 x。</h3>
            <div class="warn"><strong>模擬錯誤作答：</strong><br><code>2(x + 3) = 14 → 2x + 3 = 14 → 2x = 11 → x = 5.5</code></div>
            <p class="muted" style="font-size:0.9rem;margin:0;">請先獨立思考 15 秒，再組內討論 45 秒，記錄定位、錯因假設、引導提問與代回驗算。</p>
          </div>
          <div class="card">
            <div class="time-badge">C02 ｜ 幾何推理（02:23–02:26）</div>
            <h3>三組對應角相等能否判全等？</h3>
            <div class="warn"><strong>模擬錯誤作答：</strong><br>「可以，根據 AAA 判定定理，兩個三角形全等。」</div>
            <p class="muted" style="font-size:0.9rem;margin:0;">請指出錯誤推論、可能混淆的概念、引導問題，並給出一組具體邊長反例。</p>
          </div>
          <div class="card">
            <div class="time-badge">C03 ｜ 概率概念（02:26–02:29）</div>
            <h3>公平硬幣獨立擲出 5 次正面後</h3>
            <div class="warn"><strong>模擬錯誤作答：</strong><br>「第 6 次反面概率大於 50%，因為已連續出現 5 次正面。」</div>
            <p class="muted" style="font-size:0.9rem;margin:0;">請定位錯誤、提出可能認知假設、設計追問並給出正確條件概率。</p>
          </div>
        </div>

        <div class="card" style="margin-bottom:14px;">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px;margin-bottom:10px;">
            <h3 style="margin:0;">小組競賽線上計分表（對齊 A10 計分卡，自動加總 /18 分）</h3>
            <div style="display:flex;flex-wrap:wrap;align-items:center;gap:8px;">
              <label for="clinicGroup" style="font-weight:700;font-size:0.9rem;color:var(--brand);">本組組別：</label>
              <select id="clinicGroup" style="padding:7px 10px;border:1px solid var(--line);border-radius:7px;font-family:inherit;font-weight:700;">
                <option value="">請選擇 G01–G06</option>
                <option value="G01">G01 第一組（方程）</option>
                <option value="G02">G02 第二組（一次函數）</option>
                <option value="G03">G03 第三組（二次函數）</option>
                <option value="G04">G04 第四組（全等）</option>
                <option value="G05">G05 第五組（概率）</option>
                <option value="G06">G06 第六組（數列）</option>
              </select>
            </div>
          </div>
          <div class="tw">
            <table>
              <thead>
                <tr><th>挑戰題</th><th>① 定位錯誤 (0–1)</th><th>② 可能錯因假設 (0–2)</th><th>③ 引導問題 (0–2)</th><th>④ 反例／驗證 (0–1)</th><th>單題小計 /6</th></tr>
              </thead>
              <tbody>
                <tr>
                  <td><strong>C01 代數運算</strong></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="1" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="1" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="1" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="1" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><strong id="cl-sub-1">0 / 6</strong></td>
                </tr>
                <tr>
                  <td><strong>C02 幾何推理</strong></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="2" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="2" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="2" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="2" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><strong id="cl-sub-2">0 / 6</strong></td>
                </tr>
                <tr>
                  <td><strong>C03 概率概念</strong></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="3" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="3" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="2" value="0" class="cl-sc" data-row="3" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><input type="number" min="0" max="1" value="0" class="cl-sc" data-row="3" onchange="calcClinic()" style="width:64px;padding:6px;"></td>
                  <td><strong id="cl-sub-3">0 / 6</strong></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:12px;margin-top:10px;">
            <div style="font-size:1.1rem;font-weight:800;color:var(--brand);">三題競賽總分：<span id="cl-total" style="color:var(--key);">0</span> / 18 分 <span class="muted" style="font-size:0.86rem;font-weight:400;">（並列同分，不以速度加分；此分數為遊戲回饋，不代表個人能力測量）</span></div>
            <button type="button" class="btn btn-sm btn-primary no-print" onclick="submitClinicScore(this)">☁️ 提交本組錯誤診所計分至導師看板</button>
          </div>
          <div id="msgClinic" style="display:none;margin-top:10px;padding:10px 14px;border-radius:8px;font-weight:700;font-size:0.9rem;"></div>
        </div>

        <details class="gate restricted">
          <summary>⏱ 02:29 解密後展開｜C01–C03 導師參考解密與給分錨點（02:29 討論結束前請勿點開！）</summary>
          <div class="gate-body">
            <ul class="clean-list">
              <li><strong>C01 代數解密：</strong>① 定位（1分）：<code>2(x+3)=14 → 2x+3=14</code> 常數項 3 漏乘 2。② 可能錯因（2分）：可能未完整掌握乘法分配律或一時漏寫（須保留假設語氣，追問：把 2(x+3) 寫成兩個括號相加是甚麼？）。③ 引導問題（2分）：「兩個 (x+3) 合起來共有多少個 x 和多少個 3？」④ 驗證（1分）：<code>2x+6=14 → x=4</code>，代回 <code>2(4+3)=14</code>；錯解 5.5 代回得 17≠14。</li>
              <li><strong>C02 幾何解密：</strong>① 定位（1分）：誤將 AAA 當作全等判定。② 可能錯因（2分）：可能混淆相似（同形）與全等（同形且同大小）。③ 引導問題（2分）：「把一個三角形按比例放大兩倍，對應角與對應邊各會如何改變？」④ 反例（1分）：AAA 只保證相似；例如邊長 3, 4, 5 與 6, 8, 10 的兩個直角三角形對應角相等但邊長不等，不全等。</li>
              <li><strong>C03 概率解密：</strong>① 定位（1分）：誤認過往結果會改變下一次獨立試驗概率。② 可能錯因（2分）：可能誤解獨立性或認為短期結果必須平衡（賭徒謬誤）。③ 引導問題（2分）：「硬幣會記得前五次的結果嗎？先前結果會改變第 6 次投擲的物理機制嗎？」④ 驗證（1分）：公平且獨立，<code>P(第6次反面｜前5次正面) = 1/2</code>。</li>
            </ul>
          </div>
        </details>
      </section>

      <section class="block" id="responses">
        <div class="section-head">
          <span class="section-kicker">COMMON CASE S01–S05 · 模組 05 全班共同示範（02:52–03:06）</span>
          <h2>共同案例：五位模擬學生作答（單車租借交點題）</h2>
        </div>
        <div class="card">
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;margin-bottom:8px;">
            <strong>題目：已知方案 A 為 y = 20 + 10x、方案 B 為 y = 15x（0 ≤ x ≤ 8 小時），求費用相同的時間並解釋實際意義。</strong>
            <button type="button" class="btn btn-sm btn-primary" onclick="copyTextFromId('common-s01-s05', this)">📋 複製共同案例與 S01–S05</button>
          </div>
          <pre id="common-s01-s05" style="display:none;">題目：已知方案A為 y = 20 + 10x、方案B為 y = 15x（0 ≤ x ≤ 8 小時，按比例計費），求費用相同的租借時間，並解釋實際意義。正解：20+10x=15x → x=4，兩方案均收60元。
S01：20 + 10x = 15x，x = 4，兩方案均60元。
S02：20 = 25x，x = 0.8。
S03：x = 4。
S04：20 + 10x = 0，x = −2。
S05：B沒有基本費，所以B永遠較便宜。</pre>
          <div class="tw">
            <table>
              <thead><tr><th style="width:90px;">編號</th><th>模擬作答</th><th>初步觀察重點（先肯定正確部分，區分證據與推測）</th></tr></thead>
              <tbody>
                <tr><td><strong>S01</strong></td><td>20 + 10x = 15x，x = 4，兩方案均 60 元。</td><td>列式、時間及同費意義俱全（3/3 正確，可安排條件改變拓展）。</td></tr>
                <tr><td><strong>S02</strong></td><td>20 = 25x，x = 0.8。</td><td>等式化簡步驟出錯；可能移項運算理解困難或筆誤（待追問確認）。</td></tr>
                <tr><td><strong>S03</strong></td><td>x = 4。</td><td>時間數值正確，缺列式與情境解釋；<strong>僅表達不完整，不能武斷判定不懂</strong>。</td></tr>
                <tr><td><strong>S04</strong></td><td>20 + 10x = 0，x = −2。</td><td>只令 A 費用為零且超出定義域；可能誤讀「費用相等」條件。</td></tr>
                <tr><td><strong>S05</strong></td><td>B 沒有基本費，所以 B 永遠較便宜。</td><td>未求交點且「永遠」有反例（如 6 小時 A=80、B=90）；可能忽略每小時費率。</td></tr>
              </tbody>
            </table>
          </div>
        </div>
      </section>
    """

    extra_js = """
    var clinicState = { c01: 0, c02: 0, c03: 0, total: 0, items: [] };

    function calcClinic() {
      var total = 0;
      var subs = [];
      var allItems = [];
      for (var r = 1; r <= 3; r++) {
        var inputs = document.querySelectorAll('.cl-sc[data-row="' + r + '"]');
        var sub = 0;
        var rowArr = [];
        inputs.forEach(function(inp) {
          var mx = parseInt(inp.getAttribute('max'), 10);
          var v = parseInt(inp.value, 10);
          if (isNaN(v) || v < 0) v = 0;
          if (v > mx) v = mx;
          inp.value = v;
          sub += v;
          rowArr.push(v);
        });
        document.getElementById('cl-sub-' + r).innerText = sub + ' / 6';
        subs.push(sub);
        allItems.push(rowArr);
        total += sub;
      }
      document.getElementById('cl-total').innerText = total;
      clinicState = { c01: subs[0], c02: subs[1], c03: subs[2], total: total, items: allItems };
    }

    function showClinicMsg(ok, html) {
      var el = document.getElementById('msgClinic');
      if (!el) return;
      el.style.display = 'block';
      el.style.background = ok ? '#EFFAF5' : '#FDF2F2';
      el.style.border = '1px solid ' + (ok ? '#B7E1CD' : '#F3C3C0');
      el.style.color = ok ? '#18754B' : '#B42318';
      el.innerHTML = html;
    }

    function submitClinicScore(btn) {
      calcClinic();
      var grp = document.getElementById('clinicGroup').value;
      if (!grp) {
        showClinicMsg(false, '⚠️ 請先於計分表右上角選擇本組組別（G01–G06）！');
        document.getElementById('clinicGroup').focus();
        return;
      }
      localStorage.setItem('aimath_gid', grp);
      var oldTxt = btn.innerText;
      btn.disabled = true;
      btn.innerText = '⏳ 正在回傳計分...';
      aimathApi('/api/groups/submit', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          evalType: 'CLINIC',
          targetGroup: grp,
          evaluatorGroup: grp,
          scores: { c01: clinicState.c01, c02: clinicState.c02, c03: clinicState.c03, items: clinicState.items },
          hasPending: false,
          totalScore: clinicState.total,
          mathGate: '待核',
          notes: {}
        })
      }).then(function(r) { return r.json(); }).then(function(d) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        if (!d.ok) {
          showClinicMsg(false, '❌ 提交失敗：' + (d.error || '請稍後再試'));
          return;
        }
        showClinicMsg(true, '✅ 已成功提交【' + grp + '】錯誤診所競賽計分（' + clinicState.total + ' / 18 分）至導師看板！');
      }).catch(function(err) {
        btn.disabled = false;
        btn.innerText = oldTxt;
        showClinicMsg(false, '❌ 網路連線失敗：' + err.message);
      });
    }

    window.addEventListener('DOMContentLoaded', function() {
      calcClinic();
      var savedGid = localStorage.getItem('aimath_gid') || '';
      if (/^G0[1-6]$/.test(savedGid)) {
        document.getElementById('clinicGroup').value = savedGid;
      }
    });
    """

    html = render_page("cases.html", "六組數學教材案例與AI錯誤診所", hero, main_html, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "cases.html").write_text(html, encoding="utf-8")
    print("Generated cases.html successfully.")

if __name__ == "__main__":
    main()
