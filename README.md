# Evaluation of Multi-Agent Multimodal Large Language Models for Time Series Understanding and Analysis

Master's thesis at Warsaw University of Technology, Faculty of Electronics and Information Technology (WEiTI).

**Polish title:** Ocena wieloagentowych multimodalnych dużych modeli językowych w analizie i interpretacji szeregów czasowych

**Supervisor:** dr inż. Piotr Andruszkiewicz

## Research objective

The thesis evaluates multi-agent multimodal large language models for time series understanding and analysis.

The implementation is maintained separately:

https://github.com/kusmierzrafal/multimodal-timeseries-agents

## Requirements

A full TeX installation is required, including Polish language support, `pdflatex`, `latexmk`, and Biber. On macOS this is provided by MacTeX.

## Compilation

From the repository root:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=out main.tex
```

The compiled document is written to `out/main.pdf`. An empty bibliography warning is expected until references are added.

## Personal information

Author name and student record book number are kept in a local `personal.tex` file, which is excluded from version control.

```bash
cp personal.example.tex personal.tex
```

Edit `personal.tex` and set:

```latex
\author{Your name}
\album{XXXXXX}
```

If `personal.tex` is absent, the document compiles with placeholder author information. Do not commit `personal.tex` or completed declaration forms containing personal data.
