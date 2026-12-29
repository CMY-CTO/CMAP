# Search queries

## Term groups
- **G1 (sensing):** "sensor" OR "wearable" OR "mobile sensing" OR "IMU" OR "physiological signal" OR "context-aware"
- **G2 (personalization):** "personalization" OR "personalized" OR "user model" OR "adaptation" OR "profiling" OR "recommendation"
- **G3 (concern):** "privacy" OR "security" OR "protection" OR "fusion" OR "inference"

## Queries
- **Broad:** (G1) AND (G2)
- **Focused (screening pool):** (G1) AND (G2) AND (G3)

## Restrictions
- Fields: title, abstract, keywords
- Years: 2015–2026
- Search date: <YYYY-MM-DD>

## Library-specific notes
| Library | Field setting | Notes |
|---|---|---|
| ACM Digital Library | Advanced search, Title + Abstract + Keywords | Full Boolean string in one query |
| IEEE Xplore | Command search on Document Title, Abstract, Author/Index Keywords | Full Boolean string in one query |
| ScienceDirect | "Title, abstract or author-specified keywords" | Boolean connectors per field are limited, so the query was split by G1 term and results merged by DOI; stemming applies |
| SpringerLink | Title/abstract/keyword search | Stemming applies (*personalization* = *personalized*) |
| Google Scholar | No field-restricted Boolean search | Top 600 results of the focused query screened |

Exact strings as pasted into each library: <paste here>.

## Files
- `hits_summary.csv`: unique hits of the full broad and focused queries (Tab. 2).
- `hits_terms.csv`, `hits_core_pairs.csv`: full-text counts per term and per G1×G2 pair.
- `hit_counts_raw.csv`: raw spreadsheet with all G1×G2×G3 triple counts for all five libraries (App. A). Cells overlap and must not be summed.
