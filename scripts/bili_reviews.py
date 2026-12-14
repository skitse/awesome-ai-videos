#!/usr/bin/env python3
"""Collect Bilibili reviews of named tools: matching videos (stats) and their hot comments.

Usage: python3 bili_reviews.py SPEC.json OUT_DIR [--videos 5] [--pages 2]
SPEC.json: {"tool-id": {"search": ["keyword", ...], "match": ["substring", ...]}, ...}
A video counts only if its title or description contains one of the "match" substrings (case-insensitive).
Writes OUT_DIR/<tool-id>.json. Public, unauthenticated endpoints; sleeps between requests.
"""
import argparse, html, http.cookiejar, json, re, time, urllib.parse, urllib.request
from pathlib import Path

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://www.bilibili.com/"})
    with op.open(req, timeout=20) as r:
        return json.loads(r.read())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("spec"); ap.add_argument("out")
    ap.add_argument("--videos", type=int, default=5); ap.add_argument("--pages", type=int, default=2)
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    op.open(urllib.request.Request("https://www.bilibili.com/", headers={"User-Agent": UA}))
    spec = json.load(open(a.spec))
    for tool, s in spec.items():
        found = {}
        for kw in s["search"]:
            q = urllib.parse.urlencode({"search_type": "video", "keyword": kw, "page": 1})
            for r in (get("https://api.bilibili.com/x/web-interface/search/type?" + q).get("data") or {}).get("result") or []:
                if r.get("bvid"):
                    found.setdefault(r["bvid"], r)
            time.sleep(0.6)
        vids = []
        for bv in found:
            d = get("https://api.bilibili.com/x/web-interface/view?bvid=" + bv).get("data") or {}
            text = (d.get("title", "") + " " + d.get("desc", "")).lower()
            if any(m.lower() in text for m in s["match"]):
                st = d["stat"]
                vids.append(dict(bvid=bv, aid=d["aid"], title=d["title"], up=d["owner"]["name"], duration=d["duration"],
                                 pubdate=time.strftime("%Y-%m-%d", time.localtime(d["pubdate"])),
                                 view=st["view"], like=st["like"], fav=st["favorite"], reply=st["reply"],
                                 desc=d.get("desc", "")[:600]))
            time.sleep(0.3)
        vids.sort(key=lambda v: -v["view"])
        vids = vids[:a.videos]
        for v in vids:
            cs = []
            for pn in range(1, a.pages + 1):
                d = get(f"https://api.bilibili.com/x/v2/reply?type=1&oid={v['aid']}&sort=1&pn={pn}&ps=20")
                for r in (d.get("data") or {}).get("replies") or []:
                    cs.append(dict(like=r["like"], text=re.sub(r"\s+", " ", r["content"]["message"])[:300],
                                   sub=[re.sub(r"\s+", " ", x["content"]["message"])[:200] for x in (r.get("replies") or [])[:3]]))
                time.sleep(0.5)
            v["comments"] = cs
        json.dump(dict(tool=tool, videos=vids), open(out / f"{tool}.json", "w"), ensure_ascii=False, indent=1)
        print(tool, len(found), "searched,", len(vids), "matched,", sum(len(v["comments"]) for v in vids), "comments", flush=True)


if __name__ == "__main__":
    main()
