# Evidence independence report

**Claim audited:** Large language models can run on smartphones at practical speed and accuracy.  
**Date:** 2026-12-13  
**Papers:** 28 (28 read in full, 0 abstract-only or missing)

## Answer

The 23 papers that support the claim and could be read in full form **between 21 and 23 independent evidence families**.
Not counted because their role is not 'supports' or 'mixed': P13 (contradicts), P23 (unrelated), P24 (unrelated), P25 (unrelated), P26 (unrelated).

- **23** = strict count (papers merged only when STRONGLY dependent)
- **21** = conservative count (also merged when PARTIALLY dependent)

## Evidence families (conservative)

**Family 1**: P07, P08, P11
- P07: Fast On-device LLM Inference with NPUs
- P08: EdgeMoE: Empowering Sparse Large Language Models on Mobile Devices
- P11: Elastic On-Device LLM Service
  - P07–P08 PARTIAL: same code (mllm) and shared authors (Mengwei Xu)
  - P07–P11 PARTIAL: same code (mllm) and shared authors (Daliang Xu, Gang Huang, Mengwei Xu)
  - P08–P11 PARTIAL: same code (mllm) and shared authors (Mengwei Xu, Rongjie Yi)

**Family 2**: P01
- P01: MELTing point: Mobile Evaluation of Language Transformers

**Family 3**: P02
- P02: MobileLLM: Optimizing Sub-billion Parameter Language Models for On-Device Use Cases

**Family 4**: P03
- P03: MobileAIBench: Benchmarking LLMs and LMMs for On-Device Use Cases

**Family 5**: P04
- P04: PowerInfer-2: Fast Large Language Model Inference on a Smartphone

**Family 6**: P05
- P05: Transformer-Lite: High-efficiency Deployment of Large Language Models on Mobile Phone GPUs

**Family 7**: P06
- P06: MNN-LLM: A Generic Inference Engine for Fast Large Language Model Deployment on Mobile Dev

**Family 8**: P09
- P09: LinguaLinked: A Distributed Large Language Model Inference System for Mobile Devices

**Family 9**: P10
- P10: Neuralink: Fast LLM Inference on Smartphones with Neuron Co-Activation Linking

**Family 10**: P12
- P12: PalmBench: A Comprehensive Benchmark of Compressed Large Language Models on Mobile Platfor

**Family 11**: P14
- P14: A Performance Evaluation of a Quantized Large Language Model on Various Smartphones

**Family 12**: P15
- P15: Porting Large Language Models to Mobile Devices for Question Answering

**Family 13**: P16
- P16: MobileQuant: Mobile-friendly Quantization for On-device Language Models

**Family 14**: P17
- P17: A Systematic Evaluation of On-Device LLMs: Quantization, Performance, and Resources

**Family 15**: P18
- P18: Characterizing Mobile SoC for Accelerating Heterogeneous LLM Inference

**Family 16**: P19
- P19: Medicine on the Edge: Comparative Performance Analysis of On-Device LLMs for Clinical Reas

**Family 17**: P20
- P20: When NPUs Are Not Always Faster: A Stage-Level Analysis of Mobile LLM Inference

**Family 18**: P21
- P21: Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inf

**Family 19**: P22
- P22: EdgeFlow: Fast Cold Starts for LLMs on Mobile Devices

**Family 20**: P27
- P27: Scaling LLM Test-Time Compute with Mobile NPU on Smartphones

**Family 21**: P28
- P28: Efficient Deployment of Vision-Language Models on Mobile Devices: A Case Study on OnePlus 

## All dependent pairs

