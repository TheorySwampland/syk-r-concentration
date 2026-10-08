# Symplectic contraction and the odd strong-seed problem

Date: 2026-10-06. Analytic source for review. The full contraction and primitive calculation was independently derived in the [primitive probe](odd-symplectic-primitive-probe.md). This report extends the upstream minimal-dimension calculation to every parameter in the proposed ansatz, records its quantitative cubic-power obstruction, and distinguishes it from constructions already present in the input. No large rank search or old certificate replay was used. The frozen nine-form Casimir seed was not used or changed.

## Conclusion and provenance

The leading contraction block is indeed invertible. For \(p=2k\), its symplectically identified eigenvalue on \(L^jP^{p-2j}\) is
\[
\boxed{(-1)^{k-j}p!\binom{m-p+j}{j}.}
\]
This gives the actual inverse and exact Schur form for arbitrary \(q>p\). It is a contraction calculation; treating \(\omega^p\) itself as the relevant top-wedge Lefschetz map would not justify the assertion.

The proposed cubic-power family fails uniformly for every even \(p\ge4\):
\[
\eta=\omega^{p-2}\alpha_3
\quad\Longrightarrow\quad
\operatorname{nullity}T_F\ge\binom{N-3}{p-3}>0.
\]
More generally, a successful \(\eta\) must contain a primitive component of order at least \(p+1\). Pure holomorphic plus antiholomorphic high-degree forms have a separate mixed-input kernel, even when they satisfy this necessary primitive condition.

The upstream search found three direct precedents, all read before treating any positive family as new.

