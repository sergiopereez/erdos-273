# Why a cover must pass each leaf test

**Sergio Perez** · Erdős problem 273 · Companion to Note 18 · 26 December 2026

**Claim.** Take one class for each of finitely many distinct moduli $m$ with $m+1$ prime and at least 5. A *leaf* fixes some residue choices and allows sets of choices for the rest. If a cover of all integers respects the leaf, then, under the two numerical bounds specified below,

$$
\boxed{\displaystyle g=D_0-\sum_C w_C K_C-\epsilon\max_C w_C+\sum_h u_h L_h\ \le 0.}
\tag{1}
$$

The first term measures how much remains after allowing for moduli whose prime factors are at most 11. The next two terms subtract an upper bound on what larger prime factors can supply. The last term restores a guaranteed saving because a modulus must keep one assignment across all rank states. A strictly positive $g$ excludes this leaf.

## What must be supplied

**Leaf data.** The trees in `trees/*.json` record the choices allowed at each leaf, weighted tests and multipliers for auxiliary inequalities. Section 2 derives the lower demand $D_0$. Sections 3 and 4 state the two numerical hypotheses, (4) and (6), and derive the nonnegative coefficients $w_C,u_h$ from the leaf. The proof does not require the optimization that found these weights.

**Upper table.** $K_C$ bounds the contribution in each of 96 cells, subject to a common error budget $\epsilon$. In cell order add column 6 minus column 7 from *each* of `high/early.txt` and `outer/high.txt`, then divide by $S=10^{16}$. The first table covers primes 13 through 101, the second all larger primes. The first five columns identify the cell. The totals are

$$
 S\sum_C K_C=1\,117\,211\,477\,254\,010,\qquad
 S\epsilon=281\,437\,906\,704.
$$

**Lower table.** Each $L_h$ is a guaranteed saving for a nonnegative six-by-96 array $W_h$. In order, the files `walls`, `trained`, `fresh`, `pick61`, `odd61`, `heal61` and `under61` with suffix `.txt` supply $13,10,9,16,17,13,15$ arrays. Divide entries by $10^7$. The first 13 savings are in `high/credits.txt` in units $S^{-1}$. For the rest, the totals in `trained-83.log` and the corresponding `*-gains.log` files have units $10^{-15}$. Round each total down to a multiple of $10^{-8}$.

## A check on the smallest gap

The first leaf of `trees/001-2.json` fixes residue 2 at modulus 36. It chooses odd classes at 10 and 40, even ones at 28 and 22, and the assignments $(0,1),(0,1),(1,2)$ at 42, 66, 30 respectively, in the coordinates of Section 1. Its 51 tests give these four signed terms in (1), multiplied by $S^2$.

$$
\begin{array}{lr}
 D_0 &+2\,985\,724\,185\,398\,600\,000\,000\,000\,000\,000\\
 -\sum w_C K_C &-3\,231\,700\,206\,457\,198\,079\,405\,335\,547\,209\\
 -\epsilon\max w_C &-1\,368\,394\,490\,204\,304\,648\,982\,013\,856\\
 +\sum u_h L_h &+248\,080\,954\,693\,266\,414\,346\,000\,000\,000\\ \hline
 g &+736\,539\,144\,464\,030\,291\,682\,438\,935
\end{array}
$$

The resulting gap is about $7.3654\times10^{-6}$. The companion `check-leaf.py` recomputes these integers directly from the released text inputs, without importing the original verifier.

**Scope.** This derives the test. Proving the numerical inputs and checking that the leaves exhaust all possibilities are separate tasks. The unrestricted existence question remains open in this work. Prepared with OpenAI Codex (GPT-6) under Sergio Perez’s direction.

<!-- break -->

## 1. Why the probabilities bound a cover

**Regions.** Fix the residues $(0,1,3,2,1)$ at moduli $(4,6,12,16,18)$ and, if the branch specifies it, a residue at 36. Among the residues modulo 144 left uncovered, let $U_z$ have parity $s$ and residue $j$ modulo 3, with $z=3s+j$. Write $M_z=|U_z|/144$. Each remaining $m$ receives a single assignment, either $\{3s+j\}$ if $3\mid m$ or all three regions of parity $s$ otherwise. All moduli are even.

