"""Reproduce Fig. 3: finest sampling interval vs. per-subject span."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figs"
OUT.mkdir(exist_ok=True)

df = pd.read_csv(ROOT / "audit" / "dataset_audit.csv")
skipped = df[df[["finest_interval_s", "span_s"]].isna().any(axis=1)]["dataset"].tolist()
df = df.dropna(subset=["finest_interval_s", "span_s"]).copy()
df["multi"] = df["families"].str.split(";").str.len() > 1

COLORS = {"clinical": "#d62728", "wearable": "#1f77b4", "hybrid": "#2ca02c"}
MONTH = 30 * 86400
XMIN, XMAX, YMIN, YMAX = 2e-5, 3e5, 1, 2e8

fig, ax = plt.subplots(figsize=(6.5, 4.5))
# Empty corner: sub-second sampling sustained for >= 1 month
ax.fill_between([XMIN, 1], MONTH, YMAX, facecolor="none",
                hatch="///", edgecolor="0.65", linewidth=0, zorder=0)
ax.text(3e-5, 1.2e8, "sub-second for $\\geq$1 month", fontsize=7, color="0.4", va="top")

for _, r in df.iterrows():
    c = COLORS[r.provenance]
    size = 12 + 10 * np.log10(max(r.subjects_n, 1)) ** 2
    ax.scatter(r.finest_interval_s, r.span_s, s=size, linewidths=1, alpha=0.75,
               facecolors=c if r.multi else "none", edgecolors=c, zorder=2)
    ax.annotate(r.dataset, (r.finest_interval_s, r.span_s), fontsize=5,
                xytext=(3, 3), textcoords="offset points")

ax.set_xscale("log"); ax.set_yscale("log")
ax.set_xlim(XMIN, XMAX); ax.set_ylim(YMIN, YMAX)
ax.set_xticks([1e-4, 1e-3, 1e-2, 1, 60, 3600, 86400])
ax.set_xticklabels(["0.1 ms", "1 ms", "10 ms", "1 s", "1 min", "1 h", "1 d"])
ax.set_yticks([1, 60, 3600, 86400, 604800, MONTH, 31536000])
ax.set_yticklabels(["1 s", "1 min", "1 h", "1 d", "1 wk", "1 mo", "1 yr"])
ax.set_xlabel("Finest sampling interval")
ax.set_ylabel("Span recorded at that interval per subject")
ax.grid(True, which="major", linewidth=0.3, alpha=0.5)

handles = [Line2D([], [], marker="o", ls="", color=c, label=p) for p, c in COLORS.items()]
handles += [Line2D([], [], marker="o", ls="", mfc="0.4", mec="0.4", label="multi-family"),
            Line2D([], [], marker="o", ls="", mfc="none", mec="0.4", label="single-family")]
ax.legend(handles=handles, fontsize=7, loc="lower right", frameon=False)

fig.tight_layout()
fig.savefig(OUT / "fig3_gran_horizon.pdf", bbox_inches="tight")
fig.savefig(OUT / "fig3_gran_horizon.png", dpi=300, bbox_inches="tight")

print(f"Plotted {len(df)} datasets; not plotted (event-driven or pooled): {skipped}")
inside = df[(df.finest_interval_s < 1) & (df.span_s >= MONTH)]
if len(inside):
    print("WARNING: datasets inside the 'empty' region:", inside.dataset.tolist())
