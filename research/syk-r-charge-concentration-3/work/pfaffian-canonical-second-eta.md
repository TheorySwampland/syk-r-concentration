# Eta removes the next canonical Pfaffian image

Date: 2026-10-28. Status: the actual eta injection on the complete canonical Pfaffian image below is proved for every odd $q\ge9$. It removes the canonical part of the second-compound product reduction. The next noncanonical first-matrix kernel remains unresolved.

The unit [entry](../ENTRY.md) was reread in full. This note continues the actual eta calculation, using the accepted body generator/relation presentation and the first-compound theorem as inputs. It does not repeat the anisotropic body operator calculation and uses no finite parameter matrix rank.

## The canonical image to be removed

Put $q=2r-1=2h+1$, with $r=h+1$, and let

$$
Z=E\otimes H=Z_a\oplus Z_b,\qquad
\dim E=2r,\quad \dim H=2,\qquad W=Z\oplus\mathbb Cz.
$$

Use the matched spin matrix and the actual body forms $B_+,B_0,B_-$ from [the spin candidate](pfaffian-three-span.md). Its Pfaffian coordinate span is the harmonic binary module

$$
\mathcal P_h\cong\operatorname{Sym}^{2h}H
\subset\Lambda^{2h}Z.
$$

Choose nonzero weight coordinates $p_i$, $0\le i\le2h=2r-2$, of bidegree $(2r-2-i,i)$ with respect to $Z_a\oplus Z_b$, and let $p=(p_i)$ be the Pfaffian vector. The map at issue is

$$
\boxed{
\Theta_\eta:\Lambda^2W\longrightarrow
U\otimes\Lambda^{2q+1}W,
\qquad\gamma\longmapsto p\gamma\eta.}
\tag{1}
$$

Every form and multiplier in (1) is actual. In particular its source is the full space of two-forms, not only the invariant body three-space.

**Theorem.** For every $r\ge5$, a nonempty open of unrestricted $\eta\in\Lambda^qW$ makes (1) injective. The same property holds for generic relative $\operatorname{GL}_3$ identifications of the auxiliary and body three-spaces, and for generic independent actual two-form entries, with generic full eta. The independent-entry statement also holds universally with arbitrary polynomial coefficient dependence.

## The coefficient-evaluation rank

For fixed nonzero gamma, top-wedge duality identifies the rank of the eta evaluation in (1) with the rank of

$$
\boxed{
\mu_\gamma:\mathcal P_h\otimes\Lambda^2W\longrightarrow\Lambda^{q+3}W,
\qquad p_i\otimes\delta\longmapsto p_i\gamma\delta.}
\tag{2}
$$

We prove the uniform bound

$$
\boxed{
\operatorname{rank}\mu_\gamma\ge
R_r:=\frac{7r^3-9r^2+14r-6}{3}
\qquad(\gamma\ne0).}
\tag{3}
$$

The four irreducible types of $\Lambda^2W$ under $\operatorname{Sp}(E)\times\operatorname{SL}(H)$ and spectator scaling are

$$
L=\mathbf1\otimes\operatorname{Sym}^2H,
\quad\Lambda^2_0E\otimes\operatorname{Sym}^2H,
\quad\operatorname{Sym}^2E,
\quad zE\otimes H.
\tag{4}
$$

The rank-drop loci of (2) are closed and invariant. A highest-weight degeneration reduces their minimum to a highest line of one of these four distinct types. We may therefore take gamma to be, respectively,

$$
B_+,\qquad (e_1a)(e_2a),\qquad(e_1a)(e_1b),\qquad z(e_1a).
\tag{5}
$$

## The nonzero weight products

For the first two choices in (5), $\alpha_i=p_i\gamma$ has bidegree $(2r-i,i)$. Every $\alpha_i$ with $1\le i\le2r-2$ is nonzero.

For gamma equal to $B_+$, this follows because the invariant body's first relation has polynomial degree $r+1=h+2$, whereas $p_iB_+$ has degree $h+1$.

