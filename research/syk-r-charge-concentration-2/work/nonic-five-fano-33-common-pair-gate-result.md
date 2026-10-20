# Isotropy of the complete common space in both nonic extensions

Date: 2026-10-20. Author: Lacia research team.

Status: complete support calculation and a stronger structural proof. Every vector in the old common space is divisible by the partial coordinate \(z=e_3\). Consequently \(A\wedge A=0\), and the entire common space is isotropic under **every** degree-nine perturbation, including both surviving extra directions \(w_{584}\) and \(w_{576}\):

\[
\boxed{B_D|_{A\times A}=0.}
\tag{1}
\]

This closes the common-to-common first-order route for these families. It does not identify the actual kernel of an old coefficient or exclude coupling through additional actual-kernel vectors and higher-order terms.

## Setting

Retain the \(33\)-variable Fano architecture and

\[
H_2=\langle(1,1,1,1,0),(0,0,0,0,3)\rangle,
\qquad \tau=(0,0,0,0,3)\in H_2.
\]

The old coefficient family is \(\mathcal C_{H_2}=\bigoplus_{\eta\in H_2}(\Lambda^9V)_\eta\). Its common degree-twelve kernel is

\[
A=\bigcap_{C\in\mathcal C_{H_2}}\ker(C\wedge-)
=\bigoplus_{\chi\in G/H_2}A_\chi,
\qquad \dim A=78\,624.
\]

The [accepted census](nonic-five-fano-33-h2-kernel-census.md) supplies its exact character dimensions. Here

\[
w_{584}=(0,1,1,1,0),\qquad
w_{576}=(0,0,1,1,0),
\]

and \(D\) ranges over the whole coefficient coset \(w+H_2\). Since \(\tau\in H_2\), its physical pairing

\[
B_D(x,y)=\operatorname{top}(x\wedge D\wedge y)
\]

can pair only \(A_\chi\) with \(A_{\chi+w}\). The wall degree is even, so this pairing is symmetric.

## Fixed partial coordinate

Write \(z=e_3\) for the partial-block coordinate with local label \(3\), which is coordinate \(28\) in the zero-based ambient order. The other four partial labels split into \(P=\{4,7\}\) and \(Q=\{5,6\}\); each pair has charge \(3\). We prove that every degree-twelve common-kernel monomial contains \(z\).

In a full Fano block, call a zero-charge three-set a line and a zero-charge four-set a cap. Every set of at least five coordinates contains both: fixing one of five points and pairing the other six points by addition of that point gives a line, while deleting the xor of the five points gives a cap. Every four-set contains a line or a cap because four vectors in \(\mathbb F_2^3\) are dependent. Thus a set containing neither has size at most three, and a set containing only one type has size at most four.

Consider any twenty-set \(R\) in the \(32\) coordinates outside \(z\). Let \(t\leq4\) be its partial-block size, so its four full blocks contain \(20-t\geq16\) coordinates. Three line-containing blocks supply an allowed degree-nine subset; two cap-containing blocks supply an allowed degree-eight subset. In the remaining case there are at most two line-containing blocks and at most one cap-containing block. A block containing both must exist, since otherwise the full-block total is at most \(4+4+4+3=15\). The total is then at most \(7+4+3+3=17\), forcing \(t\geq3\).

If \(t=3\), the required full-block total \(17\) forces a second line-containing block. If \(t=4\) and there are two such blocks, the same construction applies: two lines and one complete partial pair \(P\) or \(Q\) give degree eight. If \(t=4\) and only one block contains a line, the full-block total \(16\) forces block sizes \(7,3,3,3\); a cap in the seven-set and all four partial coordinates give degree eight. Every constructed subset has full-block charge zero and partial charge \(0\) or \(3\), hence belongs to \(H_2\).

A degree-twelve source support avoiding \(z\) has complement \(\{z\}\cup R\) with \(|R|=20\). The preceding subset is either already an allowed degree-nine coefficient, or becomes one after adjoining \(z\) to the allowed degree-eight subset. It is disjoint from the source, so that source is not in the common annihilator. The common annihilator is a monomial subspace because the coefficient family is spanned by its allowed monomials. Therefore

\[
A\subset z\wedge\Lambda^{11}(V/\langle z\rangle),
\qquad A\wedge A=0.
\]

This proves (1) for every degree-nine \(D\), without a coefficient assignment, physical wall construction, or rank computation.

## Orbit reduction

All coordinate transformations used below preserve the old family and the new coefficient coset. They therefore transport the common spaces, preserve literal disjointness, and preserve whether a restricted pairing vanishes identically.

For \(w_{584}\), adding the old direction \((1,1,1,1,0)\) makes the new direction equal to \((1,0,0,0,0)\). The full blocks split into one distinguished block and three interchangeable blocks. The first quotient factor has types \(0,O\), of multiplicities \(1,3\). The remaining three-block quotient has representatives

\[
000,\ 001,\ 002,\ 012,\ 022,\ 222
\]

with multiplicities \(1,3,18,18,108,108\). The partial quotient has representatives \(0,1,4\) with multiplicities \(1,1,2\). Thus there are \(2\cdot6\cdot3=36\) pair orbits, accounting for all \(4096\) unordered pairs of old quotient characters.

