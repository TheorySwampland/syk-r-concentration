# Veronese bridge independent review

Date: 2026-10-06.

Reviewed source: [work/veronese-bridge.md](../work/veronese-bridge.md), SHA-256 `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`.

Verdict: **passes as a reformulation and finite reduction, with no mathematical correction required**. The map-level argument is valid with the termwise sign normalizations already allowed by the source. A convention clarification is recommended below. The bridge and its cited vanishing theorem also prove the general polynomial-cycle corollary stated below. They establish no new RC dimension and do not prove the remaining width exclusion.

The reviewer read the unit's full `ENTRY.md`, the input guide, the full frozen conjecture, and the entire reviewed source. The imported injection theorem was checked at its recorded scope in [upstream RESULTS, item 46](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md): generic injection for \(p<q\) whenever \(N\ge q+2p+1\). Its existing proof certificates, and the already accepted cubic theorem, were not replayed. The cited Raicu theorem and its chain-level proof were inspected directly in the primary source; a separately delegated source-index audit agreed.

## Universal coefficient module

The coefficient grading is consistent throughout. Multiplication by the universal form has bidegree \((1,q)\), so the incoming term defining \(\mathcal H_{d,p}\) is exactly \(S_{d-1}\otimes\Lambda^{p-q}V\). Oddness of \(q\) gives square zero over the characteristic-zero coefficient ring. The direct sum in \(d\), with \(p\) fixed, is a graded \(S\)-module even though the differential changes physical degree.

Finite generation follows from Noetherianity and the finite free ambient module. Localization preserves the actual kernel and image, so equation (1) computes the cohomology over the fraction field of the full coefficient space. The generic cohomology dimension equals this fraction-field dimension, since matrix ranks attain their fraction-field values on a common nonempty open set. Thus the distinction between generic vanishing and universal coefficient-degree vanishing is essential and correctly retained.

The Hilbert-rank formula (9) is valid for all admissible \(N\ge q\). For \(M>1\), a rank-\(r\) graded module has Hilbert function \(r d^{M-1}/(M-1)!+O(d^{M-2})\); degree shifts do not change that leading term. A torsion module has smaller growth. For \(M=1\), its torsion submodule has eventually zero homogeneous pieces, and its free summands each contribute one in sufficiently large degree. The Schur-dimension weights in (8) are required; unweighted multiplicity counts would not give (9).

## Dual map and super sign

For a fixed coefficient degree, all three terms are finite dimensional. Dualizing the three-term complex and using the perfect top-wedge pairing therefore commutes with taking its middle homology. The determinant twist gives exactly (2) and (4). With \(s=N-p\), the incoming term is \(\operatorname{Sym}^{d+1}A\otimes\Lambda^{s-q}V\), and the outgoing term is \(\operatorname{Sym}^{d-1}A\otimes\Lambda^{s+q}V\). Each has total polynomial degree \(L=qd+s\).

For the original map from physical degree \(u\) to \(u+q\), the adjoint wedge sign is \((-1)^{qu}\). In particular, for the outgoing dual arrow at \((d,s)\), take \(u=p-q\), giving \((-1)^{q(p-q)}\). This is a scalar on the whole arrow. The factorial choices in identifying dual symmetric powers likewise give only scalar normalizations of chain terms. After removing them, the map is the contraction sum (3), with positive coefficient-factor terms and exterior multiplication on the remaining factor. Its square vanishes by antisymmetry of two degree-\(q\) factors.

The stable super evaluation transforms the actual differential. Odd evaluation changes \(\operatorname{Sym}^q\) into the odd space underlying \(\Lambda^qV\), and the super exterior power of that space into the ordinary symmetric power of \(\Lambda^qV\). The multiplication factor becomes exterior multiplication on \(V\). All summand-dependent omission signs cancel against the super block permutation signs.

There is one optional convention clarification. If ordinary Koszul differential is written with omission sign \((-1)^{i-1}\), while the removed factor is placed on the right of the remaining factors, its super extension has coefficient

\[
(-1)^{i-1}(-1)^{|a_i|\sum_{j>i}|a_j|}.
\]

For all \(a_i\) odd this is the common factor \((-1)^{d-1}\). Thus one common convention yields \((-1)^{d-1}\partial\) before normalization. Multiplying the degree-\(d\) chain term by \((-1)^{d(d-1)/2}\) removes this factor. This falls within the source's announced harmless termwise rescaling and does not change (7) or any conclusion. Stating this explicitly would make the map-level explanation independent of extraction convention.

## Stable truncation

At each fixed total degree \(L\), the representation category of \(\mathfrak S_L\) over \(\mathbb C\) is semisimple. Passing to its sign twist is exact, and evaluation through tensor powers of \(V\) is exact as well: every short exact sequence of multiplicity representations is split. Hence these operations commute with the homology of the actual maps.

The sign twist sends \([\mu]\) to \([\mu']\). Evaluation then kills precisely the summands with \(\ell(\mu')>N\), equivalently \(\mu_1>N\). There is no further cutoff on \(\ell(\mu)\). Equations (7) and (8) therefore have exactly the required physical width restriction. Computing on an auxiliary ordinary space of dimension at least \(L\) detects every stable partition before this operation. Computing first on an ordinary space of dimension \(N\) could discard legitimate contributions and is not equivalent.

The degree-zero case is included: exterior chain degree \(d=0\) corresponds to augmented simplicial degree \(-1\), and the outgoing exterior-power term is zero. No indexing exception is needed.

## Saturation and finite degree

For \(N>q\), there are at least two independent coordinate variables \(c_I\). Their greatest common divisor in \(S\) is one. If a rational scalar \(a/b\), in reduced form, multiplies the coordinate vector \(\mathcal C\) to a polynomial vector, then \(b\) divides every \(c_I\), hence is a unit. This proves

