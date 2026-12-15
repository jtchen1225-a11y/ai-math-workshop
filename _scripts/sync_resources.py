"""
Sync all V1.0 official release package files into resources/ with clean ASCII directory segments
while preserving 100% original filenames and SHA-256 byte integrity.
"""
import hashlib
import json
import shutil
from pathlib import Path

SRC_ROOT = Path(r"C:\Users\CDSJ5\Downloads\AI助教_中學數學教師工作坊_V1.0_正式發行包")
PROJECT_ROOT = Path(r"d:\Antigravity\ai-math-workshop")
RES_ROOT = PROJECT_ROOT / "resources"

DIR_MAP = {
    "00_部署管理_先讀": "00_admin",
    "01_導師專用": "01_facilitator",
    "02_學員使用_分時派發": "02_participant",
    "03_印刷材料_按清單/A_學員常規": "03_print/A_regular",
    "03_印刷材料_按清單/B_導師及評估_受限": "03_print/B_restricted",
    "03_印刷材料_按清單/C_應急_學員": "03_print/C_emergency_participant",
    "03_印刷材料_按清單/D_應急_導師_受限": "03_print/D_emergency_facilitator",
    "03_印刷材料_按清單/E_紙本模板備援": "03_print/E_paper_backup",
    "04_評估材料_導師管理": "04_assessment",
    "05_應急材料/學員版": "05_emergency/participant",
    "05_應急材料/導師專用": "05_emergency/facilitator",
}

def sha256_of(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def main():
    if RES_ROOT.exists():
        shutil.rmtree(RES_ROOT)
    RES_ROOT.mkdir(parents=True, exist_ok=True)

    records = []
    for src_file in sorted(SRC_ROOT.rglob("*")):
        if not src_file.is_file():
            continue
        rel_parent = src_file.parent.relative_to(SRC_ROOT).as_posix()
        if rel_parent not in DIR_MAP:
            raise ValueError(f"Unmapped directory: {rel_parent}")
        mapped_dir = RES_ROOT / DIR_MAP[rel_parent]
        mapped_dir.mkdir(parents=True, exist_ok=True)
        dst_file = mapped_dir / src_file.name
        shutil.copy2(src_file, dst_file)

        s_hash = sha256_of(src_file)
        d_hash = sha256_of(dst_file)
        assert s_hash == d_hash, f"Hash mismatch for {src_file.name}"

        web_path = dst_file.relative_to(PROJECT_ROOT).as_posix()
        records.append({
            "name": src_file.name,
            "orig_rel": src_file.relative_to(SRC_ROOT).as_posix(),
            "web_path": web_path,
            "bytes": dst_file.stat().st_size,
            "sha256": d_hash,
        })

    manifest_out = PROJECT_ROOT / "_scripts" / "resource_index.json"
    manifest_out.write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Synced and verified {len(records)} files successfully.")

if __name__ == "__main__":
    main()
