# Five cubic blocks at the eleven-form wall

Date: 2026-10-20. Author: Lacia research team.

Status: the full rank-ten torus specialization is excluded, while the unrestricted five-cubic family has new actual ideal-layer injection results. No absolute wall-corank bound or qualifying witness is established.

## Candidate and result

Let \(V=\bigoplus_{i=1}^5V_i\), with \(\dim V_i=7\), and fix on each block the stable cubic

\[
a_i=z_i(x_{i1}y_{i1}+x_{i2}y_{i2}+x_{i3}y_{i3})
+x_{i1}x_{i2}x_{i3}+y_{i1}y_{i2}y_{i3}.
\]

Write \(E=\Lambda V\), \(J=(a_1,\ldots,a_5)\), and consider actual degree-eleven coefficients

\[
C=\sum_{i=1}^5a_i b_i,\qquad b_i\in E^8.
\tag{1}
\]

The wall problem is to find such a \(C\) for which

\[
\operatorname{corank}(C:E^{12}\to E^{23})\le595.
\tag{2}
\]

The five-block architecture avoids the earlier four-block common-annihilator obstruction: each local cubic annihilator starts in degree three, so the common annihilator of all five cubics starts in degree fifteen. It contributes no degree-twelve kernel.

Two distinct conclusions follow.

* Requiring the \(b_i\) to preserve the product \(T^{10}\) of the five local rank-two tori fails. Every invariant degree-eleven form, even outside the ideal \(J\), has at least \(64\,800\) actual degree-twelve cohomology classes. This follows from explicit \(5\times5\) alternating sectors rather than a character-dimension mismatch.
* With unrestricted \(b_i\), generic actual coefficients are injective on a natural \(86\,465\)-dimensional subspace containing all of \((J^3)^{12}\), and separately on the \(3\,073\,280\)-dimensional space \(\operatorname{Ann}(J^2)^{12}\). The local-cohomology part of the second ideal layer is also removed, reducing any kernel there to a square Koszul map of dimension \(11\,051\,250\) with the actual shared multiplier classes.

The [torus note](five-cubic-torus-obstruction.md) and [ideal-layer note](five-cubic-layer-reduction.md) contain the full proofs and exact small census. Neither result replaces the remaining full wall problem by an assumption about generic matrix entries.

## Full torus specialization

The seven local generator weights are \(0,\pm w_1,\pm w_2,\pm w_3\), where \(w_1+w_2+w_3=0\). The nineteen local exterior weights have four types:

| Type | Number of exact weights | Degree polynomial for one exact weight |
| --- | ---: | --- |
| Zero | \(1\) | \(1+t+3t^2+5t^3+5t^4+3t^5+t^6+t^7\) |
| Short | \(6\) | \(t+2t^2+3t^3+3t^4+2t^5+t^6\) |
| Long | \(6\) | \(t^2+t^3+t^4+t^5\) |
| Double short | \(6\) | \(t^3+t^4\) |

Taking products gives a complete census with just 56 type-count rows. The corresponding degree-twelve and degree-twenty-three dimensions agree in every exact character. In particular, ordinary character counting does not reject the family.

The obstruction instead appears in two types:

| Local type count | Exact characters | Source and target dimension |
| --- | ---: | ---: |
| Four long, one double short | \(38\,880\) | \(5\) |
| One zero, one long, three double short | \(25\,920\) | \(5\) |

Let \(Z=\operatorname{span}(z_1,\ldots,z_5)\). For each listed character \(\chi\), the nonzero-weight generators have a one-dimensional minimum space in degree eleven, a one-dimensional maximum space in degree nineteen, and no degree-twelve or degree-eighteen space. Thus

\[
(E^{12})_\chi=u_\chi\Lambda^1Z,\qquad
(E^{23})_\chi=v_\chi\Lambda^4Z.
\]

Every invariant \(C\) acts between them as multiplication by some three-form \(\gamma_\chi\in\Lambda^3Z\). Under the top pairing on \(Z\), this is an alternating matrix of odd size five. Each character therefore contributes at least one kernel vector. These characters are absent from \(V\), so the incoming image \(CV\) removes none of them:

\[
\boxed{\dim H_C^{12}\ge38\,880+25\,920=64\,800.}
\tag{3}
\]

This excludes (2) without an incoming-injectivity assumption. If \(C:E^1\to E^{12}\) is injective, its raw corank is at least \(64\,835\).

Actual coefficients of the form (1) attain rank four in each of the counted sectors. The two other type patterns with minimum degree eleven have dimensions six and seven; explicit four-monomial multiplier tuples give signed permutation matrices there. Thus an odd block dimension alone does not justify the obstruction.

Some census sizes are useful for comparing approaches:

| Quantity | Dimension or count |
| --- | ---: |
| Degree-twelve source | \(834\,451\,800\) |
| Exact characters present in that source | \(2\,312\,803\) |
| Zero-character source | \(112\,110\) |
| One invariant degree-eight multiplier space | \(11\,710\) |
| Invariant coefficient space \(J^{11}\) | \(38\,590\) |
| All invariant degree-eleven forms | \(71\,490\) |

