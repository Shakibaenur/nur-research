#!/usr/bin/env python3
"""Score every pair of papers for shared evidence, group them into evidence
families, and write the report.

Usage:
    python3 build_graph.py --work work/ [--claim "text"]

Reads papers.json, signals.json and entities.checked.json (run
check_quotes.py --strip first). Writes:
    work/graph.json   pair levels and families, for other tools
    work/report.md    the human report, with a mermaid diagram

Rules are the ones in references/dependency-levels.md. They are applied
mechanically here so that the same entities always give the same answer;
the judgment lives in which entities the agent extracted and how it chose
canonical keys.
"""
import argparse
import datetime
import itertools
import json
import os
import re
import sys
import unicodedata

ORDER = ["STRONG", "PARTIAL", "WEAK", "NONE", "UNKNOWN"]
COUNTED_ROLES = {"supports", "mixed"}
FULL_TEXT = {"arxiv_html", "pdf"}


def canon(s):
    s = unicodedata.normalize("NFKD", s or "").encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9.+]+", "-", s).strip("-")


class DSU:
    def __init__(self, items):
        self.p = {i: i for i in items}

    def find(self, x):
        while self.p[x] != x:
            self.p[x] = self.p[self.p[x]]
            x = self.p[x]
        return x

    def union(self, a, b):
        self.p[self.find(a)] = self.find(b)

    def groups(self):
        g = {}
        for i in self.p:
            g.setdefault(self.find(i), []).append(i)
        return sorted((sorted(v) for v in g.values()), key=lambda v: (-len(v), v))


def entity_index(rec, aliases):
    """type -> {canonical key -> entity}"""
    idx = {}
    for e in rec.get("entities", []):
        key = canon(e.get("canonical"))
        key = aliases.get(key, key)
        idx.setdefault(e["type"], {})[key] = e
    return idx


