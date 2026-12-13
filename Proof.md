# Exact directed flux on the eight-grid

**Claim.** In the strongly hooked elementary-square model of PC-000795,
with the two trefoil chiralities pooled, the directed excess toward the
unknot at $n=8$ is $5,290,652-876,448=4,414,204$. Both counts are exact.
The computation below uses neither sampling nor a conjectural identification
of knot type from a polynomial invariant.

## A bijection for the normalized sites

Use the row orientation in the statement. Write the two row indices as
$r,r+1$, the square columns as $c,c+1$, and the two outer columns as
$l<c<c+1<d$. Direct each horizontal edge from its O mark to its X mark.
The choice $l\to c+1$ in the lower row fixes global reversal uniquely.
The upper edge is $c\to d$ or $d\to c$; both are needed.

Regarding each row as an edge between **columns** gives the permutation
$X\circ O^{-1}$. Its cycle type equals that of $O^{-1}\circ X$ by
conjugation. Thus one ring is exactly a directed eight-cycle. Contract the
two fixed edges into ordered blocks, leaving four singleton blocks. A
cyclic order of these six blocks with the lower block first specifies each
admissible cycle once. Assign its six remaining edges bijectively to the
remaining rows in increasing row order. Keep the second incidence of $c$
below $r$ and the second incidence of $c+1$ above $r+1$. These are precisely
the two vertical conditions; the required corner crossings then follow.
Reading the cycle and the row assignment from any normalized site inverts
the construction. Swapping the two rows changes the embedding, not the cycle.

Here is an independent check on the number of sites. There are $5!=120$
cycles for each upper orientation. For $c\to d$, exactly $4!=24$ cycles
have the extra edge $c+1\to c$ and would require one row both above and
below the square. For $d\to c$, the two constrained free edges have
different sources and cannot coincide. In each surviving cycle there are
$r(6-r)4!$ assignments. There are $c(6-c)$ choices of the two outer columns.
As $\sum_{j=1}^5 j(6-j)=35$, the resulting normalized count is

$$
(96+120)\,4!\,35^2=6,350,400.
$$

Reflection gives a bijection to the other row rule, and transposition gives
the two column rules. These operations can change chirality but preserve
the three classes used here. The four rule types count directed sites,
not orbits of diagrams under square symmetries. Thus every table entry
gets a factor of four, with no further factor for X/O exchange.

## Classifying the endpoints

For each grid, the generator ranks rows in traversal order starting at row
zero. A crossing must be strictly interior to both segments. Sort its two
encounters by traversal rank, horizontal before vertical at the same rank,
then by displacement along the directed segment. A vertical encounter is
over; the sign bit is one exactly when the rightward and upward flags
differ. First-appearance relabelling gives the checker's signed Gauss word.

The shared diagram rules delete type I curls and cancellable type II
bigons. Cyclic shifts, traversal reversal, reflection and relabelling do
not affect the pooled classifications. The empty word certifies the
unknot; the alternating three-crossing reference is the trefoil. For a
nonterminal word, the absolute Alexander minor at $-1$ and the odd part
of its absolute value at $2$ give necessary tests: the unknot has $(1,1)$
and the trefoil has $(3,3)$ from $t^2-t+1$. Units $\pm t^j$ do not affect
these tests. Failure of both class tests excludes both classes. Passing
a test alone never establishes a positive identification.

For **every** remaining canonical word, breadth-first search uses the
checker's triangle generator. A type III step uses a triangular face on
three distinct crossings with six separate encounters and a consistent
top, middle and bottom strand. Its three adjacent pairs are interchanged.
The JSON records the immediate relabelled result, not its reduction.
Reductions and canonicalization are performed before expanding the next
node. A visited set merges repeated states; no step follows a terminal
state. Replaying the chains also checks spherical realizability by the
face permutation. The counts of chains of lengths 1 through 5 are
1,681; 1,464; 523; 34; 2 respectively. The 6,324 type III moves end in
2,238 unknot and 1,466 trefoil proofs, counted by starting word.

## Census and verification

The generator tallies the following directed sites after replay, using
`other` for the complement of the two named classes. No finer identification
of that complement is asserted.

| Source / destination | Unknot | Trefoil | Other |
|---|---:|---:|---:|
| Unknot | 17,442,672 | 876,448 | 107,184 |
| Trefoil | 5,290,652 | 129,072 | 13,112 |
| Other | 1,176,048 | 316,328 | 50,084 |

The sum is $25,401,600=4\cdot6,350,400$. The official checker instead
completes partial X/O permutations, tests connectivity, traces both
diagrams and requires every proof to occur. It returns coincident lower
and upper endpoints for both requested off-diagonal entries and for their
difference. The flux ratio is about 6.03647. Grid number eight exhausts
the allowed range. The result concerns a uniform, unit-site-weight
one-step ensemble and does not imply a stationary distribution or identify
an enzyme mechanism.

**Model reference:** A. Barbensi et al., *Grid diagrams as tools to
investigate knot spaces and topoisomerase-mediated simplification of DNA
topology*, Science Advances 6 (2020), DOI: 10.1126/sciadv.aay1458. The
precise site convention and certificate semantics here are those of
PC-000795 `statement.md` and `check.py`.