The source and target sizes, the obstruction, and its sharp small sectors are recorded by the [census](five-cubic-torus-census.py), [census record](five-cubic-torus-census.json), [small-sector certificate](five-cubic-torus-short-sector-probe.py), and [certificate record](five-cubic-torus-short-sector-probe.json). No large wall matrix is needed or useful for deciding this invariant specialization.

## Unrestricted ideal layer

For one block, define

\[
F_i=E_i/\operatorname{Ann}(a_i),\qquad
H_i=\operatorname{Ann}(a_i)/(a_i).
\]

The stable cubic has multiplication ranks \(1,7,21,7,1\), so

\[
f(t)=\operatorname{Hilb}F_i=1+7t+21t^2+7t^3+t^4,\qquad
h(t)=\operatorname{Hilb}H_i=27t^3+27t^4.
\tag{4}
\]

The local quotient by the ideal \((a_i)\) has Hilbert polynomial \(f+h=1+7t+21t^2+34t^3+28t^4\). Hence \(E/J\) ends in degree twenty and \(J^{23}=E^{23}\). Thus neither the common annihilator nor the common quotient supplies a degree-twelve obstruction for unrestricted multipliers.

Set

\[
T=(J^3)^{12}+
\bigl(J^2\cap\operatorname{Ann}(J^2)\bigr)^{12}.
\tag{5}
\]

The exact module census gives

\[
\begin{aligned}
\dim(J^3)^{12}&=64\,595,\\
\dim\bigl(J^2\cap\operatorname{Ann}(J^2)\bigr)^{12}&=22\,415,\\
\dim\bigl(J^3\cap\operatorname{Ann}(J^2)\bigr)^{12}&=545,
\end{aligned}
\]

and therefore \(\dim T=86\,465\).

For every nonzero \(\alpha\in T\), some \(a_i\alpha\) is a nonzero fifteen-form. Varying the actual multiplier \(b_i\) gives an evaluation rank at least

\[
\binom{20}{8}=125\,970>\dim\mathbb P(T)=86\,464.
\tag{6}
\]

The elementary coefficient-incidence argument consequently proves that generic actual \(C\) is injective on \(T\). A separate nonempty open gives incoming rank 35. These opens intersect in the same physical coefficient space, so \(CV\cap T=0\).

The exact second associated layer has the following source decomposition:

| Number of local \(H\)-factors | Dimension |
| ---: | ---: |
| Zero | \(11\,051\,250\) |
| One | \(2\,869\,020\) |
| Two | \(21\,870\) |

The two-\(H\) part lifts to \(T\). For the one-\(H\) part, put \(R=F^{\otimes4}\). Local Gorenstein duality gives the uniform multiplication estimates

\[
\operatorname{rank}(\eta:R^8\to R^{11})\ge12\,330
\quad(0\ne\eta\in R^3),
\]

\[
\operatorname{rank}(\eta:R^8\to R^{10})\ge42\,990
\quad(0\ne\eta\in R^2).
\tag{7}
\]

For a nonzero vector in \(\Lambda^2\mathbb C^4\otimes R^r\), choose a nonzero pair component. The two complementary multiplier indices give two independent copies of its multiplication map in two distinct output triples. The resulting evaluation ranks are at least \(24\,660\) and \(85\,980\), respectively, exceeding source dimensions \(18\,984\) and \(2\,268\). Incidence therefore proves simultaneous injection on both one-\(H\) diagonals with actual multipliers.

Let \(D=\bigotimes_{i=1}^5F_i\), and write \(\beta_i=[b_i]\in D^8\). On the intersection of the preceding opens, free projection gives

\[
\boxed{
\ker(C:(J^2)^{12}\to E^{23})
\hookrightarrow
\ker\!\left(
\sum_i e_i\wedge(\beta_i\cdot):
\Lambda^2\mathbb C^5\otimes D^6
\longrightarrow
\Lambda^3\mathbb C^5\otimes D^{14}
\right).
}
\tag{8}
\]

Both spaces in the displayed Koszul map have dimension \(11\,051\,250\). Every \(\beta_i\) is the image of the same physical \(b_i\) that occurs in \(C\). The [layer census](five-cubic-layer-census.py) and [exact output](five-cubic-layer-census.json) reproduce the dimensions and inequalities without constructing these large matrices.

## Second-annihilator injection

There is a further actual injection on a different subspace:

\[
\boxed{
C:\operatorname{Ann}(J^2)^{12}\longrightarrow E^{23}
\text{ is injective generically},\qquad
\dim\operatorname{Ann}(J^2)^{12}=3\,073\,280.
}
\tag{9}
\]

The [full proof](five-cubic-layer-annihilator-proof.md) uses the degree-three local decomposition \(K_i^3=\mathbb Ca_i\oplus H_i\), with \(\dim H_i=27\). If \(S=\operatorname{Ann}(J^2)^{12}\) and \(R=S\cap J\), then

