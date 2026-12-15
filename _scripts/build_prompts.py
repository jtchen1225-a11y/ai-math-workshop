"""
Build prompts.html: Complete P01-P18 AI Math Teaching Prompt Toolkit
verbatim from 03_AI數學教學提示詞工具包_V1.0.docx, with interactive G01-G06 context builder & one-click copy.
"""
import json
from pathlib import Path
from site_common import render_page, res_url

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

GROUP_PRESETS = {
    "G01": {
        "label": "G01 第一組｜初一｜一元一次方程（文具套裝的未知價格）",
        "grade": "初一",
        "topic": "一元一次方程的實際應用（文具套裝的未知價格）",
        "prior": "整數與有理數運算、代數式、等式性質；能用字母表示未知量",
        "diff": "把每套價格與總價混淆；括號展開時漏乘常數項；求得未知數後不代回情境驗算",
        "goal": "O1 能用未知數表示單套與兩套價格並建立一元一次方程；O2 能運用等式性質或分配律求解並代回原式驗算；O3 能解釋解的實際意義並處理筆價或套數改變的情況",
        "summary": "學校義賣預備兩套完全相同的文具，每套包含一本筆記簿（設售價 x 元，x ≥ 0）和一支 3 元的筆，兩套合共 14 元，不設折扣。"
    },
    "G02": {
        "label": "G02 第二組｜初二｜一次函數（哪種單車租借方案更划算？）",
        "grade": "初二",
        "topic": "一次函數的實際應用（哪種單車租借方案更划算？）",
        "prior": "一次函數基本概念、坐標及圖像、代入計算、一元一次方程",
        "diff": "不理解斜率及截距的實際意義；只看基本費作判斷；把圖像交點誤解成其中一式等於零",
        "goal": "O1 能由收費規則建立兩個一次函數並解釋固定費與每小時費率；O2 能以代數及圖像比較兩方案並解釋交點與分段選擇；O3 能在基本費改變時重新作出有理據的租借決策",
        "summary": "方案A：基本費20元、每小時10元（y=20+10x）；方案B：無基本費、每小時15元（y=15x）。定義域 0 ≤ x ≤ 8 小時，按實際時數比例計費，A確認租借後即收基本費。"
    },
    "G03": {
        "label": "G03 第三組｜初三｜二次函數（20米圍欄能圍出多大的花圃？）",
        "grade": "初三",
        "topic": "二次函數的最值應用（20米圍欄能圍出多大的花圃？）",
        "prior": "長方形周長與面積、代數式乘法、二次函數圖像與頂點；已學配方法",
        "diff": "把周長當成兩邊之和（誤寫 20−x）；忽略正邊長實際定義域；配方時括號外負號導致常數項符號錯誤",
        "goal": "O1 能由固定周長建立面積二次函數並寫出實際定義域（0 < x < 10）；O2 能用數值表、圖像或配方法找出頂點及最大面積；O3 能解釋固定周長下正方形面積最大的原因並遷移至新周長",
        "summary": "使用20米圍欄恰好圍成四邊完整的長方形花圃（不靠牆、無缺口）。設一邊為 x 米，另一邊為 (10−x) 米，兩邊須為正實數。"
    },
    "G04": {
        "label": "G04 第四組｜初二｜三角形全等（推算不便直接測量的距離）",
        "grade": "初二",
        "topic": "三角形全等的應用（利用 SAS 推算不便直接測量的距離）",
        "prior": "對頂角相等、三角形對應邊角、SSS／SAS／ASA 等全等判定",
        "diff": "全等式對應頂點順序混亂；把圖形外觀或 AAA 當作全等證據；只寫兩組邊相等而漏寫對頂角夾角",
        "goal": "O1 能從測量情境及示意圖整理已知邊、角與對應頂點關係；O2 能選用 SAS 判定三角形全等並按邏輯順序書寫證明求距離；O3 能辨別條件改變（如 CO≠AO）時原證明失效並提出反例",
        "summary": "平坦地面選取點 O，令 A、O、C 共線（O居中）且 B、O、D 共線（O居中），兩直線不重合。已知 AO=CO=4米，BO=DO=3米，AB=5米，欲證明全等並求不便直接丈量的 CD（圖僅示意，勿量圖取值）。"
    },
    "G05": {
        "label": "G05 第五組｜初二｜統計與概率（攤位轉盤：試驗數據與公平機會）",
        "grade": "初二",
        "topic": "統計相對頻率與理論概率（攤位五區轉盤與公平機會）",
        "prior": "頻數、頻率、分數與百分比；等可能事件的理論概率",
        "diff": "把頻數當作頻率或概率；認為有限試驗頻率必然等於理論概率；誤以為連續出現某結果會改變下一次獨立試驗機會（賭徒謬誤）",
        "goal": "O1 能由模擬試驗頻數計算相對頻率並由等面積扇區計算理論概率；O2 能區分理論概率與試驗頻率並解釋有限樣本隨機波動；O3 能比較不同扇區分配下的獎勵規則並說明等可能與獨立假設",
        "summary": "公平轉盤含5個等面積扇區：藍2區、紅2區、綠1區，每次轉動相互獨立（壓線重轉不計）。40次有效模擬試驗：藍20次、紅12次、綠8次。規則A轉到藍獲獎，規則B轉到紅獲獎。"
    },
    "G06": {
        "label": "G06 第六組｜初三／高一銜接｜數列（火柴棒拼圖與通項公式）",
        "grade": "初三／高一銜接",
        "topic": "數列與圖形規律探索（火柴棒拼圖：從圖形結構走向通項）",
        "prior": "整數運算、代數式、用字母表示規律；知道項、項數及等差的基本意思",
        "diff": "忽略相鄰正方形共用一邊（誤寫 4n）；混淆項數 n 與新增次數 n−1（誤寫 4+3n）；在火柴總數上限問題中直接四捨五入違反整數可行性",
        "goal": "O1 能由單行共邊正方形構造建立數列並指出固定增量 3；O2 能用「首個＋新增」與「水平＋垂直」兩種結構方法推導通項 aₙ=3n+1；O3 能解決火柴數量上限整數限制並遷移至相連正六邊形",
        "summary": "用等長火柴棒拼成單行相連的單位正方形，第一個需4根，之後每個與前一個恰好共用一條完整邊（無其他重合、不分叉）。n 為正整數，aₙ 為 n 個正方形所需總根數。"
    }
}

