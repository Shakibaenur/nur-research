#!/usr/bin/env python3
"""Resolve a list of paper identifiers and fetch their metadata and full text.

Usage:
    python3 fetch_papers.py ids.txt --out work/

ids.txt holds one identifier per line (blank lines and # comments ignored):
    10.1145/3636534.3649379          a DOI
    https://doi.org/10.1145/...      a DOI URL
    2507.08038  or  arXiv:2507.08038 an arXiv id
    https://arxiv.org/abs/2507.08038 an arXiv URL
    W4392456789                      an OpenAlex work id

Writes:
    work/papers.json        metadata per paper (P01, P02, ...) incl. text_source
    work/text/P01.txt       body text (bibliography removed)
    work/text/P01.bib.txt   bibliography text, when it could be separated

Text sources, tried in order: arXiv HTML -> open-access PDF (needs pdftotext)
-> abstract only. text_source records which one was used, so the report can
say how much of each paper was actually read.

Only the Python standard library is needed. Set OPENALEX_API_KEY to use a
free OpenAlex key (https://openalex.org/settings/api); without one, requests
share a small anonymous daily budget.
"""
import argparse
import html
import html.parser
import http.cookiejar
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

UA = "nur-research-evidence-independence/0.1 (+https://github.com/)"
ARXIV_RE = re.compile(r"(?:arxiv[:./]\s*|arxiv\.org/(?:abs|pdf|html)/)?(\d{4}\.\d{4,5})(?:v\d+)?", re.I)
DOI_RE = re.compile(r"(10\.\d{4,9}/[^\s\"<>]+)", re.I)
OA_RE = re.compile(r"^(W\d+)$", re.I)


# Some publishers (e.g. Nature) bounce PDF requests through a cookie-setting
# redirect and answer 400 if the cookie is not sent back, so keep a jar.
OPENER = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))

# Links that belong to the arXiv / LaTeXML page itself, not to the paper.
INFRA_LINK = re.compile(r"(arxiv\.org/(?!abs|pdf)|info\.arxiv\.org|brucemiller/LaTeXML|arXiv/html_feedback|"
                        r"creativecommons\.org|dlmf\.nist\.gov|math\.nist\.gov)", re.I)


def http_get(url, binary=False, tries=4, accept=None):
    delay = 2.0
    for attempt in range(tries):
        req = urllib.request.Request(url, headers={"User-Agent": UA, **({"Accept": accept} if accept else {})})
        try:
            with OPENER.open(req, timeout=60) as r:
                data = r.read()
                return data if binary else data.decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code in (429, 500, 502, 503, 504) and attempt < tries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            if e.code == 404:
                return None
            raise
        except (urllib.error.URLError, TimeoutError):
            if attempt < tries - 1:
                time.sleep(delay)
                delay *= 2
                continue
            raise
    return None


def openalex(path):
    key = os.environ.get("OPENALEX_API_KEY")
    sep = "&" if "?" in path else "?"
    url = "https://api.openalex.org/" + path + (sep + "api_key=" + key if key else "")
    txt = http_get(url)
    return json.loads(txt) if txt else None


def parse_id(raw):
    s = raw.strip()
    m = OA_RE.match(s)
    if m:
        return {"openalex": m.group(1).upper()}
    if "arxiv" in s.lower() or re.fullmatch(r"\d{4}\.\d{4,5}(v\d+)?", s):
        m = ARXIV_RE.search(s)
        if m:
            return {"arxiv": m.group(1)}
    m = DOI_RE.search(s)
    if m:
        doi = m.group(1).rstrip(".,;)")
        am = re.match(r"10\.48550/arxiv\.(\d{4}\.\d{4,5})", doi, re.I)
        if am:
            return {"arxiv": am.group(1)}
        return {"doi": doi.lower()}
    return None


def abstract_from_inverted(inv):
    if not inv:
        return ""
    pos = []
    for word, idxs in inv.items():
        for i in idxs:
            pos.append((i, word))
    return " ".join(w for _, w in sorted(pos))


def arxiv_meta(aid):
    txt = http_get("https://export.arxiv.org/api/query?id_list=" + aid)
    time.sleep(3)  # arXiv asks for one request every 3 seconds
    if not txt:
        return None
    ns = {"a": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}
    root = ET.fromstring(txt)
    e = root.find("a:entry", ns)
    if e is None or e.find("a:title", ns) is None:
        return None
    doi = e.find("arxiv:doi", ns)
    return {
        "title": " ".join(e.find("a:title", ns).text.split()),
        "year": int(e.find("a:published", ns).text[:4]),
        "authors": [{"name": a.find("a:name", ns).text, "institutions": []} for a in e.findall("a:author", ns)],
        "abstract": " ".join((e.find("a:summary", ns).text or "").split()),
        "doi": doi.text.lower() if doi is not None else None,
        "venue": "arXiv",
    }


