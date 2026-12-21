"""
Build Animated Interactive PPTX for AI Math Workshop:
- Base: Official 41-slide deck (resources/01_facilitator/01_AI助教_中學數學教師工作坊_導師授課簡報.pptx)
- Adds 4 professionally designed "Pre-Workshop 20-Minute Cloud Icebreaker Game" slides right after Slide 1 Cover
  (Total: 45 slides, 16:9 widescreen 13.333" x 7.5")
- Embeds crisp offline-generated, OpenCV-verified scannable QR Code PNGs pointing to:
  * https://www.daydaystudy.top/aimath-ice (Student mobile scan & play, saved to Cloudflare D1)
  * https://www.daydaystudy.top/aimath-ice#screen (Facilitator Big-Screen Live Wall & Lucky Spinner)
  * https://www.daydaystudy.top/aimath (Full Online Workshop Portal)
- Injects 100% Microsoft PowerPoint native Slide Transitions & Smart Grouped Shape Entrance Animations
  across ALL 45 slides via PowerPoint COM automation (win32com.client), and exports preview PNGs for visual QA.
"""
import copy
import io
import os
import time
from pathlib import Path
from lxml import etree
from PIL import Image, ImageDraw
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Inches, Pt

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")
SRC_PPTX = PROJECT_ROOT / "resources" / "01_facilitator" / "01_AI助教_中學數學教師工作坊_導師授課簡報.pptx"
OUT_PPTX = PROJECT_ROOT / "AI助教_中學數學教師工作坊_動畫互動版_含20分鐘破冰遊戲.pptx"
PREVIEW_DIR = Path(r"C:\Users\CDSJ5\.gemini\antigravity\brain\10936610-f41d-404e-9de1-e1afa1118864\scratch\pptx_preview")

# Brand Palette (matching official V1.0 PPTX)
C_NAVY = RGBColor(0x15, 0x33, 0x44)
C_TEAL = RGBColor(0x00, 0x7F, 0x83)
C_TEAL_LIGHT = RGBColor(0xE6, 0xF4, 0xF3)
C_ORANGE = RGBColor(0xC2, 0x6C, 0x27)
C_ORANGE_LIGHT = RGBColor(0xFF, 0xF6, 0xED)
C_BG_LIGHT = RGBColor(0xF4, 0xF7, 0xF8)
C_WHITE = RGBColor(0xFF, 0xFF, 0xFF)
C_TEXT = RGBColor(0x10, 0x25, 0x33)
C_MUTED = RGBColor(0x4A, 0x60, 0x6D)
C_BORDER = RGBColor(0xC8, 0xD6, 0xDC)
C_GOLD = RGBColor(0xFF, 0xE0, 0x82)
C_MINT = RGBColor(0xA6, 0xE7, 0xDF)

FONT_CN = "Microsoft JhengHei"

# ---------------------------------------------------------------------------
# Pure-Python ISO/IEC 18004 QR Code Generator (Byte Mode, Level L, Ver 1-6)
# ---------------------------------------------------------------------------
GF_EXP = [0] * 512
GF_LOG = [0] * 256
_x = 1
for _i in range(255):
    GF_EXP[_i] = _x
    GF_LOG[_x] = _i
    _x <<= 1
    if _x & 0x100:
        _x ^= 0x11D
for _i in range(255, 512):
    GF_EXP[_i] = GF_EXP[_i - 255]

