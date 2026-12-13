#!/usr/bin/env python3
"""Check that every claim in entities.json is backed by a verbatim quote from
the paper it describes, and that the file follows the schema.

Usage:
    python3 check_quotes.py --work work/            # report problems, exit 1 if any
    python3 check_quotes.py --work work/ --strip    # also write entities.checked.json without them

A quote passes when, after normalising case, whitespace, quotes, dashes and
line-break hyphenation, it appears in the paper's body text (or, for
result_reuse, its bibliography). A quote may use "..." to skip text; each
part must then appear, in order.

This is the skill's guard against invented evidence: build_graph.py reads
entities.checked.json, so an entity that fails here never reaches the report.
"""
import argparse
import json
import os
import re
import sys
import unicodedata

TYPES = {"result_reuse", "cohort", "dataset", "benchmark", "model", "code"}
ROLES = {"supports", "contradicts", "mixed", "unrelated"}


def norm(s):
    s = unicodedata.normalize("NFKC", s or "")
    s = s.replace("“", '"').replace("”", '"').replace("‘", "'").replace("’", "'")
    s = re.sub(r"[‐-―−]", "-", s)
    s = re.sub(r"(\w)-\s*\n\s*(\w)", r"\1\2", s)          # join hyphenated line breaks
    s = re.sub(r"\s+", " ", s).lower()
    return s.strip()


def found(quote, hay):
    parts = [norm(p) for p in re.split(r"\.\.\.|…", quote) if norm(p)]
    if not parts:
        return False
    pos = 0
    for part in parts:
        i = hay.find(part, pos)
        if i < 0:
            return False
        pos = i + len(part)
    return True


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", default="work")
    ap.add_argument("--entities", default=None, help="default: <work>/entities.json")
    ap.add_argument("--strip", action="store_true", help="write entities.checked.json with failing items removed")
    args = ap.parse_args()

    path = args.entities or os.path.join(args.work, "entities.json")
    with open(path) as f:
        ents = json.load(f)
    with open(os.path.join(args.work, "papers.json")) as f:
        papers = json.load(f)

    problems, kept = [], {}
    n_ok = n_total = 0
    for pid, rec in ents.items():
        if pid.startswith("_"):
            kept[pid] = rec
            continue
        if pid not in papers:
            problems.append("%s: not a paper id in papers.json" % pid)
            continue
        body = norm(open(os.path.join(args.work, "text", pid + ".txt"), encoding="utf-8").read())
        bibp = os.path.join(args.work, "text", pid + ".bib.txt")
        bib = norm(open(bibp, encoding="utf-8").read()) if os.path.exists(bibp) else ""
        out = dict(rec)
        if rec.get("role") not in ROLES:
            problems.append("%s: role must be one of %s" % (pid, sorted(ROLES)))
        if rec.get("role_quote") and not found(rec["role_quote"], body):
            problems.append("%s: role_quote not found in text: %r" % (pid, rec["role_quote"][:90]))
            out["role_quote_unverified"] = True
        good = []
        for i, e in enumerate(rec.get("entities", [])):
            n_total += 1
            tag = "%s entity %d (%s %r)" % (pid, i, e.get("type"), e.get("name"))
            errs = []
            if e.get("type") not in TYPES:
                errs.append("type must be one of %s" % sorted(TYPES))
            if not (e.get("canonical") or "").strip():
                errs.append("missing canonical key")
            q = e.get("quote") or ""
            if not 8 <= len(q) <= 400:
                errs.append("quote must be 8-400 characters")
            elif not (found(q, body) or (e.get("type") == "result_reuse" and found(q, bib))):
                errs.append("quote not found in the paper: %r" % q[:90])
            if e.get("type") == "result_reuse" and not e.get("target"):
                errs.append("result_reuse needs a target")
            if errs:
                problems.extend("%s: %s" % (tag, x) for x in errs)
            else:
                n_ok += 1
                good.append(e)
        out["entities"] = good
        kept[pid] = out

    missing = sorted(set(papers) - set(k for k in ents if not k.startswith("_")))
    for pid in missing:
        problems.append("%s: no record in entities.json (it will be reported as UNKNOWN)" % pid)

    for p in problems:
        print("FAIL  " + p)
    print("\n%d of %d entities verified; %d problem(s)." % (n_ok, n_total, len(problems)))
    if args.strip:
        outp = os.path.join(args.work, "entities.checked.json")
        with open(outp, "w") as f:
            json.dump(kept, f, indent=2, ensure_ascii=False)
        print("wrote " + outp)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
