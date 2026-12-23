# Dataset preparation

Working note for later thesis writing. Not manuscript text.

## Dataset

- TSRBench, ICML 2026.
- Hugging Face: `umd-zhou-lab/TSRBench`.
- 4,125 observations across 12 tasks.

| Dimension | Observations |
| --- | ---: |
| Perception | 700 |
| Reasoning | 1,710 |
| Prediction | 1,080 |
| Decision | 635 |
| Total | 4,125 |

## Reference implementation

- Repository: https://github.com/tianyi-lab/TSRBench
- Commit: `6b1b5ef03bd6a2627cd6853d2bce403be745caf6`

## Input preparation

- Numerical: complete numerical sequences.
- Visual: original question, options, and chart.
- Multimodal: numerical sequences and chart.
- Original prompt templates retained wherever applicable.
- Original text-only subsampling removed intentionally to improve comparability between configurations.
- Original numerical precision retained.

## Chart preparation and validation

- All 4,125 charts generated and persisted as JPEG files.
- Identical image bytes reused across configurations.
- Original multimodal renderer compatibility verified on 18 observations covering all 12 tasks.
- All 18 charts were byte-identical and pixel-identical.
- Visual and multimodal renderer compatibility additionally verified on 12 representative observations.

## Methodological considerations

- Missing series names and dataset schema adaptations.
- Original perception placeholders in visual and multimodal prompts.
- Unresolved abductive reasoning timestamp/probability alignment.
- No model inference or experimental results yet.

## Implementation reference

- Repository: https://github.com/kusmierzrafal/multimodal-timeseries-agents
- Commit: `ffacaeec6b36744a71145d8083a2c73513137bfa`
