#!/usr/bin/env python3
"""Score every in-scope repo and rebuild the generated part of README.md.

Inputs (data/):
  candidates.tsv   repo, stars, pushed, license, lang, desc   (gh_repo_meta.py)
  facts/*.jsonl    per-repo facts extracted from READMEs        (see docs/fact-schema.md)
  bili_repos.tsv   repos linked from Bilibili video descriptions (bili_github.py)
  tested.txt       repos that passed the third-party end-to-end test
  review.json      hand review after watching samples: {"owner/repo": {"adj": int, "note": "..."}}
Outputs: data/repos.csv and the block between the markers in README.md.

Score out of 100 (docs/rubric.md explains each part):
  evidence 30  stars (log scale) + Bilibili plays of videos that link the repo + third-party test
  output   25  what the README shows of the finished film
  usable   25  free to run, one-line install, recently maintained
  fit      10  vertical 9:16, Chinese on-screen text
  license  10  commercial use allowed
  review  ±10  hand adjustment after watching the sample (only for repos we watched)
"""
import csv, datetime, glob, json, math, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
D = ROOT / "data"
TODAY = datetime.date(2026, 12, 14)
CATS = ["知识讲解", "复刻爆款", "MV与音乐", "动效与风格", "全自动短视频", "作品源码", "渲染框架", "合集", "其他"]
CAT_EN = {"知识讲解": "Explainers", "复刻爆款": "Remake a viral video", "MV与音乐": "Music videos",
          "动效与风格": "Motion graphics & styles", "全自动短视频": "One-click shorts", "作品源码": "Source of a finished film",
          "渲染框架": "Engines & toolkits", "合集": "Collections", "其他": "Other"}


def load():
    meta = {r["repo"].lower(): r for r in csv.DictReader(open(D / "candidates.tsv"), delimiter="\t")}
    facts = {}
    for f in sorted(glob.glob(str(D / "facts" / "*.jsonl"))):
        for line in open(f):
            line = line.strip()
            if not line:
                continue
            try:
                j = json.loads(line)
            except json.JSONDecodeError:
                continue
            facts[j["repo"].lower()] = j
    bili = {}
    for r in csv.DictReader(open(D / "bili_repos.tsv"), delimiter="\t"):
        bili[r["repo"].lower()] = r
    tested = {l.strip().lower() for l in open(D / "tested.txt") if l.strip()}
    review = json.load(open(D / "review.json")) if (D / "review.json").exists() else {}
    review = {k.lower(): v for k, v in review.items()}
    return meta, facts, bili, tested, review


def score(m, f, b, is_tested, rv):
    stars = int(m["stars"])
    ev = 20 * min(1.0, math.log10(max(stars, 1)) / math.log10(30000))
    if b:
        ev += min(7, 7 * math.log10(max(int(b["best_play"]), 1)) / 6)  # 1M plays -> 7
    if is_tested:
        ev += 3
    ev = min(30, ev)

    out = {"video": 20, "image": 10, "none": 0}.get(f.get("sample"), 0)
    if f.get("sample") == "video" and f.get("sample_url"):
        out += 5

    us = {"none": 10, "optional": 8, "required": 0}.get(f.get("paid"), 4)
    us += 5 if f.get("install") else 0
    try:
        age = (TODAY - datetime.date.fromisoformat(m["pushed"])).days
    except ValueError:
        age = 9999
    us += 10 if age <= 60 else 6 if age <= 180 else 2

    fit = (5 if f.get("vertical") == "yes" else 0) + (5 if f.get("chinese") == "yes" else 0)
    lic = {"yes": 10, "unknown": 4, "no": 0}.get(f.get("commercial"), 4)
    adj = int(rv.get("adj", 0)) if rv else 0
    parts = dict(evidence=round(ev), output=out, usable=us, fit=fit, license=lic, review=adj)
    total = max(0, min(100, round(ev) + out + us + fit + lic + adj))
    return total, parts


def grade(t, reviewed):
    # S needs a human look at the sample that came out well (review adj >= 2); others top out at A
    if t >= 82 and reviewed:
        return "S"
    return "A" if t >= 70 else "B" if t >= 56 else "C"


def stars_fmt(n):
    n = int(n)
    return f"{n/1000:.1f}k" if n >= 1000 else str(n)


