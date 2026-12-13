#!/usr/bin/env python3
"""Pull cheap, mechanical hints out of fetched papers so the agent knows where
to look before it reads.

Usage:
    python3 extract_signals.py --work work/

Reads work/papers.json and work/text/*.txt (from fetch_papers.py). Writes:
    work/signals.json   machine-readable hints per paper and per pair
    work/signals.md     a short digest to read first

Hints are not findings. A sentence that mentions "dataset" is only a place to
read; the agent decides what the paper actually used and quotes it in
entities.json.
"""
import argparse
import itertools
import json
import os
import re
import sys
import unicodedata

CATEGORIES = {
    "data": r"\b(data ?sets?|corpus|corpora|cohorts?|participants|subjects|patients|respondents|recruited|"
            r"collected|traces|measurements were|survey(ed)?)\b",
    "benchmark": r"\b(benchmarks?|evaluated on|evaluate on|test (set|split)|leaderboard|eval(uation)? suite)\b",
    "model": r"\b(pre-?trained|checkpoints?|fine-?tun\w*|backbone|base model|foundation model|weights)\b",
    "code": r"\b(code|implementation|framework|library|toolkit|harness|built (on|upon)|open-?source)\b",
    "reuse": r"\b(taken from|reported (in|by)|borrowed from|adopted from|as reported|reproduced from|"
             r"numbers? from|results? (from|of) \[|following \[|same setup as|identical to)\b",
}
CAT_RE = {k: re.compile(v, re.I) for k, v in CATEGORIES.items()}
MAX_PER_CAT = 12

LINK_KINDS = [
    ("github", re.compile(r"github\.com/[^/\s]+/[^/\s#?]+", re.I)),
    ("hf_dataset", re.compile(r"huggingface\.co/datasets/[^/\s]+/[^/\s#?]+", re.I)),
    ("hf_model", re.compile(r"huggingface\.co/(?!datasets/|docs/|spaces/|blog/)[^/\s]+/[^/\s#?]+", re.I)),
    # keep the record path, not just the host: two papers both linking to
    # zenodo.org share nothing unless they link to the same record
    ("data_repo", re.compile(r"(?:zenodo\.org/(?:records?|doi)/[^\s#?]+|figshare\.com/articles/[^\s#?]+|"
                             r"kaggle\.com/datasets/[^/\s]+/[^/\s#?]+|osf\.io/[a-z0-9]{4,}|"
                             r"physionet\.org/content/[^/\s]+|openneuro\.org/datasets/[^/\s]+|"
                             r"paperswithcode\.com/dataset/[^/\s#?]+)", re.I)),
]


def name_parts(name):
    s = unicodedata.normalize("NFKD", name or "").encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z]+", s)


def same_person(x, y):
    """OpenAlex ids decide when both have one. Otherwise full names must match;
    'Z. Liu' may match 'Zechun Liu' only because one side is an initial.
    Never match 'Zechun Liu' to 'Zhiwei Liu' on initials alone."""
    if x.get("openalex") and y.get("openalex"):
        return x["openalex"] == y["openalex"]
    a, b = name_parts(x.get("name")), name_parts(y.get("name"))
    if not a or not b or a[-1] != b[-1]:
        return False
    if a == b:
        return True
    if len(a[0]) == 1 or len(b[0]) == 1:
        return a[0][0] == b[0][0]
    return False


def classify_link(url):
    for kind, rx in LINK_KINDS:
        m = rx.search(url)
        if m:
            return kind, m.group(0).lower().rstrip(".")
    return None, None


def sentences(text):
    out = []
    for ln, line in enumerate(text.split("\n"), 1):
        for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", line):
            s = s.strip()
            if 25 <= len(s) <= 500:
                out.append((ln, s))
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", default="work")
    args = ap.parse_args()

    with open(os.path.join(args.work, "papers.json")) as f:
        papers = json.load(f)

    sig = {"papers": {}, "pairs": []}
    for pid, p in papers.items():
        path = os.path.join(args.work, "text", pid + ".txt")
        text = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
        hits = {k: [] for k in CATEGORIES}
        for ln, s in sentences(text):
            for k, rx in CAT_RE.items():
                if len(hits[k]) < MAX_PER_CAT and rx.search(s):
                    hits[k].append({"line": ln, "text": s})
        links = {}
        for url in p.get("links", []):
            kind, key = classify_link(url)
            if kind:
                links.setdefault(kind, set()).add(key)
        sig["papers"][pid] = {
            "title": p.get("title"),
            "text_source": p.get("text_source"),
            "text_chars": p.get("text_chars", 0),
            "links": {k: sorted(v) for k, v in links.items()},
            "sentences": hits,
        }

    for a, b in itertools.combinations(sorted(papers), 2):
        pa, pb = papers[a], papers[b]
        shared_auth = sorted({x.get("name") for x in pa.get("authors", [])
                              for y in pb.get("authors", []) if same_person(x, y)})
        inst_a = {i for x in pa.get("authors", []) for i in x.get("institutions", [])}
        inst_b = {i for x in pb.get("authors", []) for i in x.get("institutions", [])}
        cites = []
        if pb.get("openalex") and pb["openalex"] in pa.get("referenced_works", []):
            cites.append("%s cites %s" % (a, b))
        if pa.get("openalex") and pa["openalex"] in pb.get("referenced_works", []):
            cites.append("%s cites %s" % (b, a))
        la = {u for v in sig["papers"][a]["links"].values() for u in v}
        lb = {u for v in sig["papers"][b]["links"].values() for u in v}
        pair = {"a": a, "b": b, "shared_authors": shared_auth,
                "shared_institutions": sorted(inst_a & inst_b),
                "citations": cites, "shared_links": sorted(la & lb)}
        if any(pair[k] for k in ("shared_authors", "shared_institutions", "citations", "shared_links")):
            sig["pairs"].append(pair)

    with open(os.path.join(args.work, "signals.json"), "w") as f:
        json.dump(sig, f, indent=2, ensure_ascii=False)

    md = ["# Signals digest", "",
          "Hints only. Read the text around each line before writing an entity.", ""]
    for pid, s in sig["papers"].items():
        md.append("## %s  %s" % (pid, s["title"]))
        md.append("read from: %s (%d chars)" % (s["text_source"], s["text_chars"]))
        for kind, urls in s["links"].items():
            md.append("- %s: %s" % (kind, ", ".join(urls[:15])))
        for k, hs in s["sentences"].items():
            if hs:
                md.append("- %s sentences at lines: %s" % (k, ", ".join(str(h["line"]) for h in hs)))
        md.append("")
    md.append("## Pairs with metadata overlap")
    for pr in sig["pairs"]:
        bits = []
        if pr["shared_authors"]:
            bits.append("authors: " + ", ".join(pr["shared_authors"][:6]))
        if pr["shared_institutions"]:
            bits.append("institutions: " + ", ".join(pr["shared_institutions"][:4]))
        if pr["citations"]:
            bits.append("; ".join(pr["citations"]))
        if pr["shared_links"]:
            bits.append("links: " + ", ".join(pr["shared_links"][:6]))
        md.append("- %s-%s  %s" % (pr["a"], pr["b"], " | ".join(bits)))
    with open(os.path.join(args.work, "signals.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    print("signals for %d papers, %d pairs with metadata overlap -> %s"
          % (len(papers), len(sig["pairs"]), os.path.join(args.work, "signals.md")))


if __name__ == "__main__":
    sys.exit(main())
