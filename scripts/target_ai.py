#!/usr/bin/env python3
"""Classify which generation of AI each repo is built for, from its README text.

Usage: python3 target_ai.py   (reads data/readmes/, data/candidates_meta.tsv; writes data/target_ai.tsv)
Levels:
  opus55  names an Opus 5.5-class model (Opus 5/5.5, Sonnet 5.5, Fable 5.x, Claude 5.5) as what it is built or tested with
  agent   a skill/plugin for coding agents (Claude Code, Codex, Cursor...) without naming a model generation
  llmapi  a pipeline that calls an LLM API (GPT-4, GPT-3.5, an OpenAI key...)
  none    nothing of the above
Era (from the repo's creation date): opus55 >= 2026-09-22 (Opus 5.5 release), opus5 >= 2026-07-24,
agent-early >= 2025-01-01, old before that.
"""
import csv, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OPUS55 = re.compile(r"opus[ \-_]?5(?:[.\-_ ]?5)?\b|opus5\.5|fable[ \-]?5|claude[ \-]?5\.5|sonnet[ \-]?5\.5", re.I)
AGENT = re.compile(r"claude[ \-]?code|\bcodex\b|skill\.md|agent skill|npx skills|skills add|plugin marketplace|coding agent|\bcursor\b|/plugin install|antigravity|deepseek harness", re.I)
LLMAPI = re.compile(r"gpt-?4|gpt-?3\.5|text-davinci|openai[_ ]api[_ ]key|gpt-4o", re.I)


def era(created):
    if created >= "2026-09-22": return "opus55"
    if created >= "2026-07-24": return "opus5"
    if created >= "2025-01-01": return "agent-early"
    return "old"


def main():
    meta = {r["repo"].lower(): r for r in csv.DictReader(open(ROOT / "data" / "candidates_meta.tsv"), delimiter="\t")}
    with open(ROOT / "data" / "target_ai.tsv", "w") as out:
        out.write("repo\tcreated\tera\ttarget\n")
        for k, m in sorted(meta.items()):
            f = ROOT / "data" / "readmes" / (m["repo"].replace("/", "_") + ".md")
            t = f.read_text(errors="ignore") if f.exists() else ""
            t += " " + m.get("desc", "")
            target = "opus55" if OPUS55.search(t) else "agent" if AGENT.search(t) else "llmapi" if LLMAPI.search(t) else "none"
            out.write(f"{m['repo']}\t{m['created']}\t{era(m['created'])}\t{target}\n")


if __name__ == "__main__":
    main()
