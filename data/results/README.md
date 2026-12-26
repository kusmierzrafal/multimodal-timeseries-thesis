# Baseline research results

This directory stores compact aggregate results for the master's thesis. The files are sufficient to regenerate later tables and figures without the implementation repository, raw experiment records, API credentials, network access, or model inference.

## Provenance

The current files were exported from three completed GPT-6 Luna baseline experiments:

- Numerical: `20261226_102603_luna_numerical_0bb7738a`
- Visual: `20261226_111217_luna_visual_80279341`
- Multimodal: `20261226_114842_luna_multimodal_b2bbbc81`

`metadata.json` records the original experiment commits, dataset fingerprint, input-preparation version, evaluation version, reused-prediction provenance, and the export schema. The export commit is distinct from the original experiment commit.

Published GPT-5 scores in `published_reference.csv` are historical ICML 2026 Table 2 aggregates. They are not experimental observations from this project and they are not matched individual predictions.

## Regeneration

From the implementation repository:

```bash
uv run python export_results.py \
  --experiments \
  20261226_102603_luna_numerical_0bb7738a \
  20261226_111217_luna_visual_80279341 \
  20261226_114842_luna_multimodal_b2bbbc81 \
  --output ../multimodal-timeseries-thesis/data/results
```

The exporter requires the local experiment directories. Thesis compilation does not.

## Files

- `metadata.json`: provenance, units, scopes, exclusions, reuse, and pricing assumptions
- `performance.csv`: overall, category, and 15-task scores
- `complementarity.csv`: paired Numerical, Visual, and Multimodal metrics
- `correctness_patterns.csv`: eight correctness combinations
- `statistical_tests.csv`: exploratory McNemar tests with Holm correction
- `efficiency.csv`: provider-reported tokens, latency, and locally estimated cost
- `published_reference.csv`: published GPT-5 reference scores as fractions

## Evaluation scopes

`configuration` scores each baseline on its own successfully parsed answers. Selected counts and coverage use the original experiment selection.

`common` scores the intersection of observations successfully parsed in all three configurations. Original selected counts and coverage are retained and are not replaced by the paired-subset size.

## Units

Accuracy, coverage, and published reference scores are fractions between 0 and 1. Differences reported as `*_pp` are percentage points. Token counts are provider-reported. Costs are local estimates from stored usage and the documented price table. They are not invoices. Fresh-call p95 latency uses the nearest-rank percentile.

Oracle values are theoretical upper bounds for a selector restricted to the available configuration predictions.

Numerical–Visual agreement uses the first character of the TSRBench-normalized predicted answer. Parsed answers outside the available choice labels remain in the paired set and follow the same scoring rule.

The McNemar tests are exploratory and treat paired observations as independent.