* [The earlier Schur source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and [its review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) give the spectrum and cubic-power obstruction at \(m=3k\), equivalently \(q=p+1\). The present calculation extends that same mechanism to all \(m\ge3k\).
* [The inverse four-form construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md) and [its review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-independent-review.md) already construct the \(p=2\) slice for every \(m\ge3\), including explicit primitive cubics, symplectic block gluing, and the pure-coordinate hypergraph family. Thus the remaining cubic-power exception is already covered, constructively.
* [The stationary-incidence source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-even-source-stationary-incidence-positive-range.md) already proves generic success in every fixed symplectic slice when \(2\binom{q+p}{p}\ge\binom{q+2p}{p}\). The [quartic-source refinement](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/uniform-symplectic-leading-quartic-tail-and-septic19-pairing.md), with its [complete audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-pointwise-tail-and-symplectic-quartic-slice-fresh-review.md), already covers the fixed slice at \(p=4\) for every odd \(q\ge9\).

Accordingly, this investigation supplies a general analytic audit and restrictions on a future construction. It does not add a positive interior seed, an RC range, or a universal obstruction to unrestricted mixed \(\eta\).

## Setup and the actual contraction matrix

Let
\[
p=2k\ge2,\qquad N=2m+1,
\qquad q=N-2p>p.
\]
The last condition is equivalent to \(m\ge3k\). Write \(V=W\oplus\mathbb CZ\), with \(z(Z)=1\), and fix a symplectic covector form \(\omega\in\Lambda^2W^*\). Consider
\[
F=\omega^p+z\eta\in\Lambda^{2p}V^*,
\qquad \eta\in\Lambda^{2p-1}W^*.
\]
Use \(\iota_{u\wedge v}=\iota_v\iota_u\). The middle contraction
\[
T_F:\Lambda^pV\longrightarrow\Lambda^pV^*,\qquad
u\longmapsto\iota_uF
\]
is symmetric because \(p\) is even. On \(\Lambda^pW\oplus Z\Lambda^{p-1}W\),
\[
T_F=\begin{pmatrix}A&B_\eta\\ B_\eta^t&0\end{pmatrix},
\qquad A(u)=\iota_u\omega^p,
\quad B_\eta(v)=\iota_v\eta.
\]
Contracting \(Z\) first in \(z\eta\) gives \(\eta\); moving \(p\) old contractions past \(z\) gives the matching positive sign in the transpose block. Two inputs containing \(Z\) give zero.

Fix Darboux covectors \(a_i,b_i\) and dual vectors \(e_i,f_i\), with
\[
\omega=\sum_i a_ib_i,\quad \Pi=\sum_i e_if_i,
\quad \iota_{\sharp\alpha}\omega=\alpha.
\]
Then \(\sharp a_i=-f_i\), \(\sharp b_i=e_i\), and \(\sharp\omega=\Pi\). Put \(L=\omega\wedge-\), \(\Lambda=\iota_\Pi\), and
\[
\mathcal F(\alpha)=\iota_{\sharp\alpha}\frac{\omega^m}{m!}.
\]

## Primitive inverse

For a primitive \(\rho_\ell\), direct Darboux contraction gives
\[
\mathcal F(L^a\rho_\ell)
=(-1)^{\ell(\ell-1)/2}
\frac{a!}{(m-\ell-a)!}
L^{m-\ell-a}\rho_\ell.
\]
The convention can be checked first on \(a_1\cdots a_\ell\), then on its Lefschetz string. Symplectic equivariance extends it to the primitive summand. With the domain of \(A\) identified by \(\sharp\), one obtains
\[
A_J(\alpha):=\iota_{\sharp\alpha}\omega^p
=\frac{p!}{(m-p)!}\,\mathcal F L^{m-p}(\alpha).
\]
For \(\alpha=L^j\rho_{p-2j}\), this gives
\[
A_J\alpha
=(-1)^{k-j}p!\binom{m-p+j}{j}\alpha.
\]
Every scalar is nonzero because \(m\ge3k>p-1\). Thus \(A\) is invertible. The [primitive probe](odd-symplectic-primitive-probe.md) also verifies these constants directly, by contracting \(\rho_{p-2j}\) into \(\omega^p\) and applying \(\Lambda^j\), without relying on the star identity.

The source operator \(L\Lambda\) has distinct eigenvalues
\[
\mu_j=j(m-p+j+1),\qquad 0\le j\le k.
\]
Let \(P_j\) be its Lagrange spectral projectors. The even-degree symplectic pairing
\[
b_\omega(\alpha,\beta)=\beta(\sharp\alpha)
\]
is symmetric, and its Lefschetz summands are orthogonal. Consequently the precise residual Gram form is
\[
\boxed{S_\eta(v,w)=\frac1{p!}
\sum_{j=0}^k
\frac{(-1)^{k-j}}{\binom{m-p+j}{j}}
b_\omega\bigl(P_j\iota_v\eta,P_j\iota_w\eta\bigr).}
\]
The Schur complement is \(-S_\eta\), and
\[
\operatorname{nullity}T_F=\operatorname{nullity}S_\eta.
\]
Strongness is therefore exactly injectivity of \(B_\eta\) together with nondegeneracy of its image for the actual inverse pairing. Injectivity alone is insufficient. The displayed primitive weights do not make this a positive Gram matrix.

There is an exact parameter redundancy:
\[
S_{\eta+L^{p-1}\ell}=S_\eta\qquad(\ell\in W^*).
\]
Indeed a shear \(Z\mapsto Z+w\) changes \(\eta\) by \(\iota_w\omega^p=pL^{p-1}\iota_w\omega\). On the middle matrix it replaces \(B\) by \(B+AT_w\), where \(T_w(v)=w\wedge v\). Alternation gives \(T_w^tAT_w=0\) and \(T_w^tB+B^tT_w=0\), so the Schur product is unchanged. Nondegeneracy of \(\omega\) allows every \(\ell\).

## A necessary primitive order

The complete decomposition of \(\eta\) is
\[
\eta=\sum_{h=0}^{H}L^{p-h-1}\rho_{2h+1},
\qquad H=\min(p-1,m-p),\quad \rho_{2h+1}\in P^{2h+1}.
\]
Its star is
\[
\mathcal F\eta
=\sum_{h=0}^{H}(-1)^h
\frac{(p-h-1)!}{(m-p-h)!}
L^{m-p-h}\rho_{2h+1}.
\]
Use volume \(z\omega^m/m!\) on \(V\). After the symplectic identification of old vectors with covectors, the volume-dual odd form is
\[
\widetilde C=
\frac{p!}{(m-p)!}\,z\omega^{m-p}-\mathcal F\eta.
\]
The old component has odd degree and passes through \(z\) with a minus sign; \(\mathcal F^2=1\) with these conventions. Contraction by \(F\) in degree \(p\) and multiplication by this degree-\(q\) form have the same rank, through the perfect volume pairing.

If all primitive orders in \(\eta\) are at most \(p-1\), choose its largest \(h_0\le k-1\). Then
\[
\widetilde C=\omega^{m-p-h_0}\kappa_{2h_0+1},
\qquad \kappa_{2h_0+1}\ne0.
\]
The \(z\)-component makes the remaining odd factor nonzero. Its degree \(a=2h_0+1\le p-1\), and its square vanishes. Hence
\[
\kappa_a\Lambda^{p-a}V\subseteq\ker T_F,
\qquad \operatorname{nullity}T_F\ge\binom{N-a}{p-a}>0.
\]
For the rank bound, fix a nonzero coefficient of \(\kappa_a\) on a set \(I\). Use input monomials on \((p-a)\)-subsets disjoint from \(I\), and output rows obtained by adjoining \(I\). The resulting multiplication minor is diagonal and nonzero. When \(\eta=0\), use the linear factor \(z\) directly.

Thus a necessary condition is
\[
\boxed{\rho_{2h+1}\ne0\text{ for some }h\ge k,
\quad\text{equivalently}\quad
\eta\notin L^k\Lambda^{p-1}W^*.}
\]
For the equivalence, \(L^k\) is injective on \(\Lambda^{p-1}W^*\), since \(p-1+k\le m\); its primitive decomposition has exactly the orders at most \(p-1\). At \(m=3k\) the only permitted order above this cutoff is \(p+1\), recovering the old top-primitive criterion. For larger \(m\), requiring the absolute highest available primitive order would be unnecessarily strong.

## The cubic power fails throughout the proposed range

Write \(\alpha_3=\rho_3+L\ell\), with \(\rho_3\) primitive, and set \(\eta=L^{p-2}\alpha_3\). The previous formula gives
\[
\widetilde C=\omega^{m-p-1}\kappa_3
=\omega^{(q-3)/2}\kappa_3,
\]
where
\[
\kappa_3=
\frac{p!}{(m-p)!}z\omega
+\frac{(p-2)!}{(m-p-1)!}\rho_3
-\frac{(p-1)!}{(m-p)!}\omega\ell\ne0.
\]
Every factorial has nonnegative argument in the stated range. For \(p\ge4\), the nonzero odd factor gives
\[
\boxed{\operatorname{nullity}S_\eta
=\operatorname{nullity}T_F
\ge\binom{N-3}{p-3}.}
\]
This holds for every cubic \(\alpha_3\), including explicit cubic seeds, sums on overlapping supports, and generic cubics. Increasing \(q\) does not remove the obstruction. At \(p=2\), the cubic factor is above the source degree and the argument does not apply; that case is already solved by the upstream inverse-four-form construction.

## High pure type is also insufficient

Suppose \(W=X\oplus Y\), with \(\dim X=\dim Y=m\), and
\[
\eta=\eta_X+\eta_Y,
\qquad \eta_X\in\Lambda^{2p-1}X^*,\quad
\eta_Y\in\Lambda^{2p-1}Y^*.
\]
Every \((p-1)\)-vector using at least one input from each block contracts both summands to zero. Therefore
\[
\operatorname{nullity}S_\eta
\ge\binom{2m}{p-1}-2\binom m{p-1}>0
\qquad(p\ge4).
\]
If \(\omega\) has type \((1,1)\) and \(m\ge2p-1\), the two nonzero pure forms are primitive of order \(2p-1>p\). They pass the preceding necessary primitive test while still failing by this mixed-input kernel. Adding the linear primitive component cannot repair either obstruction, by the exact shear invariance.

## Scope and next requirement

A viable new family for \(p\ge4\) must therefore use primitive order at least \(p+1\), contain sufficient mixed-block support to make \(B_\eta\) injective, and make that image nondegenerate for the weighted inverse pairing above. The existing fixed-slice incidence theorem supplies this generically in its accepted sufficient range; the remaining interior parameters require a further argument.

Here \(p<q\), so there is no incoming degree-\(p\) boundary: the displayed kernels directly obstruct the proposed strong seed. But \(p=(N-q)/2\) is the allowed zero-index endpoint of the closed GCW window. These special-family failures do not refute fixed RC or GCW, and the calculations do not provide the missing uniform positive strong-seed theorem.
