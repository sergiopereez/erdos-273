# What the finite answer forces outside the grid

**Sergio Perez** · 26 December 2026

Assume a finite covering as in the main theorem, with the six fixed residues of case 427. Let $B$ be the set of its moduli that do not divide $L=55440$. For each of the 32 triples $(n,k,T)$ in `lines.txt` put $w(x)=n+k[x\equiv5\bmod6]$. Let $U$ be the 248 addresses modulo 720 left by the six fixed classes. For an even divisor $d$ of 720 define
$$
 c_d=\frac d{720}\max_{a\bmod d}\sum_{\substack{x\in U\\x\equiv a\bmod d}}w(x).
$$
All $c_d$ are explicit rational numbers.

## The full exterior

For every triple we have
$$
 \boxed{\displaystyle \sum_{m\in B}\frac{c_{\gcd(m,720)}}m\ \ge\ \frac{T}{55440}.}
$$
Indeed, the covered part of each exterior class that can help with grid gaps lies above $U$. Its average weight per point of that class is at most $c_d$ by the Chinese remainder theorem. The grid classes leave cost at least $T$ in a period of length $L$. This proves the inequality by averaging over a common period. Optional missing grid classes may be inserted as in the finite proof.

For example, at $n=k=1$ the minimum is 9571. For moduli not divisible by 6 use the upper bound 1 for the price. For $6\mid m$ and $18\nmid m$ use $4/3$, and for $18\mid m$ use 2. Hence
$$
 \sum_{m\in B}\frac1m
 +\frac13\sum_{\substack{m\in B\\6\mid m,\,18\nmid m}}\frac1m
 +\sum_{\substack{m\in B\\18\mid m}}\frac1m
 \ \ge\ \frac{9571}{55440}.
$$
The complete coefficients can improve this three-group version. A simple uniform rule, checked exactly in `transfer.py`, bounds the three prices respectively by
$$
 \max(n,(5n+2k)/9),\quad\max(n,2(n+k)/3),\quad n+k.
$$
This explains why the cap $n$ on the middle group, appropriate in the high-weight range, should not simply be carried to all smaller weights.

## Removing arbitrarily large prime factors

There is a second set of necessary conditions. Write $Q=10^8$ and let $B_Q$ contain only the exterior moduli for which every prime divisor is at most $Q$. The modulus itself may be much larger than $Q$. For the same $c_d$ we prove
$$
 \boxed{\displaystyle \sum_{m\in B_Q}\frac{c_{\gcd(m,720)}}m
 \ \ge\ \frac{T}{55440}-E\sum_d \pi_d c_d.}
$$
Here $E$ and $\pi_d$ are defined below. In particular, in case 427 the reciprocal sum of the moduli in $B_Q$ alone is **greater than 0.140720985404**. The precise right-hand sides and the 24 prices for every triple are in `outside.csv`. The column `rhs_floor_1e-12` gives the right-hand side rounded down in trillionths. These are necessary conditions, not estimates of the probability of a cover.

### A change of sampling law

Expose the prime-power coordinates of a common period in increasing order of the primes. Include $L$ in the period. Through $Q$ sample uniformly. At a prime $p>Q$, for each earlier prefix write
$$
 X_p=\sum_{m=p^a v,\ P^+(m)=p}p^{-a}[x\equiv a_m\bmod v].
$$
Here $p\nmid v$, and $P^+(m)$ is the largest prime divisor. Let $z$ be the fraction hit by these classes in the current coordinate. Then $z\le\min(1,X_p)$. With $\gamma=4/3$ sample uniformly on the unhit portion if $z\le1/4$. Otherwise put density $\gamma$ relative to uniform on the unhit portion and spread the rest uniformly over the hit portion. The conditional density never exceeds $\gamma$ and the hit probability is at most
$$
 \gamma(X_p-1/4)_+\le \tfrac43 X_p^2 .
$$
The last inequality follows by squaring $X_p-1/2$. Weight this probability by $w(x)[x\bmod720\in U]$, known already in the prefix.

### The pair sum

Two congruences at earlier moduli $v,v'$ are either incompatible or give one residue modulo $s=[v,v']$, their least common multiple. Conditional density bounds at the primes above $Q$ and uniform sampling below give the following upper bound on the weighted contribution of this pair,
$$
 c_{\gcd(s,720)}\,\Gamma(s)/s,\qquad
 \Gamma(s)=\prod_{\substack{q\mid s\\q>Q}}\tfrac43 .
$$
To see this, condition first on all coordinates through $Q$. The low congruence fixes one residue modulo the part of $s$ supported there. Averaging the weight over that residue gives at most $c_{\gcd(s,720)}$. On every such prefix the remaining congruence has probability at most its uniform probability times $\Gamma(s)$.

There is at most one class for each $p^a v$. Sum over all $a\ge1$ and all even $v$ supported on earlier primes, enlarging the available family. The two powers give $(p-1)^{-2}$. The pair of even cofactors has a common compulsory factor 2, which can be removed for a factor $1/2$. In the residual pair of cofactors, the maximum exponent $j$ at prime $q$ occurs in $2j+1$ ordered exponent pairs. Thus the product without the prices is
$$
 F_{<p}=\prod_{q<p}\left(1+\gamma_q\frac{3q-1}{(q-1)^2}\right),
 \qquad
 \gamma_q=1\ (q\le Q),\quad\gamma_q=4/3\ (q>Q).
$$
At $q=2,3,5$ normalize the weights $(2j+1)/q^j$ by their sum $1+(3q-1)/(q-1)^2$. Choose the three exponents independently with these probabilities. Let $\pi_d$ be the probability of
$$
 d=2^{1+\min(j_2,3)}3^{\min(j_3,2)}5^{\min(j_5,1)}.
$$
The leading 1 restores the compulsory factor of 2. This is exactly the projected gcd in the enlarged pair sum. Its weighted second moment is consequently bounded by $F_{<p}\sum_d\pi_dc_d/(2(p-1)^2)$.

### The convergent estimate above Q

The program `large.cpp` sieves all primes through $Q$ and rounds each multiplication upward at scale $10^{14}$. It gives $F_{\le Q}\le21469.33126979492558$. Intermediate products use unsigned 128-bit integers. The accumulator is checked below $10^{19}$ and its largest extra multiplier is below $3\cdot10^8$.

For each doubling interval $(b,2b]$ with $b\ge Q$, all its primes divide $\binom{2b}{b}\le4^b$. Since $4^{13}<Q$, there are at most $b/13$ of them. The corresponding product of $(1-1/q)^{-1}$ is at most $\exp(1/13)\le13/12$ using $-\log(1-1/q)\le1/(q-1)$. Now
$$
 1+(3q-1)/(q-1)^2=(1-1/q)^{-3}(1-q^{-2}).
$$
By $(1+x)^{4/3}\ge1+4x/3$ the growth factor of $F$ in one interval is at most $\theta=(13/12)^4$. Combining the second moments and summing the geometric series gives a total weighted loss at most $E\sum_d\pi_d c_d$ with
$$
 E=\frac43\frac{21469.33126979492558}{2}\frac{\theta}{13Q(1-\theta/2)}<\frac1{20000}.
$$
The distribution of grid gaps and of the $Q$-smooth classes is unchanged by the later conditional sampling. Every such gap still needs a covering class. Deducting the upper bound for the later hits proves the second set of inequalities.

The sampling argument uses the same elementary second-moment method as the companion note *More than 3/20 in smooth moduli beyond 130*. Here all ingredients, including the weighted projection and finite product, are supplied independently.
