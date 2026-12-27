# Erdős 273 · A seventh necessary modulus and a finite gap calculation

**Sergio Perez** · 27 December 2026 · Partial results for review

[Note 18 supplement](Note-18.pdf) · [Exact calculation for case 427](frontier/README.md) · [Remaining cases](profiles/case-counts.csv) · [Certificates and source files](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27)

[Problem 273](https://www.erdosproblems.com/273) asks whether one congruence class at each of finitely many distinct moduli $m=p-1$, with $p$ prime and $p\ge5$, can cover every integer. **The question remains open.** Write $A_m$ for the class at modulus $m$ and interpret an absent class as empty.

There are three results to review. The calculation on a fixed period in Section 2 can be checked without accepting the earlier comparison bounds. Section 3 describes the proposed implications for arbitrary finite covers and where the remaining work lies.

## 1. The inequality used in Note 18

The [earlier review](https://erdosproblemaday.com/submission/zpcdyk) reports an independent arithmetic check of 299 leaves of nine trees with the numerical inputs supplied. The reviewers left open the derivation of the comparison and its input estimates.

The [five-page supplement](Note-18.pdf) derives the necessary inequality for a leaf, meaning one branch with specified residue constraints. The weights on all cells are nonnegative. Necessary coverage gives a lower bound on demand. Subtract the cell upper costs and the uniform error allowance, and add back only the guaranteed savings. If a cover extends this branch, the result must satisfy

$$
g=D_0-\sum_C w_C K_C-\epsilon \max_C w_C+\sum_h u_h L_h\leq 0.
$$

The supplement defines the entries and explains the rounding directions. For the smallest reported gap, the exact numerator is $736539144464030291682438935$ with denominator $10^{32}$. This excludes that leaf **conditional on the bounds**. The derivation and the worked example do not prove all earlier exclusions, regenerate all price tables, or certify the infinite remainder.

[Read the derivation as text](Note-18.md) or [download the small replay](https://github.com/sergiopereez/erdos-273/releases/download/partial-2026-12-27/Erdos-273-Note-18-leaf.zip). After extracting it, use Python 3.10 or later with assertions enabled in its directory.

~~~sh
python3 -B check-leaf.py data > local.txt
cmp expected-leaf.txt local.txt
~~~

For review, the priority is whether the passage from the stated upper and lower bounds to the displayed inequality is valid, including the treatment of shared contributions.

## 2. A finite result that can be checked separately

On the period $L=55\,440$, take the 43 divisors of $L$ which are admissible moduli. Fix the following six residues. The label 427 counts how many positions these six classes cover exactly once on a period of 720.

| Modulus | 4 | 6 | 10 | 12 | 16 | 18 |
|---|---:|---:|---:|---:|---:|---:|
| Residue | 0 | 1 | 0 | 3 | 2 | 5 |

Let $G$ count uncovered residues modulo $L$ and let $H$ count the uncovered ones congruent to 5 modulo 6. Over all choices of the other classes the claimed minimum of $\lambda G+H$, for $\lambda\ge0$, has [31 linear pieces](frontier/table.md). The minimum of $G$ is 7,804. At that minimum, the least possible $H$ is 2,551. The minimum of $H$ is 235, which requires at least 11,443 gaps in total.

This extends [Scott Leibrand’s calculation](https://github.com/scottleibrand/squarefree-remainders/blob/63b6727b805d5271ccb680ff0e69383f51d72021/papers/erdos-273/frontier/Frontier.md) to the interval $0\le\lambda<8$. See the [proof](frontier/PROOF.md), [attaining layouts](frontier/layouts.txt) and [consequences beyond the period](frontier/OUTSIDE.md). The quick check counts gaps for the supplied layouts and compares them with the stored supporting inequalities. The [full verification](frontier/README.md#verification) recomputes the lower bounds in C++17. Moduli outside this grid could still cover the gaps.

## 3. Restrictions on arbitrary finite covers

The following claims depend on the comparison arguments in [Notes 1–25](../../notes/README.md), the bounds for arbitrarily large prime divisors, the reductions credited below and the new computer-assisted exclusions. They remain subject to independent review.

* **Modulus 36 is compulsory**, in addition to $4,6,10,12,16,18$. The certificate for the absence of 36 reduces 1,603 ordered pairs to 22 starts and checks 526 terminal certificates with 27,601 weighted comparisons. See `packages/5-without-30/Erdos-273-modulus-36-necessary-Sergio-Perez.zip` in the update. That directory also contains earlier omission arguments.
* **Four classes cover exactly $19/36$ of the integers.** The exclusion of case 339, together with the prior eliminations, forces $A_4$ and $A_6$ to be disjoint. Since 4 and 6 divide 12, an intersection with $A_{12}$ would make it redundant, contradicting necessity. The same argument applies to $A_{36}$ because 4, 6 and 12 all divide 36. Hence the four classes are pairwise disjoint and their densities add to $1/4+1/6+1/12+1/36=19/36$.
* **The ten moduli** $4,6,10,12,16,18,30,36,60,180$ **cover at least 486 of 720 positions**, or $27/40$, with absent classes empty. The proof does not establish that all ten must occur. In particular we have not proved that 30 is compulsory. See the `ten-27-40` package in `packages/6-implications`.

The case number $S$ counts positions covered exactly once by the first six admissible moduli modulo 720. A target records $S$ and residues at 36 and 72 in normalized coordinates. The reduction can replace one cover by another. Conclusions about the existence of a normalized cover therefore have to be distinguished from claims about every original cover.

| Quantity | 26 December | 27 December |
|---|---:|---:|
| Starting cases for existence | 13 | 10 |
| Targets | 242 | 176 |
| Different comparison profiles | 183 | 134 |
| Representatives for the basic comparisons | 107 | 81 |

The [case table](profiles/case-counts.csv) accounts for all **66 removed targets**, including the three complete cases 339, 381 and 382. The last four removals are in case 395 at residue pairs $(2,5),(2,10),(2,11),(2,26)$. The proof uses the restriction on the class at 30 when the residue at 36 is even. Each pair is checked separately in `packages/4-pairs/Erdos-273-395-pass-176-Sergio-Perez.zip`.

The [176 remaining targets](profiles/targets176.txt) are a sufficient list. None is claimed to extend to a cover. The [selection proof](profiles/README.md) specifies which comparisons transfer across targets. A bound that depends on physical residue positions can require a separate calculation. Counts give no measure of the difficulty of what remains.

## Reproducing the update

From the repository root, with Python 3.10 or later and assertions enabled, these two checks need no external files.

~~~sh
U=updates/2026-12-27
python3 -B "$U/profiles/check.py" quick/cases.csv > local-output.txt
cmp "$U/profiles/expected.txt" local-output.txt
(cd "$U/frontier" && python3 -B witness.py) > local-output.txt
cmp "$U/frontier/checks.txt" local-output.txt
~~~

The first check takes the [exclusion list](profiles/excluded.txt) as input. It verifies the remaining list and all 176 assignments to representatives. It does not check the exclusions themselves.

For the comparison proofs, download the [base packet](https://github.com/sergiopereez/erdos-273/releases/download/partial-2026-12-27/Erdos-273-2026-12-26-base.zip), [update](https://github.com/sergiopereez/erdos-273/releases/download/partial-2026-12-27/Erdos-273-2026-12-27-update.zip) and [checksums](SHA256SUMS). The other four files in the manifest are standalone copies of materials in the base. From the directory containing the two packets and this manifest, run

~~~sh
grep -E ' (Erdos-273-2026-12-26-base|Erdos-273-2026-12-27-update)\.zip$' SHA256SUMS | shasum -a 256 -c -
export BASE="$PWD/Erdos-273-2026-12-26-base.zip"
unzip -q "$BASE"
unzip -q Erdos-273-2026-12-27-update.zip
(cd Erdos-273-2026-12-26-base && python3 -B audit.py)
~~~

Use `REPLAY.md` in the base and `START-HERE.md` in the update for the precise input versions and commands. These include the [Notes 1–25 release](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) and [Fahd AfwAllah’s pinned patterns](https://github.com/srfahd/erdos-273/tree/0b9ad547cadf0eeb1c2d89a1397353e89d33f663/patterns). With `NOTE25` and `PAT` set as directed, run inside the extracted update

~~~sh
python3 -B replay.py "$BASE" "$NOTE25" "$PAT"
~~~

The default run checks integrity and finite consistency. The update provides separate commands for the weighted replays, including `--run further` for the four case 395 exclusions. Local checks included exact arithmetic on the individual certificates and selected comparisons between implementations. A complete fresh run of every earlier dependency and every combined replay was not performed. The large-cutoff projection estimates in the update are separate from the case counts. The strongest projection estimate assumes a preprint result that has not been independently checked here.

## Attribution and review status

The analysis uses [Fahd AfwAllah’s prior reduction](https://erdosproblemaday.com/submission/npafcj) and his weighted comparisons. The finite calculation credits Scott Leibrand’s earlier work and includes the adapted checker and its licence. The base packet identifies further sources in `PUBLIC-WORK.md`. Sergio Perez directed the research. OpenAI Codex (GPT-6), including parallel agents, developed the arguments, wrote the code and notes, and ran the local checks. No independent human verification, formal proof of the complete chain, or priority claim is asserted.
