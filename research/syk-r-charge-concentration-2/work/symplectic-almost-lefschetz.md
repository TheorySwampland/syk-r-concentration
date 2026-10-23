# Symplectic almost Lefschetz injection

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theoretical deduction, not independently reviewed. A generic coefficient satisfies the stated boundary-alignment implication for every symplectic form and every degree in the stated range. This does not prove the middle Lefschetz isomorphism or RC.

The unit [entry](../ENTRY.md) was read in full. No finite exterior-complex instance, enumeration, or numerical rank certificate was used. The argument extends the primitive quotient method of [the single-row theorem](symplectic-row-injectivity.md). The stronger primitive-block rank estimate was developed jointly with the uniform-construction branch.

## Statement

Let

\[
q=2s+3\ge5,\qquad
m=3q-1=6s+8,\qquad N=m/2=3s+4,
\]

and let \(W\) be an \(m\)-dimensional complex vector space. For a symplectic two-form \(\omega\), write \(L\) for multiplication by \(\omega\).

**Theorem.** There is a nonempty Zariski open subset \(\mathcal U\subset\Lambda^qW\) such that, for every \(\beta\in\mathcal U\), every symplectic \(\omega\), and every integer \(0\le t\le s-1\),

\[
\boxed{\quad
L^{s-t}a\in\beta\Lambda^{2s-t}W,
\quad a\in\Lambda^{q+t}W
\quad\Longrightarrow\quad
a\in\beta\Lambda^tW.
\quad}
\tag{1}
\]

In particular, all the actual cohomology multipliers

\[
\boxed{\quad
L^{N-1-p}:H_\beta^p\longrightarrow H_\beta^{m-2-p}
\quad\text{are injective for }q\le p\le N-2.
\quad}
\tag{2}
\]

The open set can be intersected with the accepted lower-gap open. The ambient implication (1) itself does not require a lower-gap assumption, and its source form \(a\) need not be a cycle.

For \(t=1\), available whenever \(q\ge7\), this gives

\[
\omega^{(q-5)/2}:H_\beta^{q+1}\longrightarrow H_\beta^{2q-4}
\quad\text{injective for every symplectic }\omega.
\tag{3}
\]