CORE_PROMPTS = [
    {
        "code": "P01",
        "title": "六要素提示詞與多輪修訂",
        "meta": "模組 01 ｜ 00:19–00:25 個人實作 6 分鐘 ｜ 簡報 7 ｜ 手冊 p.4",
        "when": "第一次生成教學方案，並比較修訂前後差異（個人獨立輸入）。",
        "r1": """你是一名具中學數學教學經驗的教師。
我任教【年級】，準備教授【課題】，課時【40】分鐘。學生已掌握【已有知識】，但可能遇到【理解困難】。本課期望學生能【學習目標】。
請設計：①三項可觀察、可評量的學習目標；②一個有數學意義的生活情境；③五個由淺入深的探究問題；④三種可能的學生錯誤；⑤一項離堂評量。
以表格列出時間、教師活動、學生任務、學習證據。活動須符合學生程度、設備及課時，不需學生使用手機。另附正確答案及必要的推導；如有缺少的資訊，列明假設及待核實事項。""",
        "r2": """請根據原先的教學目標，檢視上文方案的課程適切性、數學準確性、課時及學生獨立思考機會。指出最需改善的三處，說明原因，只修訂有問題的部分。保留已核實的內容，並以「原內容／修訂內容／理由／待教師核實事項」列出差異。""",
        "expected": "生成包含可觀察目標、五層探究問題、三種錯誤預測與離堂評量的教案初稿，並取得一項具體修訂差異表。",
        "verify": "每人保留原提示詞、修訂提示詞及至少一項實際改進；AI 自評不能代替教師獨立驗算。"
    },
    {
        "code": "P02",
        "title": "數學課程與五層探究活動",
        "meta": "模組 02 ｜ 00:53–01:08 小組實作 15 分鐘 ｜ 簡報 14 ｜ 手冊 p.6",
        "when": "生成 15–20 分鐘五層數學探究活動紙（學生版）與教師指引（小組 AI 操作員輸入）。",
        "r1": """你是一名中學數學探究式學習設計專家。根據【年級、課題、已有知識、目標及教材摘要】，設計一項15至20分鐘數學探究活動。
1. 創設有數學意義的情境，列明數據、單位、定義域或適用條件；若是虛構數據，標示為教學模擬。
2. 設計觀察、猜想、建模、驗證、遷移五層問題鏈，每層列出學生任務及預期數學能力；先讓學生獨立思考，再交流。
3. 預測三種可能錯誤，為每種設計不直接透露答案的教師引導問題。
4. 輸出學生活動紙（不附答案）、教師指引（含時間、支架、完整解法與驗證）。不需學生使用手機或AI。
5. 檢查每個問題是否對準學習目標，是否真的要求學生推理，而非僅代入計算。若條件不足，列明待核實處。""",
        "r2": """兩位教師試做後發現【填入試做卡點及原因】。請只修改相關問題或支架，保留原數學模型及已核實答案。列明修改前後差異，重新核對活動時間及正確性。""",
        "expected": "產出不含答案的學生活動紙＋含時間分配、引導支架與完整驗算解答的教師指引。",
        "verify": "組內兩位組員親自模擬學生試做並計時；檢查情境、數學條件與定義域、五層遞進性及 15–20 分鐘可行性；保存初稿與修訂稿。"
    },
    {
        "code": "P03",
        "title": "40 分鐘微型教案與分層工作紙",
        "meta": "模組 03 ｜ 01:30–01:45 小組實作 15 分鐘 ｜ 簡報 19 ｜ 手冊 p.8",
        "when": "將 P02 已核實探究活動納入完整 40 分鐘課堂，並為不同學習需要設計 A/B/C 認知分層工作紙。",
        "r1": """你是一名中學數學教師及差異化教學設計專家。請沿用已完成的【數學探究活動及教師指引】，設計40分鐘微型教案和A4分層工作紙初稿。
教案：列出可觀察學習目標、已有知識、重難點、各環節分鐘數、教師活動、學生任務及形成性評量，總時間必須為40分鐘；保留探究及交流說理時間。
工作紙：A基礎鞏固、B應用提升、C思維拓展，各至少一題；如時間及額度足夠，再擴展至A三題、B三題、C兩題。A提供必要支架；B要求建模或應用；C要求推理、概括或遷移。三層對準同一學習目標，不只是改變數字。
分別輸出學生版及教師版。教師版逐題列知識點、預期能力、答案、完整解法及驗算。標明預計使用時間，課堂僅選做適量題目，其餘可延伸。保留已核實的數學條件，不要求學生使用手機。""",
        "r2": """請檢視【工作紙指定題目】是否與共同目標一致，是否確實具有不同認知要求。將過難或過易之處調整，保留已驗算的題目；標記修改題號及新答案。""",
        "expected": "產出總和恰好 40 分鐘的微型教案（例如導入5＋回顧5＋探究15＋交流8＋分層5＋離堂2）及學生版／教師版分開之 A/B/C 工作紙。",
        "verify": "每位教師貢獻至少一道題；組內先完成 A/B/C 各一題及教師答案，再與相鄰組交換至少一題獨立人工驗算（若 B1 考獨立建模須遮蓋 A1 已給算式）。"
    },
    {
        "code": "P04",
        "title": "模擬錯誤與課堂引導（自編錯誤診所）",
        "meta": "模組 04 ｜ 02:35–02:45 小組實作 10 分鐘 ｜ 簡報 30 ｜ 手冊 p.11",
        "when": "以本組分層工作紙上一道已核實正解的題目設計三種課堂錯誤辨析卡，引導學生自行修正。",
        "r1": """你是一名中學數學教師，協助設計課堂錯誤辨析活動。
題目：【貼上本組工作紙一道題】。已由教師核實的正確解法：【貼上】。學習目標：【貼上】。
請設計三種不同且合理的模擬錯誤解法，例如概念、運算、策略、推理或表達問題（選最符合本題的三類）。每種必須清楚標記為「模擬錯誤」，呈現學生作答步驟或說法。
以表格列出：作答、第一個可觀察的錯誤或不足、可能認知困難（假設）、教師可用的驗證提問、不直接公布答案的引導問題及修正策略。另附正確解法、代入驗算或反例。
不可根據單一作答武斷判定學生能力。若作答證據不足，列出需要進一步了解的事項。學生版與教師解密版分開。""",
        "r2": """請將上述引導問題改為只提供下一步思考線索，不直接透露答案。為每種錯誤加一個檢驗問題，確認原來的錯因假設是否成立。""",
        "expected": "產出同一題的三種不同模擬錯誤作答、待驗證錯因假設、追問與不給答案的引導策略，供模組 05 直接續用。",
        "verify": "清楚標示「模擬錯誤」，嚴格區分可見作答證據與錯因推測；確認正解與反例／代回驗算無誤。"
    },
    {
        "code": "P05",
        "title": "錯因診斷、補救與再次評量",
        "meta": "模組 05 ｜ 03:06–03:18 小組實作 12 分鐘 ｜ 簡報 35 ｜ 手冊 p.13",
        "when": "承接 P04 三種模擬作答（或材料 08 本組模擬作答），建立三列課後學習診斷、引導回饋、有支架補救與無支架再評量。",
        "r1": """你是一名中學數學教師及形成性評量設計助理。
題目及學習目標：【貼上】。教師已核實的答案及解法：【貼上】。三份模擬學生作答：【貼上】。
請為每份作答建立一列學習診斷表：①正誤及具體作答證據；②錯誤類型；③可能錯因（明確標為假設）；④需要進一步追問的問題；⑤一句不直接公布答案的引導式回饋；⑥一道對準相同困難的補救題；⑦一道不直接重複原題、且能獨立檢查改善的再評量題（題幹須明示代入驗算或寫出推理步驟）。
另附所有新題的教師參考答案、完整解法及3分評分標準（例如等價變形1分、求解1分、代入驗算1分）。補救題可提供支架，再評量題撤去支架；兩題須測量相同核心能力。
不可使用真實學生個資，不推斷學生整體能力或人格。若資料不足，明確標記待驗證，並提供所需證據。""",
        "r2": """請檢查上述補救題和再評量題是否測量同一學習困難，是否存在答案洩露或額外不必要難度。只修訂未達標題目，並重新驗算。""",
        "expected": "產出三列學習診斷表及 6 道新題（3 道有支架補救＋3 道無支架再評量）的完整解答與 3 分規準。",
        "verify": "【勘誤 E01】正式支援題統一採 3 分規準且題幹明示驗算；相鄰組互評一列回饋與新題，教師須獨立重算所有新題。"
    },
    {
        "code": "P06",
        "title": "整合教學資源包與三分鐘成果匯報",
        "meta": "模組 06 ｜ 03:20–03:30 小組整合 10 分鐘 ｜ 簡報 37 ｜ 手冊 p.14",
        "when": "整合 P01–P05 已核實成果並找出矛盾缺項、生成 3 分鐘五段匯報提綱（切勿從頭重新生成全部材料！）。",
        "r1": """你是一名資深中學數學教研員。以下是本組已完成的同一課題成果：【貼上教案、探究活動、分層工作紙、錯誤辨析、診斷與補救，或提供本對話中的具體版本】。
請按以下六部分整理索引及必要的銜接：01課程設計（目標、重難點、40分鐘流程）；02探究活動（五層問題及教師指引）；03分層工作紙（A/B/C各至少一題與答案）；04錯誤辨析（三種模擬錯誤、可能錯因及引導）；05學習診斷（三列、回饋、補救、再評量及答案）；06原提示詞、修訂提示詞與人工修改紀錄。
不要重新生成已核實材料，不擅自改變條件或答案。先列出重複、矛盾、缺項、未核實處及修訂建議，依重要性排序。
最後輸出三分鐘匯報提綱：原教學問題30秒、最有價值成果60秒、AI問題45秒、人工修訂30秒、課堂應用15秒。若未提供人工修訂證據，標為待補，不可捏造。""",
        "r2": """依據【同儕或導師實際意見】，只列需修訂的段落與原因，保留版本紀錄。生成下一次課堂實施的具體步驟和一項可收集的學習證據。""",
        "expected": "產出六部分資源包索引、矛盾與待核實清單，以及 30/60/45/30/15 秒五頁匯報講稿提綱。",
        "verify": "對照 A19 數學準確性強制放行表逐項核對；任何未修正數學錯誤或待核項目均須誠實標記，不得直接投入課堂。"
    }
]