\[
S=\bigoplus_{r=1}^5\bigotimes_{i\ne r}K_i^3,\qquad
\dim R=416\,075,\qquad
\dim(S/R)=2\,657\,205.
\tag{10}
\]

The missing block in each summand has degree zero. An explicit physical coefficient makes the restriction of the actual wall pairing to \(S/R\) nondegenerate. Its local input is a \(729\times729\) integer tensor pairing of two copies of \(H\), whose determinant is \(12\) modulo \(101\); the [certificate](five-cubic-layer-annihilator-certificate.py) and [record](five-cubic-layer-annihilator-certificate.json) retain the actual basis and calculation.

For every nonzero vector of \(R\), some actual cubic image degenerates under \(G_2^5\) to a tensor with at least two stable cubic factors. Its multiplier evaluation rank is therefore at least

\[
[t^8]f(t)^2(1+t)^{12}=681\,333>\dim\mathbb P(R)=416\,074.
\tag{11}
\]

This clears \(R\) by incidence. Intersecting the two nonempty coefficient opens proves (9). The degeneration proof explicitly treats the different irreducible tensor summands; it does not assume that an arbitrary tensor is decomposable.

The injection on \(S\) and the earlier injection on \(T\) hold simultaneously on a nonempty open. They are not added as an injection statement on \(S+T\).

## Small free-map certificate

One actual specialization of the remaining map in (8) can be evaluated through matrices of size at most ten. Choose on each \(F_i\) a quadratic \(\omega_i\) with \(\omega_i^2\ne0\) and rank six from \(F_i^1\) to \(F_i^3\), and put

\[
\beta_i=\prod_{j\ne i}\omega_j.
\]

The [quadratic calculation](five-cubic-quadratic-koszul.md), with [executable](five-cubic-quadratic-koszul.py) and [exact record](five-cubic-quadratic-koszul.json), gives

\[
\operatorname{rank}\delta_\beta=1\,247\,946,\qquad
\operatorname{nullity}\delta_\beta=9\,803\,304.
\tag{12}
\]

It splits the actual quadratic action into tensor products of local multiplication chains and calculates only 210 distinct matrices, each at most \(10\times10\). This rank condition gives a nonempty open in the full multiplier space. Intersecting it with the already proved layer opens in (8) yields the actual generic partial bound

\[
\dim\ker(C:(J^2)^{12}\to E^{23})\le9\,803\,304.
\tag{13}
\]

The same calculation proves a uniform limitation of using one quadratic per block: for every tuple of quartic polynomials \(\beta_i(\omega_1,\ldots,\omega_5)\), the free-map kernel has dimension at least \(5\,575\,590\). Therefore that coefficient restriction cannot make the free map injective. A leading kernel need not lift to an actual \(C\)-cycle, so this is not an exclusion of the corresponding full wall family.

## Larger annihilator subspace

The [third-annihilator continuation](five-cubic-third-annihilator-reduction.md) extends the positive result without a new rank computation. Put \(S_p=\operatorname{Ann}(J^p)^{12}\) and \(R_3=S_3\cap J^2\). Generic actual coefficients inject

\[
U=S_2+R_3,\qquad \dim U=6\,006\,350.
\tag{14}
\]

This uses an explicit bridge on the first ideal layer and the existing local tensor certificate; it does not add two independent injection statements. More strongly, for

\[
W=S_2+(J^2)^{12},\qquad \dim W=17\,057\,600,
\]

the actual kernels satisfy

\[
\ker(C|_W)=\ker(C|_{(J^2)^{12}}).
\tag{15}
\]

Thus (13) also bounds the kernel on \(W\). The actual incoming image is generically disjoint from \(S_4\), hence from \(S_3\); it is always contained in \(S_5\), where incoming rank 35 prevents injection.

The full \(S_3\), of dimension \(165\,722\,960\), remains unresolved. The [restricted-pairing analysis](five-cubic-third-annihilator-pairing.md) proves that its exact common radical over all actual coefficients is \(R_3\), which is already generically injected by the earlier layer argument. The available pairing pivot has dimension \(3\,444\,525\); a Schur-complement problem of dimension \(159\,322\,950\) remains. A zero common radical on the quotient does not prove that a single coefficient gives a nondegenerate pairing.

## Remaining requirement

The unrestricted five-cubic architecture passes the common-annihilator, common-quotient, and elementary ideal-support dimension tests. It also has the positive actual injections above. These facts leave it as a candidate, rather than establish that it achieves (2).

Two obstacles remain distinct. First, the free Koszul map in (8) needs much stronger rank control than (12). Second, even injection on all of \((J^2)^{12}\), together with (9), would not control every lower ideal layer. The torus obstruction occurs in those lower layers, illustrating why a second-layer certificate alone does not determine the full wall corank.

The useful next construction must allow coefficients that break the product torus, retain the actual multiplication relations, and control the full degree-twelve kernel after the incoming image is included. The current evidence does not support a full-rank genericity claim for either of these remaining stages.