Thus the common kernel identified in [the fixed-factor column analysis](moving-symplectic-column-separation.md#fixed-symplectic-factor) vanishes generically. Equation (3) is one symplectic power short of the column map \(\omega^{(q-3)/2}:H_\beta^{q+1}\to H_\beta^{2q-2}\).

## Primitive quotient

Fix \(t\) and \(\omega\), and put

\[
k=s-t,\qquad p=q+t.
\]

Then \(k=N-1-p\ge1\). Let \(P^r\) denote the primitive symplectic representation in degree \(r\le N\), so

\[
\dim P^r=\binom mr-\binom m{r-2}.
\tag{4}
\]

The two relevant pieces of the actual quotient algebra \(\Lambda W/(L^k)\) are

\[
\begin{aligned}
\mathcal B_t
&=\Lambda^{2s-t}W/L^k\Lambda^tW
\cong\bigoplus_{j=1}^{k}L^{k-j}P^{t+2j},\\
\mathcal T_t
&=\Lambda^{p+2k}W/L^k\Lambda^pW
\cong L^{k-1}P^{p+2}.
\end{aligned}
\tag{5}
\]

The second quotient has only one primitive summand because \(p+k=N-1\). Its missing string is precisely the string of primitive degree \(p+2\), whose last power is \(L^{k-1}\).

Restricting the coefficient slot to \(\mathcal A=P^q\), actual exterior multiplication followed by quotient projection gives the equivariant bilinear map

\[
\mathcal A\otimes\mathcal B_t\longrightarrow\mathcal T_t,
\qquad (\beta,b)\longmapsto[\beta b].
\tag{6}
\]

Its slot dimensions are

\[
\begin{aligned}
a&=\binom mq-\binom m{q-2},\\
b_t&=\binom m{2s-t}-\binom mt,\\
c_t&=\binom m{q+t+2}-\binom m{q+t}.
\end{aligned}
\tag{7}
\]

All quotient spaces in (5) retain their actual relation to the fixed symplectic multiplier.

## Primitive block rank

Write \(\omega=\sum_{i=1}^N e_if_i\). For the \(j\)-th summand of \(\mathcal B_t\), choose the highest-weight form

\[
b_j=L^{k-j}e_1\cdots e_{t+2j}.
\tag{8}
\]

Let \(I=\{1,\ldots,t+2j\}\), choose \(J\subset I\) of size \(j-1\), and let \(Z\) be the symplectic span of the pairs with index outside \(I\). Its symplectic rank is

\[
\ell=N-t-2j.
\]

The coefficient subspace

\[
f_JP_Z^{q-j+1}\subseteq P_W^q
\tag{9}
\]

is an irreducible representation of \(\operatorname{Sp}(Z)\). The map defined by multiplication by \(b_j\), followed by the quotient in (5), is \(\operatorname{Sp}(Z)\)-equivariant on (9).

This restriction is nonzero. To see this, choose a subset \(T\) of the complement of \(I\), of size \(q-j+1\), and put

\[
\beta=f_Je_T,\qquad
\gamma=e_{I\setminus J}e_T.
\]

The form \(\gamma\) is primitive of degree \(p+2=q+t+2\), and, up to a nonzero scalar and sign,

\[
b_j\beta=L^{k-1}\gamma\ne0.
\tag{10}
\]

Indeed, the \(j-1\) pairs indexed by \(J\) are already present; the remaining \(k-j\) pair factors must fill the rest of the symplectic complement of \(\gamma\). Equation (10) belongs to the nonzero quotient summand in (5). Irreducibility now makes the restriction (9) injective.

Put

\[
d=k-j\ge0,\qquad \ell_0=s+t+4.
\]

Then \(\ell=\ell_0+2d\) and \(q-j+1=\ell_0+d\). Inside \(Z\), choose a symplectic subspace \(X\) of rank \(\ell_0\) and \(d\) independent isotropic vectors in its symplectic complement. Wedge multiplication by their volume gives an injection

\[
P_X^{\ell_0}\hookrightarrow P_Z^{\ell_0+d}.
\tag{11}
\]

Primitivity follows because symplectic contraction vanishes separately on the primitive factor and the isotropic volume. The disjoint supports make the wedge map injective. Consequently

\[
\operatorname{rank}(\mathcal A\xrightarrow{\,b_j\,}\mathcal T_t)
\ge\dim P_X^{\ell_0}
=\binom{2\ell_0}{\ell_0}-\binom{2\ell_0}{\ell_0-2}
=\operatorname{Cat}_{\ell_0+1},
\tag{12}
\]

where \(\operatorname{Cat}_r=\frac1{r+1}\binom{2r}{r}\).

Every nonzero \(b\in\mathcal B_t\) has a projective symplectic orbit degeneration to one of the highest-weight lines (8). Explicitly, take the largest \(j\) with nonzero component, move that component so its highest-weight coefficient is nonzero, and use a strictly dominant symplectic one-parameter subgroup with positive weights on every \(e_i\). The highest weight of this summand exceeds every weight of a smaller-index summand. Rank is constant along the orbit and can only decrease in its limit. Therefore

\[
\boxed{\quad
\operatorname{rank}(\mathcal A\xrightarrow{\,b\,}\mathcal T_t)
\ge R_t:=\operatorname{Cat}_{s+t+5}
\qquad(b\ne0).
\quad}
\tag{13}
\]

In particular, every irreducible summand of \(\mathcal B_t\) couples nontrivially in (6).

## Balanced rank stratum

Choose invariant Hermitian inner products for a compact symplectic subgroup. The coefficient and target representations \(\mathcal A\) and \(\mathcal T_t\) are irreducible. The summands of \(\mathcal B_t\) are irreducible and pairwise inequivalent. Equivariance makes the tensor Gram operators scalar on \(\mathcal A\), on \(\mathcal T_t\), and separately on every summand of \(\mathcal B_t\). Equation (13) makes the last scalars positive. Rescaling the inner product on each summand of \(\mathcal B_t\) makes these scalars equal, while preserving the scalar Gram property in the other two slots.

For a smooth affine rank-\(r\) stratum \(Y\subset\mathcal B_t\), the scalar-Gram projection argument gives

\[
\dim Y\le\theta_t r,
\qquad
\theta_t=b_t\left(\frac1a+\frac1{c_t}\right).
\tag{14}
\]

For completeness, differentiating a local kernel section makes the tensor vanish on the product of the tangent space to \(Y\), the right kernel, and the left kernel. These spaces have dimensions \(\dim Y,a-r,c_t-r\). The three commuting slot projections have sum at most \(2I\) on the tensor, since its component in their common range is zero. Scalar Gram operators then give

\[
\frac{\dim Y}{b_t}+\frac{a-r}{a}+\frac{c_t-r}{c_t}\le2,
\]

which is (14). A projective rank stratum thus has dimension at most \(\theta_t r-1\).

## Uniform slope

In fact,

\[
\boxed{\qquad \theta_t<\frac14\qquad(0\le t\le s-1).\qquad}
\tag{15}
\]

First, \(b_t<\binom m{2s}\), and direct adjacent-binomial ratios give

\[
\frac{\binom m{2s}}a
=\frac{(q-1)(q-2)}{6(q+1)^2}<\frac16.
\tag{16}
\]

For the other ratio put \(Q_t=c_t/\binom m{2s-t}\). For \(0\le t\le s-2\),

\[
\frac{Q_{t+1}}{Q_t}
=\frac{4s-t+5}{2s+t+6}
\frac{s-t-1}{s-t}
\frac{4s+t+9}{2s-t}>1.
\tag{17}
\]

The three factors are respectively greater than one, at least one half, and greater than two. At the endpoint,

\[
\frac{\binom m{2s}}{c_0}
=\frac{(q-1)(q-2)(q+2)}{12q(q-3)(2q+1)}<\frac1{12}.
\tag{18}
\]

The strict inequality is equivalent to

\[
q(q-3)(2q+1)-(q-1)(q-2)(q+2)
=(q-4)(q^2+1)>0.
\]

Equations (17) and (18) give \(b_t/c_t<1/12\); together with (16) this proves (15).

## Bad coefficient codimension

For a nonzero class \([b]\) in a projective rank-\(r\) stratum, the condition

\[
[\beta b]=0\quad\text{in }\mathcal T_t
\]

imposes at least \(r\) independent linear conditions on the full coefficient space \(\Lambda^qW\). Its restriction to the primitive coefficient subspace already has rank \(r\). Thus the incidence of bad pairs has dimension at most

\[
\dim\Lambda^qW-r+\theta_t r-1.
\]

Projection over the projective \(b\)-space is closed. By (13) and (15), its image has codimension at least

\[
\boxed{\quad
(1-\theta_t)\operatorname{Cat}_{s+t+5}+1
>\frac34\operatorname{Cat}_{s+t+5}+1.
\quad}
\tag{19}
\]

Outside this proper locus, multiplication by \(\beta\) is injective from \(\mathcal B_t\) to \(\mathcal T_t\).

Suppose \(L^ka=\beta b\). The quotient injectivity forces \(b=L^kc\) for some \(c\in\Lambda^tW\). Hence

\[
L^k(a-\beta c)=0.
\]

Since \(p+k=N-1\), ambient Hard Lefschetz makes \(L^k\) injective on \(\Lambda^pW\). Therefore \(a=\beta c\), proving (1) for fixed \(\omega\) and \(t\).

## Every symplectic form

Scaling \(\omega\) does not change the implication, so its parameter space has dimension

\[
d_\omega=\binom m2-1.
\]

All symplectic forms are equivalent by a linear change of basis. The fixed-form codimension (19) is therefore uniform over this parameter space.

The scalar inequality

\[
\frac34\operatorname{Cat}_{s+t+5}>\binom{6s+8}{2}
\qquad(s\ge1,\ 0\le t\le s-1)
\tag{20}
\]

follows uniformly as follows. It suffices to take \(t=0\). The successive Catalan ratio is

\[
\frac{\operatorname{Cat}_{s+6}}{\operatorname{Cat}_{s+5}}
=\frac{2(2s+11)}{s+7}>3,
\]

whereas

\[
\frac{\binom{6s+14}{2}}{\binom{6s+8}{2}}
=\frac{(6s+14)(6s+13)}{(6s+8)(6s+7)}<3.
\]

The latter inequality follows from \(72s^2+108s-14>0\). Thus the ratio in (20) increases with \(s\); its endpoint ratio is \(99/91>1\).

Consequently (19) exceeds \(d_\omega\). The incidence of coefficients bad for some symplectic form has closure of dimension strictly less than \(\dim\Lambda^qW\). Its complement is a nonempty Zariski open satisfying (1) for every symplectic form. Intersect these finitely many opens over \(t\), and, if desired, with the lower-gap open. This proves the theorem.

## Middle limitation

The exponent in (2) is \(N-1-p\). The middle Lefschetz map would use \(N-p\) and would have target \(H_\beta^{m-p}\). At that exponent the ambient exterior map is already an isomorphism, so the target quotient used in (5) is zero. The present linear incidence argument supplies no constraint there.

In particular, for the cubic-extension column \(p=q+1\), the theorem removes the kernel of \(\omega^{s-1}\) but does not exclude a class that is nonzero after \(s-1\) powers and becomes a boundary after the next power. The quadratic operator \(\beta(\omega^s)^{-1}\beta\) still governs that remaining step. No generic minimal-corank assertion for this operator is proved here.
