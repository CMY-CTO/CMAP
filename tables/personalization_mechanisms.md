# Personalization mechanisms: where the user model lives

Full version of Fig. 5 (Sec. 4.5). Rows run from transient to durable; a
compromise becomes more damaging further down.

| Mechanism | User model lives in | Per-user labels | Dominant threat | Applicable defense | Residual exposure | Examples |
|---|---|---|---|---|---|---|
| Transient state (test-time, continual adaptation) | activation statistics | none | steering through the actuation loop | bounded adaptation rate; input validation | nothing persistent, and nothing to audit | wang2020tent, mazankiewicz2020incremental |
| Statistics (normalization, calibration) | a few numbers | none–few | baseline discloses a physiological norm | on-device retention; coarsening | the norm, once a score is displayed | — |
| Learned adaptability (meta-learning, few-shot) | shared initialization and a small support set | few | membership through the support set | keep the support set on device | the support segments | gong2019metasense, li2021meta |
| Split models (federated, clustered) | local and shared weights | few | update inversion; poisoning | secure aggregation; user-level differential privacy | what the shared part encodes about local data | chen2020fedhealth, ouyang2021clusterfl |
| Parameter deltas (fine-tuning, adapters, LoRA) | a per-user weight delta | many | inversion; membership of one person | DP during adaptation; deletion of the delta | a model trained on one person | — |
| Conditioning inputs (user embeddings, tokens) | a vector in a shared table | few–many | identity and attribute inference; bulk read of the table | access control; identity-scrubbed embeddings | scrubbing removes part of the embedding's purpose | — |
| Text memory (retrieval, verbalized profile) | readable text | none–few | direct disclosure; prompt injection | user-visible control; retrieval scoping | the profile leaks in full whenever it leaks | merrill2026transformingPHIA, khasentino2025personalPHLLM |

**Deletion semantics** (Sec. 8): a deletion is verified when the subject-identifiability
probe on the remaining artifacts returns to chance for the deleted subject.
