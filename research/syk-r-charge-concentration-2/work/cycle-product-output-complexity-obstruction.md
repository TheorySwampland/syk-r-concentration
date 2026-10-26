# Cycle product and output complexity obstruction

Date: 2026-10-27. Author: Lacia research team. Status: an actual-coefficient cycle-space construction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used.

The fixed-power product constraints do not by themselves force a low-complexity output, even after the actual cycle equation is imposed and even for a space larger than the forced output space. For the same generic coefficient $\eta$ occurring in the [output-incidence theorem](unrestricted-source-output-incidence.md), one can enlarge $\eta W$ by a nonboundary cycle so that every pair of outputs has zero product and the entire enlarged space still avoids the prescribed low-complexity family. The construction can also ensure that the new direction does not satisfy the first equation. This identifies the missing information rather than giving an excess secondary kernel.

## Statement

Let $q\ge5$ be odd, let $N=3q-3$, and put $E=\Lambda W$ with $\dim W=N$. Fix any even form $H\in E^{q-5}$ for which

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

Use the dimensions

$$
A=\binom N{q+1},\qquad
B=\binom N{q-4},\qquad
P=\binom N{2q+2}=\binom N{q-5},\qquad
R=\binom{2q+1}{q}.
\tag{2}
$$

Let $Z\subset\mathbb P(E^{q+1})$ be a closed projective family of dimension $D<7R/8$.

**Theorem.** For generic full $\eta\in E^q$, there is a subspace

$$
\mathcal D=\eta W\oplus\mathbb Cd
\subset E^{q+1},
\qquad \dim\mathcal D=N+1,
\tag{3}
$$

with all the following properties:

$$
\boxed{
\eta\mathcal D=0,\qquad
\mathcal D\mathcal D=0,\qquad
\mathcal D\cap\widehat Z=\{0\},
\qquad
\mathcal D\cap H^{-1}(\eta E^{q-4})=\eta W.
}
\tag{4}
$$

In particular, $[d]\ne0$ in $H_\eta^{q+1}$. The family of admissible projective cohomology classes has dimension at least

$$
\boxed{A-B-P-N-1.}
\tag{5}
$$

This is an actual construction inside the cycle space of the same coefficient $\eta$, not a model vector space with a separately chosen multiplication. The last condition in (4) deliberately identifies where the first equation fails for the extra direction.

## Cycle and forced output space

Choose $\eta$ on the generic injection open for

$$
\eta:E^{q-4}\longrightarrow E^{2q-4}.
\tag{6}
$$

This open follows from the ordinary exterior rank-stratum estimate used in the output-incidence theorem; its zero-output branch is already included there. Exterior duality makes the rank of
$\eta:E^{q+1}\to E^{2q+1}$ equal to $B$. Therefore

$$
\mathcal Z_\eta:=\operatorname{Ann}(\eta)^{q+1}
\quad\text{has dimension}\quad A-B.
\tag{7}
$$

The map $\eta:W\to E^{q+1}$ is injective on this open as well. If $\eta v=0$ for nonzero $v$, wedging $v$ with a suitable $(q-5)$-form would give a nonzero kernel vector in (6). Thus

$$
\mathcal F_\eta:=\eta W\subset\mathcal Z_\eta,
\qquad \dim\mathcal F_\eta=N.
\tag{8}
$$

Every forced output annihilates every cycle:

$$
\mathcal F_\eta\mathcal Z_\eta=0.
\tag{9}
$$

Indeed $(\eta v)z=-v(\eta z)=0$ for $z\in\mathcal Z_\eta$. This also includes $\mathcal F_\eta^2=0$.

Set

$$
\mathcal T_{H,\eta}=H^{-1}(\eta E^{q-4}).
\tag{10}
$$

It has dimension $B$ and contains $\mathcal F_\eta$, since
$H^{-1}(\eta Hv)=\eta v$. Intersect the injection open with the output-incidence open for $Z$. Then

$$
\mathcal T_{H,\eta}\cap\widehat Z=0,
\qquad
\mathcal F_\eta\cap\widehat Z=0.
\tag{11}
$$

All these conditions hold on one nonempty full-coefficient open for the fixed $H$.

## Nonboundary square-zero class

The degree-$(q+1)$ cohomology is the actual quotient

$$
\mathcal H_\eta=\mathcal Z_\eta/\mathcal F_\eta,
\qquad
\dim\mathcal H_\eta=A-B-N.
\tag{12}
$$