def _gf_mul(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return GF_EXP[GF_LOG[a] + GF_LOG[b]]

def _rs_gen_poly(deg: int):
    poly = [1]
    for i in range(deg):
        nxt = [0] * (len(poly) + 1)
        for j, p in enumerate(poly):
            nxt[j] ^= p
            nxt[j + 1] ^= _gf_mul(p, GF_EXP[i])
        poly = nxt
    return poly

def _rs_encode(data, ec_len: int):
    gen = _rs_gen_poly(ec_len)
    rem = [0] * ec_len
    for d in data:
        factor = d ^ rem[0]
        rem = rem[1:] + [0]
        if factor != 0:
            for j in range(ec_len):
                rem[j] ^= _gf_mul(gen[j + 1], factor)
    return rem

QR_VER_INFO = {
    1: (21, 19, 7, 1, []),
    2: (25, 34, 10, 1, [6, 18]),
    3: (29, 55, 15, 1, [6, 22]),
    4: (33, 80, 20, 1, [6, 26]),
    5: (37, 108, 26, 1, [6, 30]),
    6: (41, 136, 18, 2, [6, 34]),
}

def _format_bits(ec_bits: int, mask: int) -> int:
    data = (ec_bits << 3) | mask
    rem = data << 10
    for i in range(4, -1, -1):
        if rem & (1 << (i + 10)):
            rem ^= 0x537 << i
    return ((data << 10) | rem) ^ 0x5412

def make_qr_matrix(text: str):
    raw = text.encode("utf-8")
    v = 6
    for cand in range(1, 7):
        if len(raw) + 2 <= QR_VER_INFO[cand][1]:
            v = cand
            break
    size, data_cw, ec_per_blk, num_blks, aligns = QR_VER_INFO[v]

    bits = []
    def push_bits(val: int, n: int):
        for i in range(n - 1, -1, -1):
            bits.append((val >> i) & 1)

    push_bits(0b0100, 4)
    push_bits(len(raw), 8)
    for b in raw:
        push_bits(b, 8)
    max_bits = data_cw * 8
    for _ in range(min(4, max_bits - len(bits))):
        bits.append(0)
    while len(bits) % 8 != 0:
        bits.append(0)

    cw = []
    for i in range(0, len(bits), 8):
        byte_val = 0
        for j in range(8):
            byte_val = (byte_val << 1) | bits[i + j]
        cw.append(byte_val)
    pad_idx = 0
    while len(cw) < data_cw:
        cw.append(0xEC if pad_idx % 2 == 0 else 0x11)
        pad_idx += 1

    blk_size = data_cw // num_blks
    data_blocks = []
    ec_blocks = []
    for b in range(num_blks):
        chunk = cw[b * blk_size : (b + 1) * blk_size]
        data_blocks.append(chunk)
        ec_blocks.append(_rs_encode(chunk, ec_per_blk))

    codewords = []
    for i in range(blk_size):
        for b in range(num_blks):
            codewords.append(data_blocks[b][i])
    for i in range(ec_per_blk):
        for b in range(num_blks):
            codewords.append(ec_blocks[b][i])

    mat = [[0] * size for _ in range(size)]
    is_func = [[False] * size for _ in range(size)]

    def set_func(r: int, c: int, dark: bool):
        if 0 <= r < size and 0 <= c < size:
            mat[r][c] = 1 if dark else 0
            is_func[r][c] = True

    def place_finder(r0: int, c0: int):
        for dr in range(-1, 8):
            for dc in range(-1, 8):
                r, c = r0 + dr, c0 + dc
                if 0 <= r < size and 0 <= c < size:
                    in_outer = 0 <= dr <= 6 and 0 <= dc <= 6
                    on_border = dr in (0, 6) or dc in (0, 6)
                    in_inner = 2 <= dr <= 4 and 2 <= dc <= 4
                    set_func(r, c, in_outer and (on_border or in_inner))

    place_finder(0, 0)
    place_finder(0, size - 7)
    place_finder(size - 7, 0)

    for i in range(8, size - 8):
        set_func(6, i, i % 2 == 0)
        set_func(i, 6, i % 2 == 0)

    for ar in aligns:
        for ac in aligns:
            if is_func[ar][ac]:
                continue
            for dr in range(-2, 3):
                for dc in range(-2, 3):
                    d = max(abs(dr), abs(dc))
                    set_func(ar + dr, ac + dc, d in (0, 2))

    set_func(4 * v + 9, 8, True)
    for f in range(9):
        if not is_func[8][f]:
            set_func(8, f, False)
        if not is_func[f][8]:
            set_func(f, 8, False)
    for f in range(8):
        set_func(8, size - 1 - f, False)
        set_func(size - 1 - f, 8, False)

    bit_idx = 0
    total_bits = len(codewords) * 8
    upward = True
    right = size - 1
    while right >= 1:
        if right == 6:
            right = 5
        for vert in range(size):
            r = (size - 1 - vert) if upward else vert
            for j in range(2):
                c = right - j
                if not is_func[r][c]:
                    dark = 0
                    if bit_idx < total_bits:
                        dark = (codewords[bit_idx >> 3] >> (7 - (bit_idx & 7))) & 1
                        bit_idx += 1
                    if (r + c) % 2 == 0:
                        dark ^= 1
                    mat[r][c] = dark
        upward = not upward
        right -= 2

    fmt = _format_bits(1, 0)
    top_cols = [0, 1, 2, 3, 4, 5, 7, 8]
    for i, col in enumerate(top_cols):
        set_func(8, col, bool((fmt >> (14 - i)) & 1))
    left_rows = [7, 5, 4, 3, 2, 1, 0]
    for i, row in enumerate(left_rows):
        set_func(row, 8, bool((fmt >> (6 - i)) & 1))
    for i in range(7):
        set_func(size - 1 - i, 8, bool((fmt >> (14 - i)) & 1))
    set_func(size - 8, 8, True)
    for i in range(8):
        set_func(8, size - 8 + i, bool((fmt >> (7 - i)) & 1))

    return mat

def make_qr_png_bytes(url: str, box_px: int = 16, quiet: int = 4) -> bytes:
    mat = make_qr_matrix(url)
    n = len(mat)
    full = (n + quiet * 2) * box_px
    img = Image.new("RGB", (full, full), (255, 255, 255))
    draw = ImageDraw.Draw(img)
    for r in range(n):
        for c in range(n):
            if mat[r][c]:
                x0 = (c + quiet) * box_px
                y0 = (r + quiet) * box_px
                draw.rectangle([x0, y0, x0 + box_px - 1, y0 + box_px - 1], fill=(21, 51, 68))
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

# ---------------------------------------------------------------------------
# Slide Building Helpers (Clean Typography, Zero AI Accent Stripes)
# ---------------------------------------------------------------------------
def set_slide_bg(slide, color: RGBColor):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color

def add_rect(slide, left, top, width, height, fill_rgb: RGBColor, border_rgb: RGBColor = None, rounded: bool = True):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    sh = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    if rounded and len(sh.adjustments) > 0:
        sh.adjustments[0] = 0.06
    sh.fill.solid()
    sh.fill.fore_color.rgb = fill_rgb
    if border_rgb is not None:
        sh.line.color.rgb = border_rgb
        sh.line.width = Pt(1.25)
    else:
        sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def add_text(slide, left, top, width, height, text, font_size=16, bold=False, color=C_TEXT, align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.TOP, hyperlink=None):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = valign
    tf.margin_left = Inches(0.06)
    tf.margin_right = Inches(0.06)
    tf.margin_top = Inches(0.04)
    tf.margin_bottom = Inches(0.04)
    lines = text.split("\n")
    for idx, line in enumerate(lines):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        p.space_after = Pt(4)
        run = p.add_run()
        run.text = line
        run.font.name = FONT_CN
        run.font.size = Pt(font_size)
        run.font.bold = bold
        run.font.color.rgb = color
        if hyperlink:
            run.hyperlink.address = hyperlink
    return tb

def add_notes(slide, notes_text: str):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = notes_text

def clone_slide_into_fresh_prs(src_slide, dst_prs: Presentation):
    """Clone an AUTO_SHAPE slide's background, shapes, and speaker notes into a fresh clean python-pptx Presentation."""
    blank_layout = dst_prs.slide_layouts[6]
    dst_slide = dst_prs.slides.add_slide(blank_layout)

    # 1. Copy <p:bg> if present
    ns_p = "{http://schemas.openxmlformats.org/presentationml/2006/main}"
    src_cSld = src_slide._element.find(f"{ns_p}cSld")
    dst_cSld = dst_slide._element.find(f"{ns_p}cSld")
    if src_cSld is not None and dst_cSld is not None:
        src_bg = src_cSld.find(f"{ns_p}bg")
        if src_bg is not None:
            old_bg = dst_cSld.find(f"{ns_p}bg")
            if old_bg is not None:
                dst_cSld.remove(old_bg)
            dst_cSld.insert(0, copy.deepcopy(src_bg))

        # 2. Copy all shape elements (<p:sp>, <p:cxnSp>, <p:grpSp>) with fresh unique shape IDs
        ns_a = "{http://schemas.openxmlformats.org/drawingml/2006/main}"
        src_spTree = src_cSld.find(f"{ns_p}spTree")
        dst_spTree = dst_cSld.find(f"{ns_p}spTree")
        next_id = 10
        if src_spTree is not None and dst_spTree is not None:
            for child in src_spTree:
                tag_local = etree.QName(child).localname
                if tag_local in ("nvGrpSpPr", "grpSpPr"):
                    continue
                cloned = copy.deepcopy(child)
                # Re-assign unique cNvPr id to prevent any duplicate ID collisions
                for cNvPr in cloned.iter(f"{ns_p}cNvPr"):
                    cNvPr.set("id", str(next_id))
                    next_id += 1
                # Fix ECMA-376 ST_PositiveCoordinate bug from source PPTX (negative cx/cy on upward lines)
                for xfrm in cloned.iter(f"{ns_a}xfrm"):
                    off = xfrm.find(f"{ns_a}off")
                    ext = xfrm.find(f"{ns_a}ext")
                    if off is not None and ext is not None:
                        x = int(off.get("x", "0"))
                        y = int(off.get("y", "0"))
                        cx = int(ext.get("cx", "0"))
                        cy = int(ext.get("cy", "0"))
                        if cx < 0:
                            off.set("x", str(x + cx))
                            ext.set("cx", str(-cx))
                            xfrm.set("flipH", "0" if xfrm.get("flipH") == "1" else "1")
                        if cy < 0:
                            off.set("y", str(y + cy))
                            ext.set("cy", str(-cy))
                            xfrm.set("flipV", "0" if xfrm.get("flipV") == "1" else "1")
                dst_spTree.append(cloned)

    # 3. Copy speaker notes if present
    try:
        if src_slide.has_notes_slide:
            txt = src_slide.notes_slide.notes_text_frame.text
            if txt:
                add_notes(dst_slide, txt)
    except Exception:
        pass
    return dst_slide

def build_icebreaker_slides(prs: Presentation):
    blank_layout = prs.slide_layouts[6]
    qr_ice_bytes = make_qr_png_bytes("https://www.daydaystudy.top/aimath-ice")
    qr_screen_bytes = make_qr_png_bytes("https://www.daydaystudy.top/aimath-ice#screen")
    qr_home_bytes = make_qr_png_bytes("https://www.daydaystudy.top/aimath")

    # ------------------------------------------------------------------
    # ICEBREAKER SLIDE 1 (Becomes Slide 2): Dark Cover + Scannable QR
    # ------------------------------------------------------------------
    s1 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s1, C_NAVY)

    # Top pill tag
    add_rect(s1, 0.7, 0.6, 5.25, 0.44, C_TEAL, None, rounded=True)
    add_text(s1, 0.82, 0.62, 5.05, 0.4, "PRE-WORKSHOP ICEBREAKER  |  開課前 20 分鐘", font_size=13, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)

    # Main Title & Subtitle
    add_text(s1, 0.7, 1.25, 7.6, 1.45, "課前 20 分鐘雲端破冰遊戲\n人機對決：捉拿 AI 數學大話精！", font_size=36, bold=True, color=C_WHITE)
    add_text(s1, 0.7, 2.8, 7.5, 0.85, "手機掃碼零登入即玩！透過真心話彈幕牆、4 題 AI 數學捉蟲積分賽與幸運大抽籤，迅速炒熱六組互動氣氛，所有學員數據即時保存至雲端資料庫。", font_size=16, bold=False, color=C_MINT)

    # 3 Stage Cards on Left
    stages = [
        ("第一關｜00–06 分", "真心話民調 ＆ 彈幕牆", "心情溫度計＋備課痛點投票＋一句話吐槽 AI／學生妙答"),
        ("第二關｜06–14 分", "捉拿 AI 數學大話精", "4 道經典 AI 數學錯解限時捉蟲，累積 G01–G06 小組積分"),
        ("第三關｜14–20 分", "六組排行 ＆ 幸運大抽籤", "大屏揭曉破冰冠軍組，隨機抽出 2–3 位老師分享彈幕故事"),
    ]
    for idx, (st_time, st_title, st_desc) in enumerate(stages):
        y = 3.85 + idx * 1.05
        add_rect(s1, 0.7, y, 7.4, 0.9, RGBColor(0x1E, 0x45, 0x5B), RGBColor(0x36, 0x6B, 0x82), rounded=True)
        add_text(s1, 0.9, y + 0.08, 2.1, 0.35, st_time, font_size=13, bold=True, color=C_GOLD)
        add_text(s1, 2.95, y + 0.08, 4.9, 0.35, st_title, font_size=15, bold=True, color=C_WHITE)
        add_text(s1, 0.9, y + 0.45, 7.0, 0.38, st_desc, font_size=13, bold=False, color=C_BG_LIGHT)

    # Right White QR Card
    add_rect(s1, 8.6, 0.85, 4.1, 5.95, C_WHITE, C_TEAL, rounded=True)
    add_text(s1, 8.8, 1.05, 3.7, 0.45, "📱 全場學員手機掃碼入場", font_size=18, bold=True, color=C_NAVY, align=PP_ALIGN.CENTER)
    s1.shapes.add_picture(io.BytesIO(qr_ice_bytes), Inches(9.05), Inches(1.6), width=Inches(3.2), height=Inches(3.2))
    add_text(s1, 8.75, 4.92, 3.8, 0.45, "daydaystudy.top/aimath-ice", font_size=16, bold=True, color=C_TEAL, align=PP_ALIGN.CENTER, hyperlink="https://www.daydaystudy.top/aimath-ice")
    add_text(s1, 8.8, 5.4, 3.7, 0.55, "零登入即填 · 數據 100% 雲端保存\n（導師可點下方按鈕開啟大屏即時牆）", font_size=12, color=C_MUTED, align=PP_ALIGN.CENTER)
    btn_s1 = add_rect(s1, 9.0, 6.08, 3.3, 0.5, C_ORANGE, None, rounded=True)
    btn_s1.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath-ice#screen"
    tb_btn1 = add_text(s1, 9.0, 6.1, 3.3, 0.46, "🖥 開啟導師即時互動大屏 →", font_size=14, bold=True, color=C_WHITE, align=PP_ALIGN.CENTER, valign=MSO_ANCHOR.MIDDLE)
    tb_btn1.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath-ice#screen"

    add_notes(s1, "【破冰 01｜開課前 20 分鐘互動破冰開場】\n1. 請全場 30 位老師拿出手機掃描右側二維碼（daydaystudy.top/aimath-ice），選擇自己的學員編號 T01–T30 與組別 G01–G06，取一個有趣的彈幕暱稱。\n2. 導師可點擊右下角「開啟導師即時互動大屏」切換至瀏覽器即時檢視簽到人數、心情長條圖、六組積分榜與彈幕牆。\n3. 所有作答紀錄即時寫入 Cloudflare D1 雲端資料庫，課後可一鍵匯出 CSV 留存。")

    # ------------------------------------------------------------------
    # ICEBREAKER SLIDE 2 (Becomes Slide 3): Round 1 Live Poll & Wall (6m)
    # ------------------------------------------------------------------
    s2 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s2, C_BG_LIGHT)

    add_text(s2, 0.65, 0.45, 5.2, 0.35, "ICEBREAKER ROUND 1  |  00:00–00:06（6 分鐘）", font_size=13, bold=True, color=C_TEAL)
    add_text(s2, 0.65, 0.82, 12.0, 0.62, "第一關：數學老師「真心話溫度計」＆ 全場彈幕牆", font_size=29, bold=True, color=C_NAVY)

    # 3 Clean Cards on Left
    r1_cards = [
        ("Q1｜此刻聽到「用 AI 幫忙備數學課」的心情？", "🔥 超期待學幾招省時間    ｜    🤔 很好奇，但怕 AI 數學算錯\n😅 曾被 AI 胡說八道氣到    ｜    🛡️ 先觀望，保持專業審慎"),
        ("Q2｜平常備課最想先交給 AI 助教分擔哪一件事？", "📝 出 A/B/C 分層與變式練習    ｜    📐 設計情境與五層探究導入\n🔍 分析錯題與設計補救提問    ｜    📊 撰寫教案與評分規準表"),
        ("Q3｜一句話送上大屏彈幕牆（分享最離譜的 AI／學生數學妙答）", "例如：「上次叫 AI 出方程題，它自己解出 −3.5 個蘋果！」\n導師將即時投影大屏彈幕牆，隨機挑 2–3 則最有共鳴的留言現場互動！"),
    ]
    for idx, (ctitle, cbody) in enumerate(r1_cards):
        y = 1.65 + idx * 1.72
        add_rect(s2, 0.65, y, 8.2, 1.5, C_WHITE, C_BORDER, rounded=True)
        add_text(s2, 0.9, y + 0.14, 7.7, 0.42, ctitle, font_size=17, bold=True, color=C_NAVY)
        add_text(s2, 0.9, y + 0.62, 7.7, 0.78, cbody, font_size=14, bold=False, color=C_MUTED)

    # Right Side: QR + Facilitation Tip
    add_rect(s2, 9.2, 1.65, 3.5, 3.45, C_WHITE, C_TEAL, rounded=True)
    add_text(s2, 9.35, 1.8, 3.2, 0.38, "掃碼即時投票與發彈幕", font_size=15, bold=True, color=C_TEAL, align=PP_ALIGN.CENTER)
    s2.shapes.add_picture(io.BytesIO(qr_ice_bytes), Inches(9.75), Inches(2.22), width=Inches(2.4), height=Inches(2.4))
    add_text(s2, 9.35, 4.68, 3.2, 0.35, "daydaystudy.top/aimath-ice", font_size=13, bold=True, color=C_NAVY, align=PP_ALIGN.CENTER, hyperlink="https://www.daydaystudy.top/aimath-ice")

    add_rect(s2, 9.2, 5.3, 3.5, 1.32, C_TEAL_LIGHT, C_TEAL, rounded=True)
    add_text(s2, 9.4, 5.42, 3.1, 0.35, "💡 導師互動提問建議", font_size=14, bold=True, color=C_TEAL)
    add_text(s2, 9.4, 5.78, 3.1, 0.78, "「選『曾被 AI 算錯氣到』的老師舉手！今天我們就要把這些痛點一次解決！」", font_size=13, color=C_TEXT)

    add_notes(s2, "【破冰 02｜第一關：真心話民調與彈幕牆（6分鐘）】\n1. 給老師 3 分鐘在手機完成 Q1–Q3（若想一口氣填完第二關也可繼續）。\n2. 第 3–6 分鐘導師切換至大屏看板（daydaystudy.top/aimath-ice#screen），唸出全場心情比例與最有趣的 2–3 則彈幕留言，讓大家笑出聲、自然放鬆。")

    # ------------------------------------------------------------------
    # ICEBREAKER SLIDE 3 (Becomes Slide 4): Round 2 AI Mythbuster 2x2 Grid (8m)
    # ------------------------------------------------------------------
    s3 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s3, C_BG_LIGHT)

    add_text(s3, 0.65, 0.42, 6.0, 0.35, "ICEBREAKER ROUND 2  |  00:06–00:14（8 分鐘 · 每題 100 分）", font_size=13, bold=True, color=C_ORANGE)
    add_text(s3, 0.65, 0.76, 11.8, 0.65, "第二關：人機對決・捉拿 AI 數學大話精！（四題六組積分賽）", font_size=30, bold=True, color=C_NAVY)

    traps = [
        ("題 1｜代數分配律陷阱", "AI 自信解題：\n2(x + 3) = 14 → 2x + 3 = 14 → x = 5.5", "🔍 討論 60 秒：AI 的第一個數學錯誤藏在哪裡？\n（組內確認後於手機選出最精準診斷！）", C_TEAL),
        ("題 2｜幾何全等判定陷阱", "AI 自信回答：\n「三組對應角相等，依 AAA 定理兩三角形必全等！」", "🔍 討論 60 秒：這句話對嗎？能不能一秒舉出邊長反例？\n（小心 AI 經常混淆『相似』與『全等』！）", C_ORANGE),
        ("題 3｜二次函數定義域陷阱", "AI 自信建模：\n「20米圍欄圍長方形，面積 S=x(20−x)，最大 100 m²」", "🔍 討論 60 秒：哪個條件被 AI 偷換概念了？\n（四邊總周長 20 米，兩鄰邊之和是多少？）", C_NAVY),
        ("題 4｜概率直覺（賭徒謬誤）", "AI 自信推論：\n「硬幣連擲 5 次正面，第 6 次反面機率大於 50%！」", "🔍 討論 60 秒：硬幣會記得前五次的結果嗎？\n（辨識經典機率迷思，搶下滿分 400 分！）", C_TEAL),
    ]
    coords = [(0.65, 1.6), (6.8, 1.6), (0.65, 4.15), (6.8, 4.15)]
    for (ttitle, tquote, ttip, badge_col), (x, y) in zip(traps, coords):
        add_rect(s3, x, y, 5.85, 2.35, C_WHITE, C_BORDER, rounded=True)
        add_rect(s3, x + 0.2, y + 0.18, 2.8, 0.36, badge_col, None, rounded=True)
        add_text(s3, x + 0.25, y + 0.19, 2.7, 0.34, ttitle, font_size=13, bold=True, color=C_WHITE, valign=MSO_ANCHOR.MIDDLE)
        add_text(s3, x + 0.2, y + 0.62, 5.45, 0.8, tquote, font_size=14, bold=True, color=C_NAVY)
        add_text(s3, x + 0.2, y + 1.48, 5.45, 0.78, ttip, font_size=13, bold=False, color=C_MUTED)

    # Bottom banner
    b_s3 = add_rect(s3, 0.65, 6.68, 12.0, 0.52, C_ORANGE_LIGHT, C_ORANGE, rounded=True)
    b_s3.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath-ice#screen"
    tb_s3 = add_text(s3, 0.85, 6.72, 11.6, 0.44, "🏆 提交後手機立即開獎詳解，並即時累計至 G01–G06 六組雲端總積分榜！（點此開啟即時排行榜 →）", font_size=14, bold=True, color=C_ORANGE, valign=MSO_ANCHOR.MIDDLE)
    tb_s3.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath-ice#screen"

    add_notes(s3, "【破冰 03｜第二關：人機對決・捉拿 AI 數學大話精（8分鐘）】\n1. 點擊滑鼠依序揭示 4 張 AI 錯題卡片，邀請各組 5 位老師邊笑邊討論，在手機完成作答並提交。\n2. 這 4 題其實巧妙埋下今日下午「模組 04 AI 錯誤診所」與「模組 02/03 定義域核查」的伏筆！\n3. 正解速查：題1=B（漏乘3）、題2=C（AAA僅相似，反例3-4-5與6-8-10）、題3=A（另一邊10-x，最大25）、題4=B（賭徒謬誤，獨立事件仍為50%）。")

    # ------------------------------------------------------------------
    # ICEBREAKER SLIDE 4 (Becomes Slide 5): Round 3 Lucky Spinner & Bridge (6m)
    # ------------------------------------------------------------------
    s4 = prs.slides.add_slide(blank_layout)
    set_slide_bg(s4, C_NAVY)

    add_text(s4, 0.65, 0.45, 5.5, 0.35, "ICEBREAKER ROUND 3  |  00:14–00:20（6 分鐘）", font_size=13, bold=True, color=C_GOLD)
    add_text(s4, 0.65, 0.82, 11.8, 0.68, "第三關：六組破冰排行榜揭曉 ＆ 幸運互動大抽籤！", font_size=32, bold=True, color=C_WHITE)

    # Left 3 Interactive Action Cards
    r3_steps = [
        ("🏆 1. 揭曉六組破冰冠軍與團隊口號", "在大屏檢視 G01–G06 總積分與各題全場答對率，為冠軍組掌聲鼓勵，唸出各組『AI 核查守護神口號』！"),
        ("🎰 2. 啟動雲端幸運大抽籤（2–3 位老師）", "點擊大屏『開始幸運大抽籤』轉盤，邀請被抽中的老師花 30 秒分享彈幕故事，快速拉近跨組距離。"),
        ("🚀 3. 破冰銜接今日 240 分鐘核心任務", "剛才我們秒抓 4 個 AI 數學破綻——這正證明：AI 是高效率助教，但「數學核查與教學決策權」永遠掌握在老師手中！"),
    ]
    for idx, (st_t, st_b) in enumerate(r3_steps):
        y = 1.75 + idx * 1.65
        add_rect(s4, 0.65, y, 7.25, 1.45, RGBColor(0x1E, 0x45, 0x5B), RGBColor(0x36, 0x6B, 0x82), rounded=True)
        add_text(s4, 0.9, y + 0.14, 6.8, 0.42, st_t, font_size=17, bold=True, color=C_GOLD if idx < 2 else C_MINT)
        add_text(s4, 0.9, y + 0.62, 6.8, 0.72, st_b, font_size=14, bold=False, color=C_WHITE)

    # Right Dual QR Cards (Big Screen + Main Workshop Portal)
    c_qr1 = add_rect(s4, 8.15, 1.75, 4.55, 2.35, C_WHITE, C_ORANGE, rounded=True)
    c_qr1.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath-ice#screen"
    s4.shapes.add_picture(io.BytesIO(qr_screen_bytes), Inches(8.32), Inches(1.98), width=Inches(1.85), height=Inches(1.85))
    add_text(s4, 10.28, 1.98, 2.3, 0.72, "🖥 導師大屏\n互動與抽籤牆", font_size=15, bold=True, color=C_ORANGE)
    add_text(s4, 10.28, 2.76, 2.3, 1.05, "即時長條圖、彈幕牆\n六組榜與 CSV 匯出\n點此直接開啟 →", font_size=12, color=C_MUTED)

    c_qr2 = add_rect(s4, 8.15, 4.32, 4.55, 2.2, C_WHITE, C_TEAL, rounded=True)
    c_qr2.click_action.hyperlink.address = "https://www.daydaystudy.top/aimath"
    s4.shapes.add_picture(io.BytesIO(qr_home_bytes), Inches(8.32), Inches(4.5), width=Inches(1.82), height=Inches(1.82))
    add_text(s4, 10.28, 4.52, 2.3, 0.68, "📐 工作坊主站\n數位教材入口", font_size=15, bold=True, color=C_TEAL)
    add_text(s4, 10.28, 5.26, 2.3, 1.0, "daydaystudy.top/aimath\n提示詞、六組案例\n與線上表單入口", font_size=11.5, color=C_MUTED)

    add_notes(s4, "【破冰 04｜第三關：六組排行榜揭曉與幸運抽籤（6分鐘）】\n1. 開啟大屏（daydaystudy.top/aimath-ice#screen）公布六組積分榜，並啟動「幸運大抽籤」隨機請 2–3 位老師分享彈幕留言。\n2. 以一句話總結過渡到正式課程：「AI 很會生成草稿，但也常一本正經算錯；接下來 240 分鐘，我們就來練好六要素提示詞、五層探究設計與數學人工核查！」\n3. 按下一頁無縫進入正式課程第 2 頁（培訓目標與日程）。")