| pair | level | why |
|---|---|---|
| P07–P08 | PARTIAL | same code (mllm) and shared authors (Mengwei Xu) |
| P07–P11 | PARTIAL | same code (mllm) and shared authors (Daliang Xu, Gang Huang, Mengwei Xu) |
| P08–P11 | PARTIAL | same code (mllm) and shared authors (Mengwei Xu, Rongjie Yi) |
| P01–P02 | WEAK | shared benchmark: hellaswag, winogrande |
| P01–P03 | WEAK | shared code: llama.cpp |
| P01–P04 | WEAK | shared model: mistral-7b; shared code: llama.cpp, mlc-llm |
| P01–P05 | WEAK | shared code: mlc-llm |
| P01–P06 | WEAK | shared code: llama.cpp, mlc-llm |
| P01–P07 | WEAK | shared benchmark: hellaswag, winogrande; shared model: mistral-7b; shared code: llama.cpp, mlc-llm |
| P01–P08 | WEAK | shared benchmark: hellaswag, winogrande |
| P01–P10 | WEAK | shared code: llama.cpp |
| P01–P12 | WEAK | shared benchmark: truthfulqa; shared code: llama.cpp, mlc-llm |
| P01–P14 | WEAK | shared code: llama.cpp |
| P01–P15 | WEAK | shared code: llama.cpp |
| P01–P16 | WEAK | shared model: tinyllama-1.1b |
| P01–P17 | WEAK | shared benchmark: hellaswag, truthfulqa; shared code: llama.cpp, lm-evaluation-harness |
| P01–P18 | WEAK | shared code: llama.cpp, mlc-llm |
| P01–P20 | WEAK | shared code: llama.cpp |
| P01–P21 | WEAK | shared code: llama.cpp |
| P01–P22 | WEAK | shared benchmark: hellaswag, winogrande; shared code: llama.cpp |
| P01–P23 | WEAK | shared code: llama.cpp |
| P01–P26 | WEAK | shared model: tinyllama-1.1b; shared code: llama.cpp |
| P01–P27 | WEAK | shared benchmark: winogrande; shared code: llama.cpp |
| P01–P28 | WEAK | shared code: llama.cpp |
| P02–P04 | WEAK | shared benchmark: arc |
| P02–P07 | WEAK | shared benchmark: hellaswag, winogrande |
| P02–P08 | WEAK | shared benchmark: hellaswag, winogrande |
| P02–P11 | WEAK | shared benchmark: arc |
| P02–P17 | WEAK | shared benchmark: hellaswag |
| P02–P22 | WEAK | shared benchmark: hellaswag, winogrande |
| P02–P27 | WEAK | shared benchmark: winogrande |
| P03–P04 | WEAK | shared code: llama.cpp |
| P03–P05 | WEAK | shared model: llama-2-7b |
| P03–P06 | WEAK | shared code: llama.cpp |
| P03–P07 | WEAK | shared model: llama-2-7b, phi-2; shared code: llama.cpp |
| P03–P10 | WEAK | shared model: phi-2; shared code: llama.cpp |
| P03–P12 | WEAK | shared model: llama-2-7b; shared code: llama.cpp |
| P03–P14 | WEAK | shared code: llama.cpp |
| P03–P15 | WEAK | shared code: llama.cpp |
| P03–P17 | WEAK | shared code: llama.cpp |
| P03–P18 | WEAK | shared code: llama.cpp |
| P03–P20 | WEAK | shared code: llama.cpp |
| P03–P21 | WEAK | shared code: llama.cpp |
| P03–P22 | WEAK | shared code: llama.cpp |
| P03–P23 | WEAK | shared code: llama.cpp |
| P03–P26 | WEAK | shared code: llama.cpp |
| P03–P27 | WEAK | shared code: llama.cpp |
| P03–P28 | WEAK | shared code: llama.cpp |
| P04–P05 | WEAK | shared code: mlc-llm |
| P04–P06 | WEAK | shared code: llama.cpp, mlc-llm |
| P04–P07 | WEAK | shared benchmark: mmlu; shared model: mistral-7b; shared code: llama.cpp, mlc-llm |
| P04–P08 | WEAK | shared benchmark: mmlu |
| P04–P10 | WEAK | shared code: llama.cpp |
| P04–P11 | WEAK | shared benchmark: arc |
| P04–P12 | WEAK | shared code: llama.cpp, mlc-llm |
| P04–P14 | WEAK | shared code: llama.cpp |
| P04–P15 | WEAK | shared code: llama.cpp |
| P04–P17 | WEAK | shared benchmark: mmlu; shared code: llama.cpp |
| P04–P18 | WEAK | shared code: llama.cpp, mlc-llm; shared authors: Haibo Chen |
| P04–P20 | WEAK | shared code: llama.cpp |
| P04–P21 | WEAK | shared code: llama.cpp |
| P04–P22 | WEAK | shared benchmark: mmlu; shared code: llama.cpp |
| P04–P23 | WEAK | shared code: llama.cpp |
| P04–P26 | WEAK | shared code: llama.cpp |
| P04–P27 | WEAK | shared benchmark: mmlu; shared code: llama.cpp |
| P04–P28 | WEAK | shared code: llama.cpp |
| P05–P06 | WEAK | shared code: fastllm, mlc-llm |
| P05–P07 | WEAK | shared model: gemma-2b, llama-2-7b; shared code: mlc-llm |
| P05–P12 | WEAK | shared model: llama-2-7b; shared code: mlc-llm |
| P05–P13 | WEAK | shared model: gemma-2b |
| P05–P16 | WEAK | shared model: gemma-2b |
| P05–P18 | WEAK | shared code: mlc-llm |
| P06–P07 | WEAK | shared code: llama.cpp, mlc-llm, mnn |
| P06–P10 | WEAK | shared code: llama.cpp |
| P06–P11 | WEAK | shared code: mnn |
| P06–P12 | WEAK | shared code: llama.cpp, mlc-llm |
| P06–P14 | WEAK | shared code: llama.cpp |
| P06–P15 | WEAK | shared code: llama.cpp |
| P06–P17 | WEAK | shared code: llama.cpp |
| P06–P18 | WEAK | shared code: llama.cpp, mlc-llm, mnn |
| P06–P20 | WEAK | shared code: llama.cpp |
| P06–P21 | WEAK | shared code: llama.cpp, mnn |
| P06–P22 | WEAK | shared code: llama.cpp, mnn |
| P06–P23 | WEAK | shared code: llama.cpp |
| P06–P26 | WEAK | shared code: llama.cpp |
| P06–P27 | WEAK | shared code: llama.cpp |
| P06–P28 | WEAK | shared code: llama.cpp |
| P07–P10 | WEAK | shared model: phi-2; shared code: llama.cpp |
| P07–P12 | WEAK | shared model: llama-2-7b; shared code: llama.cpp, mlc-llm; shared authors: Hao Zhang |
| P07–P13 | WEAK | shared model: gemma-2b |
| P07–P14 | WEAK | shared code: llama.cpp |
| P07–P15 | WEAK | shared code: llama.cpp |
| P07–P16 | WEAK | shared benchmark: lambada; shared model: gemma-2b |
| P07–P17 | WEAK | shared benchmark: hellaswag, mmlu; shared code: llama.cpp |
| P07–P18 | WEAK | shared benchmark: longbench; shared code: llama.cpp, mlc-llm, mnn, powerinfer-2, qnn |
| P07–P20 | WEAK | shared code: llama.cpp |
| P07–P21 | WEAK | shared code: llama.cpp, mllm, mnn, qnn |
| P07–P22 | WEAK | shared benchmark: hellaswag, lambada, mmlu, obqa, winogrande; shared code: llama.cpp, mnn |
| P07–P23 | WEAK | shared code: llama.cpp |
| P07–P26 | WEAK | shared code: llama.cpp |
| P07–P27 | WEAK | shared benchmark: mmlu, winogrande; shared code: llama.cpp, qnn |
| P07–P28 | WEAK | shared code: llama.cpp, mllm |
| P08–P17 | WEAK | shared benchmark: hellaswag, mmlu |
| P08–P21 | WEAK | shared code: mllm |
| P08–P22 | WEAK | shared benchmark: hellaswag, mmlu, winogrande |
| P08–P27 | WEAK | shared benchmark: mmlu, winogrande |
| P08–P28 | WEAK | shared code: mllm |
| P10–P12 | WEAK | shared code: llama.cpp |
| P10–P14 | WEAK | shared code: llama.cpp |
| P10–P15 | WEAK | shared code: llama.cpp |
| P10–P16 | WEAK | shared benchmark: wikitext |
| P10–P17 | WEAK | shared code: llama.cpp |
| P10–P18 | WEAK | shared code: llama.cpp |
| P10–P20 | WEAK | shared code: llama.cpp |
| P10–P21 | WEAK | shared benchmark: wikitext; shared code: llama.cpp |
| P10–P22 | WEAK | shared code: llama.cpp |
| P10–P23 | WEAK | shared code: llama.cpp |
| P10–P26 | WEAK | shared benchmark: wikitext; shared code: llama.cpp |
| P10–P27 | WEAK | shared code: llama.cpp; shared authors: Minxing Huang, Ting Cao, Tuowei Wang |
| P10–P28 | WEAK | shared code: llama.cpp |
| P11–P18 | WEAK | shared model: llama-7b; shared code: mnn |
| P11–P21 | WEAK | shared code: mllm, mnn |
| P11–P22 | WEAK | shared benchmark: obqa; shared code: mnn |
| P11–P28 | WEAK | shared code: mllm |
| P12–P13 | WEAK | shared model: gemma-2-2b, llama-3.2-3b |
| P12–P14 | WEAK | shared code: llama.cpp |
| P12–P15 | WEAK | shared code: llama.cpp |
| P12–P17 | WEAK | shared benchmark: truthfulqa; shared model: llama-3-8b; shared code: llama.cpp |
| P12–P18 | WEAK | shared code: llama.cpp, mlc-llm |
| P12–P20 | WEAK | shared model: llama-3.2-3b; shared code: llama.cpp |
| P12–P21 | WEAK | shared model: llama-3.2-3b; shared code: llama.cpp |
| P12–P22 | WEAK | shared code: llama.cpp |
| P12–P23 | WEAK | shared code: llama.cpp |
| P12–P25 | WEAK | shared model: llama-3.2-3b |
| P12–P26 | WEAK | shared code: llama.cpp |
| P12–P27 | WEAK | shared code: llama.cpp |
| P12–P28 | WEAK | shared code: llama.cpp |
| P13–P16 | WEAK | shared model: gemma-2b |
| P13–P19 | WEAK | shared model: llama-3.2-1b |
| P13–P20 | WEAK | shared model: llama-3.2-3b |
| P13–P21 | WEAK | shared model: llama-3.2-1b, llama-3.2-3b |
| P13–P25 | WEAK | shared model: llama-3.2-3b |
| P13–P27 | WEAK | shared model: llama-3.2-1b |
| P14–P15 | WEAK | shared code: llama.cpp |
| P14–P17 | WEAK | shared code: llama.cpp |
| P14–P18 | WEAK | shared code: llama.cpp |
| P14–P20 | WEAK | shared code: llama.cpp |
| P14–P21 | WEAK | shared code: llama.cpp |
| P14–P22 | WEAK | shared code: llama.cpp |
| P14–P23 | WEAK | shared code: llama.cpp |
| P14–P26 | WEAK | shared code: llama.cpp |
| P14–P27 | WEAK | shared code: llama.cpp |
| P14–P28 | WEAK | shared code: llama.cpp |
| P15–P17 | WEAK | shared code: llama.cpp |
| P15–P18 | WEAK | shared code: llama.cpp |
| P15–P20 | WEAK | shared code: llama.cpp |
| P15–P21 | WEAK | shared code: llama.cpp |
| P15–P22 | WEAK | shared code: llama.cpp |
| P15–P23 | WEAK | shared code: llama.cpp |
| P15–P26 | WEAK | shared code: llama.cpp |
| P15–P27 | WEAK | shared code: llama.cpp |
| P15–P28 | WEAK | shared code: llama.cpp |
| P16–P21 | WEAK | shared benchmark: wikitext |
| P16–P22 | WEAK | shared benchmark: lambada |
| P16–P26 | WEAK | shared benchmark: wikitext; shared model: tinyllama-1.1b |
| P17–P18 | WEAK | shared benchmark: gsm8k; shared code: llama.cpp |
| P17–P20 | WEAK | shared code: llama.cpp |
| P17–P21 | WEAK | shared code: llama.cpp |
| P17–P22 | WEAK | shared benchmark: hellaswag, mmlu; shared code: llama.cpp |
| P17–P23 | WEAK | shared code: llama.cpp |
| P17–P26 | WEAK | shared code: llama.cpp |
| P17–P27 | WEAK | shared benchmark: gsm8k, mmlu; shared code: llama.cpp |
| P17–P28 | WEAK | shared code: llama.cpp |
| P18–P20 | WEAK | shared code: llama.cpp |
| P18–P21 | WEAK | shared code: llama.cpp, mnn, qnn |
| P18–P22 | WEAK | shared code: llama.cpp, mnn |
| P18–P23 | WEAK | shared code: llama.cpp |
| P18–P26 | WEAK | shared code: llama.cpp |
| P18–P27 | WEAK | shared benchmark: gsm8k; shared code: llama.cpp, qnn |
| P18–P28 | WEAK | shared code: llama.cpp |
| P19–P21 | WEAK | shared model: llama-3.2-1b |
| P19–P22 | WEAK | shared model: phi-3-mini |
| P19–P27 | WEAK | shared model: llama-3.2-1b |
| P20–P21 | WEAK | shared model: llama-3.2-3b; shared code: llama.cpp |
| P20–P22 | WEAK | shared code: llama.cpp |
| P20–P23 | WEAK | shared code: llama.cpp |
| P20–P25 | WEAK | shared model: llama-3.2-3b |
| P20–P26 | WEAK | shared code: llama.cpp |
| P20–P27 | WEAK | shared code: llama.cpp |
| P20–P28 | WEAK | shared code: llama.cpp |
| P21–P22 | WEAK | shared code: llama.cpp, mnn |
| P21–P23 | WEAK | shared code: llama.cpp |
| P21–P25 | WEAK | shared model: llama-3.2-3b |
| P21–P26 | WEAK | shared benchmark: wikitext; shared code: llama.cpp |
| P21–P27 | WEAK | shared model: llama-3.2-1b, qwen2.5-1.5b; shared code: llama.cpp, qnn |
| P21–P28 | WEAK | shared code: llama.cpp, mllm |
| P22–P23 | WEAK | shared code: llama.cpp |
| P22–P26 | WEAK | shared code: llama.cpp |
| P22–P27 | WEAK | shared benchmark: mmlu, winogrande; shared code: llama.cpp |
| P22–P28 | WEAK | shared code: llama.cpp |
| P23–P26 | WEAK | shared code: llama.cpp |
| P23–P27 | WEAK | shared code: llama.cpp |
| P23–P28 | WEAK | shared code: llama.cpp |
| P26–P27 | WEAK | shared code: llama.cpp |
| P26–P28 | WEAK | shared code: llama.cpp |
| P27–P28 | WEAK | shared code: llama.cpp |

