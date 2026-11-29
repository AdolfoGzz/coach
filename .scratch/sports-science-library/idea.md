# Idea: Sports-science library

Not yet grilled. Next step: `/grill-with-docs`, then `/to-spec`.
Depends on: the coach shipping, and evals existing to show whether the library helps.

## Sketch

- A private library of PDFs and articles the athlete trusts, kept in AWS next to the other athlete data, never in this public repo (copyright on books and papers).
- Split into searchable passages, reached through a `search_library` read tool that returns passages with their sources.
- Evals compare coaching with and without the library before it's switched on.
- It can suggest new Coaching principles with sources attached; each still needs the athlete's approval.

## Open questions

- How are passages searched: keyword, embeddings, or both, and where does that index run?
- Which jobs get the tool: chat only, or the Week proposal too?
- Who adds documents, and how?
