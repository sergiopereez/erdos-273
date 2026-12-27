# 81 sufficient comparison profiles

**Sergio Perez** · 27 December 2026 · Conditional computational result for [Erdős problem 273](https://www.erdosproblems.com/273)

Begin with `targets242.txt` from the 26 December `382-thirds` selection. Delete exactly the rows in `excluded.txt` on the authority of the separate exclusion certificates in this update. The outcome is `targets176.txt`. The checker verifies the complete finite selection conditional on this deletion list. It does not verify the weighted exclusions.

The 176 remaining targets from 10 starting cases fall into 134 different profiles. The following selection reduces the prospective calculations to 81 representatives **for the specified comparisons**. Direct CRT bounds on general low labels can require additional divisors, and physical refinements such as known residue digits need additional data. Do not copy such a proof to another target until its additional bounds have been checked there. The selection supplies no exclusion in itself. The earlier existence list removed case 376 by exchange. The separate 376-all certificate in this update excludes it directly for statements about every cover.

## Profiles

Remove the seven classes at 4, 6, 12, 16, 18, 36 and 72 from a period of 144. Write U for the remaining set. Keep the parity of the class at 10. Let z = 3s+j denote parity s and ternary digit j. For each of these six regions record two vectors.

1. The numbers of points of U in each of the three rows modulo 9, sorted in decreasing order within the region.
2. For each d in 16, 18, 36, 48, 72, 144, the largest number of points of U in the region having a single residue modulo d.

Sort the region records within each parity. Together with the parity of 10 this gives one profile. These six divisors are exactly the gcds with 144 of the pure listed labels in Note 25 after removing 36 and 72. The checker enumerates them directly. The price for pure label m in a region is the entry for d = gcd(m,144) divided by lcm(m,144), with upward rounding as needed.

## Selection rule and proof

Consider a template profile P and an actual target Q of the same parity at 10. Allow permutations of the three regions within each parity. In each region of Q choose a subset of its free points whose sorted widths equal those in P and whose six maxima are at most the respective ones in P. Call the resulting subset V.

Any cover extending Q must cover V after the seven fixed classes have been removed. The normalized region demands on V are exactly the sums of widths in P divided by 144. The maxima condition permits all six pure-price bounds of P as upper bounds for V.

Use the weighted inequalities of Notes 7, 8, 16 and 25 as implemented in the separate Erdos-273-376-even proof, now with both 36 and 72 removed from the pure list. Binary and ternary compression on V gives exactly the profiles of P at every depth because these depend only on the sorted widths. This applies to the low prices, tail weights and rank comparisons. For a test removing further selected pure labels, the bounds in narrow.md depend only on widths and those selected labels. Capping the other pure prices by the ordinary bounds of P is valid by the previous paragraph. The marker conditions concern the assignments of labels to regions or parities and are unchanged by selection. The high-parameter bounds, assignment masks and simultaneous payment credits are independent of the locations of the retained points. Region permutations carry the tests and assignments together. Symmetric branches may be combined after replacing maxima by the upper bounds in P. Hence a contradiction using only those comparisons for P is also a contradiction for Q.

This implication does not transport arbitrary additional hypotheses about physical residues. It makes no claim that a cover of Q would extend the physical placement representing P.

## The finite check and optimality

If the selection succeeds, the sorted widths in each region of P are necessarily componentwise at most the matched widths of Q. This weaker comparison is transitive. On the finite list the checker processes profiles by increasing demand in positions modulo 720. A strict reduction of any width strictly decreases demand because points in each parity have positive weights 4 or 5. The checker keeps 81 profiles which are pairwise incomparable even by the weaker comparison. Every profile belongs above one of them.

For the stronger comparison the script enumerates row subsets within each matched region and verifies the six maxima explicitly. It succeeds on every target. A template from the actual list serving any of the 81 minimal profiles must have equivalent widths by minimality. It cannot serve two of them. This proves the claimed optimality when templates are chosen from the original list and selection preserves the prescribed widths and the parity of 10.

## Verification

Use Python 3.10 or later with assertions enabled and NOTE25 set to expanded/note-25 after extracting [Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). Verify the earlier results separately.

~~~sh
python3 -B check.py "$NOTE25/cases.csv" > local.txt
cmp expected.txt local.txt
~~~

Each template line gives its index, gap count, S, residue at 36 and residue at 72. Each selection line gives the four target fields, the template index, the six actual region indices in sorted template order and a hexadecimal mask for the selected points in the original coordinates. Bit x represents residue x modulo 144.

Sergio Perez directed the research. OpenAI Codex (GPT-6) developed and ran this extension. Peer review is pending. The general existence question remains open.