For \(w_{576}\), the full blocks split into two interchangeable two-block groups. Each group has quotient types \(00,01,02,22\), of multiplicities \(1,1,12,18\). For distinct group types the pair-orbit multiplicity is twice the product of their multiplicities; for equal types it is their square. Appending the three partial types gives \(10\cdot3=30\) pair orbits, again accounting for all \(4096\) pairs.

Only six of the first family's pair orbits and three of the second family's have both common spaces nonzero. The two \(144\times144\) orbits for direction 584 are distinct; the distinguished full block prevents transporting one into the other.

## Literal support result

The following table lists every nonempty common-space rectangle. Character tuples are five local labels; the final label belongs to the partial block.

| Direction | Left representative | Right representative | Common dimensions | Pair multiplicity | Result |
| --- | --- | --- | --- | ---: | --- |
| 584 | \((0,0,0,2,1)\) | \((1,0,0,2,1)\) | \(84\times144\) | 18 | All supports intersect |
| 584 | \((0,0,1,2,1)\) | \((1,0,1,2,1)\) | \(144\times144\) | 18 | All supports intersect |
| 584 | \((2,0,0,0,1)\) | \((3,0,0,0,1)\) | \(84\times84\) | 3 | Inherited closed zero |
| 584 | \((2,0,0,0,4)\) | \((3,0,0,0,4)\) | \(84\times84\) | 6 | All supports intersect |
| 584 | \((2,0,0,1,1)\) | \((3,0,0,1,1)\) | \(144\times144\) | 9 | All supports intersect |
| 584 | \((2,0,0,2,1)\) | \((3,0,0,2,1)\) | \(288\times288\) | 54 | All supports intersect |
| 576 | \((0,0,0,2,1)\) | \((0,0,1,3,1)\) | \(84\times144\) | 24 | All supports intersect |
| 576 | \((0,0,2,2,1)\) | \((0,0,3,3,1)\) | \(288\times288\) | 36 | All supports intersect |
| 576 | \((0,1,0,2,1)\) | \((0,1,1,3,1)\) | \(144\times144\) | 24 | All supports intersect |

The [previously accepted \(84\times84\) zero](nonic-five-fano-33-pairing-84-result.md) was reused without repeating its \(7056\) support checks. The eight new rectangles required **259,344** literal support-pair checks. None had disjoint supports.

For any tested source monomials \(e_S,e_T\), their nonempty intersection gives

\[
e_S\wedge D\wedge e_T=0
\]

for every degree-nine \(D\), independently of coefficient values. Transport gives the same conclusion throughout each displayed orbit. Pair orbits with an empty common space vanish automatically; all other character combinations vanish by grading. This proves (1) for the entire \(78\,624\)-dimensional common space, for each of the two allowed perturbation families.

The literal orbit calculation alone concerns the two perturbation cosets. The fixed-coordinate proof above independently explains the same zeros and strengthens the conclusion to \(A\wedge A=0\) and arbitrary degree-nine \(D\).

## Source record

The [new script](nonic-five-fano-33-common-pair-gate.py) imports the frozen source functions of the accepted \(84\)-space constructor read-only. It enumerates new common bases by local character filtering and suffix-DP pruning. It creates no full old wall basis and does not enumerate all \(\binom{33}{12}\) source monomials.

The [source record](nonic-five-fano-33-common-pair-gate-source.json) contains **16 distinct common-basis lists with 2580 vectors**, including the two inherited \(84\)-lists. Shared character bases are reused between rectangles. It also records every normalizer orbit, its multiplicity, and the dimension of each common factor. The [manifest](nonic-five-fano-33-common-pair-gate-manifest.json) binds the new source, frozen constructor, old common-kernel census, and accepted \(84\)-zero manifest before the new support tests.

The [result record](nonic-five-fano-33-common-pair-gate-result.json) retains the full pair-orbit census and each test's status. Every nonempty rectangle has zero disjoint-support pairs. No new coefficient assignment, random sample, Gaussian elimination, physical rank, or old factor was used.

The single source stage took \(0.064\) seconds and approximately \(30.2\) MB peak resident memory. Its new script and JSON artifacts total approximately \(194\) kB before this note, well below the \(10\) MiB limit.

## Mechanism boundary

For an actual old \(C_0\), let \(K=\ker B_{C_0}\) and \(I_0=C_0\wedge\Lambda^3V\). The known inclusions are \(A\subseteq K\) and \(I_0\subseteq K\). Equation (1) sets only the \(A\times A\) part of the first-order form to zero. Pairing between \(A\) and additional vectors in \(K/A\) remains possible.

The incoming image \(I_0\) is in the radical of \(B_D|_K\). Thus, under the additional unproved condition \(K=A+I_0\), the entire first-order form would vanish. The present source count does not establish that condition.

After an actual old nonsingular complement is eliminated, second and higher Schur terms may induce nonzero forms on these common spaces. Their inverse channels are not controlled by a direct support-overlap calculation. The next substantive route therefore needs information about an actual old kernel or a justified higher-order elimination; the cheap common-to-common first-order route supplies no rank gain here.

No new wall bound or RC dimension follows.
