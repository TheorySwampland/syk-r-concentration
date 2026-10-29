# The rank-one coefficient stratum of the actual compound

Date: 2026-10-28. Status: the actual-net theorem below is proved for every odd $q\ge9$. Independent review pending. At $q=7$ the remaining projective auxiliary stratum has dimension at most one; its body kernel is not decided here. No conclusion for coefficient rank at least two is asserted.

The unit [entry](../ENTRY.md) was reread in full. The proof retains one actual ternary alternating net throughout. Its decisive generic-fiber and compression-incidence arguments were developed with the geometry branch. The body input is the separate [rank-at-most-two theorem](spin-body-rank-two-exclusion.md); it is not re-proved here.

## Statement

Let $q=2h+1$, $h\ge3$, and $\dim U=q$. Let $E$ be symplectic of dimension $q+1$, put $Z=E\otimes\mathbb C^2$, and use the fixed quaternionic body three-space of two-forms on $Z$. For an actual general ternary alternating net $\Omega$, put

$$
X_\Omega=
\ker\!\left[
\Lambda^2\Omega:
\Lambda^2U\otimes\Lambda^{2h}Z
\longrightarrow
\Lambda^2U^*\otimes\Lambda^{2h+4}Z
\right].
\tag{1}
$$

Then

$$
\boxed{
q\ge9\text{ odd}
\quad\Longrightarrow\quad
X_\Omega\text{ contains no nonzero tensor }A\otimes\alpha.}
\tag{2}
$$

The quantifier includes auxiliary bivectors $A$ depending on the net. Equivalently every nonzero element of the actual raw kernel has exterior coefficient rank at least two.

For $q=7$, every possible tensor in (1) has decomposable auxiliary factor $A\in\Lambda^2L$, and there is a three-plane $H\subset U^*$ such that

$$
\dim L=2,\qquad
H\subset L^\perp,\qquad
\Omega_iL\subset H\quad(i=1,2,3).
\tag{3}
$$

Over a generic net the locus of such possible projective auxiliary factors has dimension at most one. This does not bound the full tensor locus by one: its body annihilator fibers remain present.

## Actual net and body input

Write $S=\mathbb C[x_1,x_2,x_3]$ and

$$
\Omega(x)=x_1\Omega_1+x_2\Omega_2+x_3\Omega_3.
$$

We restrict to the common established open where the Pfaffian column $P=(P_1,\ldots,P_q)$ has height-three ideal $I=(P)$ and

$$
I^2=\mathfrak m^{2h}.
\tag{4}
$$

These are the actual ideal-square conditions used in the [conductor theorem](conormal-truncation-conductor.md) and [canonical-source theorem](spin-net-canonical-source.md). In particular $\Omega(x)$ has rank $q-1$ at every projective coefficient point. Since $\deg P_i=h$ and
$\binom{q+1}{2}=\dim S_{2h}$, equation (4) gives

$$
\operatorname{Sym}^2\operatorname{span}\{P_1,\ldots,P_q\}
\xrightarrow{\ \sim\ }S_{2h}.
\tag{5}
$$

For $A\ne0$ define the actual quadratic bivector

$$
M_A(x)=\Lambda^2\Omega(x)(A)\in\Lambda^2U^*\otimes S_2
$$

and let $W_A\subset S_2$ be the span of its scalar coordinates. Up to the harmless fixed matrix sign, $M_A=\Omega A\Omega^{\mathsf T}$. Thus

$$
A\otimes\alpha\in X_\Omega
\quad\Longleftrightarrow\quad
W_A\alpha=0
\tag{6}
$$

under the fixed body action $S_1\to\Lambda^2Z$.

The body theorem says that a nonzero $\alpha\in\Lambda^{2h}Z$ with quadratic body image of dimension at most two lies in the bare type $V_{\operatorname{Sp}(E)}(2^h)$, where that image has dimension one. The actual bare compound is injective on a nonempty net open for every $h\ge3$. Consequently, on the intersection with that open,

$$
A\otimes\alpha\in X_\Omega,\quad A,\alpha\ne0
\quad\Longrightarrow\quad
\dim W_A\le3.
\tag{7}
$$

This uses injectivity of the complete bare block, so it already allows $A$ to vary with $\Omega$.

## Pfaffian line section

The morphism

$$
\mathsf P:\mathbb P^2\longrightarrow\mathbb P(U),\qquad x\longmapsto[P(x)]
$$

