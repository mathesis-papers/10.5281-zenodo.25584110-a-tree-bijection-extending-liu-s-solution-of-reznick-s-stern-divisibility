# A tree bijection extending Liu's solution of Reznick's Stern divisibility conjecture

**Authors:** Haobo Ma, Wenlin Zhang

We extend Liu's solution (2 December 2026, Theorem 1, doi:10.5281/zenodo.24734338) of Reznick's conjecture (Journal of Integer Sequences 11, Article 08.4.1, Section 1, p. 3, after (15)) by matching binary prefixes so that divisibility of Stern's sequence by 22 corresponds to divisibility by 27 at every depth. The matching preserves the tests on both consecutive terms and their sum. Among moduli from 2 through 128, agreement of the divisibility counts through depth 14 is equivalent to such a matching, and 14 is sharp.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.25584111](https://doi.org/10.5281/zenodo.25584111)
- Concept DOI: [https://doi.org/10.5281/zenodo.25584110](https://doi.org/10.5281/zenodo.25584110)
- License: CC-BY-4.0
- Version: 2
- Mathesis record: [reznick-2008-dyadic-stern-divisibility](https://mathesis-omega-research.apps.chrono-ai.fun/papers/reznick-2008-dyadic-stern-divisibility?version=2)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A tree bijection extending Liu's solution of Reznick's Stern divisibility conjecture. Mathesis, version 2. https://doi.org/10.5281/zenodo.25584111

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/45d283379d65d62ca324976c21714af047c861f5/D5/S3/PrimeForms/SternBrocot/ReznickSternDivisibility.lean) | No public receipt |
| Corollary (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/45d283379d65d62ca324976c21714af047c861f5/D5/S3/PrimeForms/SternBrocot/ReznickSternDivisibility.lean) | No public receipt |
| Corollary (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/45d283379d65d62ca324976c21714af047c861f5/D5/S3/PrimeForms/SternBrocot/ReznickSternDivisibility.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