The finite list in Section 2 may omit assignments meeting only empty regions. A class assigned there can be moved before the split, since it contributes nothing to the free set. Missing listed classes can be inserted. In the example on page 1 the six free counts, before charging the listed moduli, are $9,9,6,12,0,24$.

**A weighted test.** Test $i$ selects a region $z_i$, a positive weight $\lambda_i$, an order of $5,7,11$ and three thresholds. Visit prime coordinates in order $2,3$, those three primes, then the larger primes in increasing order. By the Chinese remainder theorem a common period, enlarged to include 144 and the listed moduli, is a product of prime-power coordinates. Use the actual finite period for the probability argument. For each stage $q\ge5$ put

$$
 0\le\delta_q\le 1-1/q,\qquad \gamma_q=(1-\delta_q)^{-1},
 \qquad h_q(x)=\gamma_q(x-\delta_q)_+.
$$

The last prime factor visited for a modulus sets its stage. Consider $q\ge5$. Conditional on the preceding coordinates, let $\alpha$ be the uniform fraction of the $q$-coordinate hit by this stage. Give this part mass $h_q(\alpha)$ and its complement the rest, uniformly on each part. Here $x_+=\max(x,0)$. Every atom has at most $\gamma_q$ times uniform mass, since $h_q(\alpha)\le\gamma_q\alpha$ and $1-h_q(\alpha)\le\gamma_q(1-\alpha)$. At the endpoints use uniform mass. Later stages preserve earlier marginals. Coordinates 2 and 3 stay uniform.

**The rank comparison.** Let $T_p$ be independent with $\Pr(T_p\ge k)=\gamma_p/p^k$ for integers $k\ge1$, taking $\gamma_2=\gamma_3=1$. At stage $q$, write $m=q^a d$ with $q\nmid d$. For $V_q=\prod_{p\ \mathrm{before}\ q}p^{T_p}$ set $v_m=q^{-a}\mathbf1_{d\mid V_q}$. Let $Z_{q,z}$ sum these $v_m$ over the actual stage assignments allowing $z$. These ranks compare with the true conditional laws without assuming independence of the placements. The mass hit in $U_z$ by stage $q$ is at most

$$
 \mathbb E[ F_z(T_2,T_3)\, h_q(Z_{q,z})].\tag{2}
$$

To see this, the conditional fraction hit is at most the sum of $q^{-a}$ over classes meeting the prefix. For $X=\sum_l a_l\mathbf1_{E_l}$ with $a_l\ge0$, the sum of its largest $k$ values is at most $\sum_l a_l\min(k,|E_l|)$, attained by nesting all sets as initial segments. This also maximizes the top-$k$ sum of $h_q(X)$, since it is $\gamma_q\max_{0\le b\le k}(\sum_{l\le b}X_l^\downarrow-b\delta_q)$.

Eliminate earlier primes $p\ge5$ in reverse order. For fixed preceding coordinates and already replaced ranks, fill the largest entries up to the atom cap. A congruence of exponent $k$ now occupies the initial fraction $p^{-k}$ with mass $\gamma_p/p^k$, independent of the prefix. This gives the stated ranks. In the two uniform coordinates the same top-sum bound applies first within each row, keeping the free width, then within each column, keeping its height. Indeed the free set selects only that many positions on the relevant line, and its sum is bounded by the sum of the same number of largest values.

**Reading $F_z$.** On a $16\times9$ grid, count $U_z$ in each row modulo 9. Left-align the widths and sort them decreasingly, including zeros. Each active condition is now an initial rectangle. Uniformly repeat squares to any needed powers of 2 and 3. On an axis of length $p^A$, rank $\ge k$ occupies the first $p^{A-k}$ positions for $k\le A$. The fraction of occupied squares at each exact rank pair is $F_z$. It depends only on the ranks capped at 4 and 2, and vanishes if either rank is zero. This proves (2).

<!-- break -->

## 2. How much must be covered at primes above 11?

