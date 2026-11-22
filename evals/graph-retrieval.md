# Graph retrieval evaluation protocol

The cases and query strings are in [graph-retrieval.json](graph-retrieval.json). Run the portable query tool once per case, capture JSON, compare retrieved concept IDs with each curated expected set, and compare recommended Markdown paths with the directly routed `INDEX.md` baseline. Record precision, recall, extra files, reading-cost word counts, deterministic repeatability, and whether contraindications appear. The expected set is a routing target, not ground truth for every useful concept.

Do not label a direct index path as an executed baseline search. This protocol does not test whether Codex autonomously chooses the script, follows all returned paths, or produces a good implementation. For that, use fresh-session behavioral prompts with blinded scoring and separately record observed results.

Observed results for the current curated set are stored in [graph-retrieval-results.json](graph-retrieval-results.json). Current aggregate: concept precision 0.813, recall 0.967, mean 0.2 extra Markdown references across ten queries. This indicates routing behavior against these expected sets only; it is not a claim of UX quality or Codex behavioral improvement.
