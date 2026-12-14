#!/usr/bin/env python3
"""Score every in-scope repo and rebuild the generated part of README.md.

Inputs (data/):
  candidates_meta.tsv  repo, stars, pushed, created, license, lang, desc   (gh_repo_meta.py)
  facts/*.jsonl        per-repo facts extracted from READMEs                (docs/fact-schema.md)
  target_ai.tsv        era (creation date vs Opus 5.5 release) and target AI (target_ai.py)
  bili_plays.tsv       Bilibili videos found by searching the repo name     (bili_plays.py)
  bili_repos.tsv       repos linked from Bilibili video descriptions        (bili_github.py)
  tested.txt           repos that passed the third-party end-to-end test
  review.json          hand review: {"owner/repo": {"adj": int, "note": "...", "category": "..."}}
Outputs: data/repos.csv and the block between the markers in README.md.

Score out of 100 (docs/rubric.md explains each part):
  era      25  built in the Opus 5.5 era and for Opus 5.5-class agents (engines/collections: by recent updates)
  momentum 20  stars per day since creation (log) + total stars (log)
  plays    15  Bilibili plays of videos about the repo (log) + favourite rate
  output   15  what the README shows of the finished film
  usable   15  free to run, one-line install, recently maintained
  fit       5  vertical 9:16, Chinese
  license   5  commercial use allowed
  review  ±10  hand adjustment after looking at samples and user reviews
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
    meta = {r["repo"].lower(): r for r in csv.DictReader(open(D / "candidates_meta.tsv"), delimiter="\t")}
    for r in csv.DictReader(open(D / "target_ai.tsv"), delimiter="\t"):
        if r["repo"].lower() in meta:
            meta[r["repo"].lower()].update(era=r["era"], target=r["target"])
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
    bili = {}  # best Bilibili video per repo: (view, fav, bvid)
    for r in csv.DictReader(open(D / "bili_repos.tsv"), delimiter="\t"):
        bili[r["repo"].lower()] = (int(r["best_play"]), 0, r["best_bvid"])
    for r in csv.DictReader(open(D / "bili_manual.tsv"), delimiter="\t"):  # hand-linked: the repo points to the video
        bili[r["repo"].lower()] = (int(r["view"]), int(r["fav"]), r["bvid"])
    false = {l.strip().lower() for l in open(D / "bili_false.txt") if "/" in l and not l.startswith("#")}
    if (D / "bili_plays.tsv").exists():
        for r in csv.DictReader(open(D / "bili_plays.tsv"), delimiter="\t"):
            k = r["repo"].lower()
            if k in false:
                continue
            if int(r["best_view"] or 0) > bili.get(k, (0,))[0]:
                bili[k] = (int(r["best_view"]), int(r["best_fav"]), r["best_bvid"])
    tested = {l.strip().lower() for l in open(D / "tested.txt") if l.strip()}
    review = json.load(open(D / "review.json")) if (D / "review.json").exists() else {}
    review = {k.lower(): v for k, v in review.items()}
    return meta, facts, bili, tested, review


ERA = {"opus55": 12, "opus5": 9, "agent-early": 5, "old": 0}
TARGET = {"opus55": 13, "agent": 9, "llmapi": 2, "none": 0}


def days_since(d):
    try:
        return (TODAY - datetime.date.fromisoformat(d)).days
    except ValueError:
        return 9999


def score(m, f, b, is_tested, rv, cat):
    stars = int(m["stars"])
    age_pushed = days_since(m["pushed"])
    # era & target AI; engines and collections are judged by whether they keep up, not by birth date
    if cat in ("渲染框架", "合集"):
        era = 12 if age_pushed <= 60 else 6 if age_pushed <= 180 else 0
    else:
        era = ERA.get(m.get("era"), 0)
    era += TARGET.get(m.get("target"), 0)

    days = max(14, days_since(m["created"]))
    mom = 12 * min(1.0, max(0.0, math.log10(stars / days + 1) / 2))      # 100 stars/day -> 12
    mom += 8 * min(1.0, math.log10(max(stars, 1)) / math.log10(30000))  # 30k stars -> 8
    if is_tested:
        mom += 2
    mom = min(20, mom)

    plays = 0.0
    if b and b[0] > 0:
        plays = 12 * min(1.0, math.log10(b[0]) / 6)                      # 1M plays -> 12
        if b[1]:
            plays += 3 * min(1.0, (b[1] / b[0]) / 0.05)                   # favourite rate 5% -> 3

    out = {"video": 12, "image": 6, "none": 0}.get(f.get("sample"), 0)
    if f.get("sample") == "video" and f.get("sample_url"):
        out += 3

    us = {"none": 6, "optional": 5, "required": 0}.get(f.get("paid"), 3)
    us += 3 if f.get("install") else 0
    us += 6 if age_pushed <= 60 else 3 if age_pushed <= 180 else 0

    fit = (3 if f.get("vertical") == "yes" else 0) + (2 if f.get("chinese") == "yes" else 0)
    lic = {"yes": 5, "unknown": 2, "no": 0}.get(f.get("commercial"), 2)
    adj = int(rv.get("adj", 0)) if rv else 0
    parts = dict(era=era, momentum=round(mom), plays=round(plays), output=out, usable=us, fit=fit, license=lic, review=adj)
    total = max(0, min(100, sum(parts.values())))
    return total, parts


def grade(t, reviewed):
    # S needs a human look at the sample that came out well (review adj >= 2); others top out at A
    if t >= 82 and reviewed:
        return "S"
    return "A" if t >= 70 else "B" if t >= 56 else "C"


def plays_fmt(n):
    n = int(n)
    return f"{n/10000:.1f} 万" if n >= 10000 else str(n)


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
        rv = review.get(k) or {}
        cat = rv.get("category") or (f.get("category") if f.get("category") in CATS else "其他")
        t, p = score(m, f, bili.get(k), k in tested, rv, cat)
        url = (f.get("sample_url") or "").strip()
        if url and not url.startswith("http"):
            url = f"https://github.com/{m['repo']}/blob/HEAD/{url.lstrip('./')}"
        rows.append(dict(repo=m["repo"], grade=grade(t, bool(rv.get("note")) and int(rv.get("adj", 0)) >= 2), score=t, category=cat, stars=int(m["stars"]),
                         pushed=m["pushed"], license=m["license"], commercial=f.get("commercial", ""),
                         paid=f.get("paid", ""), paid_what=f.get("paid_what", ""), vertical=f.get("vertical", ""),
                         chinese=f.get("chinese", ""), sample=f.get("sample", ""), sample_url=url,
                         renderer=f.get("renderer", ""), makes=f.get("makes", ""), notes=f.get("notes", ""),
                         install=f.get("install", ""),
                         bili_best=f"{bili[k][2]} {bili[k][0]}" if k in bili and bili[k][0] else "",
                         created=m["created"], era=m.get("era", ""), target=m.get("target", ""),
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
    lines.append("图例：🆕 Opus 5.5 发布（2026-09-22）后创建 · 🧠 README 写明面向 Opus 5.5 级模型 · 📱 支持竖屏 · 🀄 支持中文 · 💰 必须付费 · ⚠️ 不可商用 · 🧪 通过第三方实测 · 👀 看过样片抽帧，部分参考了用户评价\n")
    for cat in CATS:
        rs = [r for r in rows if r["category"] == cat and r["grade"] != "C"]
        if not rs:
            continue
        lines.append(f"\n### {cat} · {CAT_EN[cat]}\n")
        lines.append("| 级 | 分 | 仓库 | ★ | 创建 | B 站最高播放 | 做什么 | 标记 |")
        lines.append("|:-:|--:|---|--:|---|--:|---|---|")
        for r in rs:
            tags = ("🆕" if r["era"] == "opus55" else "") + ("🧠" if r["target"] == "opus55" else "") + \
                   ("📱" if r["vertical"] == "yes" else "") + ("🀄" if r["chinese"] == "yes" else "") + \
                   ("💰" if r["paid"] == "required" else "") + ("⚠️" if r["commercial"] == "no" else "") + \
                   ("🧪" if r["tested"] else "") + ("👀" if r["reviewed"] else "")
            what = r["makes"].replace("|", "/")
            if r["reviewed"]:
                what += f"<br><sub>👀 {r['reviewed'].replace('|', '/')}</sub>"
            demo = f" [样片]({r['sample_url']})" if r["sample_url"] else ""
            if r["bili_best"]:
                bv, view = r["bili_best"].split()
                bl = f"[{plays_fmt(view)}](https://www.bilibili.com/video/{bv})"
            else:
                bl = ""
            lines.append(f"| **{r['grade']}** | {r['score']} | [{r['repo']}](https://github.com/{r['repo']}){demo} | {stars_fmt(r['stars'])} | {r['created'][:7]} | {bl} | {what} | {tags} |")
    block = "\n".join(lines)
    readme = ROOT / "README.md"
    text = readme.read_text()
    a, b = "<!-- LIST:START -->", "<!-- LIST:END -->"
    text = text.split(a)[0] + a + "\n" + block + "\n" + b + text.split(b)[1]
    readme.write_text(text)
    print(f"{len(rows)} in scope; S {counts['S']} A {counts['A']} B {counts['B']} C {counts['C']}")


if __name__ == "__main__":
    main()
