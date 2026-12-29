# Corpus codebook (172 papers)

| Column | Values |
|---|---|
| `primary_stage` | curation, modeling, actuation, protection (exactly one) |
| `secondary_stages` | `;`-separated subset of the four stages |
| `modality_families` | `;`-separated subset of P, M, C, L, V |
| `personalization_mechanism` | transient_state, statistics, learned_adaptability, split_models, parameter_deltas, conditioning_inputs, text_memory, none |
| `decision_type` | estimate, warn, prompt, adapt, answer, none |
| `evaluation_split` | loso, within_random, within_chronological, other_unreported |
| `leakage_measured` | none, identifiability_probe, membership_inference, attribute_inference, reconstruction, other (`;`-separated) |

Papers combining several mechanisms are coded by the mechanism to which the
paper attributes its reported gain.

Agreement on a random 20% double-coded sample (Cohen's kappa): primary stage
0.86, mechanism 0.74, decision type 0.79, evaluation split 0.81. Remaining
papers were coded by one author and checked by a second.
