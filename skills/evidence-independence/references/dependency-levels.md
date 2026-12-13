# Dependency levels

Two papers that "agree" are only two pieces of evidence if they could have
been wrong independently. A shared dataset, cohort, result, lab or model is a
shared way of being wrong. This file defines how strongly each kind of sharing
ties two papers together. `build_graph.py` applies these rules mechanically, so
keep the entity types in `entities.json` consistent with the names below.

## Entity types (what a paper can share)

| type | what it is | example |
|---|---|---|
| `result_reuse` | The paper reports or re-analyses numbers produced by another paper rather than producing its own | "we take the latency figures from [12]" |
| `cohort` | The same human participants, patients, devices-in-the-wild or field deployment | "the 2019 UK Biobank sub-cohort" |
| `dataset` | Data the evidence is computed from (training data, measurement traces, survey data) | "LibriSpeech", "our 2023 Pixel 6 traces" |
| `benchmark` | A shared evaluation suite or test set used to score methods | "MMLU", "GLUE", "MLPerf Mobile" |
| `model` | A shared pretrained model or checkpoint the result is built on | "Llama-3.2-1B", "ResNet-50 ImageNet weights" |
| `code` | A shared implementation, harness or library that produces the numbers | "llama.cpp", "the authors' public repo" |
| `lab` | Derived from metadata: shared authors or the same research group | computed, not extracted |

A paper's own new data counts only if it is named or described concretely
enough that another paper could be shown to share it.

## Levels for a pair of papers

| level | meaning | rule (first match wins) |
|---|---|---|
| **STRONG** | Not independent. Count them as one piece of evidence. | One paper's `result_reuse` points at the other; or they share a `cohort`; or they share a `dataset` **and** at least one author |
| **PARTIAL** | Partly independent. Different analysis, same raw material. | They share a `dataset` (no shared author); or they share `code` that neither uses only as a comparison baseline, **and** at least one author |
| **WEAK** | Mostly independent, with a common failure mode worth naming. | They share only a `benchmark`, `model`, `code` or authors |
| **NONE** | No shared entity found in the text that was read. | No match |
| **UNKNOWN** | Cannot judge. | Either paper was read from its abstract only, or has no extracted entities |

Why these choices:
- **Dataset + author is STRONG** because the same team re-analysing its own
  data is the classic "one study, many papers" case that Cochrane asks review
  authors to collapse into one study.
- **Dataset alone is PARTIAL, not STRONG.** Two independent groups analysing
  the same data can still disagree, so their agreement means something, but a
  flaw in the data itself (label noise, sampling bias) is shared.
- **Benchmark and model are WEAK.** Sharing MMLU does not make two papers the
  same experiment, but benchmark contamination or a quirk of one checkpoint
  would hit both, so the report names the shared item.
- **UNKNOWN is never counted as independent.** Absence of evidence of sharing
  in an abstract is not evidence of independence.

## Evidence families

- **Strict count**: connected components when papers are joined by STRONG
  links only. This is the most generous count of independent evidence.
- **Conservative count**: components when joined by STRONG or PARTIAL links.
- The report states the result as a range ("between 7 and 11 independent
  evidence families"), and lists UNKNOWN papers separately rather than
  folding them in.
