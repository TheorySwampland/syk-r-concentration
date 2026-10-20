# Coupled cubic ideal at the eleven-form wall

Date: 2026-10-20. Author: Lacia research team. Status: analytic reduction and exact dimension census, not a wall-rank witness. No independent review is claimed.

## Result

There is a concrete coefficient architecture that survives the new raw-corank target \(595\), together with a positive generic injectivity theorem on its third ideal power. Choose a decomposition

\[
V=V_1\oplus V_2\oplus V_3\oplus V_4,\qquad
(\dim V_1,\dim V_2,\dim V_3,\dim V_4)=(7,9,9,10),
\]

choose actual cubics \(a_i\in\Lambda^3V_i\) on their local generic rank opens, and allow

\[
C=\sum_{i=1}^4a_i b_i,\qquad b_i\in\Lambda^8V.
\tag{1}
\]

The multipliers in (1) are arbitrary forms on the whole \(35\)-dimensional space. They may couple every block. In particular, the family is the full degree-eleven part \(I^{11}\) of the exterior ideal \(I=(a_1,a_2,a_3,a_4)\), rather than a direct sum of separate eleven-forms.

Its constant degree-twelve common annihilator is exactly \(448\)-dimensional. On a nonempty open in \(I^{11}\), it is disjoint from the \(35\)-dimensional actual incoming image \(CV\). Thus the actual wall pairing descends to a symmetric pairing after removing a known radical of dimension \(483\). A residual nullity at most \(112\) would meet the target \(595\).

The first actual upper bound in this family is

\[
\ker(C:I^3\cap E^{12}\longrightarrow E^{23})
=A^{12}\cap I^3,\qquad \dim(A^{12}\cap I^3)=34
\tag{A}
\]

for generic \(C\in I^{11}\). Thus \(C\) is injective on a fixed \(26,032\)-dimensional quotient of \(I^3\cap E^{12}\). This coefficient open intersects the incoming-separation open.

The [one-active-cubic continuation](coupled-cubic-singleton-stratum.md) also removes all movable second-layer kernel vectors annihilated by the other three cubics, after a further nonempty shrinking of the local cubic open. The four source spaces have dimensions \(107414,169694,169694,177398\), and their kernels are exactly the common \(205\)-dimensional fixed radical. Its proof uses an explicit nonsimple-form multiplication bound and coefficient incidence; the stored rational local sample has not been checked for that additional geometric open.

The full residual-rank bound has not been proved. The entire second ideal layer has dimension \(9010001\), while the complete degree-twelve source has dimension \(\binom{35}{12}=834451800\). Neither (A) nor the one-active-cubic continuation controls these full spaces.

Among all decompositions of \(35\) into at most four blocks of dimension at least three, \((7,9,9,10)\) is the only four-block partition not already excluded by the common-annihilator dimension bound used below. The exhaustive dimension census requires no exterior matrix. Every other four-block partition has common degree-twelve kernel at least \(784\); at most three blocks give much larger bounds.

## Actual common annihilator

For arbitrary finite-dimensional spaces \(V_i\), put \(E_i=\Lambda V_i\), \(E=\bigotimes_iE_i\), and let \(a_i\) act on its own tensor factor. Write

\[
K_i=\operatorname{Ann}_{E_i}(a_i).
\]

The intersection of the extended kernels is exactly

\[
A=\operatorname{Ann}_{E}(I)
=\bigcap_i\ker(a_i:E\longrightarrow E)
=\bigotimes_iK_i.
\tag{2}
\]

For example, choose a vector-space complement of \(K_i\) in each \(E_i\). The tensor decomposition by those choices proves that membership in every extended kernel leaves precisely the tensor product of the \(K_i\). This uses actual multiplication by the given cubics.

Every \(C\in I^{11}\) kills \(A\), since \(a_i x=0\) implies \(a_i b_i x=0\). Hence \(A^{12}\subseteq\ker(C:E^{12}\to E^{23})\) for every choice of the shared coefficients in (1). Conversely, if \(a_i x\ne0\), then this degree-fifteen form has a nonzero product with some eight-form: use a nonzero monomial coefficient and choose eight complementary coordinates. Consequently \(A^{12}\) is exactly the common kernel of the whole coefficient space \(I^{11}\), not just a subspace of that common kernel.