## Common failure points

Shared benchmarks, models and code do not merge families, but a flaw in any of these (contamination, a buggy release, a quirk of one checkpoint) would affect every paper that builds on or measures with it. Papers that only compare against a tool are listed separately.

| type | item | papers that depend on it | only as a comparison baseline |
|---|---|---|---|
| code | llama.cpp | P01, P03, P12, P14, P15, P17, P20, P21, P23, P26, P27, P28 | P04, P06, P07, P10, P18, P22 |
| benchmark | hellaswag | P01, P02, P07, P08, P17, P22 | — |
| benchmark | mmlu | P04, P07, P08, P17, P22, P27 | — |
| benchmark | winogrande | P01, P02, P07, P08, P22, P27 | — |
| code | mllm | P07, P08, P11, P21, P28 | — |
| model | llama-3.2-3b | P12, P13, P20, P21, P25 | — |
| benchmark | wikitext | P10, P16, P21, P26 | — |
| model | gemma-2b | P05, P07, P13, P16 | — |
| model | llama-2-7b | P03, P05, P07, P12 | — |
| model | llama-3.2-1b | P13, P19, P21, P27 | — |
| benchmark | arc | P02, P04, P11 | — |
| benchmark | gsm8k | P17, P18, P27 | — |
| benchmark | lambada | P07, P16, P22 | — |
| benchmark | obqa | P07, P11, P22 | — |
| benchmark | truthfulqa | P01, P12, P17 | — |
| code | mnn | P06, P11, P21 | P07, P18, P22 |
| code | qnn | P07, P18, P21 | P27 |
| model | mistral-7b | P01, P04, P07 | — |
| model | phi-2 | P03, P07, P10 | — |
| model | tinyllama-1.1b | P01, P16, P26 | — |
| benchmark | longbench | P07, P18 | — |
| benchmark | piqa | P08, P11 | — |
| code | lm-evaluation-harness | P01, P17 | — |
| code | mlc-llm | P01, P12 | P04, P05, P06, P07, P18 |
| model | gemma-2-2b | P12, P13 | — |
| model | llama-3-8b | P12, P17 | — |
| model | llama-7b | P11, P18 | — |
| model | phi-3-mini | P19, P22 | — |
| model | qwen2.5-1.5b | P21, P27 | — |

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
role: mixed · read from: arxiv_html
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

