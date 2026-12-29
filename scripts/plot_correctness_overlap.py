#!/usr/bin/env python3
"""Plot Numerical-Visual correctness overlap from exported complementarity counts.

The four cells are mutually exclusive correctness groups. They are not
predicted-answer agreement groups.
"""

from pathlib import Path
import csv

import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle


def load_overall_counts(path: Path) -> dict[str, int]:
    with path.open(newline="") as handle:
        rows = list(csv.DictReader(handle))
    overall = next(row for row in rows if row["scope"] == "overall")
    return {
        "n": int(overall["common_observations"]),
        "both": int(overall["both_numerical_visual_correct"]),
        "numerical_only": int(overall["numerical_only_correct"]),
        "visual_only": int(overall["visual_only_correct"]),
        "neither": int(overall["neither_numerical_visual_correct"]),
    }


def cell_text(count: int, total: int) -> str:
    return f"{count:,}\n{100.0 * count / total:.1f}%"


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    counts = load_overall_counts(root / "data" / "results" / "complementarity.csv")
    total = counts["n"]
    if counts["both"] + counts["numerical_only"] + counts["visual_only"] + counts["neither"] != total:
        raise ValueError("Correctness groups do not sum to the common scored population.")

    output = root / "img" / "correctness-overlap.pdf"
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

    # Rows: Numerical correct, Numerical incorrect.
    # Columns: Visual correct, Visual incorrect.
    cells = [
        (0, 1, counts["both"], "#4d4d4d", "white"),
        (1, 1, counts["numerical_only"], "#bdbdbd", "#1a1a1a"),
        (0, 0, counts["visual_only"], "#8a8a8a", "white"),
        (1, 0, counts["neither"], "#efefef", "#1a1a1a"),
    ]

    fig, ax = plt.subplots(figsize=(5.8, 4.4))
    for col, row, count, facecolor, textcolor in cells:
        ax.add_patch(
            Rectangle(
                (col, row),
                1,
                1,
                facecolor=facecolor,
                edgecolor="#1a1a1a",
                linewidth=0.8,
            )
        )
        ax.text(
            col + 0.5,
            row + 0.5,
            cell_text(count, total),
            ha="center",
            va="center",
            color=textcolor,
            fontsize=12,
            linespacing=1.35,
        )

    ax.set_xlim(0, 2)
    ax.set_ylim(0, 2)
    ax.set_xticks([0.5, 1.5])
    ax.set_xticklabels(["Visual correct", "Visual incorrect"])
    ax.set_yticks([1.5, 0.5])
    ax.set_yticklabels(["Numerical correct", "Numerical incorrect"])
    ax.tick_params(length=0)
    ax.set_xlabel("Visual prediction")
    ax.set_ylabel("Numerical prediction")
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.set_aspect("equal")

    fig.tight_layout()
    fig.savefig(output, format="pdf")
    plt.close(fig)
    print(f"Wrote {output}")


if __name__ == "__main__":
    main()