For generic cubics in dimensions \(7,9,10\), multiplication is injective through degree two, and the degree-three kernel dimensions are respectively

\[
\dim K_7^3=28,\qquad
\dim K_9^3=4,\qquad
\dim K_{10}^3=1.
\tag{3}
\]

The nine-variable value is the exceptional cubic result in [Lundqvist–Nicklasson, Proposition 4.4](https://arxiv.org/html/1803.03563v1#S4); Proposition 4.5 gives the other small-dimensional profiles. In degree three, the seven-variable map has target dimension seven and full target rank, while the ten-variable kernel is precisely its incoming cubic line. A new [local certificate executable](coupled-cubic-local-certificate.py) and [exact rational output](coupled-cubic-local-certificate.json) fix integer cubics in all three dimensions and verify their degree-zero-through-three kernel profiles as \((0,0,0,28)\), \((0,0,0,4)\), and \((0,0,0,1)\). Reusing the nine-variable coefficient on two disjoint blocks therefore fixes one actual rational ideal \(I\) with the required properties.

Since each \(K_i\) starts in degree three, the only tensor contribution to degree twelve is

\[
A^{12}
=K_1^3\otimes K_2^3\otimes K_3^3\otimes K_4^3,
\qquad
\dim A^{12}=28\cdot4\cdot4\cdot1=448.
\tag{4}
\]

In particular, this is a space of literal cycles, not a calculation on a first page of a spectral sequence. Its relation to the incoming image is handled separately below.

## Incoming separation

Let \(U=V_1\oplus V_2\oplus V_3\). Choose maximal-rank quadratics \(\omega_i\in\Lambda^2V_i\) for \(1\le i\le3\), and put

\[
L=\omega_1+\omega_2+\omega_3,\qquad
C_0=a_4 L^4\in I^{11}.
\tag{5}
\]

The quadratic \(L\) has rank \(6+8+8=22\) on \(U\), with a three-dimensional kernel complement. Symplectic Lefschetz injection on its \(22\)-dimensional support, together with the direct decomposition by spectator degree, shows that

\[
L^4:U\longrightarrow\Lambda^9U
\]

is injective. Also \(a_4:V_4\to\Lambda^4V_4\) is injective on the chosen local generic open.

For \(x\in U\) and \(y\in V_4\), the two terms of

\[
C_0(x+y)=a_4L^4x+a_4L^4y
\]

have different \(V_4\)-degrees, three and four. Their separate injectivity proves that \(C_0:V\to\Lambda^{12}V\) is injective.

Every term of \(L^4x\), with \(x\in U\), has odd degree in exactly one of \(V_1,V_2,V_3\), because every local quadratic has even block degree. In contrast, (4) has degree three in all three blocks. The other incoming component \(a_4L^4y\) has \(V_4\)-degree four, whereas (4) has \(V_4\)-degree three. Therefore

\[
C_0V\cap A^{12}=0.
\tag{6}
\]

Equivalently, the induced map

\[
V\longrightarrow E^{12}/A^{12},\qquad v\longmapsto Cv
\tag{7}
\]

has rank \(35\) at \(C_0\). Full rank in (7) is a polynomial minor condition. It follows that there is a nonempty Zariski-open subset of the fixed actual coefficient space \(I^{11}\) on which \(CV\) has dimension \(35\) and is disjoint from \(A^{12}\).

The coefficient (5) proves only this incoming-separation statement. It has a common cubic factor and therefore has a large wall kernel; it is not offered as a wall witness.

## Exact remaining pairing

Choose a volume form on \(V\). For every \(C\in I^{11}\), define the symmetric pairing

\[
Q_C(u,v)=\operatorname{top}(uCv),
\qquad u,v\in E^{12}.
\tag{8}
\]

Symmetry follows because both source degrees are even. Perfect exterior duality identifies its radical with the actual kernel of \(C:E^{12}\to E^{23}\).

On the open defined by (7), let

\[
R_C=A^{12}\oplus CV,\qquad\dim R_C=483.
\tag{9}
\]

The first summand is radical by (2), and the second is radical because the same odd form \(C\) satisfies \(C^2=0\). Thus (8) induces a symmetric pairing \(\overline Q_C\) on \(E^{12}/R_C\), with the exact equality

\[
\operatorname{nullity} Q_C
=483+\operatorname{nullity}\overline Q_C.
\tag{10}
\]

Its actual cohomology dimension is consequently

\[
\dim H_C^{12}
=448+\operatorname{nullity}\overline Q_C.
\tag{11}
\]

The action threshold from the current result is \(560\) for cohomology, or \(595\) before removing the incoming image. Equations (10)–(11) reduce the requested witness in this family to

\[
\operatorname{nullity}\overline Q_C\le112.
\tag{12}
\]

All entries of (8), all incoming vectors, and the quotient in (9) depend on the same physical coefficient \(C=\sum_i a_i b_i\). Replacing \(\overline Q_C\) by a generic symmetric matrix would discard the unresolved issue. This reduction does not make its large ambient matrix practical to store; a further algebraic elimination is still needed.

## Positive third-power injection

The following calculation and incidence argument remove all movable kernel vectors in the third ideal power. The graded free-module calculation was supplied by the parallel geometric route.

For each local cubic, split its square-zero multiplication complex into actual two-dimensional strings and homology representatives. As a graded module over the exterior algebra on the single degree-three generator \(a_i\), this gives

\[
E_i\simeq
\bigl(\mathbb C\oplus a_i\mathbb C\bigr)\otimes F_i
\;\oplus\; H_i.
\tag{16}
\]

The Hilbert coefficient \(\dim F_i^d\) equals the actual outgoing rank of \(a_i:E_i^d\to E_i^{d+3}\). All needed coefficients have \(d\le3\), so the fixed local certificates give the prefixes

\[
\begin{aligned}
\operatorname{Hilb}(F_1)&=1+7t+21t^2+7t^3+\cdots,\\
\operatorname{Hilb}(F_2)=\operatorname{Hilb}(F_3)
&=1+9t+36t^2+80t^3+\cdots,\\
\operatorname{Hilb}(F_4)&=1+10t+45t^2+119t^3+\cdots.
\end{aligned}
\tag{17}
\]

Each \(H_i\) starts in degree at least three, with degree-three dimensions \(27,3,3,0\). Let \(F=\bigotimes_iF_i\). Direct coefficient multiplication gives

\[
\dim F^3
=286+3585+2637=6508.
\tag{18}
\]

Here the three terms come from one local degree-three component, one degree-two and one degree-one component, and three degree-one components, respectively.

Tensor the decompositions (16). On a summand with \(s\) active free factors, the ideal \(I\) acts as the positive-degree ideal of the exterior algebra on those \(s\) degree-three generators. Thus \(I^3\) uses at least three upper positions in the free strings. In physical degree twelve there are exactly three possibilities:

* All four factors are free, with three upper positions and free-base degree three. This has dimension \(4\cdot6508=26032\).
* All four factors are free, with all four upper positions and free-base degree zero. This has dimension one.
* Three factors are free in all their upper positions, while the fourth is a degree-three homology representative. This has dimension \(27+3+3=33\).

Consequently, for \(T=I^3\cap E^{12}\),

\[
\dim T=26066,\qquad
\dim(T\cap A^{12})=1+33=34.
\tag{19}
\]

The common annihilator takes precisely the top exterior position in each active free tensor, so the last intersection statement follows from the same decomposition. In particular,

\[
\dim \overline T=26032,\qquad
\overline T=T/(T\cap A^{12}).
\tag{20}
\]

Fix any nonzero \([\alpha]\in\overline T\). Since \(\alpha\notin A^{12}\), some \(a_i\alpha\) is a nonzero fifteen-form. The elementary diagonal monomial minor gives

\[
\operatorname{rank}\bigl(
E^8\longrightarrow E^{23},\
b_i\longmapsto a_i b_i\alpha
\bigr)
\ge\binom{35-15}{8}=125970.
\tag{21}
\]

Let \(B=(E^8)^4\) be the actual multiplier parameter space. The evaluation map

\[
B\longrightarrow E^{23},\qquad
(b_1,\ldots,b_4)\longmapsto
\left(\sum_i a_i b_i\right)\alpha
\]

has at least the rank in (21), by varying the indicated one multiplier and fixing the others to zero. This evaluation depends only on \([\alpha]\), because every coefficient in \(I^{11}\) kills \(A^{12}\).

The incidence of multiplier tuples that kill some nonzero class of \(\overline T\) therefore has dimension at most

\[
\dim B-125970+\dim\mathbb P(\overline T)
=\dim B-125970+26031<\dim B.
\tag{22}
\]

The incidence projection is closed since its source class varies in the projective space \(\mathbb P(\overline T)\). Thus a nonempty Zariski-open subset of \(B\) induces an injective map from \(\overline T\). The linear map \(B\to I^{11}\) is surjective, and the rank property depends only on its image \(C\), so it defines a nonempty open in the fixed coefficient space \(I^{11}\). This proves (A).

Intersect this open with the one in (7). The intersection is nonempty because \(I^{11}\) is an affine space. It simultaneously retains all actual incoming boundaries and removes every kernel vector of \(T\) except its fixed \(34\)-dimensional common annihilator. On this intersection one also has \(CV\cap T=0\): any incoming vector in \(T\) is a \(C\)-cycle, hence lies in \(A^{12}\) by (A), and (6) then forces it to vanish.

This proof uses the freedom of the actual eight-form multipliers and the same four fixed cubics. It does not replace the multiplication maps by unrelated matrices. The [census output](coupled-cubic-ideal-census.json) also records (17)–(22).

## Dimension census

The following elementary bound avoids assuming a complete generic cubic profile in large dimension. Let \(0\ne a\in\Lambda^3\mathbb C^n\), and write \(k_n(d)=\dim\ker(a:\Lambda^d\to\Lambda^{d+3})\). A nonzero monomial coefficient of \(a\) gives a diagonal multiplication minor and therefore

\[
\operatorname{rank}(a:\Lambda^j\to\Lambda^{j+3})
\ge\binom{n-3}{j}.
\tag{23}
\]

The incoming image lies in the kernel. Also the outgoing image lies in the kernel of the next multiplication by the same \(a\). Together with source and target dimensions, these facts give the coefficientwise lower bound

\[
k_n(d)\ge
\max\!\left\{
0,\
\binom nd-\binom n{d+3},\
\binom{n-3}{d-3},\
\binom nd-\binom n{d+3}+\binom{n-3}{d+3}
\right\}.
\tag{24}
\]

Binomial coefficients outside their usual range are zero. When \(n=2d+3\) and \(d\) is odd, the top pairing is alternating, so the right side can be increased to the next integer congruent to \(\binom nd\) modulo two. The published nine-variable bound improves \(k_9(3)\) to at least four. These are the only inputs to the census.

For a partition \(n_1+\cdots+n_s=35\), equation (2) gives

\[
\dim A^{12}
=[t^{12}]\prod_{i=1}^s\left(\sum_{d=0}^{12}k_{n_i}(d)t^d\right).
\tag{25}
\]

The [short executable](coupled-cubic-ideal-census.py) inserts the nonnegative bounds (24), including parity and the cubic-nine exception, and enumerates every integer partition with \(n_i\ge3\). The [exact output](coupled-cubic-ideal-census.json) records the complete partition counts and every threshold-compatible partition.

| Cubic block count | Smallest forced common kernel | A partition attaining that bound |
| ---: | ---: | --- |
| 1 | 28,048,800 | \(35\) |
| 2 | 814,425 | \(17+18\) |
| 3 | 13,913 | \(11+11+13\) |
| 4 | 448 | \(7+9+9+10\) |

The next four-block bound is \(784\), attained by \(7+7+10+11\) and \(7+8+10+10\). Thus the partition in (1) is uniquely compatible among four disjoint cubic generators under this test. Allowing an unused spectator space does not create an omitted case: assign it to one block and view its cubic as a possibly nongeneric cubic on the enlarged block. The bounds hold for every nonzero cubic. Vanishing local cubics are covered by closedness of the fixed common-kernel dimension condition from the dense nonzero locus.

## Further constraint

Five cubic generators avoid this particular obstruction: for example five seven-dimensional blocks have no common annihilator in degree twelve, since every local kernel begins in degree three. This by itself supplies no rank bound for a coupled eleven-form. The arbitrary multipliers in (1) need not preserve a local cubic stabilizer; adding such a symmetry restriction would require a separate rank analysis.

The useful next question is whether the \(112\)-defect target (12) can be attained by actual multipliers, perhaps by eliminating blocks while retaining their shared coefficient identities. Neither local cubic exactness nor absence of a common annihilator proves that statement.