### P05 — Transformer-Lite: High-efficiency Deployment of Large Language Models on Mobile Phone GPUs
role: supports · read from: pdf
- code `mlc-llm`: "We compared the performance of GPU inference with MLC-LLM and CPU"
- code `fastllm`: "3.3 Comparison with MLC-LLM and FastLLM"
- model `chatglm2-6b`: "Llama2 7B and Qwen1.5 4B compared with ChatGLM2 6B and Gemma 2B, because"
- model `gemma-2b`: "Llama2 7B and Qwen1.5 4B compared with ChatGLM2 6B and Gemma 2B, because"
- model `llama-2-7b`: "Llama2 7B and Qwen1.5 4B compared with ChatGLM2 6B and Gemma 2B, because"
- model `qwen1.5-4b`: "Llama2 7B and Qwen1.5 4B compared with ChatGLM2 6B and Gemma 2B, because"

### P06 — MNN-LLM: A Generic Inference Engine for Fast Large Language Model Deployment on Mobile Dev
role: supports · read from: arxiv_html
- code `mnn`: "MNN-LLM: A Generic Inference Engine for Fast Large Language Model Deployment on Mobile Devices"
- code `llama.cpp`: "employing inference engines such as llama.cpp, MLC-LLM, and fastllm"
- code `mlc-llm`: "employing inference engines such as llama.cpp, MLC-LLM, and fastllm"
- code `fastllm`: "employing inference engines such as llama.cpp, MLC-LLM, and fastllm"
- model `qwen2-7b`: "particularly when using Qwen2-7B with shorter prompts"

