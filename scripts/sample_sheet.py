#!/usr/bin/env python3
"""Download the first sample film (gif/mp4/webm/webp/mov or a GitHub attachment) from a repo's README
and tile frames into one contact sheet, so a human can judge the look quickly.

Usage: python3 sample_sheet.py OUT_DIR owner/repo [owner/repo ...]
Reads data/readmes/<owner>_<repo>.md. Needs ffmpeg and curl. Skips files over 40 MB.
"""
import re, subprocess, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MEDIA = re.compile(r"""(https?://[^\s)"'<>]+?\.(?:gif|mp4|webm|webp|mov)(?:\?[^\s)"'<>]*)?)""", re.I)
ATTACH = re.compile(r"(https://github\.com/user-attachments/assets/[0-9a-f-]{36})")
REL = re.compile(r"""(?:src=["']|\]\()(?!https?:)\.?/?([^"')\s]+?\.(?:gif|mp4|webm|webp|mov))""", re.I)


def candidates(repo, text):
    urls = []
    for m in REL.finditer(text):
        urls.append(f"https://raw.githubusercontent.com/{repo}/HEAD/{m.group(1)}")
    urls += MEDIA.findall(text) + ATTACH.findall(text)
    # prefer moving formats
    order = {"mp4": 0, "webm": 0, "mov": 0, "gif": 1, "webp": 2}
    def key(u):
        ext = re.search(r"\.(\w+)(?:\?|$)", u)
        return order.get(ext.group(1).lower(), 1) if ext else 0
    seen, out = set(), []
    for u in sorted(urls, key=key):
        u = u.replace("github.com/" + repo + "/blob/", "raw.githubusercontent.com/" + repo + "/")
        if u not in seen and "badge" not in u and "shields.io" not in u:
            seen.add(u); out.append(u)
    return out


def webp_sheet(src, dst):
    """Animated webp (ffmpeg cannot decode it): tile 12 frames with Pillow."""
    try:
        from PIL import Image, ImageSequence
        im = Image.open(src)
        frames = [f.convert("RGB") for f in ImageSequence.Iterator(im)]
        pick = [frames[int(i * len(frames) / 12)] for i in range(12)] if len(frames) >= 12 else frames
        w = 320; h = int(pick[0].height * w / pick[0].width)
        S = Image.new("RGB", (w * 4, h * ((len(pick) + 3) // 4)))
        for i, f in enumerate(pick):
            S.paste(f.resize((w, h)), ((i % 4) * w, (i // 4) * h))
        S.save(dst, quality=80)
        return subprocess.CompletedProcess([], 0)
    except Exception:
        return subprocess.CompletedProcess([], 1)


def sheet(repo, out):
    f = ROOT / "data" / "readmes" / (repo.replace("/", "_") + ".md")
    if not f.exists():
        return "no readme"
    for u in candidates(repo, f.read_text(errors="ignore"))[:4]:
        tmp = out / (repo.replace("/", "_") + ".src")
        r = subprocess.run(["curl", "-sL", "--max-time", "60", "--max-filesize", str(40 << 20), "-o", str(tmp), u])
        if r.returncode or not tmp.exists() or tmp.stat().st_size < 20000:
            continue
        dst = out / (repo.replace("/", "_") + ".jpg")
        dur = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(tmp)],
                             capture_output=True, text=True).stdout.strip()
        try:
            d = float(dur)
        except ValueError:
            d = 0
        vf = f"fps={12/d:.4f}," if d > 1 else ""
        r = subprocess.run(["ffmpeg", "-v", "quiet", "-y", "-i", str(tmp), "-vf", vf + "scale=320:-2,tile=4x3", "-frames:v", "1", str(dst)])
        if r.returncode or not dst.exists():
            r = webp_sheet(tmp, dst)
        tmp.unlink(missing_ok=True)
        if r.returncode == 0 and dst.exists():
            return f"ok {u}"
    return "no usable media"


if __name__ == "__main__":
    out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
    for repo in sys.argv[2:]:
        print(repo, sheet(repo, out), flush=True)