def merge_openalex(p, w):
    if not w:
        return
    p["openalex"] = w.get("id", "").rsplit("/", 1)[-1]
    p.setdefault("title", w.get("title") or w.get("display_name"))
    p.setdefault("year", w.get("publication_year"))
    if not p.get("doi") and w.get("doi"):
        p["doi"] = w["doi"].replace("https://doi.org/", "").lower()
    if not p.get("abstract"):
        p["abstract"] = abstract_from_inverted(w.get("abstract_inverted_index"))
    src = ((w.get("primary_location") or {}).get("source") or {})
    if src.get("display_name") and p.get("venue") in (None, "arXiv"):
        p["venue"] = src["display_name"]
    # OpenAlex has institutions; prefer its author list when it is complete.
    oa_auth = []
    for a in w.get("authorships", []):
        oa_auth.append({
            "name": (a.get("author") or {}).get("display_name"),
            "openalex": ((a.get("author") or {}).get("id") or "").rsplit("/", 1)[-1] or None,
            "institutions": [i.get("display_name") for i in a.get("institutions", []) if i.get("display_name")],
        })
    if oa_auth and len(oa_auth) >= len(p.get("authors", [])):
        p["authors"] = oa_auth
    p["referenced_works"] = [r.rsplit("/", 1)[-1] for r in w.get("referenced_works", [])]
    best = w.get("best_oa_location") or {}
    p["oa_pdf"] = best.get("pdf_url")
    for loc in w.get("locations", []):
        url = (loc.get("landing_page_url") or "") + " " + (loc.get("pdf_url") or "")
        m = re.search(r"arxiv\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})", url)
        if m and not p.get("arxiv"):
            p["arxiv"] = m.group(1)