### P07 — Fast On-device LLM Inference with NPUs
role: supports · read from: arxiv_html
- code `mllm`: "We have implemented llm.npu on top of MLLM (23) and QNN (25)"
- code `qnn`: "We have implemented llm.npu on top of MLLM (23) and QNN (25)"
- code `llama.cpp`: "We compared llm.npu with five competitive baselines, including three industrial open-source engines (llama.cpp (59), TFLite (57), MNN (49))"
- code `tflite`: "We compared llm.npu with five competitive baselines, including three industrial open-source engines (llama.cpp (59), TFLite (57), MNN (49))"
- code `mnn`: "We compared llm.npu with five competitive baselines, including three industrial open-source engines (llama.cpp (59), TFLite (57), MNN (49))"
- code `mlc-llm`: "two state-of-the-art research prototypes (MLC-LLM (75) and PowerInfer-v2 (94))"
- code `powerinfer-2`: "two state-of-the-art research prototypes (MLC-LLM (75) and PowerInfer-v2 (94))"
- benchmark `lambada`: "we employed widely recognized LLM benchmarks, including LAMBADA (68), HellaSwag (103), WinoGrande (4), OpenBookQA (62) and MMLU (43)."
- benchmark `hellaswag`: "we employed widely recognized LLM benchmarks, including LAMBADA (68), HellaSwag (103), WinoGrande (4), OpenBookQA (62) and MMLU (43)."
- benchmark `winogrande`: "we employed widely recognized LLM benchmarks, including LAMBADA (68), HellaSwag (103), WinoGrande (4), OpenBookQA (62) and MMLU (43)."
- benchmark `obqa`: "we employed widely recognized LLM benchmarks, including LAMBADA (68), HellaSwag (103), WinoGrande (4), OpenBookQA (62) and MMLU (43)."
- benchmark `mmlu`: "we employed widely recognized LLM benchmarks, including LAMBADA (68), HellaSwag (103), WinoGrande (4), OpenBookQA (62) and MMLU (43)."
- benchmark `longbench`: "we selected retrieval-based datasets from Longbench, 2wikimqa and TriviaQA (28)"
- model `qwen1.5-1.8b`: "We conducted tests using a variety of typical mobile-sized LLMs: Qwen1.5-1.8B (27), Gemma-2B (9), Phi2-2.7B (16), LLaMA2-Chat-7B (11), and Mistral-7B (14)."
- model `gemma-2b`: "We conducted tests using a variety of typical mobile-sized LLMs: Qwen1.5-1.8B (27), Gemma-2B (9), Phi2-2.7B (16), LLaMA2-Chat-7B (11), and Mistral-7B (14)."
- model `phi-2`: "We conducted tests using a variety of typical mobile-sized LLMs: Qwen1.5-1.8B (27), Gemma-2B (9), Phi2-2.7B (16), LLaMA2-Chat-7B (11), and Mistral-7B (14)."
- model `llama-2-7b`: "We conducted tests using a variety of typical mobile-sized LLMs: Qwen1.5-1.8B (27), Gemma-2B (9), Phi2-2.7B (16), LLaMA2-Chat-7B (11), and Mistral-7B (14)."
- model `mistral-7b`: "We conducted tests using a variety of typical mobile-sized LLMs: Qwen1.5-1.8B (27), Gemma-2B (9), Phi2-2.7B (16), LLaMA2-Chat-7B (11), and Mistral-7B (14)."

### P08 — EdgeMoE: Empowering Sparse Large Language Models on Mobile Devices
role: supports · read from: arxiv_html
- code `mllm`: "we implemented EdgeMoE in the self-developed C++-based large language model inference engine mllm"
- model `minicpm-moe-8x2b`: "The experiments of EdgeMoE for MiniCPM MoE 8x2B model"
- model `switch-transformer`: "we characterize the execution of Switch Transformer"
- benchmark `winogrande`: "test MiniCPM MoE 8x2B model in Winograde, Helloswag, MMLU and PiQA dataset"
- benchmark `hellaswag`: "test MiniCPM MoE 8x2B model in Winograde, Helloswag, MMLU and PiQA dataset"
- benchmark `mmlu`: "test MiniCPM MoE 8x2B model in Winograde, Helloswag, MMLU and PiQA dataset"
- benchmark `piqa`: "test MiniCPM MoE 8x2B model in Winograde, Helloswag, MMLU and PiQA dataset"
- dataset `c4`: "Dataset: C4 [4]."

### P09 — LinguaLinked: A Distributed Large Language Model Inference System for Mobile Devices
role: supports · read from: arxiv_html
- model `bloom`: "For our system evaluation, we utilize the BLOOM series of LLMs"

### P10 — Neuralink: Fast LLM Inference on Smartphones with Neuron Co-Activation Linking
role: supports · read from: arxiv_html
- code `llama.cpp`: "over llama.cpp, LLMFlash, and Neuralink-S, respectively"
- code `llmflash`: "over llama.cpp, LLMFlash, and Neuralink-S, respectively"
- dataset `alpaca`: "Neuralink uses Alpaca as the profiling dataset and is evaluated on Alpaca, OpenWebText, and WikiText during inference"
- benchmark `wikitext`: "evaluated on Alpaca, OpenWebText, and WikiText during inference"
- model `phi-2`: "GeLU-family LLM (Phi-2)"
- model `opt-350m`: "non-activated neurons in OPT-350M on OnePlus 12"

### P11 — Elastic On-Device LLM Service
role: supports · read from: arxiv_html
- code `mnn`: "We use MNN (Jiang et al., 2020) and mllm-NPU (Xu et al., 2024) for GPU/NPU profiling on Mi 14, respectively."
- code `mllm`: "We use MNN (Jiang et al., 2020) and mllm-NPU (Xu et al., 2024) for GPU/NPU profiling on Mi 14, respectively."
- model `llama-7b`: "Measured on LLaMA-7B, Redmi K60 Champion"
- dataset `alpaca-cleaned`: "each sub-model is recovered on about 50M tokens of Alpaca-cleaned"
- benchmark `mmlu-pro`: "ElastiLM collects training samples from a comprehensive benchmark MMLU-Pro"
- benchmark `arc`: "The datasets encompass fundamental language tasks ARC_E/OBQA/PIQA/SCIQ"
- benchmark `obqa`: "The datasets encompass fundamental language tasks ARC_E/OBQA/PIQA/SCIQ"
- benchmark `piqa`: "The datasets encompass fundamental language tasks ARC_E/OBQA/PIQA/SCIQ"