For gamma equal to $(e_1a)(e_2a)$, the [actual body presentation](spin-body-decomposition.md) has bottom type $\Lambda^2_0E\otimes\operatorname{Sym}^2H$. Its first relation appears precisely at polynomial degree h, and is the single Cartan summand $\operatorname{Sym}^{2h+2}H$ in $\mathcal P_h\otimes\operatorname{Sym}^2H$. The product with $p_0$ is its highest vector and is zero. For every $1\le i\le2h$, the tensor $p_i\otimes a^2$ is not entirely in that Cartan summand: the Cartan weight vector at its weight has a nonzero $p_{i-1}\otimes ab$ term as well. Its image in the actual quotient is therefore nonzero.

For gamma equal to $(e_1a)(e_1b)$, the body type is $\operatorname{Sym}^2E$, whose first relation occurs in polynomial degree r. Thus all $p_i\gamma$ are nonzero in degree h. Reindexing by $j=i+1$ gives bidegrees $(2r-j,j)$ for $1\le j\le2r-1$; in particular the same range $1\le j\le2r-2$ is available.

For gamma equal to $z(e_1a)$, its body part has type $E\otimes H$, again with first relation in polynomial degree r. All products are nonzero and their body bidegrees are $(2r-1-i,i)$ for $0\le i\le2r-2$.

These statements use the actual relation channel, including the single relation that kills the first primitive product. They do not treat the body as free in that exceptional degree.

## A bidegree rank lemma

Let $0\ne\alpha\in\Lambda^A Z_a\otimes\Lambda^B Z_b$. Torus degeneration to a nonzero basis monomial, preserving the two degrees, gives the following multiplication-rank bounds:

$$
\begin{array}{c|c}
\text{Multiplying subspace}&\text{Rank lower bound}\\ \hline
\Lambda^2Z_a&\binom{2r-A}{2}\\
Z_a\otimes Z_b&(2r-A)(2r-B)\\
\Lambda^2Z_b&\binom{2r-B}{2}\\
zZ_a&2r-A\\
zZ_b&2r-B.
\end{array}
\tag{6}
$$

For the last two rows alpha has no spectator. If alpha already has a z factor, only the first three rows are used on its body part. These ranks are those of multiplication by a decomposable limit; specialization cannot increase rank.

Images with different final b-degrees or different spectator degrees are disjoint. We can therefore add one bound for each selected final bidegree without assuming that different products at the same bidegree are independent.

## Uniform bound for the three nonspectator types

For the first three types, use the nonzero products $\alpha_i$ of bidegree $(2r-i,i)$ for $1\le i\le2r-2$. The following choices give disjoint output bidegrees j. The variable delta is the second factor in (2).

$$
\begin{array}{c|c|c|c}
\text{Spectator degree}&j&i\text{ and delta type}&\text{Rank lower bound}\\ \hline
0&2&i=1,\ Z_aZ_b&2r-1\\
0&3\le j\le r&i=j-2,\ \Lambda^2Z_b&\binom{2r-j+2}{2}\\
0&r+1&i=r,\ Z_aZ_b&r^2\\
0&r+2\le j\le2r-2&i=j,\ \Lambda^2Z_a&\binom j2\\
0&2r-1&i=2r-2,\ Z_aZ_b&4r-4\\
0&2r&i=2r-2,\ \Lambda^2Z_b&1\\ \hline
1&1&i=1,\ zZ_a&1\\
1&2\le j\le r+1&i=j-1,\ zZ_b&2r-j+1\\
1&r+2\le j\le2r-2&i=j,\ zZ_a&j\\
1&2r-1&i=2r-2,\ zZ_b&2.
\end{array}
\tag{7}
$$

All selected indices belong to the nonzero range. The nonspectator rows sum to

$$
\binom{2r}{3}+\binom{2r-1}{3}-2\binom{r+2}{3}+r^2+6r-4.
$$

The spectator rows sum to $3r^2-5r+3$. Their total is precisely $R_r$ in (3).

## Uniform bound for the spectator type

For gamma equal to $z(e_1a)$, use the nonzero products with body bidegree $(2r-1-i,i)$, $0\le i\le2r-2$. All outputs now have spectator degree one. Select