class TextExtractor(html.parser.HTMLParser):
    """Turns arXiv (LaTeXML) HTML into plain text, keeping link targets and
    sending the bibliography to a separate buffer."""

    SKIP = {"script", "style", "nav", "header", "footer", "math", "svg", "button"}
    BLOCK = {"p", "div", "section", "h1", "h2", "h3", "h4", "h5", "li", "tr", "br", "figcaption", "table", "caption"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.body, self.bib, self.links = [], [], []
        self.skip_depth = 0
        self.bib_depth = 0
        self.doc_depth = 0  # >0 only inside the paper itself (ltx_document), not arXiv's page chrome
        self.stack = []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        cls = a.get("class") or ""
        in_bib = "ltx_bibliography" in cls
        in_doc = "ltx_document" in cls.split()
        self.stack.append((tag, in_bib, tag in self.SKIP, in_doc))
        if in_bib:
            self.bib_depth += 1
        if in_doc:
            self.doc_depth += 1
        if tag in self.SKIP:
            self.skip_depth += 1
        href = a.get("href") or ""
        if tag == "a" and self.doc_depth and href.startswith("http") and not INFRA_LINK.search(href):
            self.links.append(href)
        if tag in self.BLOCK:
            (self.bib if self.bib_depth else self.body).append("\n")

    def handle_endtag(self, tag):
        while self.stack:
            t, was_bib, was_skip, was_doc = self.stack.pop()
            if was_bib:
                self.bib_depth -= 1
            if was_skip:
                self.skip_depth -= 1
            if was_doc:
                self.doc_depth -= 1
            if t == tag:
                break
        if tag in self.BLOCK:
            (self.bib if self.bib_depth else self.body).append("\n")

    def handle_data(self, data):
        if self.skip_depth or not self.doc_depth:
            return
        (self.bib if self.bib_depth else self.body).append(data)


def tidy(text):
    text = re.sub(r"[ \t\r\f\v]+", " ", text)
    text = re.sub(r" *\n *", "\n", text)
    return re.sub(r"\n{3,}", "\n\n", text).strip()


def text_from_arxiv_html(aid):
    page = http_get("https://arxiv.org/html/" + aid)
    if not page or "ltx_document" not in page:
        return None
    ex = TextExtractor()
    ex.feed(page)
    return tidy("".join(ex.body)), tidy("".join(ex.bib)), sorted(set(ex.links))


def split_references(text):
    m = None
    for m in re.finditer(r"\n\s*(references|bibliography|literature cited)\s*\n", text, re.I):
        pass  # keep the last heading: earlier hits are usually the table of contents
    if m and m.start() > len(text) * 0.4:
        return text[:m.start()], text[m.start():]
    return text, ""


def text_from_pdf(url):
    if not shutil.which("pdftotext"):
        return None
    data = http_get(url, binary=True, accept="application/pdf")
    if not data or not data[:5].startswith(b"%PDF"):
        return None
    with tempfile.TemporaryDirectory() as d:
        pdf, txt = os.path.join(d, "p.pdf"), os.path.join(d, "p.txt")
        with open(pdf, "wb") as f:
            f.write(data)
        subprocess.run(["pdftotext", "-q", "-layout", pdf, txt], check=False)
        if not os.path.exists(txt):
            return None
        with open(txt, encoding="utf-8", errors="replace") as f:
            full = tidy(f.read())
    body, bib = split_references(full)
    links = sorted(set(u.rstrip(".") for u in re.findall(r"https?://[^\s)\]>,;]+", full) if not INFRA_LINK.search(u)))
    return body, bib, links


def resolve(raw):
    ident = parse_id(raw)
    if not ident:
        return {"input": raw, "error": "could not parse identifier"}
    p = {"input": raw}
    if "arxiv" in ident:
        p["arxiv"] = ident["arxiv"]
        meta = arxiv_meta(ident["arxiv"])
        if meta:
            p.update(meta)
        w = openalex("works/doi:10.48550/arxiv." + ident["arxiv"])
        if not w and p.get("doi"):
            w = openalex("works/doi:" + p["doi"])
        merge_openalex(p, w)
    elif "doi" in ident:
        p["doi"] = ident["doi"]
        merge_openalex(p, openalex("works/doi:" + urllib.parse.quote(ident["doi"], safe="/:")))
        if not p.get("title"):
            cr = http_get("https://api.crossref.org/works/" + urllib.parse.quote(ident["doi"], safe="/:"))
            if cr:
                m = json.loads(cr)["message"]
                p["title"] = (m.get("title") or [""])[0]
                p["year"] = (m.get("issued", {}).get("date-parts") or [[None]])[0][0]
                p["authors"] = [{"name": (a.get("given", "") + " " + a.get("family", "")).strip(),
                                 "institutions": [x.get("name") for x in a.get("affiliation", [])]}
                                for a in m.get("author", [])]
    else:
        merge_openalex(p, openalex("works/" + ident["openalex"]))
    if not p.get("title"):
        p["error"] = "not found in arXiv, OpenAlex or Crossref"
    return p


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("ids", help="file with one identifier per line")
    ap.add_argument("--out", default="work", help="output directory (default: work)")
    ap.add_argument("--force", action="store_true", help="refetch papers already in papers.json")
    args = ap.parse_args()

    os.makedirs(os.path.join(args.out, "text"), exist_ok=True)
    out_json = os.path.join(args.out, "papers.json")
    old = {}
    if os.path.exists(out_json) and not args.force:
        with open(out_json) as f:
            old = {p["input"]: p for p in json.load(f).values()}

    with open(args.ids) as f:
        raws = [l.strip() for l in f if l.strip() and not l.strip().startswith("#")]

    papers = {}
    for n, raw in enumerate(raws, 1):
        pid = "P%02d" % n
        if raw in old and not old[raw].get("error"):
            papers[pid] = old[raw]
            papers[pid]["pid"] = pid
            print("%s  cached  %s" % (pid, papers[pid].get("title", "")[:70]))
            continue
        try:
            p = resolve(raw)
        except Exception as e:  # keep going: one bad id should not sink the run
            p = {"input": raw, "error": "%s: %s" % (type(e).__name__, e)}
        p["pid"] = pid
        got = None
        if not p.get("error"):
            try:
                if p.get("arxiv"):
                    got = text_from_arxiv_html(p["arxiv"])
                    p["text_source"] = "arxiv_html" if got else None
                    if not got:
                        p.setdefault("oa_pdf", "https://arxiv.org/pdf/" + p["arxiv"])
                if not got and p.get("oa_pdf"):
                    got = text_from_pdf(p["oa_pdf"])
                    p["text_source"] = "pdf" if got else None
            except Exception as e:
                p["text_error"] = "%s: %s" % (type(e).__name__, e)
        if got:
            body, bib, links = got
            p["links"] = links
            p["text_chars"] = len(body)
        else:
            body, bib = p.get("abstract") or "", ""
            p["text_source"] = "abstract" if body else "none"
            p["links"] = []
            p["text_chars"] = len(body)
        with open(os.path.join(args.out, "text", pid + ".txt"), "w") as f:
            f.write("TITLE: %s\n\n%s\n" % (p.get("title", ""), body))
        if bib:
            with open(os.path.join(args.out, "text", pid + ".bib.txt"), "w") as f:
                f.write(bib)
        papers[pid] = p
        status = p.get("error") or "%s, %d chars" % (p["text_source"], p["text_chars"])
        print("%s  %-28s %s" % (pid, status[:28], (p.get("title") or raw)[:70]))

    with open(out_json, "w") as f:
        json.dump(papers, f, indent=2, ensure_ascii=False)
    n_full = sum(1 for p in papers.values() if p.get("text_source") in ("arxiv_html", "pdf"))
    print("\n%d papers, %d with full text, %d abstract-only or missing -> %s"
          % (len(papers), n_full, len(papers) - n_full, out_json))


if __name__ == "__main__":
    sys.exit(main())
