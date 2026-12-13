# Evidence independence report

**Claim audited:** Large language models can run on smartphones at practical speed and accuracy.  
**Date:** 2026-12-13  
**Papers:** 5 (5 read in full, 0 abstract-only or missing)

## Answer

The 4 papers that support the claim and could be read in full form **4 independent evidence families**.
Not counted because their role is not 'supports' or 'mixed': P05 (unrelated).

- **4** = strict count (papers merged only when STRONGLY dependent)
- **4** = conservative count (also merged when PARTIALLY dependent)

## Evidence families (conservative)

**Family 1**: P01
- P01: MELTing point: Mobile Evaluation of Language Transformers

**Family 2**: P02
- P02: MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases

**Family 3**: P03
- P03: MobileAIBench: Benchmarking LLMs and LMMs for On-Device Use Cases

**Family 4**: P04
- P04: PowerInfer-2: Fast Large Language Model Inference on a Smartphone

## All dependent pairs

| pair | level | why |
|---|---|---|
| P01–P02 | WEAK | shared benchmark: hellaswag, winogrande |
| P01–P03 | WEAK | shared code: llama.cpp |
| P01–P04 | WEAK | shared model: mistral-7b; shared code: llama.cpp, mlc-llm |
| P02–P04 | WEAK | shared benchmark: arc |
| P03–P04 | WEAK | shared code: llama.cpp |

## Common failure points

Shared benchmarks, models and code do not merge families, but a flaw in any of these (contamination, a buggy release, a quirk of one checkpoint) would affect every paper that builds on or measures with it. Papers that only compare against a tool are listed separately.

| type | item | papers that depend on it | only as a comparison baseline |
|---|---|---|---|
| code | llama.cpp | P01, P03, P04 | — |
| benchmark | arc | P02, P04 | — |
| benchmark | hellaswag | P01, P02 | — |
| benchmark | winogrande | P01, P02 | — |
| code | mlc-llm | P01, P04 | — |
| model | mistral-7b | P01, P04 | — |

## Evidence per paper

### P01 — MELTing point: Mobile Evaluation of Language Transformers
role: mixed · read from: arxiv_html
- code `llama.cpp`: "GPU acceleration has been used for MLC-LLM and llama.cpp when it yielded performance benefits."
- code `mlc-llm`: "GPU acceleration has been used for MLC-LLM and llama.cpp when it yielded performance benefits."
- code `lm-evaluation-harness`: "We leveraged the LM-Evaluation Harness (Gao et al., 2021)"
- code `melt`: "we created MELT as a benchmarking framework"
- benchmark `hellaswag`: "HellaSwag (Zellers et al., 2019)"
- benchmark `winogrande`: "Winogrande (Sakaguchi et al., 2021)"
- benchmark `truthfulqa`: "(c) TruthfulQA"
- model `tinyllama-1.1b`: "TinyLlama/TinyLlama-1.1B-Chat-v0.5"
- model `mistral-7b`: "mistralai/Mistral-7B-Instruct-v0.1"

### P02 — MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases
role: supports · read from: arxiv_html
- benchmark `arc`: "including ARC-easy, ARC-challenge (Clark et al., 2018)"
- benchmark `hellaswag`: "HellaSwag (Zellers et al., 2019)"
- benchmark `winogrande`: "WinoGrande (Sakaguchi et al., 2021)"
- benchmark `triviaqa`: "We evaluate pre-trained models on the TQA question answering benchmark (Joshi et al., 2017)"
- benchmark `alpacaeval`: "We evaluate two benchmarks: AlpacaEval (Li et al., 2023)"
- benchmark `mt-bench`: "and MT-Bench (Zheng et al., 2023), a multi-run chat benchmark"
- dataset `mobilellm-api-calling-synthetic`: "we create a synthetic dataset with 5000 training samples and 2500 testing samples"

### P03 — MobileAIBench: Benchmarking LLMs and LMMs for On-Device Use Cases
role: supports · read from: arxiv_html
- benchmark `databricks-dolly`: "for which we use the Databricks-dolly [11] and HotpotQA [44] datasets"
- benchmark `hotpotqa`: "for which we use the Databricks-dolly [11] and HotpotQA [44] datasets"
- benchmark `vqa-v2`: "Among them, VQA-v2 [15], VizWiz [16], GQA [20], and TextVQA [34]"
- benchmark `gqa`: "Among them, VQA-v2 [15], VizWiz [16], GQA [20], and TextVQA [34]"
- code `llama.cpp`: "Inference with Huggingface provides the performance of the original pre-trained models. (2) Llama.cpp"
- model `llama-2-7b`: "Llama 2 7B"
- model `gemma-7b`: "Gemma 7B"
- model `phi-2`: "Phi 2 3B"

### P04 — PowerInfer-2: Fast Large Language Model Inference on a Smartphone
role: supports · read from: arxiv_html
- benchmark `arc`: "The evaluation metrics include Arc Challenge [16], Arc Easy, MMLU [25], and GSM8K [17] benchmarks."
- benchmark `mmlu`: "The evaluation metrics include Arc Challenge [16], Arc Easy, MMLU [25], and GSM8K [17] benchmarks."
- code `opencompass`: "We evaluate inference accuracy using OpenCompass [19], a widely-adopted benchmark suite"
- code `llama.cpp`: "llama.cpp [21], QNN [46], MLC-LLM [53], and LLMFlash [7]."
- code `mlc-llm`: "llama.cpp [21], QNN [46], MLC-LLM [53], and LLMFlash [7]."
- model `mistral-7b`: "namely Mistral(SiLU)-7B, sparse Qwen2-7B [59], Bamboo-7B [52]"
- model `turbosparse-mixtral-47b`: "and TurboSparse-Mixtral-47B [52]"

### P05 — Highly accurate protein structure prediction with AlphaFold
role: unrelated · read from: pdf
- dataset `pdb`: "the Protein Data Bank (PDB)"

## Graph

```mermaid
flowchart LR
  P01["P01: MELTing point: Mobile Evaluation of Lang"]
  P02["P02: MobileLLM: Optimizing Sub-billion Parame"]
  P03["P03: MobileAIBench: Benchmarking LLMs and LMM"]
  P04["P04: PowerInfer-2: Fast Large Language Model "]
  P05["P05: Highly accurate protein structure predic"]
  P01 -.->|weak| P02
  P01 -.->|weak| P03
  P01 -.->|weak| P04
  P02 -.->|weak| P04
  P03 -.->|weak| P04
```

## Limits of this audit

- Only text that could be fetched was read; paywalled papers fall back to the abstract and are marked Unknown.
- Two papers share an entity only if they were given the same canonical key; a missed alias hides a dependency.
- Hidden dependencies (same unpublished data, same annotators, unreported shared code) cannot be seen in text.
- No shared entity found (NONE) is a statement about what the papers say, not proof of independence.