By (9), the literal product of two cycle representatives is unchanged when either representative is changed by a boundary. Hence the square defines a homogeneous quadratic map

$$
\sigma_\eta:\mathcal H_\eta\longrightarrow E^{2q+2},
\qquad [z]\longmapsto z^2.
\tag{13}
$$

Let $\mathcal Q_\eta\subset\mathbb P(\mathcal H_\eta)$ be its zero locus. It is cut out by at most $P$ quadrics, so the projective dimension theorem gives

$$
\dim\mathcal Q_\eta\ge A-B-N-P-1.
\tag{14}
$$

The positive lower bound verified below also guarantees nonemptiness.

Projecting the closed family $Z\cap\mathbb P(\mathcal Z_\eta)$ away from $\mathbb P(\mathcal F_\eta)$ gives a closed family in $\mathbb P(\mathcal H_\eta)$ of dimension at most $D$. The projection is a morphism on that family because (11) makes its intersection with the center empty. Call its image $Z_\eta^{\mathrm{bad}}$.

A projective class outside $Z_\eta^{\mathrm{bad}}$ gives an extension $\mathcal F_\eta+\mathbb Cz$ that has zero intersection with $\widehat Z$. Indeed, a nonzero member of that extension lying in $\widehat Z$ would either belong to $\mathcal F_\eta$, contradicting (11), or project to the chosen class.

There is a second family to avoid: the projectivization of

$$
(\mathcal T_{H,\eta}\cap\mathcal Z_\eta)/\mathcal F_\eta
\subset\mathcal H_\eta.
\tag{15}
$$

Its dimension is at most $B-N-1$, with the empty-space convention when the quotient is zero. A class outside it gives an extension intersecting $\mathcal T_{H,\eta}$ exactly in $\mathcal F_\eta$.

It remains to show that the lower bound in (14) exceeds both $D$ and $B-N-1$.

## Uniform dimension margin

The elementary ratios already used in the output-incidence estimate give

$$
\frac BA<\frac1{16},
\qquad
\frac PB=\frac{q-4}{2q+2}<\frac12.
\tag{16}
$$

Consequently

$$
A-B-P>\frac{29}{32}A.
\tag{17}
$$

Vandermonde's identity, splitting $N=(2q+1)+(q-4)$, gives

$$
A=\sum_j\binom{q-4}{j}\binom{2q+1}{q+1-j}
\ge(q-3)R\ge2R.
\tag{18}
$$

The first two summands provide the middle inequality. Therefore

$$
A-B-P-N-1-\frac78R
>\frac{15}{16}R-N-1>0.
\tag{19}
$$

For the final strict inequality, unimodality gives $R\ge\binom{2q+1}{2}=q(2q+1)$, and

$$
15q(2q+1)-16(N+1)
=30q^2-33q+32>0.
$$

Also (16) implies $A>2B+P$, so

$$
A-B-P-N-1>B-N-1.
\tag{20}
$$

Thus a component of $\mathcal Q_\eta$ of dimension at least (14) cannot be contained in the union of the two bad families. Choose a projective class outside their union and a cycle representative $d$. Its square is literally zero. Equations (9), (11), and (15) then prove every assertion in (4). Removing the lower-dimensional bad families does not lower the dimension of that component, proving (5).

## Consequence for the secondary route

One may take $Z$ to be the union of the two closed families at the complexity cutoffs in [unrestricted-source-output-incidence.md](unrestricted-source-output-incidence.md): bounded exterior border length and bounded border sums of the moving two-form modules. Their dimensions are each strictly below $7R/8$. The theorem then produces an entire $(N+1)$-dimensional actual cycle space whose nonzero vectors avoid both low-complexity families and whose pairwise products are all zero.

For $q=2p+5$ and $H=X^p$, such a space automatically satisfies

$$
X^{p-1}\mathcal D^2=0,
$$

and every stronger product-ideal or reduced-bivector condition obtained from the fixed-power normal. Thus even the stronger product conclusion corresponding to no rank-increase loss does not force a low-complexity vector. Allowing the codimension loss $\Delta$ from [fixed-power-compression-normal.md](fixed-power-compression-normal.md#specialization-with-a-rank-increase) cannot supply such an implication by itself.

This is not a counterexample to secondary minimality: the constructed space satisfies
$\mathcal D\cap H^{-1}(\eta E^{q-4})=\eta W$, so its extra direction has no first-equation source. A successful obstruction must still exploit how the actual first-output space meets these high-complexity square-zero cycle classes, rather than deducing low output complexity from the cycle and product constraints alone.
