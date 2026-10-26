# A primitive mixed block and its coefficient codimension

Date: 2026-10-27. Author: Lacia research team.

Status: an exact mixed-symbol block and a uniform codimension bound for the scalar equations imposed by a fixed high symbol. The result does not bound the full generic Schur radical.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Let \(p=2m+1\), \(m\ge2\), and let \(H\) have symplectic dimension \(3p+1=6m+4\). Put

\[
L=\omega\wedge-,\quad X=\Lambda^pH,\quad
Y=\Lambda^{2m}H,\quad D=L^{m+1}|_X,
\]

\[
J_a=D^{-1}L L_a,
\qquad
\Omega(u,v)=\int_H\omega^{m+1}uv.
\]

Let \(P_d:\Lambda^dH\to P_H^d\) be the genuine top primitive projector, and let \(C_\theta\) be the quadratic contraction normalized as in the [quadratic-sector formula](symplectic-quadratic-sector-minimal-corank.md), so

\[
C_\theta=-\tfrac12[\Lambda,[\Lambda,L_\theta]],
\qquad C_\omega=\Lambda.
\]

Filter the symbol space by \(Y_r=L^{m-r}\Lambda^{2r}H\). For a symbol

\[
a\in Y_r\setminus Y_{r-1},\qquad 2\le r\le m,
\]

define the actual coefficient zero set

\[
Z_a=\left\{\beta\in X:
S_\beta(a,b)=0\text{ for every }b\in Y_1\right\}.
\]

**Theorem.** Every such fixed actual symbol satisfies

\[
\boxed{\operatorname{codim}_X Z_a\ge\binom{p+2}{2}.}
\tag{1}
\]

Consequently, a projective family of high symbols of dimension strictly less than \(\binom{p+2}{2}\) is absent from the generic full Schur radical. This follows by coefficient-symbol incidence and uses the scalar radical equations; no mixed vector-annihilation condition is assumed.

## The last active primitive block

Write \(a=L^{m-r}\alpha\), where \(\deg\alpha=2r\), and abbreviate

\[
\mathcal J_\theta=J_{L^{m-1}\theta}.
\]

For \(v\in\Lambda^{p-2r+2}H\), the exact mixed block is

\[
\boxed{
[J_a,\mathcal J_\theta]L^{r-1}v
=-\frac{1}{m(m+1)}
C_\theta P_{p+2}(\alpha v).
}
\tag{2}
\]

In particular, it maps the last potentially active primitive level entirely into \(P_H^p\).

To prove (2), put \(R=D^{-1}L^m:\Lambda^{p+2}H\to\Lambda^pH\). Lefschetz decomposition gives

\[
LRx=x-P_{p+2}x.
\]

Since \(r\ge2\), actual exterior multiplication yields

\[
\begin{aligned}
D J_a\mathcal J_\theta L^{r-1}v
&=L^{m-1}\alpha\theta v,\\
D\mathcal J_\theta J_a L^{r-1}v
&=L^m\theta R(\alpha v).
\end{aligned}
\]

Their difference is

\[
L^{m-1}\theta P_{p+2}(\alpha v).
\tag{3}
\]

For primitive \(w\) of degree \(p+2\), decompose \(\theta w\) into primitive levels. Applying \(L^{m-1}\) kills its first two levels, leaving only the \(L^2P_H^p\) component. Since

\[
\Lambda^2(\theta w)=-2C_\theta w,
\qquad
\Lambda^2L^2u=2m(m+1)u\quad(u\in P_H^p),
\]

that component is \(-L^2C_\theta w/(m(m+1))\). Applying \(D^{-1}\) to (3) proves (2).

Only the primitive component \(\alpha_0=P_{2r}\alpha\) matters in (2): every lower component of \(\alpha\) is divisible by \(L\), so its product has zero top primitive projection. Since \(a\notin Y_{r-1}\), this \(\alpha_0\) is nonzero.

## Rank of primitive multiplication

Set \(k=p-2r+2\) and consider

\[
M_{\alpha_0}:P_H^k\longrightarrow P_H^{p+2},
\qquad v\longmapsto P_{p+2}(\alpha_0v).
\]

Every nonzero primitive \(\alpha_0\) satisfies

\[
\boxed{
\operatorname{rank}M_{\alpha_0}\ge B_{p,r}
:=\binom{3p+1-4r}{k}
-\binom{3p+1-4r}{k-2}.
}
\tag{4}
\]

Indeed, the projective symplectic orbit closure of any nonzero vector in the irreducible module \(P_H^{2r}\) contains its highest-weight line. Rank is upper semicontinuous, so it suffices to use

\[
\alpha_0=e_1\cdots e_{2r}.
\]

Let \(H_0\) be the symplectic complement of the first \(2r\) pair planes. For \(v\in P_{H_0}^k\), the product \(\alpha_0v\) is primitive and multiplication by \(\alpha_0\) is injective. Its domain has the dimension in (4).

These lower bounds satisfy

\[
B_{p,r}\ge B_{p,m}
=\dim P^3(\mathbb C^{p+3})
=\frac{(p+3)(p-1)(p+4)}6
>\binom{p+2}{2}
\quad(p\ge5).
\tag{5}
\]

