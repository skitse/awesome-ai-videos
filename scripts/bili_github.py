#!/usr/bin/env python3
"""Search Bilibili videos by keyword and collect GitHub repo links from their descriptions.

Usage: python3 bili_github.py OUT_DIR "keyword 1" "keyword 2" ... [--pages 2]
Writes OUT_DIR/bili_videos.tsv (one row per video) and OUT_DIR/bili_repos.tsv
(one row per repo: videos linking it, total plays, best video).
Public, unauthenticated endpoints only; sleeps between requests.
"""
import argparse, html, http.cookiejar, json, re, sys, time, urllib.parse, urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
GH = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
SKIP_OWNERS = {"features", "topics", "orgs", "settings", "login", "sponsors", "marketplace"}

jar = http.cookiejar.CookieJar()
opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(jar))


def get(url, referer="https://search.bilibili.com/"):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": referer})
    with opener.open(req, timeout=20) as r:
        return r.read()


def search(keyword, page):
    q = urllib.parse.urlencode({"search_type": "video", "keyword": keyword, "page": page})
    d = json.loads(get("https://api.bilibili.com/x/web-interface/search/type?" + q))
    if d.get("code") != 0:
        print(f"search failed {keyword!r} p{page}: {d.get('code')} {d.get('message')}", file=sys.stderr)
        return []
    return d.get("data", {}).get("result") or []


def view(bvid):
    d = json.loads(get("https://api.bilibili.com/x/web-interface/view?bvid=" + bvid, "https://www.bilibili.com/"))
    return d.get("data") or {}


def repos_in(text):
    out = []
    for owner, name in GH.findall(text or ""):
        name = re.sub(r"\.git$", "", name).rstrip(".")
        if owner.lower() in SKIP_OWNERS or not name:
            continue
        slug = f"{owner}/{name}"
        if slug.lower() not in (s.lower() for s in out):
            out.append(slug)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("out")
    ap.add_argument("keywords", nargs="+")
    ap.add_argument("--pages", type=int, default=2)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    get("https://www.bilibili.com/", "https://www.bilibili.com/")  # cookies

    seen = {}
    for kw in a.keywords:
        for p in range(1, a.pages + 1):
            for r in search(kw, p):
                bv = r.get("bvid")
                if bv and bv not in seen:
                    seen[bv] = {"kw": kw, "title": html.unescape(re.sub(r"<[^>]+>", "", r.get("title", ""))),
                                "play": int(r.get("play") or 0), "author": r.get("author", ""),
                                "pubdate": time.strftime("%Y-%m-%d", time.localtime(r.get("pubdate") or 0))}
            time.sleep(0.6)

    rows, repo_hits = [], {}
    for i, (bv, v) in enumerate(seen.items()):
        try:
            d = view(bv)
        except Exception as e:  # network hiccup: keep going
            print(f"view failed {bv}: {e}", file=sys.stderr); continue
        desc = d.get("desc", "")
        found = repos_in(desc)
        v["repos"] = found
        rows.append((bv, v))
        for slug in found:
            h = repo_hits.setdefault(slug.lower(), {"slug": slug, "videos": 0, "plays": 0, "best": None})
            h["videos"] += 1; h["plays"] += v["play"]
            if not h["best"] or v["play"] > h["best"][1]:
                h["best"] = (bv, v["play"], v["title"])
        time.sleep(0.35)
        if i % 50 == 49:
            print(f"{i+1}/{len(seen)} videos read", file=sys.stderr)

    with open(out / "bili_videos.tsv", "w") as f:
        f.write("bvid\tplay\tpubdate\tauthor\tkeyword\ttitle\trepos\n")
        for bv, v in sorted(rows, key=lambda x: -x[1]["play"]):
            f.write(f"{bv}\t{v['play']}\t{v['pubdate']}\t{v['author']}\t{v['kw']}\t{v['title']}\t{' '.join(v['repos'])}\n")
    with open(out / "bili_repos.tsv", "w") as f:
        f.write("repo\tvideos\ttotal_play\tbest_bvid\tbest_play\tbest_title\n")
        for h in sorted(repo_hits.values(), key=lambda h: -h["plays"]):
            bv, pl, t = h["best"]
            f.write(f"{h['slug']}\t{h['videos']}\t{h['plays']}\t{bv}\t{pl}\t{t}\n")
    print(f"{len(rows)} videos, {len(repo_hits)} repos -> {out}")


if __name__ == "__main__":
    main()
