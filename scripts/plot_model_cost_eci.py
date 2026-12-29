#!/usr/bin/env python3
"""Plot estimated inference cost against Epoch Capabilities Index.

All numerical values were verified on 22 December 2026 against:
- Epoch AI ECI estimates: https://epoch.ai/data/eci_scores.csv
- Official OpenAI model documentation for Standard short-context prices.

Cost assumes 3,000 input tokens and 1,000 output tokens per request,
with no caching discount.
"""

from pathlib import Path

import matplotlib.pyplot as plt

# model, ECI, standard cost per 1,000 requests (USD), role
# role: primary = completed baseline model; candidate = optional later model
MODELS = [
    ("GPT-5", 150.00, 13.75, "other"),
    ("GPT-6 Luna", 156.81, 0.80, "primary"),
    ("GPT-6 Sol", 163.79, 16.00, "other"),
    ("GPT-6.1 Sol", 168.02, 16.00, "other"),
    ("GPT-6.1 Terra", 167.51, 8.00, "candidate"),
    ("GPT-6 Astra", 169.43, 80.00, "other"),
    ("GPT-6.2 Sol", 169.37, 16.00, "other"),
    ("GPT-6.2 Astra", 171.07, 64.00, "other"),
    ("GPT-6.3 Astra", 174.75, 64.00, "other"),
]

# Short local offsets keep each label attached to its own point.
# Models that share a price are separated vertically rather than with long leaders.
LABELS = {
    "GPT-5": {"xytext": (7, -10), "ha": "left", "va": "center"},
    "GPT-6 Luna": {"xytext": (7, 0), "ha": "left", "va": "center"},
    "GPT-6 Sol": {"xytext": (7, -11), "ha": "left", "va": "center"},
    "GPT-6.1 Sol": {"xytext": (7, -8), "ha": "left", "va": "center"},
    "GPT-6.1 Terra": {"xytext": (-7, 9), "ha": "right", "va": "center"},
    "GPT-6 Astra": {"xytext": (7, -10), "ha": "left", "va": "center"},
    "GPT-6.2 Sol": {"xytext": (7, 9), "ha": "left", "va": "center"},
    "GPT-6.2 Astra": {"xytext": (-7, 9), "ha": "right", "va": "center"},
    "GPT-6.3 Astra": {"xytext": (-7, 8), "ha": "right", "va": "center"},
}


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    output = root / "img" / "model-cost-eci.pdf"
    output.parent.mkdir(parents=True, exist_ok=True)

    plt.rcParams.update(
        {
            "font.family": "serif",
            "font.size": 10,
            "axes.labelsize": 11,
            "pdf.fonttype": 42,
            "ps.fonttype": 42,
        }
    )

    fig, ax = plt.subplots(figsize=(6.6, 4.4))

    for name, eci, cost, role in MODELS:
        if role == "primary":
            ax.scatter(
                cost,
                eci,
                s=46,
                marker="s",
                color="#1a1a1a",
                edgecolors="#1a1a1a",
                zorder=3,
            )
        elif role == "candidate":
            ax.scatter(
                cost,
                eci,
                s=46,
                marker="D",
                facecolors="white",
                edgecolors="#1a1a1a",
                linewidths=1.0,
                zorder=3,
            )
        else:
            ax.scatter(
                cost,
                eci,
                s=36,
                marker="o",
                facecolors="#d9d9d9",
                edgecolors="#4d4d4d",
                linewidths=0.8,
                zorder=2,
            )
        spec = LABELS[name]
        ax.annotate(
            name,
            xy=(cost, eci),
            xytext=spec["xytext"],
            textcoords="offset points",
            fontsize=9,
            fontweight="bold" if role != "other" else "regular",
            color="#1a1a1a",
            ha=spec["ha"],
            va=spec["va"],
        )

    ax.set_xscale("log")
    ax.set_xlabel("Estimated standard inference cost per 1,000 requests (USD)")
    ax.set_ylabel("Epoch Capabilities Index")
    ax.set_xlim(0.5, 150)
    ax.set_ylim(147.5, 177.8)
    ax.grid(True, which="both", linestyle=":", linewidth=0.5, color="#b0b0b0")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    fig.tight_layout()
    fig.savefig(output, format="pdf")
    plt.close(fig)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