EXT_PROMPTS_B = [
    ("P07", "教材分析與教學重難點", "課前新單元備課｜替換參數：【年級／課題／教材摘錄／已學內容】",
     "你是一名中學數學教研員。根據以下教材或課程摘要【貼上】及學生已有知識【貼上】，分析本單元的核心概念、先備知識、概念間的依賴關係、三項可觀察目標與可能的學習難點。以「教材證據／教學目標／重難點／教學建議／評量證據」表格呈現，指出哪些判斷來自教材、哪些只是待驗證假設。不要虛構教材頁碼、課程標準或未提供的內容。",
     "核查：對照實際教材及本校課程要求；由教師確認重難點。"),
    ("P08", "課前診斷與預習任務", "新授課前紙本預習｜替換參數：【年級及課題／目標／先備知識／5至8分鐘】",
     "請為【年級及課題】設計一項5至8分鐘紙本預習任務。目標：【貼上】；學生已有知識：【貼上】。設計2道先備知識診斷題、1道情境觀察題及1道學生自我提問，不提前教授全部新知。學生版不提供答案。教師版附答案、每題所測能力及「不同作答情況→下一節課的教學調整」。若學生作答不足以判斷錯因，列出後續追問。",
     "核查：預習不依賴 AI 帳號；題目能在指定時間完成，答案可驗算。"),
    ("P09", "數學概念可視化（黑板／紙本手繪步驟）", "課中抽象概念教學｜對應簡報 22–24｜替換參數：【數學概念／參數範圍】",
     "請將【數學概念】轉化為教師可在黑板、投影或紙本展示的數學圖像。提供準確的關係式、定義域、坐標軸及單位、必要的關鍵點與數值表。設計兩組控制變量的比較（每次只改一項參數），說明學生應觀察的變化和不變性，並列出三個引導提問及答案。輸出可手繪的步驟，不依賴圖片生成、程式執行或付費工具。若圖像無法由文字確定，明確說明。",
     "核查：例如一次函數要求 k≠0；固定 k 時只有 b 不同才是不重合的平行線；核對坐標、比例及截距。"),
    ("P10", "課堂問題鏈與數學說理", "課中設計提問順序｜對應簡報 24｜替換參數：【課題／已有活動／學習目標】",
     "你是一名中學數學教師。根據【課題、已有活動及學習目標】，設計四個由觀察、比較、解釋至遷移的課堂問題。每題列出等待與交流方式、預期學生回應、可能錯誤、教師追問及判斷理解的證據。避免只問「明白嗎」或要求單純背誦。至少一題要求學生用式子、圖像或反例支持結論。附教師參考解答及必要條件，不直接在學生問題中洩露答案。",
     "核查：提問真正要求說理；追問不替學生完成論證。"),
    ("P11", "一題多解與解法比較", "課中例題講評｜替換參數：【原題／教師核實解法／學生已學方法】",
     "請分析以下數學題【貼上題目】及教師已核實的解法【貼上】。在學生已掌握的知識【貼上】範圍內，提供兩至三種真正不同的解題方法；若只有一種合理方法，不勉強創造。逐一列明推導、適用條件、核心思想及驗算。比較各方法的效率、理解價值與可能錯誤，設計一個讓學生解釋不同解法為何等價的問題。不要引入未學定理而不說明。",
     "核查：圖解與代數解相互印證；近似讀圖不得冒充精確證明。"),
    ("P12", "變式教學與概念遷移", "鞏固或拓展｜替換參數：【已核實原題／學習目標】",
     "請以【已核實原題】為基礎，設計三道變式：第一題只改變數值以鞏固方法；第二題改變問題呈現或條件，要求辨識不變的數學關係；第三題要求推理、反例或概括。每次只改有教學意義的因素，清楚標明「變甚麼／不變甚麼／預期學生理解」。附每題完整解法、適用條件、答案與驗算，確保沒有因修改條件而令題目無解或超出課程；若有意設計無解題，須標明教學目的。",
     "核查：確認定義域與參數範圍；交點超出定義域時不能套用原決策。"),
    ("P13", "小測命題與評分標準", "課後小測｜替換參數：【課題／學習目標／已學內容／題量／分數／分鐘】",
     "你是一名中學數學命題助理。根據【課題、學習目標、已學內容】，設計【題量】題、總分【分數】、時間【分鐘】的小測。先列命題藍圖（題號、知識點、認知要求、分值及預計時間），再生成學生卷及獨立教師卷。涵蓋基本理解、應用及至少一道說理題；若題量不足，說明取捨。教師卷附完整解法、逐步給分、可接受替代方法與常見錯誤。逐題檢查條件、答案、單位與分值總和；不要聲稱試題難度已經實測。",
     "核查：題型和分值由教師決定；獨立驗算、試做時間及評分一致性。"),
    ("P14", "教學反思與下一輪改進", "課後教研｜替換參數：【教學目標／實際實施紀錄／合規匿名或模擬證據】",
     "你是一名數學教研員。以下為我的教學目標【貼上】、實際實施紀錄【貼上】及可分享的學習證據【貼上】。請分開呈現事實與推測：哪些目標有證據支持、哪些尚未確認？哪個環節可能需要改進？列出兩項最值得優化的策略，每項包括具體調整、預期學生表現及下一輪收集的證據。保留原有有效設計；不得捏造學生表現、因果效果或課堂觀察。輸出一頁教研反思及改進行動表。",
     "核查：單次課堂資料不能證明 AI 提高學習成效；缺證據須標記。")
]