\[
F\mathcal C\cap(S\otimes A)=S\mathcal C.
\]

Consequently the quotient of the entire free module by \(S\mathcal C\) is torsion-free, and its submodule \(\mathcal H_q\) is torsion-free. The \(N=q\) exception in the source is real: the quotient is then a one-variable torsion module. The source excludes it from every use of saturation. Equation (10) follows without any assumption that all higher physical cohomology modules are torsion-free.

The finite bound \(D=M-2\) in (12) is correct. If generic degree-\(q\) cohomology is nonzero, the rational kernel of the multiplication matrix has dimension at least two, so its rank \(r\le M-2\). An \(r\times r\) nonzero pivot minor produces polynomial kernel vectors of degree \(r\) by Cramer's rule. The independent pivot rows span the full rational row space; clearing their common nonzero denominator therefore solves every row. These vectors span the rational kernel, so at least one lies outside \(F\mathcal C\). It gives a nonzero class in \(\mathcal H_{r,q}\). Torsion-freeness preserves that class after multiplication to degree \(D\). The rank-zero case is covered by constant kernel vectors and the empty minor. The reverse direction is exactly saturation.

No bound on an arbitrary module's Castelnuovo–Mumford regularity is being assumed. The proof only needs the explicit matrix-minor construction and the saturated known boundary line.

## First boundary and conjecture scope

At \(N=3q+1\), the strict lower GCW condition is \(p<q+1/2\), hence \(p\le q\). For \(p<q\), the imported theorem applies because \(3q+1\ge q+2p+1\). Degree \(p=0\) is immediate as well. The only remaining lower physical degree is \(q\), and top-wedge duality handles the upper side.

Since \(q\) is odd, \(3q+1\) is even. All residues have nonzero index, so fixed-parameter RC and GCW coincide by the frozen conjecture's logical relation. This validates (11), including its quantifier over every coefficient degree and every partition of width at most \(3q+1\). Combining it with (12) gives (13) at the single coefficient degree \(D=\binom{3q+1}{q}-2\).

This equivalence is uniform in odd \(q\), but proving its right-hand side for every odd \(q\) would still only settle the first boundary family. Further dimensions and physical degrees remain part of full RC. At physical degrees \(p>q\), the source correctly returns to fraction-field rank or weighted Hilbert growth instead of importing the \(p=q\) saturation argument.

## Matching correspondence and source range

The multilinear chain has \(d\) oriented, disjoint \(q\)-subsets and their forced complement. Removing one subset gives the augmented simplicial boundary, so chain degree \(d\) corresponds to reduced homology degree \(d-1\). The permutation action gives Specht type \([\mu]\), with no extra sign twist at this stage; the transposition occurs separately under odd evaluation.

The dictionary for [Raicu, Theorem 2.1 and Theorem 2.2, pp. 1208–1210](https://ems.press/content/serial-article-files/32122?nt=1), is \(p_{\mathrm{Raicu}}=d\), \(q_{\mathrm{Raicu}}=0\), \(d_1=q\), \(b_1=s\), and \(N_1=qd+s\). Theorem 2.1 and its displayed boundary map give (14). Theorem 2.2 applies when \(qd+s\ge d(q+1)+q\), equivalently \(d\le s-q\). Thus the quoted first-boundary range \(d\le q+1\) is exact. The theorem has no width-specific conclusion and does not reach \(D\). Its statement also includes \(d=0\).

## General polynomial-cycle corollary

The bridge and that vanishing theorem imply the following additional result for the unit's physical domain:

\[
\boxed{\quad
\mathcal H_{d,p}=0
\quad\text{whenever}\quad
q\ge3\text{ is odd},\quad N\ge q,\quad 0\le p\le N,
\quad 0\le d\le N-p-q.
\quad}
\]

Indeed set \(s=N-p\). The displayed inequality is exactly the source range \(d\le s-q\), which kills the whole stable Koszul homology, hence every retained partition in (7). This is an inference from the reviewed bridge and source theorem, not a statement that a finite coefficient interval controls all generic cohomology.

Equivalently, if \(d\ge1\), \(N\ge p+q+d\), and a homogeneous polynomial map

\[
T:\Lambda^q\mathbb C^N\longrightarrow\Lambda^p\mathbb C^N
\]

of coefficient degree \(d\) satisfies \(C\wedge T(C)=0\) identically, then

\[
T(C)=C\wedge U(C)
\]

for a homogeneous polynomial map \(U\) of coefficient degree \(d-1\) valued in \(\Lambda^{p-q}\mathbb C^N\). For \(p<q\), this says \(T=0\). For \(d=0\), every constant universal cycle in the stated range is zero. General \(U\) need not be unique; uniqueness at \(p=q\) follows separately because multiplication of the nonzero coordinate vector by a scalar polynomial is injective.

At \(p=q\), this recovers the accepted elementary polynomial-cycle theorem's range \(N\ge2q+d\). At \(d=1\), it recovers the linear-cycle range. It also covers arbitrary physical degree at \(d=2\) whenever \(N\ge p+q+2\). At the first boundary it still gives only \(d\le q+1\), leaving \(d\ge q+2\) uncontrolled. It therefore strengthens the general polynomial-cycle statement while supplying no new RC parameter pair.

## Acceptance boundary

All mathematical constructions and equivalences in the frozen note pass this review. The optional sign clarification above can be incorporated without changing a theorem. The general polynomial-cycle corollary is established by the same reviewed chain and the explicitly checked source range.

The bounded local prior-work comparison is not a novelty theorem. The claimed absence of the bridge from inspected local matches does not imply its absence from the literature; no such implication is used. The width exclusion in (11) or (13) remains unproved, and the full fixed `conj:RC` remains unresolved.