### P12 — PalmBench: A Comprehensive Benchmark of Compressed Large Language Models on Mobile Platfor
role: supports · read from: arxiv_html
- code `llama.cpp`: "These models are converted into experimental formats such as GGUF and K-quant for Llama.cpp"
- code `mlc-llm`: "Measured memory usage (GB) across different platforms using Llama-3-8B and Gemma-2-2B by MLC LLM"
- model `llama-3-8b`: "Measured memory usage (GB) across different platforms using Llama-3-8B and Gemma-2-2B by MLC LLM"
- model `gemma-2-2b`: "Measured memory usage (GB) across different platforms using Llama-3-8B and Gemma-2-2B by MLC LLM"
- model `llama-2-7b`: "In our benchmark, we evaluated the various LLMs, including Llama-2-7b-chat"
- model `llama-3.2-3b`: "the 4-bit Llama-3.2-3B model consuming 25.2% more power than its 3-bit counterpart"
- benchmark `squad`: "using mainstream datasets like Natural Questions (Kwiatkowski et al., 2019) and SQuAD"
- benchmark `natural-questions`: "using mainstream datasets like Natural Questions (Kwiatkowski et al., 2019) and SQuAD"
- benchmark `truthfulqa`: "evaluate hallucination in each quantized LLM using HaluEval (Li et al., 2023a) and TruthfulQA"

### P13 — Are We There Yet? A Measurement Study of Efficiency for LLM Applications on Mobile Devices
role: contradicts · read from: arxiv_html
- code `mediapipe`: "We leverage Google MediaPipe (Google AI, 2025) (recently rebranded as LiteRT) to deploy Gemma-2B and Gemma2-2B"
- code `executorch`: "and PyTorch Executorch (PyTorch, 2025) to deploy the Llama3.2-1B and Llama3.2-3B on the smartphone."
- model `gemma-2b`: "We successfully deployed four small-size LLMs (Gemma-2B, Gemma2-2B, Llama3.2-1B, and Llama3.2-3B) on an Android phone"
- model `gemma-2-2b`: "We successfully deployed four small-size LLMs (Gemma-2B, Gemma2-2B, Llama3.2-1B, and Llama3.2-3B) on an Android phone"
- model `llama-3.2-1b`: "We successfully deployed four small-size LLMs (Gemma-2B, Gemma2-2B, Llama3.2-1B, and Llama3.2-3B) on an Android phone"
- model `llama-3.2-3b`: "We successfully deployed four small-size LLMs (Gemma-2B, Gemma2-2B, Llama3.2-1B, and Llama3.2-3B) on an Android phone"

### P14 — A Performance Evaluation of a Quantized Large Language Model on Various Smartphones
role: mixed · read from: arxiv_html
- code `llama.cpp`: "We would like to extend our gratitude to the llama.cpp [17] project for providing the GGUF format"
- model `orca-mini-v3-7b`: "the orca_mini_v3_7B [14] model, which uses the Llama 2"

### P15 — Porting Large Language Models to Mobile Devices for Question Answering
role: supports · read from: pdf
- code `llama.cpp`: "We employ the llama.cpp framework"

### P16 — MobileQuant: Mobile-friendly Quantization for On-device Language Models
role: supports · read from: arxiv_html
- model `tinyllama-1.1b`: "we evaluate the W8A8 quantized TinyLLaMA-1.1B-Chat-v1.0"
- model `gemma-2b`: "and Gemma-2B Google (2024)."
- model `stablelm-2-1.6b`: "StableLM-2-1.6B Bellagente et al."
- benchmark `wikitext`: "Evaluation: perplexity on WikiText"
- benchmark `lambada`: "and ii) LAMBADA"

### P17 — A Systematic Evaluation of On-Device LLMs: Quantization, Performance, and Resources
role: mixed · read from: arxiv_html
- code `llama.cpp`: "we selected llama.cpp to investigate the performance limits of LLMs on consumer hardware"
- code `lm-evaluation-harness`: "We adopt lm-evaluation-harness (Gao et al., 2024) (version 0.4.8)"
- benchmark `hellaswag`: "HellaSwag, MMLU, and TruthfulQA are all multiple-choice evaluation tasks."
- benchmark `mmlu`: "HellaSwag, MMLU, and TruthfulQA are all multiple-choice evaluation tasks."
- benchmark `truthfulqa`: "HellaSwag, MMLU, and TruthfulQA are all multiple-choice evaluation tasks."
- benchmark `gsm8k`: "the 1.5B model achieves 60.80% accuracy on GSM8K with fp16"
- benchmark `humaneval`: "achieve performance on HumanEval comparable to"
- model `qwen2.5-7b`: "Qwen 2.5’s 7B models surpass Llama 3 8B models on all five tasks"
- model `llama-3-8b`: "Qwen 2.5’s 7B models surpass Llama 3 8B models on all five tasks"

### P18 — Characterizing Mobile SoC for Accelerating Heterogeneous LLM Inference
role: supports · read from: arxiv_html
- code `qnn`: "incorporating NPU support via the QNN-NPU library"
- code `mnn`: "Hetero-layer achieves 5.85, 5.64 and 24.9 speedup compared to MNN-OpenCL, MLC and llama.cpp."
- code `mlc-llm`: "Hetero-layer achieves 5.85, 5.64 and 24.9 speedup compared to MNN-OpenCL, MLC and llama.cpp."
- code `llama.cpp`: "Hetero-layer achieves 5.85, 5.64 and 24.9 speedup compared to MNN-OpenCL, MLC and llama.cpp."
- code `powerinfer-2`: "Even compared to the NPU-only engine like PowerInfer-2-FP16, Hetero-layer achieves 3.29 speedup."
- model `internlm-1.8b`: "and is up to 1092 tokens per second on InternLM-1.8B."
- model `llama-7b`: "In the decoding-heavy multi-turn dialogue task with Llama-7B,"
- benchmark `gsm8k`: "On GSM8K, where prefill and decoding are balanced"
- benchmark `longbench`: "LongBench-TriviaQA"

