---
name: evidence-independence
description: Audit how many independent pieces of evidence a set of research papers really gives for a claim. Finds papers that share datasets, cohorts, reused results, benchmarks, pretrained models, code or authors, groups them into evidence families, and reports the count as a range with every link backed by a verbatim quote. Use whenever someone has a list of papers (DOIs, arXiv IDs, a reading list, a related-work section, a systematic review's included studies) and asks whether the papers are independent, whether "N studies show X" is really N, whether the evidence base rests on one dataset or benchmark, how much the literature on a claim is double-counted, or wants to stress-test a literature review, thesis chapter, meta-analysis or reviewer's claim of consensus, even if they never say "independence".
---

# Evidence Independence Auditor

Ten papers that agree are worth less than ten if they all analysed the same
dataset, reused one paper's numbers, or came out of one lab. This skill finds
those shared roots and answers one question: **how many independent evidence
families support the claim?**

The answer is honest only if every dependency it reports can be traced to a
sentence in a paper, and every paper it could not read is counted as unknown
rather than as independent. The scripts enforce both; your job is the reading
in step 3.

## What you need from the user

1. **The papers**: DOIs, arXiv IDs or URLs, OpenAlex IDs, or a reading list /
   bibliography you can turn into those. 5–50 papers works well.
2. **The claim** the papers are said to support, in one sentence. If the user
   gives only a topic, propose a claim and confirm it, because a paper's role
   (supports / contradicts) depends on it.

## Workflow

Scripts live in `scripts/` next to this file; they need only Python 3.8+
(`pdftotext` from poppler is optional, for PDFs). Use a fresh working folder
per audit, e.g. `audit-<topic>/`, and pass it as `--work`.

### 1. Fetch the papers

Write the identifiers to `ids.txt`, one per line, then:

```bash
python3 scripts/fetch_papers.py ids.txt --out audit/
```

It prints, per paper, where the text came from: `arxiv_html`, `pdf`,
`abstract` or `none`. Tell the user which papers fell back to the abstract:
they will be reported as Unknown. If the user has PDFs of paywalled papers,
they can drop text into `audit/text/Pxx.txt` and set `text_source` to `pdf`
in `papers.json`, then continue.

If OpenAlex answers slowly or with budget notices, the user can get a free
key at https://openalex.org/settings/api and `export OPENALEX_API_KEY=...`.
Let them sign up themselves; do not create accounts for them.

### 2. Get the hints

```bash
python3 scripts/extract_signals.py --work audit/
```

Read `audit/signals.md`. It lists, per paper, the GitHub / Hugging Face /
data-repository links found, the line numbers of sentences that mention data,
benchmarks, models, code or reused results, and the pairs of papers that
share authors, institutions or links, or cite each other. These are places to
read, not findings.

### 3. Read each paper and write `audit/entities.json`

This is the step that needs judgment. For each paper, open
`audit/text/Pxx.txt` and read the abstract, the experimental setup / methods /
data section, and the lines the signals point to. Then record, following
`references/entity-schema.md`:

- its **role** for the claim, with the sentence that shows it;
- every **dataset, cohort, benchmark, model, code base and reused result** the
  paper's evidence depends on, each with a **verbatim quote** (copy it from the
  text; whitespace and case may differ, and `...` may skip words).

Read `references/dependency-levels.md` before you start: it explains what
each type means and why a shared dataset counts for more than a shared
benchmark.

Choices that decide the answer:

- **Canonical keys are how papers get matched.** Use the same key for the same
  thing across papers (`librispeech` for every LibriSpeech split,
  `llama-2-7b` for "Llama 2 7B" and "LLaMA-2-7B"), and different keys for
  different things (`llama-2-7b` ≠ `llama-2-13b`). When you merge spellings,
  record them under `_aliases`. When unsure whether two names are the same
  thing, keep them apart and say so in `notes`; a false merge invents a
  dependency, a missed one hides it, and the report lists shared items so a
  reader can check.
- **Extract what the evidence depends on, not everything mentioned.** A
  related-work sentence about ImageNet is not a dependency; "we fine-tune the
  ImageNet-pretrained ResNet-50" is.
- **Result reuse is the strongest link.** Look for "taken from", "as reported
  in", "we use the numbers of [x]", baselines copied from another paper. If the
  reused paper is in the set, put its `P..` id in `target`.
- **A paper's own new data** gets `own_data: true` and a key specific to it
  (`melt-device-traces-2024`), so it only matches a paper that names the same
  data.
- **Code a paper only compares against** ("we compare with llama.cpp and
  MNN") gets `baseline: true`. Code a paper is built on or measures with gets
  no flag. A comparison baseline does not produce the paper's own numbers, so
  it never makes a pair PARTIAL and is listed apart in the failure points.
- Put the claim in `_claim` at the top of the file.

Do not add an entity you cannot quote. If the text is silent on something you
suspect (for example, two papers from one lab probably share data), write it
in `notes` and in the report's caveats, not as an entity.

For more than ~15 papers, process them in batches and keep one
`entities.json`; it is fine to read several papers' setup sections in turn
and write their records together.

### 4. Check every quote

```bash
python3 scripts/check_quotes.py --work audit/ --strip
```

Fix every `FAIL` line: usually a paraphrased quote (copy the real sentence),
a typo in `type`, or a missing `canonical`. Re-run until it passes or only
deliberate gaps remain. `--strip` writes `entities.checked.json`, the only
file the next step reads, so an unverified claim cannot reach the report.

### 5. Build the report

```bash
python3 scripts/build_graph.py --work audit/
```

This applies the rules in `references/dependency-levels.md` to every pair,
merges papers into families, and writes `audit/report.md` and
`audit/graph.json`.

### 6. Present the result

Give the user the headline in your reply: the family count as a range, the
one or two dependencies that matter most (the biggest family and why it is
one family), the shared benchmarks or models that are common failure points,
and the papers counted as Unknown. Link `report.md` for the rest. Keep the
report's wording about limits: "no shared entity found" is not proof of
independence.

If a family count looks surprising, sanity-check it before presenting: open
the pairs that formed the biggest family and confirm the shared key is truly
the same thing.

## Wording rules

- Say "the papers form between 3 and 5 independent evidence families", never
  "only 3 papers are valid". Dependence is about counting evidence, not about
  paper quality.
- Say "we found no shared dataset in the text", not "these papers are
  independent".
- Name what is shared ("both evaluate on MMLU"); do not speculate about
  misconduct or intent.
