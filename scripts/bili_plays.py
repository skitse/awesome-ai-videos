#!/usr/bin/env python3
"""For each repo, search Bilibili by its name and sum the plays of videos that mention it.

Usage: python3 bili_plays.py REPOS_FILE OUT_TSV
A video counts if its title or description contains "owner/repo", or the repo name when the name is
distinctive (8+ characters, or has '-'/'_', and is not a generic word). Search results carry title and
description, so only matched videos are fetched again for favourites.
"""
import html, http.cookiejar, json, re, sys, time, urllib.parse, urllib.request

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130 Safari/537.36"
GENERIC = {"skills", "videos", "video", "animate", "editor", "motion", "manim", "remotion", "explainer-video",
           "video-skill", "video-skills", "motion-graphics", "motion-skills", "video-editor", "video-agent"}
op = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))


def get(url):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Referer": "https://search.bilibili.com/"})
    with op.open(req, timeout=20) as r:
        return json.loads(r.read())


def terms(repo):
    owner, name = repo.split("/")
    t = [repo.lower()]
    if name.lower() not in GENERIC and (len(name) >= 8 or "-" in name or "_" in name):
        t.append(name.lower())
    return t


def main():
    repos = [l.strip() for l in open(sys.argv[1]) if "/" in l]
    op.open(urllib.request.Request("https://www.bilibili.com/", headers={"User-Agent": UA}))
    with open(sys.argv[2], "w") as out:
        out.write("repo\tvideos\ttotal_view\tbest_view\tbest_fav\tbest_bvid\tbest_title\n")
        for i, repo in enumerate(repos):
            ts = terms(repo)
            q = urllib.parse.urlencode({"search_type": "video", "keyword": ts[-1], "page": 1})
            try:
                res = (get("https://api.bilibili.com/x/web-interface/search/type?" + q).get("data") or {}).get("result") or []
            except Exception as e:
                print("search failed", repo, e, file=sys.stderr); res = []
            hits = []
            for r in res:
                text = (html.unescape(re.sub(r"<[^>]+>", "", r.get("title", ""))) + " " + (r.get("description") or "")).lower()
                if any(t in text for t in ts):
                    hits.append(r)
            vids = []
            for r in hits[:5]:
                try:
                    d = get("https://api.bilibili.com/x/web-interface/view?bvid=" + r["bvid"]).get("data") or {}
                    vids.append((d["stat"]["view"], d["stat"]["favorite"], r["bvid"], d["title"]))
                except Exception:
                    pass
                time.sleep(0.3)
            vids.sort(reverse=True)
            if vids:
                b = vids[0]
                out.write(f"{repo}\t{len(vids)}\t{sum(v[0] for v in vids)}\t{b[0]}\t{b[1]}\t{b[2]}\t{b[3]}\n")
            else:
                out.write(f"{repo}\t0\t0\t0\t0\t\t\n")
            out.flush()
            time.sleep(0.6)
            if i % 50 == 49:
                print(f"{i + 1}/{len(repos)}", file=sys.stderr, flush=True)


if __name__ == "__main__":
    main()