def main():
    meta, facts, bili, tested, review = load()
    rows = []
    for k, f in facts.items():
        if not f.get("in_scope") or k not in meta:
            continue
        m = meta[k]
        t, p = score(m, f, bili.get(k), k in tested, review.get(k))
        rv = review.get(k) or {}
        cat = rv.get("category") or (f.get("category") if f.get("category") in CATS else "其他")
        url = (f.get("sample_url") or "").strip()
        if url and not url.startswith("http"):
            url = f"https://github.com/{m['repo']}/blob/HEAD/{url.lstrip('./')}"
        rows.append(dict(repo=m["repo"], grade=grade(t, bool(rv.get("note")) and int(rv.get("adj", 0)) >= 2), score=t, category=cat, stars=int(m["stars"]),
                         pushed=m["pushed"], license=m["license"], commercial=f.get("commercial", ""),
                         paid=f.get("paid", ""), paid_what=f.get("paid_what", ""), vertical=f.get("vertical", ""),
                         chinese=f.get("chinese", ""), sample=f.get("sample", ""), sample_url=url,
                         renderer=f.get("renderer", ""), makes=f.get("makes", ""), notes=f.get("notes", ""),
                         install=f.get("install", ""),
                         bili_best=(bili[k]["best_bvid"] + " " + bili[k]["best_play"]) if k in bili else "",
                         tested="yes" if k in tested else "", reviewed=review.get(k, {}).get("note", ""),
                         **{f"s_{a}": b for a, b in p.items()}))
    rows.sort(key=lambda r: (-r["score"], -r["stars"]))
    with open(D / "repos.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader(); w.writerows(rows)

    # README block
    lines = []
    counts = {g: sum(1 for r in rows if r["grade"] == g) for g in "SABC"}
    lines.append(f"共收录 **{len(rows)}** 个仓库：S 级 {counts['S']} 个，A 级 {counts['A']} 个，B 级 {counts['B']} 个，C 级 {counts['C']} 个。"
                 "下面每类列出 S、A、B 级；C 级和全部字段见 [`data/repos.csv`](data/repos.csv)。\n")
    lines.append(f"**{len(rows)}** repos: {counts['S']} S, {counts['A']} A, {counts['B']} B, {counts['C']} C. "
                 "Each section lists S, A and B; every repo and field is in `data/repos.csv`.\n")
    lines.append("图例：📱 支持竖屏 · 🀄 支持中文 · 💰 必须付费 · ⚠️ 不可商用 · 🧪 通过第三方实测 · 📺 有 B 站视频介绍 · 👀 看过样片抽帧，部分参考了用户评价\n")
    for cat in CATS:
        rs = [r for r in rows if r["category"] == cat and r["grade"] != "C"]
        if not rs:
            continue
        lines.append(f"\n### {cat} · {CAT_EN[cat]}\n")
        lines.append("| 级 | 分 | 仓库 | ★ | 做什么 | 标记 |")
        lines.append("|:-:|--:|---|--:|---|---|")
        for r in rs:
            tags = ("📱" if r["vertical"] == "yes" else "") + ("🀄" if r["chinese"] == "yes" else "") + \
                   ("💰" if r["paid"] == "required" else "") + ("⚠️" if r["commercial"] == "no" else "") + \
                   ("🧪" if r["tested"] else "") + ("📺" if r["bili_best"] else "") + ("👀" if r["reviewed"] else "")
            what = r["makes"].replace("|", "/")
            if r["reviewed"]:
                what += f"<br><sub>👀 {r['reviewed'].replace('|', '/')}</sub>"
            demo = f" [样片]({r['sample_url']})" if r["sample_url"] else ""
            lines.append(f"| **{r['grade']}** | {r['score']} | [{r['repo']}](https://github.com/{r['repo']}){demo} | {stars_fmt(r['stars'])} | {what} | {tags} |")
    block = "\n".join(lines)
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = "<!-- LIST:START -->", "<!-- LIST:END -->"
    text = text.split(a)[0] + a + "\n" + block + "\n" + b + text.split(b)[1]
    readme.write_text(text)
    print(f"{len(rows)} in scope; S {counts['S']} A {counts['A']} B {counts['B']} C {counts['C']}")


if __name__ == "__main__":
    main()
