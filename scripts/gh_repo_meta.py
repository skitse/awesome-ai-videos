#!/usr/bin/env python3
"""Fetch GitHub metadata for many repos at once (GraphQL via `gh api graphql`).

Usage:
  python3 gh_repo_meta.py links  FILE...        # print owner/repo slugs found in text files
  python3 gh_repo_meta.py meta   SLUGS_FILE OUT  # write OUT tsv: repo, stars, pushed, created, license, lang, archived, desc
"""
import json, re, subprocess, sys

GH = re.compile(r"github\.com/([A-Za-z0-9_.-]+)/([A-Za-z0-9_.-]+)")
SKIP = {"features", "topics", "orgs", "settings", "login", "sponsors", "marketplace", "user-attachments", "apps", "collections"}


def links(files):
    seen = {}
    for f in files:
        for o, n in GH.findall(open(f, errors="ignore").read()):
            n = re.sub(r"\.git$", "", n).rstrip(".")
            if o.lower() in SKIP or not n or n.lower() in {"blob", "tree"}:
                continue
            seen.setdefault(f"{o}/{n}".lower(), f"{o}/{n}")
    print("\n".join(seen.values()))


def meta(slugs_file, out):
    slugs = [s.strip() for s in open(slugs_file) if "/" in s]
    rows = []
    for i in range(0, len(slugs), 40):
        chunk = slugs[i:i + 40]
        parts = []
        for j, s in enumerate(chunk):
            o, n = s.split("/", 1)
            parts.append(f'r{j}: repository(owner: {json.dumps(o)}, name: {json.dumps(n)}) {{ nameWithOwner stargazerCount createdAt pushedAt isArchived licenseInfo {{ spdxId }} primaryLanguage {{ name }} description }}')
        q = "query {" + " ".join(parts) + "}"
        p = subprocess.run(["gh", "api", "graphql", "-f", f"query={q}"], capture_output=True, text=True)
        data = (json.loads(p.stdout or "{}").get("data") or {})
        for j, s in enumerate(chunk):
            r = data.get(f"r{j}")
            if not r:
                continue
            rows.append([r["nameWithOwner"], r["stargazerCount"], (r["pushedAt"] or "")[:10], (r["createdAt"] or "")[:10],
                         (r["licenseInfo"] or {}).get("spdxId") or "", (r["primaryLanguage"] or {}).get("name") or "",
                         "archived" if r["isArchived"] else "",
                         re.sub(r"\s+", " ", r["description"] or "")[:200]])
        print(f"{min(i + 40, len(slugs))}/{len(slugs)}", file=sys.stderr)
    rows.sort(key=lambda r: -r[1])
    with open(out, "w") as f:
        f.write("repo\tstars\tpushed\tcreated\tlicense\tlang\tarchived\tdesc\n")
        for r in rows:
            f.write("\t".join(map(str, r)) + "\n")
    print(f"{len(rows)} repos -> {out}")


if __name__ == "__main__":
    {"links": lambda: links(sys.argv[2:]), "meta": lambda: meta(sys.argv[2], sys.argv[3])}[sys.argv[1]]()
