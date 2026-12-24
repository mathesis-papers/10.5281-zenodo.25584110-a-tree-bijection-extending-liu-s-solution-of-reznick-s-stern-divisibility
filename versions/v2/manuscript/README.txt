A tree bijection extending Liu's solution of Reznick's Stern divisibility conjecture
Haobo Ma and Wenlin Zhang, 2026. CC BY 4.0.

Build with Tectonic 0.17.0 using tectonic note.tex or with two runs of
pdflatex note.tex. Both tables and the bibliography are in note.tex.

Run python3 verify.py with Python 3.9 or later and assertions enabled.
The script reads both tables from note.tex. It expands all unit orbits
and compares the three zero tests and the two child labels for every
primitive pair. The moduli 22, 27, 4, 5, 6, 9 and 11 have respectively
360, 648, 12, 24, 24, 72 and 120 such pairs. Refining the first-coordinate
test by the unordered child classes recovers the partitions in the tables.
Theorem 1 uses the resulting matches at every depth by induction.

For Corollary 2 the script computes all descendant vectors through depth 8.
For Corollary 3 it generates Stern values for 0 <= n < 2^14 and compares
the count vectors of all 127 moduli from 2 through 128. The extra pairs
at depth 13 separate at depth 14. Only the groups {4,5}, {6,9,11} and
{22,27} remain. The PDF links the Lean proofs of the count identities.