is a closed embedding, spans $\mathbb P(U)$, and satisfies
$\mathsf P^*\mathcal O(1)=\mathcal O(h)$. Indeed its composition with the second Veronese is, by (5), the complete $2h$-Veronese embedding up to a linear coordinate change.

Constant corank one gives the pointwise identity

$$
M_A(x)=0
\quad\Longleftrightarrow\quad
A\in P(x)\wedge U.
\tag{8}
$$

For a decomposable $A=u\wedge v$ with $L=\operatorname{span}\{u,v\}$, the base scheme of $W_A$ is exactly

$$
\boxed{\Gamma_A=\mathsf P^{-1}(\mathbb P(L))}
\tag{9}
$$

scheme-theoretically. To see the scheme assertion, locally identify $\Omega$ with its constant-rank map from $U/\mathbb CP$ onto its image. Its compound preserves the vanishing ideal of the image of $u\wedge v$ in $\Lambda^2(U/\mathbb CP)$. At a point of (9), choose $u,v$ as the first two basis vectors and normalize the $u$-coordinate of $P$ to one. In the quotient, the coordinates of $\bar u\wedge\bar v$ are precisely the coordinates of $P$ outside $L$, up to units and a free change of target basis. They are the defining ideal of $\mathsf P^{-1}(\mathbb P(L))$. Away from that incidence the wedge has a unit coordinate. Thus nonreduced line sections are retained.

The scheme $\Gamma_A$ is finite. Otherwise an integral plane curve $C$ would map by the closed embedding $\mathsf P$ onto the projective line $\mathbb P(L)$. The restricted hyperplane bundle would have both degree one and degree $h\deg C$, impossible for $h\ge2$.

If $A$ is not decomposable, (8) instead says that $W_A$ is base-point-free.

## Every auxiliary span has dimension at least three

For every nonzero $A$,

$$
\boxed{\dim W_A\ge3.}
\tag{10}
$$

For nondecomposable $A$, two or fewer plane quadrics cannot be base-point-free, so (10) follows immediately.

For decomposable $A$, one or fewer independent quadrics would have a curve of common zeros, contradicting the finiteness just proved. Suppose there are exactly two. They have no common factor, so their projective base scheme $\Gamma_A$ is a complete intersection of two quadrics, of length four. Its Hilbert function is four in every degree at least two.

By (9), $\mathsf P|_{\Gamma_A}$ factors through the fixed line $\mathbb P(L)$. Therefore the restrictions of the products $P_iP_j$ span a space of dimension at most
$\dim\operatorname{Sym}^2L^*=3$. But (5) identifies their span with all of $S_{2h}$, whose restriction to the complete intersection has dimension four. This contradiction proves (10), including nonreduced complete intersections.

## A base-point-free span of three is impossible

Suppose $W_A=\operatorname{span}\{f_1,f_2,f_3\}$ is base-point-free. Write

$$
M_A(x)=f_1(x)C_1+f_2(x)C_2+f_3(x)C_3.
$$

The morphism

$$
f:\mathbb P^2\longrightarrow\mathbb P^2,\qquad
x\longmapsto[f_1(x):f_2(x):f_3(x)]
$$

is finite of degree four: its hyperplane pullback is $\mathcal O(2)$, so no curve is contracted and the intersection degree is four.

Let $V_A=\operatorname{supp}A\subset U$, of even dimension $2r>0$. Since $\mathsf P$ spans $U$, a general $P(x)$ is outside the proper subspace $V_A$. At every such point,

$$
\operatorname{rank}M_A(x)=2r,\qquad
\operatorname{im}M_A(x)=\Omega(x)V_A.
\tag{11}
$$

Choose a general fiber of $f$. In characteristic zero it consists of four distinct points, all avoiding the exceptional set $P(x)\in V_A$. These four points span the coefficient plane. Indeed they form a reduced complete intersection of two quadrics; three collinear points would force both quadrics to contain their line, contradicting finiteness.

The matrices $M_A(x)$ are proportional at these four points, so their images are one common $2r$-plane $H_y$. Because the coefficient points span, equation (11) implies

$$
H_A:=\sum_{i=1}^3\Omega_iV_A
=\sum_{x\in f^{-1}(y)}\Omega(x)V_A
=H_y.
\tag{12}
$$

Thus $H_A$ is a fixed $2r$-plane, and $\Omega(x)V_A=H_A$ for general $x$. Alternation and $\Omega(x)P(x)=0$ imply that $P(x)$ annihilates $H_A$. This places the complete Pfaffian image in the proper linear space $\mathbb P(H_A^\perp)$, contradicting its span.

