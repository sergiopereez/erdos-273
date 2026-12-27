# Erdős problem 273 · Covering systems with moduli one less than a prime

**Sergio Perez** · 27 December 2026 · Open problem · Computer-assisted partial results

[Read the 27 December update](updates/2026-12-27/README.md) · [Download the review files](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27) · [Earlier review](https://erdosproblemaday.com/submission/zpcdyk)

The new work gives a conditional argument that modulus **36** is compulsory and that the classes at 4, 6, 12 and 36 are pairwise disjoint. The existence reduction leaves **176 targets in ten starting cases**. The earlier bounds and the new exclusions require independent review. No cover or general impossibility proof is claimed.

* [The Note 18 supplement](updates/2026-12-27/Note-18.pdf) derives the inequality used for a single branch and works through the smallest reported gap.
* [The fixed-period result for case 427](updates/2026-12-27/frontier/README.md) includes a standalone checker and a table of 31 optimal linear pieces.
* [The target list and selection proof](updates/2026-12-27/profiles/README.md) document which comparisons can be reused.

## Original submission of 22 December 2026

[Read the paper](Erdos-273-Sergio-Perez.pdf) · [Browse 25 notes and their TeX sources](notes/README.md) · [Download the certificates](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) · [Reproduce the checks](VERIFY.md)

Can a finite collection of congruence classes cover every integer if the moduli are distinct and each is one less than a prime of at least five? This is [Erdős problem 273](https://erdosproblemaday.com/problem/273). The existence question remains **open** in this work.

### Main claims in the original submission

The arguments in [Note 18](notes/18-eighteen.pdf) and [Note 21](notes/21-parity.pdf) would require every such cover to contain all six moduli **4, 6, 10, 12, 16 and 18**, with at least two of these classes in each parity. After the proposed exclusions and symmetry reductions, [19 starting arrangements](CASES.md) remain. Each still allows arbitrarily large additional moduli.

One arrangement has 375 positions covered exactly once per period of 720. In that case [Notes 22–25](notes/README.md) force the moduli 36 and 72 and reduce their possible placements to one representative under the stated changes of variables. [Note 25](notes/25-single.pdf) describes the surviving pattern. Whether it can be extended to a cover is unresolved.

### A result that can be checked separately

For **any** residues at the six moduli above, at least **247** integers in each block of 720 lie in none of the six classes. At most **429** lie in exactly one. Both bounds are attained by the residues (0, 1, 1, 3, 2, 5), in increasing order of modulus. [Note 20](notes/20-singles.pdf) gives elementary proofs independent of the sieve calculations.

To repeat the finite check with Python 3.10 or later, from the repository root run

~~~sh
python3 -B quick/check.py
~~~

Compare the output with [the reference transcript](quick/expected.txt). The checker enumerates 1,152 normalized assignments. It verifies the elementary bounds and then checks two implications using the supplied lists. Those later checks assume the numerical exclusions. For the computational evidence behind the exclusions, use the [full release and verification instructions](VERIFY.md).

## Scope and credit

Sergio Perez directed the project. OpenAI Codex (GPT-6), including parallel agents, developed the arguments, wrote the notes and code, and ran the calculations. The notes are research drafts. The results are subject to independent review of the mathematical reductions, numerical estimates and verification programs. No independent human verification, formal proof of the whole argument or priority claim is asserted.

The first three notes are in Spanish and the others are in English. See [selected references](REFERENCES.md) for related work and the precise problem statement.
