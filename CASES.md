# Nineteen remaining starting arrangements

**Sergio Perez** · [Note 20](notes/20-singles.pdf) · [Note 21](notes/21-parity.pdf) · [Note 25](notes/25-single.pdf)

Write S for the number of positions covered exactly once by the first six classes in a block of 720 consecutive integers. The following table is conditional on the computer-assisted arguments in the notes. Each row allows a priori arbitrarily large additional moduli.

Translation lets us set a₄=0. Record the tuple (a₄,a₆,a₁₂,a₁₆,a₁₈) followed by the parity of a₁₀. The remaining residue modulo 5 for a₁₀ can always be set by a translation preserving the tuple. Note 20 shows that the labelled graph of intersections of the six classes determines extension to a cover up to explicit symmetry. The count S is a convenient unambiguous key on the list after the earlier exclusions. It need not classify arbitrary six-tuples.

## The outstanding cases

Each row gives the index in the certificate files, one normalized tuple and the S values for the indicated parities of a₁₀. A dash indicates a ruled-out possibility. A number indicates a case still requiring an argument. For instance 67-0 is S=375.

| Index | Tuple | 10 even | 10 odd |
|---|---|---:|---:|
| 29 | 0,0,2,1,1 | — | 356 |
| 30 | 0,0,2,1,4 | — | 339 |
| 46 | 0,1,2,1,0 | — | 390 |
| 48 | 0,1,2,1,3 | 381 | 407 |
| 49 | 0,1,2,2,0 | — | 389 |
| 51 | 0,1,2,2,3 | 382 | 423 |
| 56 | 0,1,3,1,0 | 371 | 366 |
| 58 | 0,1,3,1,3 | 365 | — |
| 59 | 0,1,3,1,5 | 405 | — |
| 60 | 0,1,3,2,0 | 376 | 395 |
| 62 | 0,1,3,2,3 | 387 | 401 |
| 63 | 0,1,3,2,5 | 427 | 429 |
| 67 | 0,1,3,3,5 | 375 | — |

The 19 entries represent 146 surviving choices in the original normalized list of 1,152. This count relies on the exclusions in Notes 1–21. An assignment of six classes can satisfy every restriction above and still be impossible to complete. Some of these cases appear substantially harder than others. Elimination of one entry proves nothing about the feasibility of the next without a separate implication.

## Where the latest calculation applies

A cover with opposite parities at 4 and 12 and intersecting classes at 12 and 16 is exactly the entry 67-0. The number 375 counts positions covered **exactly once** by the six starting moduli in a period of 720. It is different from the number of gaps.

Note 22 forces the presence of classes at 36 and 72 in this case, and leaves 104 out of 2,592 pairs per initial tuple. Note 23 rules out 72 of those pairs. The surviving 32 choices reduce under actual residue maps to five patterns. Two patterns leave 244 gaps and three leave 249. For a test using only sorted widths and the specified pure prices, the two patterns represented by (17,9) and (17,71) suffice.

Note 24 eliminates all 249-gap patterns. Note 25 eliminates (17,71) in three trees comprising 1,172 terminal branches and 90,603 weighted inequalities. This leaves 12 out of the initial 2,592 pairs for each of the four normalized starting tuples. All 48 instances are equivalent to (17,9) under actual residue maps. Write the initial residues at 4, 6, 10, 12, 16, 18, 36 and 72 as (0,1,0,3,3,5,17,9). They leave precisely 144 even gaps and 100 odd gaps per 720.