Therefore a base-point-free $W_A$ never has dimension three on the open (4). In particular,

$$
\boxed{A\text{ nondecomposable}\quad\Longrightarrow\quad \dim W_A\ge4.}
\tag{13}
$$

Together with (7), this excludes every nondecomposable auxiliary factor of a rank-one raw source. The proof applies to all auxiliary ranks; it does not assume that $A$ has maximal rank.

## A remaining source has a common-isotropic auxiliary plane

Let $A=u\wedge v$ be the remaining decomposable factor, and put

$$
\ell_A(x)=\Omega(x)(u,v).
$$

If $\ell_A\ne0$, choose $u,v$ as the first two coordinate vectors. The two columns have the form

$$
\Omega(x)u=(0,-\ell_A,a(x)),\qquad
\Omega(x)v=(\ell_A,0,b(x)).
$$

Their entries span $S_1$. Otherwise they would vanish simultaneously at a projective coefficient point, giving a two-dimensional kernel of $\Omega$ there. The coordinates of their wedge include
$\ell_A^2,\ell_Aa_i,\ell_Ab_i$. Hence

$$
\ell_AS_1\subset W_A.
\tag{14}
$$

Equations (7) and (10) would force $W_A=\ell_AS_1$, with a whole coefficient line of base points, contradicting (9). Consequently $\ell_A=0$ identically.

Write $F(x)=\Omega(x)u$ and $G(x)=\Omega(x)v$. They take values in $L^\perp$. Their wedge has a three-dimensional coefficient output space

$$
\mathcal C_A
=\operatorname{span}\{\text{coefficient bivectors of }F(x)\wedge G(x)\}
\subset\Lambda^2(L^\perp).
\tag{15}
$$

Its dimension is three because the two flattenings of the coefficient tensor have the same rank $\dim W_A=3$.

## The output three-space

There are two possibilities for the projective plane $\mathbb P(\mathcal C_A)$.

First suppose some member is not decomposable. A Plücker quadratic restricts nontrivially to this plane and vanishes on the irreducible image of the map defined by the three coordinates of $M_A(x)$. That image spans the plane, since the coordinates are linearly independent. It must therefore be an irreducible conic: a reducible conic would force the irreducible image into one line.

Choose conic coordinates so that the coordinate quadrics satisfy $f_1f_3=f_2^2$. They have no common nonconstant factor because their base scheme is finite. Unique factorization then gives, after nonzero scalar normalizations,

$$
(f_1,f_2,f_3)=(\ell_1^2,\ell_1\ell_2,\ell_2^2)
$$

for independent linear forms $\ell_1,\ell_2$. Thus $W_A=\operatorname{Sym}^2\operatorname{span}\{\ell_1,\ell_2\}$.

The corresponding body plane contains a nonsingular two-form $B$, since the singular body conic contains no projective line. Its square belongs to $W_A$. Hard Lefschetz gives an isomorphism

$$
B^2:\Lambda^{2h}Z\xrightarrow{\ \sim\ }\Lambda^{2h+4}Z.
$$

Equation (6) would force $\alpha=0$. Hence this conic possibility contributes no rank-one raw source.

It remains that every member of $\mathcal C_A$ is decomposable. The elementary classification of linear spaces of bivectors gives two possibilities: a fixed common vector, or $\mathcal C_A=\Lambda^2H$ for a three-plane $H$. For completeness, take two independent members with supports meeting in a line. If every other support contains that line, the common-vector case holds. Otherwise intersecting it with those two supports forces every support into their three-dimensional sum. This gives the second case.

In the common-vector case write $\mathcal C_A\subset z\wedge U^*$. Modulo $z$, the two linear maps $\bar F,\bar G$ are pointwise proportional. A linear space of matrices with two columns and rank at most one has either a common column relation or a common image line. This follows by adding two rank-one matrices: independent image vectors require their row covectors to be proportional, while independent row covectors require their image vectors to be proportional.

A common column relation gives a fixed nonzero $u_0\in L$ with
$\Omega(x)u_0=c(x)z$. Along the coefficient line $c=0$, the Pfaffian kernel is the constant line $\mathbb Cu_0$, contradicting the embedding $\mathsf P$. If $c$ is identically zero, the same contradiction holds on the whole coefficient plane. A common image line modulo $z$ puts $F$ and $G$ in one fixed two-plane, so their wedges span at most one dimension, again a contradiction.

