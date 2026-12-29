# Dataset audit: coding rules

Two authors coded each dataset from its primary publication and official
documentation and resolved disagreements by discussion.

| Axis | Column | Rule |
|---|---|---|
| Modality family | `families` | By what a stream observes: P physiological, M motion, C context, L position; V flags vision/imaging. Derived steps, calories, and sleep summaries count as C. Multi-family = at least two families released for all subjects or a documented sub-cohort. |
| Derivation level | `level` | L1 raw transducer output; L2 features from a published algorithm; L3 vendor summary from an undisclosed algorithm; a range (e.g. L1-L2) when released streams differ. |
| Provenance | `provenance` | clinical (clinical monitors or encounters), wearable (consumer/research wearables, smartphones), hybrid (both, same subjects). |
| Supervision | `supervision` | CO clinical outcome or reference measurement, EV event/activity, SR self-report, NA clinical narrative, LA language-aligned, NO none. |
| Cohort scale | `subjects`, `subjects_n` | Unique subjects, not recordings. |
| Finest interval | `finest_interval`, `finest_interval_s` | Shortest sampling interval of any released stream; event-driven streams coded "event" (not plotted). |
| Span per subject | `span`, `span_s` | Duration one subject is recorded at the finest interval: reported median if available, else protocol duration. `span_s` is an approximate numeric conversion for plotting. |
| Value range | see `dataset_details.csv` | Physical unit and range per channel as documented; nominal device range otherwise. |

Reporting coverage (`reporting_coverage.csv`): 1 = stated for every released
channel/subject in the paper or official documentation; 0 = absent or partial;
NA = field not applicable (e.g. EMA compliance for datasets without self-report).
