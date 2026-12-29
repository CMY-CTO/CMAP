# CMAP: Trustworthy AI for Personalized Sensing — Survey Artifacts

Supplementary material for
*Trustworthy AI in Personalized End-to-End Sensing: A Survey Across Curation,
Modeling, Actuation, and Protection*.

| Folder | Content | Paper reference |
|---|---|---|
| `search/` | Query strings, field restrictions, hit counts per library and term combination | Sec. 2.3, Tab. 2, App. A |
| `screening/` | PRISMA counts, full-text exclusion reasons, per-record screening log | Sec. 2.4, Fig. 2 |
| `audit/` | Coding rules and codes for the 51 audited datasets; per-dataset reporting coverage | Sec. 3, Tab. 3, Tabs. B3–B4, Fig. 3 |
| `corpus/` | Codebook and per-paper codes for the 172-paper corpus | App. C |
| `tables/` | Full personalization-mechanism table (threat, defense, residual exposure) | Sec. 4.5, Fig. 5 |
| `checklists/` | Reporting checklists for dataset releases and personalization results | Sec. 8 |
| `scripts/` | Scripts that reproduce the summary counts and Fig. 3 | — |

## Reproduce

    pip install -r scripts/requirements.txt
    python scripts/summary_counts.py   # counts in Sec. 2.4, 3.5, Tab. 3, App. C
    python scripts/plot_plane.py       # writes figs/fig3_gran_horizon.{pdf,png}

## Notes

- `audit/dataset_audit.csv` is authoritative for all dataset codes in the paper.
  `audit/dataset_details.csv` is the earlier per-channel working sheet and may
  differ in individual values.
- `span_s` in `dataset_audit.csv` converts qualitative spans ("one night",
  "ICU stay") into seconds for plotting; these values are approximate.
- Hit counts were retrieved on <SEARCH DATE>; library counts change over time.

<!-- ## Citation

    @article{cmap2026, title={Trustworthy AI in Personalized End-to-End Sensing: ...}, ...}

## License

Data and documents: CC BY 4.0. Code: MIT. -->
