<p align="center">
  <img src="assets/cover.jpg" alt="Nur Research. Ten papers can cast one shadow. A blue owl in round glasses shines a torch at ten papers in a row, and only one shadow falls on the wall." width="100%">
</p>

<p align="center">
  <img src="https://img.shields.io/badge/works%20with-Claude%20Code-2f6fff?style=flat-square" alt="Works with Claude Code">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6fff?style=flat-square" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/python-3.8%2B-2f6fff?style=flat-square" alt="Python 3.8 or newer">
  <img src="https://img.shields.io/badge/packages%20to%20install-0-e8502f?style=flat-square" alt="No packages to install">
</p>

<p align="center">
  <a href="#what-it-found-in-28-real-papers">Results</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="#how-it-works">How it works</a> ·
  <a href="#what-it-cannot-do">Limits</a> ·
  <a href="#help-make-it-better">Contribute</a>
</p>

# Nur Research

Papers often share a dataset, a lab, a piece of software, or even each other's
numbers. Count them one by one and the evidence looks stronger than it is.

Nur Research is a set of free, open-source skills for AI agents such as Claude
Code. They help you find weak points in your evidence *before* a reviewer does.

| Skill | The question it answers | Status |
|---|---|---|
| [`evidence-independence`](skills/evidence-independence/) | These papers agree, but how many independent pieces of evidence are they? | v0.1, ready to use |
| `amendment-impact` | I changed an inclusion rule in the middle of my review. Which decisions does that affect? | Planned |

## What it found in 28 real papers

We tested one claim: *"Large language models can run on smartphones at
practical speed and accuracy."* All 28 papers were read in full.

| | |
|---|---|
| Papers that support the claim, fully or partly | **23** |
| Independent evidence families they form | **21 to 23** |
| Of those 23, papers whose own numbers come from one tool, `llama.cpp` | **10** |
| Recorded facts with a checked quote from the paper | **173** |

So the papers are mostly independent, which is good news. The risk is somewhere
else: a bug in one piece of software could affect ten of them at once. A simple
paper count would never show you that.

[Read the full report](skills/evidence-independence/examples/on-device-llm-28/report.md)
or a [small 5-paper example](skills/evidence-independence/examples/on-device-llm/report.md).

## Try it

**1. Install** (Claude Code):

```bash
git clone https://github.com/Shakibaenur/nur-research.git
mkdir -p ~/.claude/skills
cp -r nur-research/skills/evidence-independence ~/.claude/skills/
```

**2. Ask in plain words:**

> Here are 12 arXiv IDs on quantized LLMs on phones. How independent is the
> evidence that 4-bit quantization keeps accuracy?

You need a list of papers (DOIs, arXiv IDs or links; 5 to 50 works well) and
the claim they are supposed to support.

**3. Read the report.** It gives you:

- the number of independent evidence families, as a range;
- which papers are connected, how strongly, and the exact sentence that shows it;
- the datasets, models and software that many of the papers rely on;
- the papers it could not read, marked **Unknown** and never counted as independent.

<details>
<summary>Requirements and other agents</summary>

- Python 3.8 or newer. No packages to install.
- Optional: `pdftotext` (from poppler), to read open-access PDFs when a paper
  has no HTML version on arXiv.
- Paper data comes from arXiv, OpenAlex and Crossref, which are free. For heavy
  use, get a free key at https://openalex.org/settings/api and run
  `export OPENALEX_API_KEY=...`.
- Codex CLI, Gemini CLI, Cursor and others: copy the
  `skills/evidence-independence` folder to wherever your agent loads `SKILL.md`
  skills, or point the agent at that file.

</details>

## How it works

```mermaid
flowchart LR
    A[Your papers<br/>and claim] --> B[Fetch<br/>the text]
    B --> C[Agent reads<br/>each paper]
    C --> D{Is the quote<br/>in the paper?}
    D -- no --> X[Rejected]
    D -- yes --> E[Fixed rules<br/>group the papers]
    E --> F[Report]
```

The AI reads. Plain scripts check and count. **If a quote is not in the paper,
the link it supports is thrown out**, so the agent cannot invent a connection.

Each pair of papers gets one level:

| Level | Meaning |
|---|---|
| **Strong** | One reuses the other's results, or they share a cohort, or the same data and an author |
| **Partial** | Same dataset, or the same code and an author |
| **Weak** | Only a benchmark, model, code or author in common |
| **Unknown** | The full text could not be read, or nothing usable was found in it |

The strict count joins only Strong pairs. The careful count also joins Partial
pairs. That is why the answer is a range. The exact rules are in
[`dependency-levels.md`](skills/evidence-independence/references/dependency-levels.md).

## What it cannot do

- It cannot read paywalled papers. You can add their text yourself.
- It cannot see links that a paper does not mention, such as unpublished shared data.
- It can miss a link when two papers use different names for the same thing. The
  report lists every shared item so you can check.
- "No shared item found" does not prove that papers are independent.
- It says nothing about the quality of a paper, only how to count it.

## Related work

- [GROOVE](https://es.cochrane.org/es/groovetool) measures how much systematic
  reviews overlap in the studies they include.
- [LaunderBench](https://arxiv.org/abs/2611.38579) tests whether research agents
  notice repeated sources.

We have not found another tool that checks a set of papers for shared data,
models, code and reused results, and turns that into a count. If you know one,
please open an issue.

## Help make it better

The most useful thing you can send is a real case: a set of papers where the
report got a link wrong, or missed one.
[Open an issue](https://github.com/Shakibaenur/nur-research/issues).

To run the tests (offline, no setup):

```bash
python3 -m unittest discover tests
```

If this saved you from counting the same evidence twice, a star helps other
researchers find it.

## License

[MIT](LICENSE). Made by Shakiba ([Algonur](https://algonur.com)).