The union bound applies to each test separately. Let $\Lambda=\sum_i\lambda_i$. List all eligible $m\le10^6$ whose prime factors are at most 11, excluding only the moduli already used in forming $U_z$. A partial assignment such as a fixed parity at 10 leaves that modulus on the list.

**Listed costs.** If $m$ has no prime factor above 3, test $i$ gives the upper price $\max_t|\{x\in U_{z_i}:x\equiv t\bmod\gcd(m,144)\}|/\operatorname{lcm}(m,144)$ by uniformity. Otherwise order the listed moduli at each stage as specified by the test. With $B_m$ the sum of all preceding listed activations at this stage, use the price

$$
 p_{im}=\mathbb E\big[F_{z_i}\big(h_q(B_m+v_m)-h_q(B_m)\big)\big].
$$

Restricting to any compatible sublist decreases each increment by convexity, and the restricted increments telescope. Round both kinds of price upward to units of $1/S$. The weighted cost of a listed $m$ is at most $P_m=\max_A\sum_{i:z_i\in A}\lambda_i p_{im}$ over its permitted assignments $A$. Summing before maximizing is essential. Before branch restrictions, 22 takes the larger of the two parity totals. For 66 one takes the largest individual region total. In the example on page 1 only the even parity total for 22 and region 1 for 66 are permitted.

**Unlisted costs.** For even $m>10^6$ with all prime factors at most 11, group by $b=\gcd(m,385)$ and $t=\mathbf1_{3\mid m}$. Start $R_{t,b}$ at $(1+t)^{-1}\prod_{p\mid b}(p-1)^{-1}$, the full reciprocal sum by geometric series. Deduct $1/m$ for every member of that full group with $m\le10^6$ and for every $10^6<m\le10^{11}$ failing $2^m\equiv1\bmod(m+1)$. The latter test only discards composites $m+1$. Each positive exponent at an earlier prime $p$ contributes a factor $\gamma_p$ to the activation probability, and $h_q$ has Lipschitz constant $\gamma_q$. Thus each remaining compatible cost is bounded by $\prod_{p\mid b}\gamma_p^{(i)}/m$. Thus with $J_z(b)=\sum_{i:z_i=z}\lambda_i\prod_{p\mid b}\gamma_p^{(i)}$, take