### P19 — Medicine on the Edge: Comparative Performance Analysis of On-Device LLMs for Clinical Reas
role: supports · read from: arxiv_html
- benchmark `amega`: "Using the open-source AMEGA benchmarking dataset"
- model `phi-3-mini`: "compact general-purpose models like Phi-3 Mini achieve a strong balance"
- model `llama-3.2-1b`: "reaching 120 T/son the Llama 3.2 1B model"

### P20 — When NPUs Are Not Always Faster: A Stage-Level Analysis of Mobile LLM Inference
role: mixed · read from: arxiv_html
- code `llama.cpp`: "We build our analysis framework on top of the llama.cpp [18] inference engine"
- model `llama-3.2-3b`: "We evaluate four Q4_0-quantized models: Llama-3.2-3B (27 repeating layers) [3], Llama-3.1-8B (31 repeating layers), Qwen3-4B (35 repeating layers), and Qwen3-8B"
- model `llama-3.1-8b`: "We evaluate four Q4_0-quantized models: Llama-3.2-3B (27 repeating layers) [3], Llama-3.1-8B (31 repeating layers), Qwen3-4B (35 repeating layers), and Qwen3-8B"
- model `qwen3-4b`: "We evaluate four Q4_0-quantized models: Llama-3.2-3B (27 repeating layers) [3], Llama-3.1-8B (31 repeating layers), Qwen3-4B (35 repeating layers), and Qwen3-8B"
- model `qwen3-8b`: "We evaluate four Q4_0-quantized models: Llama-3.2-3B (27 repeating layers) [3], Llama-3.1-8B (31 repeating layers), Qwen3-4B (35 repeating layers), and Qwen3-8B"

### P21 — Is Your NPU Ready for LLMs? Dissecting the Hidden Efficiency Bottlenecks in Mobile LLM Inf
role: mixed · read from: arxiv_html
- code `llama.cpp`: "Among them, llama.cpp has the most active open-source community, MNN benefits from commercial support, MLLM represents an early NPU-oriented LLM inference framework"
- code `mnn`: "Among them, llama.cpp has the most active open-source community, MNN benefits from commercial support, MLLM represents an early NPU-oriented LLM inference framework"
- code `mllm`: "Among them, llama.cpp has the most active open-source community, MNN benefits from commercial support, MLLM represents an early NPU-oriented LLM inference framework"
- code `qnn`: "Comparison of matmul cycles between the QNN implementation used by GENIE and llama.cpp."
- model `qwen2.5-1.5b`: "on Qwen2.5-1.5B decode on OnePlus 15"
- model `llama-3.2-1b`: "for Llama-3.2-1B and Llama-3.2-3B shows consistent end-to-end gains"
- model `llama-3.2-3b`: "for Llama-3.2-1B and Llama-3.2-3B shows consistent end-to-end gains"
- benchmark `wikitext`: "Perplexity (PPL) is measured on the WikiText-2 test split."

### P22 — EdgeFlow: Fast Cold Starts for LLMs on Mobile Devices
role: supports · read from: arxiv_html
- code `llama.cpp`: "EdgeFlow reduces cold-start latency by up to compared with three state-of-the-art mobile LLM inference frameworks, i.e., llama.cpp, MNN, and llm.npu"
- code `mnn`: "EdgeFlow reduces cold-start latency by up to compared with three state-of-the-art mobile LLM inference frameworks, i.e., llama.cpp, MNN, and llm.npu"
- code `llm.npu`: "EdgeFlow reduces cold-start latency by up to compared with three state-of-the-art mobile LLM inference frameworks, i.e., llama.cpp, MNN, and llm.npu"
- benchmark `lambada`: "we utilize five datasets, i.e., LAMBADA (Paperno et al., 2016), WinoGrande (Sakaguchi et al., 2020), OpenBookQA (Mihaylov et al., 2018), MMLU (Hendrycks et al., 2021), and HellaSwag"
- benchmark `winogrande`: "we utilize five datasets, i.e., LAMBADA (Paperno et al., 2016), WinoGrande (Sakaguchi et al., 2020), OpenBookQA (Mihaylov et al., 2018), MMLU (Hendrycks et al., 2021), and HellaSwag"
- benchmark `obqa`: "we utilize five datasets, i.e., LAMBADA (Paperno et al., 2016), WinoGrande (Sakaguchi et al., 2020), OpenBookQA (Mihaylov et al., 2018), MMLU (Hendrycks et al., 2021), and HellaSwag"
- benchmark `mmlu`: "we utilize five datasets, i.e., LAMBADA (Paperno et al., 2016), WinoGrande (Sakaguchi et al., 2020), OpenBookQA (Mihaylov et al., 2018), MMLU (Hendrycks et al., 2021), and HellaSwag"
- benchmark `hellaswag`: "we utilize five datasets, i.e., LAMBADA (Paperno et al., 2016), WinoGrande (Sakaguchi et al., 2020), OpenBookQA (Mihaylov et al., 2018), MMLU (Hendrycks et al., 2021), and HellaSwag"
- model `phi-3-mini`: "We further evaluate adaptive quantization on Phi3 3.8B"

### P23 — The Battery Price of edge AI: A study of the Environmental Impact of LLM Inference on Mobi
role: unrelated · read from: arxiv_html
- code `llama.cpp`: "using llama.cpp as its inference backend"
- model `gemma-3`: "Gemma 3, Llama 3.2, Qwen 3"

### P24 — Keyword Matters: Unveiling the Energy Sensitivity of On-Device LLM Prompting
role: unrelated · read from: arxiv_html
- dataset `alpaca-gpt4`: "drawn exclusively from two sources: Alpaca-GPT4 and Yelp reviews"
- model `smollm`: "We evaluated models from the Qwen, SmolLM, Gemma, and Llama families"