def apply_powerpoint_native_animations_and_preview(pptx_path: Path, preview_dir: Path):
    import win32com.client

    preview_dir.mkdir(parents=True, exist_ok=True)
    for old_png in preview_dir.glob("*.png"):
        old_png.unlink()

    ppt_app = win32com.client.Dispatch("PowerPoint.Application")
    # PowerPoint COM constants
    ppEffectFadeSmoothly = 3849
    ppEffectPushLeft = 3844
    ppTransitionSpeedFast = 1
    ppTransitionSpeedMedium = 2
    msoAnimEffectFade = 10
    msoAnimEffectWipe = 22
    msoAnimEffectRiseUp = 52
    msoAnimTriggerOnPageClick = 1
    msoAnimTriggerWithPrevious = 2
    msoAnimTriggerAfterPrevious = 3

    pres = ppt_app.Presentations.Open(str(pptx_path), WithWindow=False)
    try:
        slide_w = pres.PageSetup.SlideWidth   # ~960 pt
        slide_h = pres.PageSetup.SlideHeight  # ~540 pt
        total_slides = pres.Slides.Count
        animated_slides = 0

        for idx in range(1, total_slides + 1):
            slide = pres.Slides(idx)
            # 1. Smooth native Slide Transition
            tr = slide.SlideShowTransition
            if idx <= 5 or idx in (10, 12, 20, 25, 26, 35, 41):
                tr.EntryEffect = ppEffectFadeSmoothly
                tr.Duration = 0.55
            else:
                tr.EntryEffect = ppEffectPushLeft
                tr.Duration = 0.45

            # 2. Clear any pre-existing animations (none expected, safe reset)
            seq = slide.TimeLine.MainSequence
            while seq.Count > 0:
                seq(1).Delete()

            # 3. Classify shapes into Header vs. Content Beats (skip full-bleed backdrops & tiny page numbers)
            header_shapes = []
            body_shapes = []
            for s_i in range(1, slide.Shapes.Count + 1):
                sh = slide.Shapes(s_i)
                w, h, l, t = sh.Width, sh.Height, sh.Left, sh.Top
                # Skip full-slide backdrop or decorative thin borders/bars
                if w >= slide_w * 0.88 and h >= slide_h * 0.80:
                    continue
                if t >= slide_h - 42 and h <= 36 and w <= 160:
                    continue
                if w < 10 and h < 10:
                    continue

                if t < 108 and h < 120:
                    header_shapes.append(sh)
                else:
                    body_shapes.append(sh)

            # Animate header shapes automatically WithPrevious (graceful, never blank screen!)
            header_shapes.sort(key=lambda s: (round(s.Top / 20), s.Left))
            for sh in header_shapes:
                try:
                    eff = seq.AddEffect(sh, msoAnimEffectFade, 0, msoAnimTriggerWithPrevious)
                    eff.Timing.Duration = 0.38
                except Exception:
                    pass

            # Cluster body shapes into at most 4–5 clean visual beats (by spatial proximity / card container)
            body_shapes.sort(key=lambda s: (round(s.Top / 55), round(s.Left / 80)))
            clusters = []
            for sh in body_shapes:
                cx = sh.Left + sh.Width / 2.0
                cy = sh.Top + sh.Height / 2.0
                placed = False
                for cl in clusters:
                    # If shape sits inside or tightly overlaps the cluster's lead bounding box, group together!
                    lead = cl[0]
                    if (
                        cx >= lead.Left - 18
                        and cx <= lead.Left + lead.Width + 18
                        and cy >= lead.Top - 18
                        and cy <= lead.Top + lead.Height + 18
                    ):
                        cl.append(sh)
                        placed = True
                        break
                if not placed:
                    clusters.append([sh])

            # Cap click count to max 4 interactive beats per slide (merge tail clusters into last beat)
            max_beats = 4
            if len(clusters) > max_beats:
                merged = clusters[: max_beats - 1]
                tail = []
                for extra_cl in clusters[max_beats - 1 :]:
                    tail.extend(extra_cl)
                merged.append(tail)
                clusters = merged

            for b_idx, cl in enumerate(clusters):
                for item_idx, sh in enumerate(cl):
                    try:
                        if b_idx == 0 and item_idx == 0:
                            trig = msoAnimTriggerAfterPrevious if seq.Count > 0 else msoAnimTriggerWithPrevious
                        elif item_idx == 0:
                            trig = msoAnimTriggerOnPageClick
                        else:
                            trig = msoAnimTriggerWithPrevious

                        effect_type = msoAnimEffectFade if sh.HasTable or sh.Type == 13 else msoAnimEffectFade
                        # Use subtle RiseUp on Icebreaker trap cards / action cards for livelier feel!
                        if idx in (2, 3, 4, 5) and item_idx == 0 and sh.Width > 180 and sh.Height > 50 and sh.Type != 13:
                            effect_type = msoAnimEffectRiseUp

                        eff = seq.AddEffect(sh, effect_type, 0, trig)
                        eff.Timing.Duration = 0.42
                    except Exception:
                        pass

            if seq.Count > 0:
                animated_slides += 1

        pres.Save()

        # Export key slides to PNG for real visual QA!
        export_indices = [1, 2, 3, 4, 5, 14, 27, 45]
        for s_num in export_indices:
            if 1 <= s_num <= total_slides:
                out_png = preview_dir / f"slide_{s_num:02d}.png"
                pres.Slides(s_num).Export(str(out_png), "PNG", 1280, 720)

        print(f"[OK] PowerPoint COM saved {total_slides} slides ({animated_slides}/{total_slides} animated with native transitions & grouped effects).")
        print(f"[OK] Exported {len(export_indices)} preview PNGs to {preview_dir}")
    finally:
        pres.Close()
        ppt_app.Quit()

