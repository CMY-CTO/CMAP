"""Reproduce the summary counts reported in the survey."""
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]

# ---------------- Dataset audit (Sec. 3.5, Tab. B3-B4) ----------------
audit = pd.read_csv(ROOT / "audit" / "dataset_audit.csv")
fams = audit["families"].str.split(";")
audit["n_fam"] = fams.str.len()

print(f"Datasets: {len(audit)}")
for prov, sub in audit.groupby("provenance"):
    print(f"  {prov:9s} n={len(sub):2d}  single={(sub.n_fam == 1).sum():2d}  multi={(sub.n_fam > 1).sum():2d}")
print(f"Single-family: {(audit.n_fam == 1).sum()}  Multi-family: {(audit.n_fam > 1).sum()}")
print("Family counts:", {f: int(fams.apply(lambda x: f in x).sum()) for f in "PMCLV"})

iv = audit["finest_interval_s"].dropna()
print(f"Finest interval: {iv.min():.2e} s to {iv.max():.0f} s "
      f"({np.log10(iv.max() / iv.min()):.1f} orders of magnitude)")

# ---------------- Reporting coverage (Tab. 3) ----------------
EXPECTED = {
    "sampling_rate": "47/51", "unit_range": "22/51", "device_model": "33/51",
    "firmware": "3/51", "placement": "29/51", "derivation_level": "12/51",
    "sync": "8/51", "missingness": "11/51", "ema_compliance": "9/21",
    "covariates": "4/51", "per_subject_volume": "26/51", "governance": "38/51",
}
rep = pd.read_csv(ROOT / "audit" / "reporting_coverage.csv")
if rep.empty:
    print("\nreporting_coverage.csv is empty; fill it to reproduce Tab. 3.")
else:
    print("\nReporting coverage (computed vs. paper):")
    for field, exp in EXPECTED.items():
        col = pd.to_numeric(rep[field], errors="coerce").dropna()
        got = f"{int(col.sum())}/{len(col)}"
        print(f"  {field:20s} {got:>6s}  paper {exp:>6s}  {'OK' if got == exp else 'MISMATCH'}")

# ---------------- Corpus (Sec. 2.4, App. C) ----------------
corpus = pd.read_csv(ROOT / "corpus" / "coded_corpus.csv")
if corpus.empty:
    print("\ncoded_corpus.csv is empty; fill it to reproduce the corpus counts.")
else:
    print(f"\nCorpus: {len(corpus)} papers (paper: 172), "
          f"dataset papers: {int(corpus.is_dataset_paper.sum())} (paper: 51)")
    print("Primary stage (paper: curation 58, modeling 54, actuation 29, protection 31):")
    print(corpus.primary_stage.value_counts().to_string())
    pers = corpus[corpus.personalization_mechanism != "none"]
    print("\nEvaluation split among papers reporting personalization:")
    print(pers.evaluation_split.value_counts().to_string())