$$
\begin{array}{c|c|c}
j&i\text{ and delta type}&\text{Rank lower bound}\\ \hline
1&i=0,\ Z_aZ_b&2r\\
2\le j\le r&i=j-2,\ \Lambda^2Z_b&\binom{2r-j+2}{2}\\
r+1&i=r,\ Z_aZ_b&r(r+1)\\
r+2\le j\le2r-2&i=j,\ \Lambda^2Z_a&\binom{j+1}{2}\\
2r-1&i=2r-2,\ Z_aZ_b&4r-2\\
2r&i=2r-2,\ \Lambda^2Z_b&1.
\end{array}
\tag{8}
$$

The sum is

$$
\binom{2r+1}{3}+\binom{2r}{3}-\binom{r+2}{3}-\binom{r+3}{3}+r^2+7r-1
=R_r+\frac{r(r+1)}2.
$$

It is larger than $R_r$. This completes the proof of (3) for every highest type and therefore for every nonzero gamma.

## Proper incidence and relative identification

For $r\ge5$,

$$
R_r-\binom{4r+1}{2}
=\frac{7r^3-33r^2+8r-6}{3}>0.
\tag{9}
$$

Indeed, with $r=t+5$, its numerator is $7t^3+72t^2+203t+84$. Thus the coefficient-evaluation rank in (2) exceeds the full projective source dimension in (1). Proper incidence over $\mathbb P(\Lambda^2W)$ proves that a generic full eta has no nonzero gamma in the kernel of (1).

For a relative identification $g\in\operatorname{GL}_3$, the Pfaffian vector $p_g$ is polynomial in g and the actual body forms. Injectivity of $\gamma\mapsto p_g\gamma\eta$ is open in the product of the g and eta spaces. The matched witness just proved makes this open nonempty. Consequently there is a nonempty relative-g open on which a generic eta has the same property. This is sufficient to intersect any subsequently proved generic anisotropic body-rank open. The theorem does not assert this eta injection for every relative identification.

The matched matrix is also an actual point in the full independent two-form coefficient space. Let $S_\eta$ and $P_\beta$ be the polynomial rings in all eta coefficients and all independent actual two-form entries. The same nonzero maximal minor proves the universal injection

$$
\boxed{
\gamma\longmapsto\eta\,p(\boldsymbol\beta)\,\gamma:
S_\eta\otimes P_\beta\otimes\Lambda^2W
\hookrightarrow
S_\eta\otimes P_\beta\otimes U\otimes\Lambda^{2q+1}W,
\qquad q\ge9.}
\tag{10}
$$

Indeed, the map has zero kernel over the full coefficient fraction field, and its source is free over the polynomial domain. Thus (10) retains arbitrary polynomial dependence on every eta and two-form coefficient. This universal statement is about the canonical Pfaffian image itself; it does not classify the remaining specialized compound kernel.

## Consequence for the actual second-compound product

Intersect the preceding open with the actual [first-compound open](pfaffian-matrix-lower-range.md). Let a be an alternating matrix of eta cycles in degree $q-1$ representing a second-compound kernel. Retain its actual cubic repair $\Omega a\Omega=\eta\gamma$. Put $T=a\Omega$; its columns are eta cycles in degree $q+1$ whose classes belong to the next cohomological first-matrix kernel. This statement applies both to generic relative identifications and to generic independent entries.

Suppose those columns lie in the canonical image, even allowing the actual incoming eta boundary:

$$
T=p_gv^{\mathsf T}+\eta w,
\qquad v_j\in\Lambda^2W,\quad w_j\in U\otimes W.
\tag{11}
$$

Since $\eta T=0$, equation (1) gives $v_j=0$ for every j. Hence T is eta-exact. The first-compound injection in degree $q-1$, applied to the rows of a, now gives $a=0$ in cohomology. Its source degree is below q, so there is no incoming boundary hiding a nonzero representative.

Thus the entire canonical-image part is removed for every odd $q\ge9$, without bounding its parameter dimension by $q\binom{2q+3}{2}$ and without setting the cubic repair to zero in this argument. In the body three-space, the separate [strong cubic primitive theorem](pfaffian-second-primitive.md) does make that repair zero, allowing the remaining class to be compared with the complete next raw first-matrix kernel. A full second-compound theorem still requires controlling its noncanonical part and actual eta cycles. Neither that intersection nor the complete Pfaffian residual is discarded here.