def pair_level(a, b, ia, ib, ents, authors_shared, reuse):
    shared = {t: sorted(set(ia.get(t, {})) & set(ib.get(t, {})))
              for t in ("cohort", "dataset", "benchmark", "model", "code")}
    why = []
    if reuse:
        why.append("result reuse: " + "; ".join(reuse))
        return "STRONG", shared, why
    if shared["cohort"]:
        why.append("same cohort: " + ", ".join(shared["cohort"]))
        return "STRONG", shared, why
    if shared["dataset"] and authors_shared:
        why.append("same dataset (%s) and shared authors (%s)" % (", ".join(shared["dataset"]), ", ".join(authors_shared[:3])))
        return "STRONG", shared, why
    if shared["dataset"]:
        why.append("same dataset, different authors: " + ", ".join(shared["dataset"]))
        return "PARTIAL", shared, why
    # Code only produces the numbers if a paper is built on it or measures with
    # it. Two papers that merely compare against llama.cpp as a baseline do
    # not share a measurement pipeline, so baseline-only code stays WEAK.
    core_code = [k for k in shared["code"]
                 if not ia["code"][k].get("baseline") and not ib["code"][k].get("baseline")]
    if core_code and authors_shared:
        why.append("same code (%s) and shared authors (%s)" % (", ".join(core_code), ", ".join(authors_shared[:3])))
        return "PARTIAL", shared, why
    weak = [(t, shared[t]) for t in ("benchmark", "model", "code") if shared[t]]
    if weak or authors_shared:
        why += ["shared %s: %s" % (t, ", ".join(v)) for t, v in weak]
        if authors_shared:
            why.append("shared authors: " + ", ".join(authors_shared[:3]))
        return "WEAK", shared, why
    return "NONE", shared, why


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--work", default="work")
    ap.add_argument("--claim", default=None)
    args = ap.parse_args()
    W = args.work

    papers = json.load(open(os.path.join(W, "papers.json")))
    signals = json.load(open(os.path.join(W, "signals.json")))
    ep = os.path.join(W, "entities.checked.json")
    if not os.path.exists(ep):
        sys.exit("entities.checked.json not found: run check_quotes.py --strip first")
    ents = json.load(open(ep))
    claim = args.claim or ents.get("_claim") or "(claim not given)"
    aliases = {}
    for k, vs in (ents.get("_aliases") or {}).items():
        for v in vs:
            aliases[canon(v)] = canon(k)

    meta_pairs = {(p["a"], p["b"]): p for p in signals.get("pairs", [])}
    pids = sorted(papers)
    known, unknown = [], []
    for pid in pids:
        rec = ents.get(pid)
        why = None
        if papers[pid].get("text_source") not in FULL_TEXT:
            why = "only the %s was available" % (papers[pid].get("text_source") or "metadata")
        elif not rec:
            why = "no entities.json record"
        elif not rec.get("entities"):
            why = "no verified entities extracted"
        (unknown if why else known).append((pid, why))
    unknown_ids = {p for p, _ in unknown}
    idx = {pid: entity_index(ents.get(pid, {}), aliases) for pid in pids}

    def role(pid):
        return (ents.get(pid) or {}).get("role", "unrelated")

    pairs = []
    for a, b in itertools.combinations(pids, 2):
        m = meta_pairs.get((a, b), {})
        reuse = []
        for x, y in ((a, b), (b, a)):
            for e in idx[x].get("result_reuse", {}).values():
                if e.get("target") == y:
                    reuse.append("%s reuses results from %s" % (x, y))
        if a in unknown_ids or b in unknown_ids:
            level, shared, why = "UNKNOWN", {}, ["%s could not be read fully" % (a if a in unknown_ids else b)]
        else:
            level, shared, why = pair_level(a, b, idx[a], idx[b], ents, m.get("shared_authors", []), reuse)
        pairs.append({"a": a, "b": b, "level": level, "shared": shared, "why": why,
                      "citations": m.get("citations", [])})

    counted = [p for p, _ in known if role(p) in COUNTED_ROLES]
    strict, cons = DSU(counted), DSU(counted)
    for pr in pairs:
        if pr["a"] in counted and pr["b"] in counted:
            if pr["level"] == "STRONG":
                strict.union(pr["a"], pr["b"])
                cons.union(pr["a"], pr["b"])
            elif pr["level"] == "PARTIAL":
                cons.union(pr["a"], pr["b"])
    fam_strict, fam_cons = strict.groups(), cons.groups()

    graph = {"claim": claim, "generated": datetime.date.today().isoformat(), "pairs": pairs,
             "counted": counted, "unknown": [{"pid": p, "why": w} for p, w in unknown],
             "families_strict": fam_strict, "families_conservative": fam_cons}
    json.dump(graph, open(os.path.join(W, "graph.json"), "w"), indent=2, ensure_ascii=False)

    # ---------- report ----------
    T = lambda pid: (papers[pid].get("title") or "")[:90]
    n_full = sum(1 for p in pids if papers[p].get("text_source") in FULL_TEXT)
    hi, lo = len(fam_strict), len(fam_cons)
    L = ["# Evidence independence report", "",
         "**Claim audited:** %s  " % claim,
         "**Date:** %s  " % graph["generated"],
         "**Papers:** %d (%d read in full, %d abstract-only or missing)" % (len(pids), n_full, len(pids) - n_full), "",
         "## Answer", ""]
    if counted:
        rng = "%d" % hi if hi == lo else "between %d and %d" % (lo, hi)
        L.append("The %d papers that support the claim and could be read in full form **%s independent "
                 "evidence families**." % (len(counted), rng))
    else:
        L.append("No paper that supports the claim could be read in full, so no family count is possible.")
    if unknown:
        L.append("%d more paper(s) could not be judged and are **not** counted as independent (see Unknown)." % len(unknown))
    others = [p for p, _ in known if role(p) not in COUNTED_ROLES]
    if others:
        L.append("Not counted because their role is not 'supports' or 'mixed': %s." %
                 ", ".join("%s (%s)" % (p, role(p)) for p in others))
    L += ["", "- **%d** = strict count (papers merged only when STRONGLY dependent)" % hi,
          "- **%d** = conservative count (also merged when PARTIALLY dependent)" % lo, ""]

    L += ["## Evidence families (conservative)", ""]
    for i, fam in enumerate(fam_cons, 1):
        L.append("**Family %d**: %s" % (i, ", ".join(fam)))
        for pid in fam:
            L.append("- %s: %s" % (pid, T(pid)))
        binds = [pr for pr in pairs if pr["a"] in fam and pr["b"] in fam and pr["level"] in ("STRONG", "PARTIAL")]
        for pr in binds:
            L.append("  - %s–%s %s: %s" % (pr["a"], pr["b"], pr["level"], "; ".join(pr["why"])))
        L.append("")

    L += ["## All dependent pairs", "", "| pair | level | why |", "|---|---|---|"]
    for lvl in ORDER[:3]:
        for pr in pairs:
            if pr["level"] == lvl:
                L.append("| %s–%s | %s | %s |" % (pr["a"], pr["b"], lvl, "; ".join(pr["why"]).replace("|", "/")))
    L.append("")

    # A shared benchmark, model or code is a common failure point only for
    # papers that depend on it. Code a paper merely compares against is listed
    # apart: a bug in it would not change that paper's own numbers.
    users, baseline_only = {}, {}
    for pr in pairs:
        for t in ("benchmark", "model", "code"):
            for k in pr["shared"].get(t, []):
                for pid in (pr["a"], pr["b"]):
                    if t == "code" and idx[pid]["code"][k].get("baseline"):
                        baseline_only.setdefault((t, k), set()).add(pid)
                    else:
                        users.setdefault((t, k), set()).add(pid)
    rows = [(tk, ps) for tk, ps in users.items() if len(ps) >= 2]
    if rows:
        L += ["## Common failure points", "",
              "Shared benchmarks, models and code do not merge families, but a flaw in any of these "
              "(contamination, a buggy release, a quirk of one checkpoint) would affect every paper that "
              "builds on or measures with it. Papers that only compare against a tool are listed separately.", "",
              "| type | item | papers that depend on it | only as a comparison baseline |", "|---|---|---|---|"]
        for (t, k), ps in sorted(rows, key=lambda kv: (-len(kv[1]), kv[0])):
            L.append("| %s | %s | %s | %s |" % (t, k, ", ".join(sorted(ps)),
                                                ", ".join(sorted(baseline_only.get((t, k), ()))) or "—"))
        L.append("")

    L += ["## Evidence per paper", ""]
    for pid in pids:
        rec = ents.get(pid) or {}
        L.append("### %s — %s" % (pid, T(pid)))
        L.append("role: %s · read from: %s" % (rec.get("role", "?"), papers[pid].get("text_source")))
        for e in rec.get("entities", []):
            L.append('- %s `%s`: "%s"' % (e["type"], canon(e["canonical"]), e["quote"]))
        L.append("")

    if unknown:
        L += ["## Unknown", ""]
        for p, w in unknown:
            L.append("- %s: %s — %s" % (p, T(p), w))
        L.append("")

    L += ["## Graph", "", "```mermaid", "flowchart LR"]
    for pid in pids:
        L.append('  %s["%s"]' % (pid, pid + ": " + re.sub(r'["\[\]]', "", T(pid)[:40])))
    style = {"STRONG": "==>", "PARTIAL": "-->", "WEAK": "-.->"}
    # Past ~40 weak edges the diagram stops being readable; keep the edges
    # that change the family count and say how many weak ones were left out.
    n_weak = sum(pr["level"] == "WEAK" for pr in pairs)
    drop_weak = n_weak > 40
    for pr in pairs:
        if pr["level"] in style and not (drop_weak and pr["level"] == "WEAK"):
            L.append("  %s %s|%s| %s" % (pr["a"], style[pr["level"]], pr["level"].lower(), pr["b"]))
    L += ["```", ""]
    if drop_weak:
        L += ["%d weak edges are not drawn; they are listed under All dependent pairs." % n_weak, ""]
    L += [
          "## Limits of this audit", "",
          "- Only text that could be fetched was read; paywalled papers fall back to the abstract and are marked Unknown.",
          "- Two papers share an entity only if they were given the same canonical key; a missed alias hides a dependency.",
          "- Hidden dependencies (same unpublished data, same annotators, unreported shared code) cannot be seen in text.",
          "- No shared entity found (NONE) is a statement about what the papers say, not proof of independence.", ""]
    open(os.path.join(W, "report.md"), "w").write("\n".join(L))
    print("%d papers: %d counted, %d unknown; families %s; pairs strong/partial/weak = %d/%d/%d -> %s" % (
        len(pids), len(counted), len(unknown), ("%d" % hi if hi == lo else "%d-%d" % (lo, hi)),
        sum(p["level"] == "STRONG" for p in pairs), sum(p["level"] == "PARTIAL" for p in pairs),
        sum(p["level"] == "WEAK" for p in pairs), os.path.join(W, "report.md")))


if __name__ == "__main__":
    sys.exit(main())