For the first inequality, decreasing \(r\) by one adds a symplectic four-space and increases \(k\) by two. Multiplication by its primitive two-forms injects
\(P^k\otimes P^2(\mathbb C^4)\) into the new primitive space, so in fact \(B_{p,r-1}\ge5B_{p,r}\).

The combined block in (2), with all \(\theta\), has rank exactly \(\operatorname{rank}M_{\alpha_0}\): quadratic contractions separate a nonzero form of degree \(p+2\). This is a collective rank statement about an actual flattening, not a minimum-rank claim for every individual mixed commutator.

## A bilinear leading system

Decompose the coefficient using the complete primitive decomposition, and single out

\[
\beta=x+L^{r-1}v+\beta',
\qquad x\in P_H^p,\quad v\in P_H^k,
\]

where \(\beta'\) contains the other primitive levels. The level \(r-1\) is distinct from the top level because \(r\ge2\).

Give the coordinates of \(v\) weight one and all other coefficient coordinates weight zero. By (2), the mixed commutator maps this entire level into the top primitive level. Its symplectic skew-adjointness then shows that its quadratic form has no \(v^2\) term and no product of \(v\) with \(\beta'\). Up to one nonzero common constant, its positive-weight part is precisely

\[
F_\theta(x,v)
=\Omega\bigl(x,C_\theta M_{\alpha_0}(v)\bigr).
\tag{6}
\]

Thus the common zero set of the original mixed quadrics has codimension at least that of the bilinear system \(F_\theta=0\). One way to see this is to take the weighted initial ideal: it contains the positive-weight leading forms (6), while the flat initial degeneration preserves the dimension of the original ideal. Forms whose leading part is zero simply supply no additional equation in this comparison.

For a fixed \(v\notin\ker M_{\alpha_0}\), write \(w=M_{\alpha_0}(v)\ne0\). The linear equations in \(x\) have rank

\[
\dim\operatorname{span}\{C_\theta w:\theta\in\Lambda^2H\}
\ge\binom{p+2}{2}.
\tag{7}
\]

Here the contractions range over all two-fold contractions through the symplectic identification. To prove (7), choose a leading nonzero monomial of \(w\), of size \(p+2\). Contracting its distinct two-subsets produces \(\binom{p+2}{2}\) distinct leading monomials, hence independent outputs. Each output is primitive because quadratic contraction commutes with \(\Lambda\); the restriction of \(\Omega\) to \(P_H^p\) is nondegenerate.

Over \(v\in\ker M_{\alpha_0}\), all equations in (6) vanish, but this base locus has codimension \(\operatorname{rank}M_{\alpha_0}\). Therefore the full bilinear zero set has codimension at least

\[
\min\left(\operatorname{rank}M_{\alpha_0},\binom{p+2}{2}\right)
=\binom{p+2}{2},
\]

by (4)–(5). Weighted degeneration proves (1).

## Scope

The bound concerns all actual mixed scalar equations for a fixed high symbol and therefore applies to the full moving-radical incidence. It rules out every high-symbol family of projective dimension below the displayed threshold.

The entire high-symbol parameter space has much larger dimension. Controlling it still requires stronger estimates on larger strata, or additional actual test-symbol sectors. Neither the collective rank in (4) nor the codimension in (1) alone implies bounded full endpoint nullity.

The stronger [mixed-rank theorem](symplectic-mixed-commutator-rank-and-low-strength-exclusion.md) supplies a uniform minimum rank for all nonzero primitive quadratic tests. It improves the coefficient-codimension bound in the larger-degree range. The exact block formula (2) and its primitive-multiplication interpretation remain separate structural identities.

## Algebra generated by the quadratic sector

The quadratic operators alone already generate \(\operatorname{End}(X)\). A direct common-commutant argument proves this without the higher symbols.

Suppose \(M\) commutes with every \(\mathcal J_\theta\). Fix a nonzero decomposable \(u\in\Lambda^pU\), where \(\dim U=p\). For \(e\in U\) and arbitrary \(f\in H\), multiplication by \(ef\) kills \(u\), so

\[
\mathcal J_{ef}u=0,
\qquad L^m ef(Mu)=0.
\]

As this holds for every \(f\), perfect exterior pairing gives \(L^m e(Mu)=0\). But

\[
L^m:\Lambda^{p+1}H\longrightarrow\Lambda^{2p}H
\]

is a Lefschetz isomorphism, since \(p+1+m=h\). Hence \(e(Mu)=0\) for every \(e\in U\), and \(Mu\in\mathbb Cu\). As in the [full operator-algebra proof](symplectic-residual-full-operator-algebra.md), preservation of every decomposable line forces \(M\) to be scalar.

The algebra generated by these quadratic operators is symplectic-group stable and stable under the \(\Omega\)-adjoint anti-involution. The multiplicity-free primitive decomposition of \(X\) makes every symplectic-group-stable subspace nondegenerate. The radical argument in that same proof therefore shows this algebra is semisimple. Its scalar commutant forces irreducibility, and Burnside's theorem gives the asserted full endomorphism algebra. This remains an operator-algebra statement, not a corank bound for the moving Schur family.