Thus only the three-plane alternative remains:

$$
\boxed{
\mathcal C_A=\Lambda^2H,\qquad
\dim H=3,\qquad H\subset L^\perp,\qquad
\Omega_iL\subset H\quad(i=1,2,3).}
\tag{16}
$$

The last containment follows first at every point where $F\wedge G\ne0$, where its support lies in $H$, and then everywhere by linearity. The plane $H$ is uniquely recovered as the support of $\mathcal C_A$.

## Actual compression incidence

The flag parameter space in (16) has dimension

$$
\dim\{(L,H):L\in\operatorname{Gr}(2,U),\
H\in\operatorname{Gr}(3,L^\perp)\}
=2(q-2)+3(q-5)=5q-19.
\tag{17}
$$

For a fixed flag, one alternating form $\Omega_i$ satisfies $\Omega_iL\subset H$ precisely when it vanishes on $L\wedge H^\perp$. Since $L\subset H^\perp$ and $\dim H^\perp=q-3$,

$$
\dim(L\wedge H^\perp)
=\binom22+2(q-5)=2q-9.
\tag{18}
$$

These are independent linear conditions on that alternating form. The three forms of the net therefore impose $6q-27$ conditions. The incidence over the flag variety is a vector bundle, and its image in the actual net space is closed because the flag variety is projective. Its codimension is at least

$$
(6q-27)-(5q-19)=q-8.
\tag{19}
$$

For every odd $q\ge9$ this is positive. Its complement is a nonempty net open. Intersect it with the nonempty actual opens (4) and (7); the net parameter space is irreducible. Every possible rank-one raw source has already been reduced to (16), so this intersection proves (2).

At $q=7$, the incidence has total dimension equal to the net dimension plus one. If it does not dominate the net space, its generic fiber is empty. If it does, its generic fiber has dimension one. Because $H$ is uniquely determined by the three-dimensional output space in (16), the resulting possible projective auxiliary factors $[A]=[\Lambda^2L]$ have dimension at most one. No generic exclusion of their body annihilator is claimed.

## The nonzero-pairing secant stratum

The stronger low-span classification in the branch $\ell_A\ne0$ is useful separately. Suppose $\dim W_A\le4$. Equation (14) gives three independent quadrics. Modulo $\ell_A$, the wedge of the reduced linear columns is a binary quadratic with coefficient span at most one.

That span cannot be zero: otherwise the whole coefficient line $\ell_A=0$ would be contained in (9). Hence it is one-dimensional and $\dim W_A=4$. Where that binary wedge is nonzero, its two column vectors span one fixed two-plane; therefore both reduced columns lie in that two-plane everywhere. Their wedge is a nonzero $2\times2$ linear-pencil determinant $g$. Its zeros form a length-two scheme $\Gamma$ on $\ell_A=0$. The columns cannot both vanish at a point, by constant corank one, so this determinant description also retains a double root.

Consequently

$$
\boxed{
W_A=\ell_AS_1+\mathbb C\widetilde g=I_{\Gamma,2},
\qquad \operatorname{length}\Gamma=2.}
\tag{20}
$$

The scheme is the line section (9). Since $\mathsf P$ embeds it, its image spans the auxiliary line $\mathbb P(L)$. Thus this projective auxiliary stratum is parametrized by length-two schemes of the coefficient plane and has dimension at most four. Its nonreduced part is the tangent case. The saved [two-point body annihilator theorem](spin-body-two-point-annihilator.md) excludes every rank-one raw source in this stratum. Equation (20) is not needed for the shorter main proof using (7).

## Remaining eta-incidence problem

For a general source $a$, write $S_a\subset\Lambda^{q-1}Z$ for its exterior coefficient span. With $W=Z\oplus\mathbb Cz$, the actual full-eta evaluation rank is

$$
\operatorname{rank}(\eta\longmapsto\eta a)
=\dim(S_a\wedge\Lambda^4W).
$$

The theorem removes the entire stratum $\dim S_a=1$ for odd $q\ge9$. It does not replace the remaining actual compound constraints by arbitrary exterior subspaces, and it gives no dimension bound for the strata $\dim S_a\ge2$. Those are the remaining input to the [coefficient-span incidence criterion](eta-coefficient-span-incidence.md).

No finite physical instance, numerical rank certificate, independent audit, RESULT edit, or commit was used.