EXT_PROMPTS_C = [
    ("P15", "數學內容獨立核查", "所有試題及工作紙使用前必用｜替換參數：【題目及條件／AI原答案】",
     "請先不依賴下列原答案，獨立求解【題目及條件】；再與AI原答案【貼上】比較。逐題檢查定義域、隱含條件、計算、推導、單位、圖像及結論是否一致。若可行，提供另一種驗證方式（代入、反例、數值檢查或邏輯推導）。輸出「題號／原答案／獨立解法／差異／修訂建議／仍待人工核實」。區分正確、需修訂、資料不足；不要把AI自我核查當作已經通過人工驗證。",
     "核查：教師必須親自獨立重算；開放題明列可接受答案及評分條件。"),
    ("P16", "局部修訂與版本差異", "避免整份重做｜替換參數：【指定段落或題號／具體要求／不可變更內容】",
     "請只修訂【指定段落、題號或錯誤】，修訂目標為【具體要求】。不可變更【已核實的數值、答案、學習目標、課時及版面結構】；如確實必須變更，先列原因及影響，不擅自修改。輸出「原內容／修訂內容／理由／受影響的相關內容／待核實事項」。如需更新教師答案或評分標準，僅更新受影響部分並重新驗算。最後列版本號建議及教師應核對的三項重點。",
     "核查：檢查修改是否連動影響其他頁、圖像、答案或評分；人工記錄修改人及理由。"),
    ("P17", "對話續接與免費平台額度節省（500字交接摘要）", "換平台、額度將盡或對話過長時使用",
     "請根據本對話中已確認的內容，整理一份不超過500字的教學任務交接摘要。必須保留年級、課題、課時、學習目標、數學條件及已核實的答案；列出已完成成果、待核實或未完成項目、下一步唯一任務。不要重新生成整份教案，不要加入未提供的資訊。若摘要長度不足以保留必要條件，優先保留數學條件及答案，並註明需另貼完整材料。",
     "核查：摘要不能替代完整題目；確認轉貼至新對話後沒有遺漏定義域與必要數據。"),
    ("P18", "兩星期教學遷移與重用（D+14）", "培訓後在其他班級或新課題實施時使用",
     "請根據已核查的教學資源【貼上】及下一次教學情境【年級、課題、已有知識、課時、設備】，制定可行的課堂遷移方案。列出哪些教學設計可直接保留、哪些需要重新調整、哪些數學內容須再次驗算。提出一項小規模實施任務、一項可觀察學習證據及一份簡短教師反思記錄模板。不要虛構實施結果；若沒有合規資料，只使用模擬案例。",
     "核查：記錄實施日期、課題、人工修改及實際學習證據；不用滿意度代替學習成效。")
]

