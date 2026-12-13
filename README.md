# Nur Research

Open-source AI agent skills that help researchers find the weak points in
their evidence **before** reviewers do.

Each skill is a folder with a `SKILL.md` (instructions an AI coding agent such
as Claude Code follows) plus small, dependency-free Python scripts that do the
deterministic parts: fetching papers, checking quotes, applying rules. The
model reads; the scripts count and verify.

| Skill | Status | Question it answers |
|---|---|---|
| [`evidence-independence`](skills/evidence-independence/) | v0.1 | *These papers agree, but how many independent pieces of evidence are they really?* |
| `amendment-impact` | planned | *I changed an eligibility criterion mid-review. Which screening decisions does that touch?* |

---

## evidence-independence

> 50 papers support a claim. If 30 of them analysed the same dataset, reused
> one paper's numbers, or came from the same lab, they are not 50 pieces of
> evidence.

Give the agent a list of papers (DOIs, arXiv IDs) and the claim they support.
It returns:

- the number of **independent evidence families**, as a range
  (strict / conservative);
- every dependent pair, classified **STRONG** (shared cohort, reused results,
  same data + same authors), **PARTIAL** (same dataset, different team) or
  **WEAK** (shared benchmark, model or code);
- **common failure points**: benchmarks, checkpoints and libraries that many
  papers lean on;
- papers it could not read, listed as **Unknown** and never counted as
  independent;
- a mermaid graph, and for every link the **verbatim sentence** from the
  paper that supports it.

### How it works

```
paper IDs + claim
  → fetch_papers.py      arXiv / OpenAlex / Crossref: full text, links, authors
  → extract_signals.py   where to look: data, benchmark, model, code, reuse sentences
  → agent reads papers   entities.json: each dataset/model/... with a verbatim quote
  → check_quotes.py      rejects any claim whose quote is not in the paper
  → build_graph.py       pair levels, evidence families, report.md
```

The quote check is the point: the agent cannot add a dependency it cannot
quote, so the report never rests on an invented fact. The rules that turn
shared entities into levels are written down in
[`dependency-levels.md`](skills/evidence-independence/references/dependency-levels.md)
and applied by code, so the same reading always gives the same answer.

### Examples

**[28 papers on running LLMs on phones](skills/evidence-independence/examples/on-device-llm-28/report.md)**:
the claim is "LLMs can run on smartphones at practical speed and accuracy".
All 28 papers were read in full, and the 173 extracted facts all carry a
verified quote.

- 23 papers support the claim (or support it in part). They form **between 21
  and 23 independent evidence families**.
- One lab cluster merges: llm.npu, EdgeMoE and ElastiLM share authors and are
  all built on the same `mllm` engine.
- 5 papers are left out of the count, each for a stated reason. One
  contradicts the claim (latency over 30 s); four measure something else
  (energy, carbon, benchmark accuracy, Jetson boards).
- The bigger risk is not double counting but a single point of failure. **12
  papers produce their own numbers with `llama.cpp`**, and 6 more only use it
  as a comparison baseline. A bug or quirk in one runtime would move most of
  this literature at once. Count-based reviews miss that; this report lists it.

**[5-paper smoke test](skills/evidence-independence/examples/on-device-llm/report.md)**:
MELT, MobileLLM, MobileAIBench and PowerInfer-2, plus AlphaFold as an
off-topic control. Result: 4 families, with AlphaFold correctly excluded.

### Install

**Claude Code**

```bash
git clone https://github.com/Shakibaenur/nur-research.git
mkdir -p ~/.claude/skills
cp -r nur-research/skills/evidence-independence ~/.claude/skills/
```

Then ask, for example: *"Here are 12 arXiv IDs on quantized LLMs on phones.
How independent is the evidence that 4-bit quantization keeps accuracy?"*

**Other agents** (Codex CLI, Gemini CLI, Cursor, …): copy the
`skills/evidence-independence` folder to wherever your agent loads
`SKILL.md` skills from, or point the agent at `SKILL.md` directly.

**Requirements:** Python 3.8+, no packages. `pdftotext` (poppler) is optional
and lets the fetcher read open-access PDFs when no arXiv HTML exists.
Everything it calls is free: arXiv, OpenAlex and Crossref. For heavy use, get a
free OpenAlex key at https://openalex.org/settings/api and
`export OPENALEX_API_KEY=...`.

### Limits (read these)

- Only fetchable text is read. Paywalled papers fall back to the abstract and
  are reported as Unknown. You can drop your own text into `text/Pxx.txt`.
- Two papers share something only if the agent gave it the same canonical key.
  A missed alias hides a dependency; a wrong merge invents one. The report
  lists every shared key so you can check.
- Dependencies a paper does not mention (same annotators, unpublished shared
  data) are invisible to any text-based tool.
- "No shared entity found" is not proof of independence.

### Related tools

This skill sits next to, not on top of, existing work:
[GROOVE](https://es.cochrane.org/es/groovetool) measures primary-study overlap
between systematic reviews in an overview; GWAS sample-overlap methods detect
shared participants from summary statistics;
[LaunderBench](https://arxiv.org/abs/2611.38579) tests whether research agents
notice echoed sources. As far as we know, none of them audits a set of
papers for shared datasets, benchmarks, models, code and reused results and
turns that into an evidence-family count. If you know of one, please open an
issue.

### Tests

```bash
python3 -m unittest discover tests
```

Offline tests with synthetic papers cover every level (STRONG, PARTIAL, WEAK,
UNKNOWN), alias merging, a same-surname author collision, and rejection of an
invented quote.

## Contributing

Issues with real cases are the most useful contribution: a set of papers
where the audit got a dependency wrong, or a dependency it should have found.

## License

[MIT](LICENSE)
