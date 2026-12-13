# entities.json schema

One file per run, written by the agent after reading each paper's text and
its `signals` file. `check_quotes.py` rejects any entity whose quote is not
found in the paper's text, so every entity must be backed by a verbatim quote.

```json
{
  "P01": {
    "role": "supports",
    "role_quote": "our results show that 4-bit quantization preserves accuracy",
    "entities": [
      {
        "type": "dataset",
        "name": "LibriSpeech test-clean",
        "canonical": "librispeech",
        "quote": "We evaluate on the LibriSpeech test-clean split",
        "own_data": false
      },
      {
        "type": "result_reuse",
        "name": "latency numbers from Li et al. 2024",
        "target": "P07",
        "quote": "latency figures are taken from Li et al. [12]"
      }
    ],
    "notes": "Appendix B describes the device set; no new cohort."
  }
}
```

Fields:

| field | required | notes |
|---|---|---|
| `role` | yes | `supports`, `contradicts`, `mixed` or `unrelated` with respect to the claim under audit |
| `role_quote` | yes | Verbatim sentence that shows the role. |
| `entities[].type` | yes | One of `result_reuse`, `cohort`, `dataset`, `benchmark`, `model`, `code` (see dependency-levels.md) |
| `entities[].name` | yes | As the paper names it. |
| `entities[].canonical` | yes | Lower-case key used for matching across papers. Two papers share an entity only if their canonical keys are equal, so pick keys deliberately: `librispeech` for every LibriSpeech split, `llama-3.2-1b` not `llama`. Record merges you made in `aliases` (below). |
| `entities[].quote` | yes | Verbatim text from the paper (whitespace and case may differ). 8–300 characters. |
| `entities[].own_data` | dataset/cohort only | `true` when the paper collected this data itself. Own data is only shared with another paper if that paper names it too. |
| `entities[].baseline` | code only | `true` when the paper only compares against this code (e.g. "we compare with llama.cpp") rather than building on it or measuring with it. Baseline-only code can make a pair WEAK, never PARTIAL. |
| `entities[].target` | result_reuse only | The `P..` id of the reused paper if it is in the set, otherwise a citation string. |
| `notes` | no | Anything the reader should know (e.g. "only abstract available"). |

Optional top-level key:

```json
"_aliases": {"librispeech": ["librispeech test-clean", "libri-speech", "ls-960"]}
```