EXTRA_CSS = """
.builder-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
  margin-bottom: 12px;
}
.form-field label {
  display: block;
  font-size: 0.86rem;
  font-weight: 700;
  color: var(--brand);
  margin-bottom: 4px;
}
.form-field input, .form-field textarea, .form-field select {
  width: 100%;
  padding: 9px 11px;
  border: 1px solid var(--line);
  border-radius: 8px;
  font-family: inherit;
  font-size: 0.94rem;
  background: #FFFFFF;
  color: var(--text);
}
@media (max-width: 640px) {
  .builder-grid {
    grid-template-columns: 1fr;
  }
}
"""

def render_core_cards() -> str:
    blocks = []
    for p in CORE_PROMPTS:
        c = p["code"]
        blocks.append(f"""
        <div class="card" id="{c}" style="margin-bottom:18px;">
          <div class="time-badge">{c} ｜ {p["meta"]}</div>
          <h3>{c} · {p["title"]}</h3>
          <p class="muted"><strong>使用時機與輸入者：</strong>{p["when"]}</p>

          <div class="prompt">
            <div class="prompt-header">
              <span>{c} 第一輪生成提示詞（複製後替換【方括號參數】）</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('pr-{c}-r1', this)">複製第一輪提示詞</button>
            </div>
            <pre id="pr-{c}-r1">{p["r1"]}</pre>
          </div>

          <div class="prompt" style="background:#1A3547;">
            <div class="prompt-header">
              <span>{c} 第二輪局部修訂提示詞（檢視初稿／試做後貼入）</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('pr-{c}-r2', this)">複製第二輪修訂詞</button>
            </div>
            <pre id="pr-{c}-r2">{p["r2"]}</pre>
          </div>

          <div class="two-col">
            <div class="out" style="margin:0;"><strong>預期結果：</strong>{p["expected"]}</div>
            <div class="check" style="margin:0;"><strong>教師核查底線：</strong>{p["verify"]}</div>
          </div>
        </div>
        """)
    return "\n".join(blocks)

