"""
Validate all generated HTML pages in ai-math-workshop:
1. Root directory cleanliness (no stray scripts in project root).
2. All local href/src links & target files exist on disk (URL-decoded).
3. All #anchor targets exist in target HTML pages (except numeric #1..#41 slide hash routes on deck.html).
4. 41-slide timing continuity & 240-minute total duration invariant (225 teaching + 15 break).
"""
import re
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote
from build_deck import SLIDES

PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")

EXPECTED_HTML = [
    "index.html",
    "icebreaker.html",
    "deck.html",
    "facilitator.html",
    "workshop-flow.html",
    "prompts.html",
    "cases.html",
    "assessment.html",
    "resources.html",
    "troubleshooting.html",
]

class LinkAndIdParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.hrefs = []
        self.srcs = []

    def handle_starttag(self, tag, attrs):
        attr_dict = dict(attrs)
        if "id" in attr_dict and attr_dict["id"]:
            self.ids.add(attr_dict["id"])
        if "href" in attr_dict and attr_dict["href"]:
            self.hrefs.append(attr_dict["href"])
        if "src" in attr_dict and attr_dict["src"]:
            self.srcs.append(attr_dict["src"])

def parse_mm(t: str) -> int:
    hh, mm = t.split(":")
    return int(hh) * 60 + int(mm)

def main():
    # 1. Check root directory cleanliness
    forbidden_exts = {".py", ".js", ".ps1", ".bat", ".sh"}
    root_files = [p.name for p in PROJECT_ROOT.iterdir() if p.is_file()]
    stray = [f for f in root_files if Path(f).suffix.lower() in forbidden_exts]
    assert not stray, f"Stray scripts found in project root: {stray}"
    print(f"[OK] Project root clean ({len(root_files)} deliverable files: {sorted(root_files)})")

    # 2. Parse all HTML pages
    parsed = {}
    for fname in EXPECTED_HTML:
        fpath = PROJECT_ROOT / fname
        assert fpath.exists(), f"Missing expected HTML page: {fname}"
        parser = LinkAndIdParser()
        content = fpath.read_text(encoding="utf-8")
        parser.feed(content)
        parsed[fname] = parser

    # 3. Validate all links and anchors
    total_links = 0
    broken = []
    for fname, parser in parsed.items():
        for href in parser.hrefs + parser.srcs:
            if href.startswith(("http://", "https://", "mailto:", "javascript:")) or href == "#":
                continue
            total_links += 1
            if "#" in href:
                page_part, anchor = href.split("#", 1)
            else:
                page_part, anchor = href, ""

            if "?" in page_part:
                page_part = page_part.split("?", 1)[0]

            target_page = page_part if page_part else fname
            decoded_rel = unquote(target_page)
            target_path = PROJECT_ROOT / decoded_rel
            if not target_path.exists():
                broken.append(f"{fname} -> missing file: {href} (decoded: {decoded_rel})")
                continue

            if anchor and target_path.name in parsed:
                if target_path.name == "deck.html" and anchor.isdigit():
                    s_num = int(anchor)
                    if not (1 <= s_num <= 41):
                        broken.append(f"{fname} -> invalid slide number #{anchor} on deck.html")
                else:
                    if anchor not in parsed[target_path.name].ids:
                        broken.append(f"{fname} -> missing anchor #{anchor} in {target_path.name}")

    assert not broken, "Broken links found:\n" + "\n".join(broken)
    print(f"[OK] All {total_links} local links, downloadable files, and anchors verified with 0 broken links.")

    # 4. Validate 41-slide timing continuity & 240-min sum
    assert len(SLIDES) == 41, f"Expected 41 slides, got {len(SLIDES)}"
    total_mins = 0
    teaching_mins = 0
    break_mins = 0
    prev_end = 0
    for idx, s in enumerate(SLIDES, 1):
        assert s["num"] == idx, f"Slide numbering mismatch at {idx}"
        st_str, en_str = s["time"].split("–")
        st_m, en_m = parse_mm(st_str), parse_mm(en_str)
        assert st_m == prev_end, f"Slide {idx} start {st_str} != previous end {prev_end}"
        assert (en_m - st_m) == s["mins"], f"Slide {idx} duration {s['mins']} != {en_m - st_m}"
        prev_end = en_m
        total_mins += s["mins"]
        if s["module"] == "中場休息":
            break_mins += s["mins"]
        else:
            teaching_mins += s["mins"]

    assert prev_end == 240 and total_mins == 240, f"Total duration {total_mins} != 240"
    assert teaching_mins == 225 and break_mins == 15, f"Teaching {teaching_mins} / break {break_mins} mismatch"
    print(f"[OK] 41 slides timing continuous 00:00–04:00: total={total_mins}m (teaching={teaching_mins}m + break={break_mins}m).")

if __name__ == "__main__":
    main()