### P25 — Mobile-MMLU: A Mobile Intelligence Language Understanding Benchmark
role: unrelated · read from: arxiv_html
- benchmark `mobile-mmlu`: "A challenging subset, Mobile-MMLU-Pro, provides advanced evaluation"
- model `qwen2.5-3b`: "Qwen2.5-3B-Instruct achieves 68.1% accuracy on Mobile-MMLU, while Llama-3.2-3B-Instruct scores 50.2%"
- model `llama-3.2-3b`: "Qwen2.5-3B-Instruct achieves 68.1% accuracy on Mobile-MMLU, while Llama-3.2-3B-Instruct scores 50.2%"

### P26 — DVFS for Small Language Model Inference on Mobile Edge Devices
role: unrelated · read from: arxiv_html
- code `llama.cpp`: "q4_0 because it is one of the most widely used and deployment-friendly quantization formats in llama.cpp-based edge inference"
- model `tinyllama-1.1b`: "prominent SLMs: GPT2 [29], Qwen [30], TinyLLaMA [31] and OLMoE [32]"
- model `qwen2.5-0.5b`: "two more recent SLMs Qwen2.5-0.5B [30] and TinyLLaMA [31]"
- benchmark `wikitext`: "Experiments on the WikiText-2 dataset show that the fp16 model achieves a perplexity of 13.91"

### P27 — Scaling LLM Test-Time Compute with Mobile NPU on Smartphones
role: supports · read from: arxiv_html
- code `llama.cpp`: "Our inference system is implemented on top of llama.cpp (16)"
- code `qnn`: "the baseline accuracy achieved by QNN fails to meet"
- model `qwen2.5-1.5b`: "We use Qwen2.5-1.5B and prompt length is set to 4096."
- model `llama-3.2-1b`: "PowerServe/Llama-3.2-1B-PowerServe-QNN29-8G3"
- benchmark `gsm8k`: "MATH500 (21) and GSM8K (9)"
- benchmark `math500`: "MATH500 (21) and GSM8K (9)"
- benchmark `mmlu`: "the WinoGrande (53) accuracy, the MMLU (20) accuracy"
- benchmark `winogrande`: "the WinoGrande (53) accuracy, the MMLU (20) accuracy"

### P28 — Efficient Deployment of Vision-Language Models on Mobile Devices: A Case Study on OnePlus 
role: mixed · read from: arxiv_html
- code `llama.cpp`: "evaluating llama.cpp, MLC-Imp, and mllm in the context of running LLaVA-1.5 7B, MobileVLM-3B, and Imp-v1.5 3B"
- code `mllm`: "evaluating llama.cpp, MLC-Imp, and mllm in the context of running LLaVA-1.5 7B, MobileVLM-3B, and Imp-v1.5 3B"
- model `llava-1.5-7b`: "evaluating llama.cpp, MLC-Imp, and mllm in the context of running LLaVA-1.5 7B, MobileVLM-3B, and Imp-v1.5 3B"
- model `mobilevlm-3b`: "evaluating llama.cpp, MLC-Imp, and mllm in the context of running LLaVA-1.5 7B, MobileVLM-3B, and Imp-v1.5 3B"
- model `imp-v1.5-3b`: "evaluating llama.cpp, MLC-Imp, and mllm in the context of running LLaVA-1.5 7B, MobileVLM-3B, and Imp-v1.5 3B"

## Graph

```mermaid
flowchart LR
  P01["P01: MELTing point: Mobile Evaluation of Lang"]
  P02["P02: MobileLLM: Optimizing Sub-billion Parame"]
  P03["P03: MobileAIBench: Benchmarking LLMs and LMM"]
  P04["P04: PowerInfer-2: Fast Large Language Model "]
  P05["P05: Transformer-Lite: High-efficiency Deploy"]
  P06["P06: MNN-LLM: A Generic Inference Engine for "]
  P07["P07: Fast On-device LLM Inference with NPUs"]
  P08["P08: EdgeMoE: Empowering Sparse Large Languag"]
  P09["P09: LinguaLinked: A Distributed Large Langua"]
  P10["P10: Neuralink: Fast LLM Inference on Smartph"]
  P11["P11: Elastic On-Device LLM Service"]
  P12["P12: PalmBench: A Comprehensive Benchmark of "]
  P13["P13: Are We There Yet? A Measurement Study of"]
  P14["P14: A Performance Evaluation of a Quantized "]
  P15["P15: Porting Large Language Models to Mobile "]
  P16["P16: MobileQuant: Mobile-friendly Quantizatio"]
  P17["P17: A Systematic Evaluation of On-Device LLM"]
  P18["P18: Characterizing Mobile SoC for Accelerati"]
  P19["P19: Medicine on the Edge: Comparative Perfor"]
  P20["P20: When NPUs Are Not Always Faster: A Stage"]
  P21["P21: Is Your NPU Ready for LLMs? Dissecting t"]
  P22["P22: EdgeFlow: Fast Cold Starts for LLMs on M"]
  P23["P23: The Battery Price of edge AI: A study of"]
  P24["P24: Keyword Matters: Unveiling the Energy Se"]
  P25["P25: Mobile-MMLU: A Mobile Intelligence Langu"]
  P26["P26: DVFS for Small Language Model Inference "]
  P27["P27: Scaling LLM Test-Time Compute with Mobil"]
  P28["P28: Efficient Deployment of Vision-Language "]
  P07 -->|partial| P08
  P07 -->|partial| P11
  P08 -->|partial| P11
```

203 weak edges are not drawn; they are listed under All dependent pairs.

## Limits of this audit

- Only text that could be fetched was read; paywalled papers fall back to the abstract and are marked Unknown.
- Two papers share an entity only if they were given the same canonical key; a missed alias hides a dependency.
- Hidden dependencies (same unpublished data, same annotators, unreported shared code) cannot be seen in text.
- No shared entity found (NONE) is a statement about what the papers say, not proof of independence.