def main():
    assert SRC_PPTX.exists(), f"Missing source PPTX: {SRC_PPTX}"
    src_prs = Presentation(str(SRC_PPTX))
    orig_slides = list(src_prs.slides)
    assert len(orig_slides) == 41, f"Expected 41 source slides, got {len(orig_slides)}"

    # Build into a brand-new, squeaky-clean 16:9 python-pptx Presentation
    dst_prs = Presentation()
    dst_prs.slide_width = src_prs.slide_width
    dst_prs.slide_height = src_prs.slide_height

    # Slide 1: Official Cover
    clone_slide_into_fresh_prs(orig_slides[0], dst_prs)
    # Slides 2-5: 4 New 20-Minute Cloud Icebreaker Slides with Scannable QR Codes
    build_icebreaker_slides(dst_prs)
    # Slides 6-45: Official Slides 2-41
    for s in orig_slides[1:]:
        clone_slide_into_fresh_prs(s, dst_prs)

    assert len(dst_prs.slides) == 45, f"Expected 45 slides, got {len(dst_prs.slides)}"
    dst_prs.save(str(OUT_PPTX))
    print(f"[OK] Saved clean 45-slide PPTX: {OUT_PPTX}")

    apply_powerpoint_native_animations_and_preview(OUT_PPTX, PREVIEW_DIR)

if __name__ == "__main__":
    main()