def render_ext_cards(items, prefix) -> str:
    blocks = []
    for code, title, when, body, verify in items:
        blocks.append(f"""
        <div class="card" id="{code}">
          <span class="role-tag role-participant">{code} · {prefix}</span>
          <h3>{title}</h3>
          <p class="muted" style="font-size:0.9rem;">{when}</p>
          <div class="prompt">
            <div class="prompt-header">
              <span>{code} 可複製提示詞正文</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('pr-{code}', this)">複製 {code}</button>
            </div>
            <pre id="pr-{code}">{body}</pre>
          </div>
          <div class="check" style="margin:0;font-size:0.9rem;"><strong>{verify}</strong></div>
        </div>
        """)
    return "\n".join(blocks)

def main():
    docx_url = res_url("resources/02_participant/03_AI數學教學提示詞工具包_V1.0.docx")
    presets_json = json.dumps(GROUP_PRESETS, ensure_ascii=False)

    hero = f"""
      <span class="hero-eyebrow">PROMPT TOOLKIT · 材料 03 完整 18 套模板線上版</span>
      <h1>AI 數學教學提示詞工具包（P01–P18 一鍵複製）</h1>
      <p class="lead">先建立六要素教學情境，再複製提示詞貼入免費文字 AI 平台。內建 G01–G06 六組案例參數一鍵帶入器，涵蓋現場六項核心任務（P01–P06）、日常教學延伸（P07–P14）與獨立驗算遷移（P15–P18）。</p>
      <div class="hero-actions">
        <a class="btn btn-primary" href="#context-builder">⚡ 六要素共用情境產生器</a>
        <a class="btn btn-accent" href="#core-prompts">A. 核心任務 P01–P06</a>
        <a class="btn btn-outline-light" href="#ext-b">B. 日常延伸 P07–P14</a>
        <a class="btn btn-outline-light" href="#ext-c">C. 驗算重用 P15–P18</a>
        <a class="btn btn-outline-light" href="{docx_url}" download>⬇ 下載 03 工具包 DOCX</a>
      </div>
    """

    main_html = f"""
      <section class="block" id="context-builder">
        <div class="section-head">
          <span class="section-kicker">SHARED CONTEXT CARD · 六要素共用情境卡產生器</span>
          <h2>一鍵套用 G01–G06 組別案例（或填入本校課題）</h2>
          <p class="muted">開啟新對話或跨平台續接時，先選擇組別（或自行修改下方欄位），即可一鍵複製完整的「六要素共用情境卡」貼給 AI：</p>
        </div>
        <div class="card-strong">
          <div class="form-field" style="margin-bottom:12px;">
            <label for="groupPresetSelect">快速載入工作坊六組預設案例：</label>
            <select id="groupPresetSelect" onchange="applyGroupPreset(this.value)">
              <option value="G02">G02 第二組｜初二｜一次函數（哪種單車租借方案更划算？・全場示範）</option>
              <option value="G01">G01 第一組｜初一｜一元一次方程（文具套裝的未知價格）</option>
              <option value="G03">G03 第三組｜初三｜二次函數（20米圍欄能圍出多大的花圃？）</option>
              <option value="G04">G04 第四組｜初二｜三角形全等（推算不便直接測量的距離）</option>
              <option value="G05">G05 第五組｜初二｜統計與概率（攤位轉盤：試驗數據與公平機會）</option>
              <option value="G06">G06 第六組｜初三／高一銜接｜數列（火柴棒拼圖與通項公式）</option>
            </select>
          </div>
          <div class="builder-grid">
            <div class="form-field">
              <label for="ctxGrade">年級與課時</label>
              <input type="text" id="ctxGrade" oninput="updateContextCard()" value="初二（40分鐘課堂）">
            </div>
            <div class="form-field">
              <label for="ctxTopic">數學課題</label>
              <input type="text" id="ctxTopic" oninput="updateContextCard()" value="一次函數的實際應用">
            </div>
            <div class="form-field">
              <label for="ctxPrior">學生已有先備知識</label>
              <input type="text" id="ctxPrior" oninput="updateContextCard()">
            </div>
            <div class="form-field">
              <label for="ctxDiff">常見理解困難（待驗證假設）</label>
              <input type="text" id="ctxDiff" oninput="updateContextCard()">
            </div>
          </div>
          <div class="form-field" style="margin-bottom:10px;">
            <label for="ctxSummary">教材情境與數學條件摘要（不含真實學生個資）</label>
            <textarea id="ctxSummary" rows="2" oninput="updateContextCard()"></textarea>
          </div>
          <div class="form-field" style="margin-bottom:10px;">
            <label for="ctxGoal">可觀察學習目標（O1–O3）</label>
            <textarea id="ctxGoal" rows="2" oninput="updateContextCard()"></textarea>
          </div>

          <div class="prompt" style="margin-bottom:0;">
            <div class="prompt-header">
              <span>自動組裝｜六要素共用情境卡（可直接複製貼入新對話首段）</span>
              <button type="button" class="copy-btn" onclick="copyTextFromId('generatedContextPre', this)">📋 複製六要素共用情境卡</button>
            </div>
            <pre id="generatedContextPre"></pre>
          </div>
        </div>
      </section>

      <section class="block" id="core-prompts">
        <div class="section-head">
          <span class="section-kicker">PART A · 工作坊現場同步操作（00:00–04:00）</span>
          <h2>六項核心實作提示詞（P01–P06）</h2>
          <p class="muted">共同規則：只用可分享教材與模擬學生資料；先保存初稿、再局部修訂；所有 AI 數學條件與解答均須教師獨立驗算。</p>
        </div>
        {render_core_cards()}
      </section>

      <section class="block" id="ext-b">
        <div class="section-head">
          <span class="section-kicker">PART B · 日常教學延伸（課後自主選用，不佔 240 分鐘）</span>
          <h2>備課、課堂可視化、說理提問、命題與教研（P07–P14）</h2>
        </div>
        <div class="grid-2">
          {render_ext_cards(EXT_PROMPTS_B, "日常教學延伸")}
        </div>
      </section>

      <section class="block" id="ext-c">
        <div class="section-head">
          <span class="section-kicker">PART C · 品質核查、免費平台節流與教學遷移</span>
          <h2>獨立驗算、局部修訂、對話交接與兩星期遷移（P15–P18）</h2>
        </div>
        <div class="grid-2">
          {render_ext_cards(EXT_PROMPTS_C, "品質與重用")}
        </div>
      </section>
    """

    extra_js = f"""
    var GROUP_PRESETS = {presets_json};
    function updateContextCard() {{
      var g = document.getElementById('ctxGrade').value.trim();
      var t = document.getElementById('ctxTopic').value.trim();
      var pr = document.getElementById('ctxPrior').value.trim();
      var df = document.getElementById('ctxDiff').value.trim();
      var sm = document.getElementById('ctxSummary').value.trim();
      var gl = document.getElementById('ctxGoal').value.trim();
      var out = [
        "【六要素共用情境卡】",
        "角色 Role：你是一名中學數學教師及課程設計助理。",
        "情境 Context：年級與課時：" + g + "；課題：" + t + "。教材與條件摘要：" + sm + " 學生已有知識：" + pr + "。可能理解困難（待驗證假設）：" + df + "。",
        "目標 Goal：" + gl + "。",
        "任務 Task：請依我接下來貼入的具體教學任務指令執行，沿用上述已確認的數學條件。",
        "限制 Constraints：符合上述課時與學生程度，提供適度學習支架；課堂實施不需學生使用手機、AI帳號或付費軟件；只使用教學模擬資料。",
        "輸出 Output：以繁體中文輸出，數學符號與定義域清晰，學生版與教師參考答案（含完整解法與驗算）分開。若缺少必要條件，請先指出缺口，不虛構課程標準或數據。"
      ].join("\\n");
      document.getElementById('generatedContextPre').innerText = out;
    }}
    function applyGroupPreset(code) {{
      var p = GROUP_PRESETS[code];
      if (!p) return;
      document.getElementById('ctxGrade').value = p.grade + "（40分鐘課堂）";
      document.getElementById('ctxTopic').value = p.topic;
      document.getElementById('ctxPrior').value = p.prior;
      document.getElementById('ctxDiff').value = p.diff;
      document.getElementById('ctxSummary').value = p.summary;
      document.getElementById('ctxGoal').value = p.goal;
      updateContextCard();
    }}
    window.addEventListener('DOMContentLoaded', function() {{
      applyGroupPreset('G02');
    }});
    """

    html = render_page("prompts.html", "AI數學教學提示詞工具包 P01-P18", hero, main_html, extra_css=EXTRA_CSS, extra_js=extra_js, wide=True)
    (PROJECT_ROOT / "prompts.html").write_text(html, encoding="utf-8")
    print("Generated prompts.html successfully.")

if __name__ == "__main__":
    main()
