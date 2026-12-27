# The complete weighted gap function for case 427

**Sergio Perez** · 26 December 2026 · Computer-assisted proof for independent review

## Result

[Erdős problem 273](https://www.erdosproblems.com/273) asks whether one class per distinct modulus $m=p-1$, with $p$ prime at least 5, can cover every integer in a finite system. We determine a finite optimization that any proposed cover of one particular type must satisfy. The unrestricted existence question remains open.

Set $L=55440=720\cdot7\cdot11$. Take the admissible divisors of $L$, one residue class per modulus. Fix the following initial six classes, called case 427 because exactly 427 positions modulo 720 are hit once by them.

| Modulus | 4 | 6 | 10 | 12 | 16 | 18 |
|---|---:|---:|---:|---:|---:|---:|
| Residue | 0 | 1 | 0 | 3 | 2 | 5 |

Let $G$ count the gaps modulo $L$ after the grid classes. Let $H$ count the gaps that are $5\bmod6$. The term grid means only the 43 admissible divisors of $L$. Missing grid labels can be inserted arbitrarily, because this can only decrease both counts.

**Theorem.** For every real $\lambda\ge0$, the minimum of $\lambda G+H$ over these layouts is the piecewise-linear function in [the exact table](table.md). There are **31 linear pieces and 30 positive breakpoints**. At the two extremes, $\min H=235$ and $\min G=7804$. Among layouts with $H=235$, the least possible $G$ is **11443**. Among layouts with $G=7804$, the least possible $H$ is **2551**.

The table describes minima for linear objectives. It need not list every attainable pair on a supporting segment or every Pareto-optimal integer pair. The minimum over layouts that extend to a full cover may be larger.

Scott Leibrand's [26 December calculation](https://github.com/scottleibrand/squarefree-remainders/blob/63b6727b805d5271ccb680ff0e69383f51d72021/papers/erdos-273/frontier/Frontier.md) supplied the question, the two ranges starting at 8 and 9, three layouts at the high-weight end, and the original projection checker. This work extends that calculation over the entire interval $0\le\lambda<8$. We also obtain [32 necessary inequalities for full covers](OUTSIDE.md). Neither the finite theorem nor this application uses numerical tables from Notes 1–25 or a claim that the 19 initial cases exhaust all possible covers.

## How to read the result

For $233/36\le\lambda\le8$ an attaining pair is $(7807,2525)$. For $5\le\lambda\le233/36$ one can use $(7915,1826)$. Thus the tradeoff changes abruptly. A layout with 108 more total gaps can leave 699 fewer gaps in the marked progression. The quotient $699/108$ is exactly $233/36$.

For $0\le\lambda\le9/158$ use $(11443,235)$. At the right endpoint the pair $(10969,262)$ ties it. Thus among layouts with 235 marked gaps, even a reduction by one in the total number of gaps is impossible. The other extreme follows from the line of slope 9.

## Verification

A C++17 compiler with support for unsigned 128-bit integers and the common popcount and count-trailing-zeros builtins is needed. Use Python 3.10+ and keep assertions enabled. No optimizer, downloaded tables or external source files are required. The full supporting check can take several minutes.

~~~sh
set -e
python3 -B witness.py > quick
cmp quick checks.txt
c++ -O3 -std=c++17 -ftrapv marked.cpp -o marked
./marked
c++ -O3 -std=c++17 -ftrapv verify.cpp -o verify
./verify < lines.txt > run
python3 -B witness.py run > local
cmp local checks.txt
c++ -O3 -std=c++17 -ftrapv large.cpp -o large
./large > local
cmp local large.txt
python3 -B transfer.py > local
cmp local outside.csv
~~~

The quick check enumerates all 55,440 residues for every layout and tests the lines against the supplied transcript. The full run recomputes the lower bounds. The diagnostic node counts in `expected.txt` and `marked.txt` may vary with tie ordering. Only successful termination and the checked triples matter. As a negative control, `printf '0 1 236\n' | ./verify` must reject the false lower bound. On our run it exited with code 2 and a residual cost of 235.

The full standalone supporting check visited 6,657,332 base nodes, 170,169,963 row nodes and 1,201,128 colour nodes, counting repeated nodes across objectives. The separate checker for the marked progression visited 1,533,129 row projections and 20,180 colour nodes. All layouts were independently marked on the full period. For the ten new breakpoints from 1 through $233/36$, including 1, we also reproduced the bounds directly with the unmodified upstream program.

## Files

* [PROOF.md](PROOF.md) gives the finite comparisons, symmetry proof and a separate proof for the endpoint.
* [table.md](table.md) records the attaining pairs in increasing order of weight.
* `layouts.txt` begins each row with $G,H$, followed by 43 residues in increasing modulus order. The order of the rows is increasing $G$.
* `lines.txt` is a list of $(n,k,T)$ meaning $nG+kH\ge T$. The case $k=0$ checks the limiting coefficient.
* `witness.py` checks the 31 layouts, adjacency, endpoint equalities and interpolation. `verify.cpp` proves the 32 inequalities. `marked.cpp` independently handles the minimum of $H$.
* [OUTSIDE.md](OUTSIDE.md), `large.cpp` and `transfer.py` turn the finite lower bounds into inequalities for exterior moduli, including a version using only exterior moduli all of whose prime divisors are at most $10^8$. The exact coefficients are in `outside.csv`.

## Attribution and scope

The file `verify.cpp` is adapted from [Scott Leibrand's fibers.cpp](https://github.com/scottleibrand/squarefree-remainders/blob/63b6727b805d5271ccb680ff0e69383f51d72021/papers/erdos-273/frontier/fibers.cpp). It includes a marked change notice. The first two layouts are Leibrand's published examples. The upstream [Apache 2.0 license](LICENSE) is included. The remaining layouts were recovered by lifting the optimized projections to actual residues. Sergio Perez directed this research with OpenAI Codex (GPT-6). This is a draft for review. No claim of publication, peer review or priority is made.