$$
 E'=\sum_{b\mid385}\left(R_{1,b}\max_z J_z(b)+R_{0,b}\max_s\sum_j J_{3s+j}(b)\right),
 \quad D_0\le\frac{\sum_i\lambda_iM_{z_i}-\sum_m P_m-E'}{\Lambda}.
$$

**A common reference law.** For all $q\ge13$ the tests share the same thresholds and preceding primes. Set $\gamma_5=\gamma_7=\gamma_{11}=1$ in the reference law. For $T_2\ge1$ partition the ranks into 96 cells

$$
 C=(a,b,c,d,e)=(\min(T_2,4),\min(T_3,2),\mathbf1_{T_5>0},\mathbf1_{T_7>0},\mathbf1_{T_{11}>0}).
$$

Write $\mu_C=\Pr(C)$. To recover test $i$, multiply by $R_{iC}$, the product over $p=5,7,11$ of $\gamma_p^{(i)}$ for positive rank or $(p-\gamma_p^{(i)})/(p-1)$ otherwise. This ratio is constant within each cell. Put $X_{zC}=\sum_{q\ge13}\mathbb E[h_q(Z_{q,z})\mid C]$ under the reference law. Summing (2) with the listed and unlisted costs gives

$$
 D_0\le\sum_{z,C}\mu_C b_{zC}X_{zC},\qquad
 b_{zC}=\frac{F_z(a,b)}{\Lambda}\sum_{i:z_i=z}\lambda_iR_{iC}.\tag{3}
$$

Thus one collection of conditional charges $X$ works simultaneously for every test. In lexicographic cell order the masses are given by

$$
 \mu_C=\frac{(4,2,1,1)_a(6,2,1)_b(4,1)_c(6,1)_d(10,1)_e}{55\,440}.
$$

Index $a$ starts at 1, all others at zero. These masses sum to $1/2$. When $T_2=0$ no even modulus can activate at a late stage.

<!-- break -->

## 3. Bounding shared contributions

**First numerical hypothesis.** For each $q\ge13$, use a pool containing every eligible modulus whose largest prime factor is $q$. Let $\widehat Z_q$ sum all its activations, ignoring assignment. For $q\ge103$ the exact eligible pool suffices. For $13\le q\le101$, retain all even cofactors $d$ supported below $q$ and all $m=q^a d$ except the following provably ineligible terms. For $d\le10^{11}$ and $q^a$ up to and including the first power $\ge10^6$, remove $m$ if $m+1$ has a proper odd prime divisor $\le97$ or fails the base-2 Fermat test. The upper table must satisfy, for some $e_C\ge0$,

$$
 P_C:=\sum_{q\ge13}\mathbb E[\mathbf1_C h_q(\widehat Z_q)]
 \le K_C+e_C,\qquad \sum_C e_C\le\epsilon.\tag{4}
$$

This is the step requiring a bound on the infinite range of primes. The inequality for the leaf only needs (4) and does not assume any upper bound on the period.

**Sharing.** Write $C_0$ for $C$ with $b$ reset to zero. At $b=0$ only moduli prime to 3 activate, giving a common value $B_{s,C_0}=X_{3s+j,C_0}$ over the three $j$. For any $C$ write $D_{zC}=X_{zC}-B_{s,C_0}$, $s=\lfloor z/3\rfloor$. At fixed ranks let $A_s$ be the sum of activations prime to 3 in parity $s$ and $Y_{sj}$ the sums for moduli divisible by 3 in region $3s+j$. Convex increments give

$$
 \sum_j h_q(A_s+Y_{sj})-2h_q(A_s)\le h_q(A_s+\sum_jY_{sj}).
$$

The law of $A_s$ is unchanged by resetting $b$. Also $D_{zC}\ge0$ by adding terms to the base. Since $h_q(x)+h_q(y)\le h_q(x+y)$ for nonnegative inputs, adding the two parities and averaging gives

$$
 \mu_C\left(\sum_z D_{zC}+\sum_s B_{s,C_0}\right)\le P_C.\tag{5}
$$

**Second numerical hypothesis.** For an array $W\ge0$ vanishing at $b=0$, let $A_C=\max_z W_{zC}$. The saving $L(W)$ must be a certified lower bound on the slack in the following inequality for every permutation $\sigma$ of the six regions.

$$
 Q(W,\sigma):=\sum_C\mu_C\left(\sum_z W_{zC}D_{\sigma(z),C}
                    +A_C\sum_s B_{s,C_0}\right)
 \le\sum_C A_CP_C-L(W).\tag{6}
$$

**Why a saving is possible.** With $L=0$, (6) follows directly from (5). For a quantitative saving work pointwise before averaging, representing each base term by $h_q(A_s)$ at that state. At a fixed prime and state $v=V_q$ write $B$ for the entire pool base prime to 3 and $\phi(x)=h_q(B+x)-h_q(B)$. Reserve a fixed set of pool terms divisible by 3, grouping them by cofactor $d$ with weights $y_d=\sum q^{-a}$ over their powers. The fraction $\theta_{dz}$ of $y_d$ assigned to $\sigma(z)$ is independent of $v$, since the terms activate together. Assign unused terms arbitrarily. Put $R=\sum_{d\mid v} y_d$, $R_z=\sum_{d\mid v}\theta_{dz}y_d$.

Replacing actual bases by the pool base only increases increments. If $Y$ is the total pool weight divisible by 3, all unreserved increments together cost at most $A_C[\phi(Y)-\phi(R)]$ by adding them successively from $R$. The bases cost at most $A_Ch_q(B)$. Subtract both costs and the reserved contributions from $A_Ch_q(B+Y)$. Thus the saving at this state is at least

$$
 A_C\phi(R)-\sum_zW_{zC}\phi(R_z).
$$

Only primes through 83 contribute to the recorded savings. All higher stages use the zero-saving version, which keeps the later refinements of the upper table separate.

<!-- break -->

## 4. From shared contributions to the leaf inequality

**Computing a valid saving.** For each $z,v$, order the active reserved cofactors and price them by successive increments $p_{zdv}$ of $\phi$ on their weights. Take zero for inactive terms. Convex averages of such prices also work. Their sum over $d$ is $\phi(R)$ and $0\le p_{zdv}\le\gamma_q y_d$. Thus $\phi(R_z)\le\sum_d\theta_{dz}p_{zdv}$. Indeed if $\phi(R_z)>0$, omitting the remaining fractions can lose at most $\gamma_q(R-R_z)=\phi(R)-\phi(R_z)$. On any finite list of even states $v$ divisible by 3 with $0\le l_v\le\Pr(V_q=v)$, a valid deduction for this prime is the positive part of

$$
 \sum_v l_v A_{C(v)}\phi_v(R)-\sum_d\max_z\sum_v l_v W_{z,C(v)}p_{zdv}.\tag{7}
$$

The single maximum for each $d$ follows from the fixed fractions $\theta_{dz}$ summing to one. Use (5) with zero saving on the unused mass. Sum over primes and round down to get $L(W)$. This describes what the lower table must certify and proves (6) given those inputs.

**Eliminating $X$.** Begin with the right side of (3). Add the leaf’s nonnegative multiples of first and distinct-axis mixed differences of $X_{zC}$. These differences are nonnegative. Couple the conditional ranks by increasing the selected coordinates independently. Each activation is a positive multiple of a product of threshold indicators. Raising one axis cannot decrease the increment in another. This property survives summation, and $h_q$ preserves it because both the starting point and the increment can only increase. Finally take expectations.

For each selected $(W,\sigma)$ and multiplier $t\ge0$, subtract $tQ(W,\sigma)$ and add $t(\sum_C A_C P_C-L(W))$. By (6) this can only increase the bound. All test, difference and array multipliers here use the same normalization by $\Lambda$. Merge the three copies at $C_0$ into a single coefficient of $\mu_{C_0}B_{s,C_0}$ per parity. For each $C$ with $b>0$, let $\rho_C$ be the maximum of zero and the six remaining coefficients of $\mu_C X_{zC}$. By (5) their contribution is at most

$$
 \rho_C P_C+2\rho_C\mu_C\sum_s B_{s,C_0}.
$$

Transfer the second term to the base coefficients, adding $2\rho_C\mu_C/\mu_{C_0}$ to each. Take $\rho_{C_0}$ to be the maximum of zero and the two final coefficients. Equation (5) bounds this base by $\rho_{C_0}P_{C_0}$. Take $w_C=\rho_C+\sum tA_C$ and $u_h=\sum_{W=W_h}t$ with all permutations combined. Substitution of (4) and $\sum_C w_C e_C\le\epsilon\max_C w_C$ gives (1).

**Rounding.** Round $w_C$ upward and $u_h$ downward to units $1/S$. For $D_0$, the released computation subtracts an interim allowance in place of $E'$ and restores the difference, rounding the two normalized terms down separately. For a simpler replay, let $d$ be the exact right side defining $D_0$ in Section 2. Use $(\lfloor Sd\rfloor-1)/S$. This lies at most one unit below the two-floor value, since $\lfloor x+y\rfloor-1\le\lfloor x\rfloor+\lfloor y\rfloor\le\lfloor x+y\rfloor$. Strict positivity after outward rounding gives the contradiction.

**Thresholds.** For primes 13 through 101 in order, the values of $1000\delta_q$ are

$$
\begin{gathered}
326,\ 300,\ 267,\ 339,\ 328,\ 301,\ 327,\ 313,\ 339,\ 329,\ 324,\\
319,\ 335,\ 345,\ 352,\ 342,\ 348,\ 352,\ 348,\ 363,\ 371.
\end{gathered}
$$

Thereafter each value applies from its inclusive start until the next start, the last continuing forever.

$$
\begin{array}{r|rrrrrrrrrrr}
q\text{ from} &103&151&503&1009&2003&5003&10007&20011&50021&100003&10^6\\
1000\delta_q &251&220&250&259&273&310&320&360&385&420&500
\end{array}
$$

[Submitted revision](https://github.com/sergiopereez/erdos-273/tree/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0) · [Certificate files](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1)
