# The actual same-level centralizer

Date: 2026-10-27. Author: Lacia research team.

Status: an exact centralizer theorem for every actual symbol and a full-dimensional space of necessary quadratic equations, awaiting independent review. The common-zero height of those equations, and the full generic radical dimension, remain unresolved.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

## Statement

Let

\[
p=2m+1\ge3,\qquad h=3m+2,\qquad \dim H=2h,
\]

with symplectic form \(\omega\). Write

\[
L=\omega\wedge-,\quad X=\Lambda^pH,\quad
Y=\Lambda^{2m}H,\quad a_0=\omega^m,
\quad Y_r=L^{m-r}\Lambda^{2r}H,
\]

and retain the actual operators

\[
D=L^{m+1}|_X,
\qquad J_a=D^{-1}L L_a.
\]

**Centralizer theorem.** For every \(a\in Y\setminus\mathbb C a_0\),

\[
\boxed{
\{b\in Y:[J_a,J_b]=0\}
=\operatorname{span}(a_0,a).
}
\tag{1}
\]

In particular, the scalar quadrics

\[
q_{a,b}(\beta)
=\frac12\Omega\bigl(\beta,[J_a,J_b]\beta\bigr),
\qquad
\Omega(u,v)=\int_H\omega^{m+1}uv,
\tag{2}
\]

span a space of dimension exactly

\[
\boxed{\dim Y-2}
\tag{3}
\]

for every nonprincipal fixed symbol \(a\). All those quadrics are necessary equations for \(a\in\ker S_\beta\), where \(S_\beta\) is the full actual Schur form.

The new ingredient is a same-level statement. For \(k=2r\), the component

\[
V_{\lambda_r}\subset\Lambda^2(P_H^{2r}),
\qquad
\lambda_r=\varpi_{2r-1}+\varpi_{2r+1},
\tag{4}
\]

detects every independent pair of primitive symbols. Its projection has no nonzero decomposable tensor in its kernel, and the actual commutator is injective on that component.

## The exterior Cartan component detects a pair

Fix an even \(k\) with \(2\le k<h\), and set \(V=P_H^k\). Choose a symplectic basis and put

\[
v_0=e_1\cdots e_k,
\qquad v_1=e_1\cdots e_{k-1}e_{k+1},
\qquad T_0=v_0\wedge v_1\in\Lambda^2V.
\]

The wedge here is in the symbol vector space. The vector \(T_0\) is highest weight of weight

\[
\lambda=2\varpi_k-\alpha_k
=\varpi_{k-1}+\varpi_{k+1}.
\tag{5}
\]

Its multiplicity in \(\Lambda^2V\) is one. Indeed, to obtain weight \(2\varpi_k-\alpha_k\) from two weights of \(V\), one factor must have the highest weight and the other must be lowered by the simple root \(\alpha_k\). Both weight spaces are one-dimensional. Antisymmetrization leaves exactly the line spanned by \(T_0\).

Let \(\pi_\lambda\) be projection onto this irreducible summand. Then

\[
\boxed{
\pi_\lambda(a\wedge b)=0
\quad\Longleftrightarrow\quad
a,b\text{ are linearly dependent}.
}
\tag{6}
\]

The proof of (6) uses the actual isotropic Grassmannian geometry, described next; it is not a consequence of injectivity of the full exterior-square map.

## Horizontal derivative on the isotropic Grassmannian

The invariant form

\[
B_V(u,v)=\int_H\omega^{h-k}uv
\]

is symmetric and nondegenerate on \(V\). It induces a nondegenerate invariant form on \(\Lambda^2V\). Distinct irreducible types are orthogonal, and its restriction to the multiplicity-one summand \(V_\lambda\) is nondegenerate.

Suppose \(\pi_\lambda(a\wedge b)=0\), with \(b\ne0\). Pairing with every symplectic translate of \(T_0\) gives

\[
B_V(a,gv_0)B_V(b,gv_1)
-B_V(a,gv_1)B_V(b,gv_0)=0
\qquad(g\in\operatorname{Sp}(H)).
\tag{7}
\]

Let \(\mathcal G=\operatorname{IG}(k,H)\), embedded in \(\mathbb P(V)\) by its Plücker line. The two linear forms defined by \(a,b\) give sections of \(\mathcal O_{\mathcal G}(1)\). Their ratio

\[
f(U)=\frac{B_V(a,v_U)}{B_V(b,v_U)}
\tag{8}
\]

is a rational function, defined on a nonempty open set. The choice of nonzero Plücker representative \(v_U\) cancels in the ratio. Nonemptiness follows because the symplectic orbit of \(v_0\) spans the irreducible representation \(V\).

At the reference plane \(U=\langle e_1,\ldots,e_k\rangle\), the curve replacing \(e_k\) by \(e_k+t e_{k+1}\) has Plücker derivative \(v_1\). Equation (7) says that the derivative of (8) in this direction vanishes, and the same is true at every symplectic translate.

The span of these directions is the natural horizontal subbundle

\[
\mathcal D_U=\operatorname{Hom}(U,U^\perp/U)
\subset T_U\mathcal G.
\tag{9}
\]

Indeed, the stabilizer of \(U\) acts on this space through \(\operatorname{GL}(U)\times\operatorname{Sp}(U^\perp/U)\); its translates of the displayed rank-one replacement span all of (9). Replacing a Plücker derivative by that derivative plus a multiple of \(v_U\) does not affect the ratio derivative. Thus (7) proves

\[
df|_{\mathcal D}=0.
\tag{10}
\]

This horizontal distribution generates the whole tangent bundle under one bracket. To see this directly, split

\[
H=U\oplus W\oplus U^*,
\qquad W\cong U^\perp/U.
\]

The tangent filtration has

\[
\mathcal D_U\cong U^*\otimes W,
\qquad T_U\mathcal G/\mathcal D_U\cong\operatorname{Sym}^2U^*.
\]

The Levi bracket is, up to the irrelevant common normalization,

\[
(\xi\otimes w,\eta\otimes w')
\longmapsto
\omega_W(w,w')\,\xi\odot\eta.
\tag{11}
\]

This formula follows by taking the commutator of the corresponding lower-block matrices in \(\mathfrak{sp}(H)\). It is surjective: \(W\ne0\) because \(k<h\), so a symplectic pair \(w,w'\) produces every symmetric rank-one or rank-two tensor \(\xi\odot\eta\). Consequently,

\[
\mathcal D+[\mathcal D,\mathcal D]=T\mathcal G.
\tag{12}
\]

If local horizontal vector fields annihilate \(f\), their brackets also annihilate it. Equations (10)–(12) therefore imply \(df=0\) on its domain. In characteristic zero, this rational function on the irreducible variety \(\mathcal G\) is constant. Hence the section defined by \(a-cb\) vanishes on the Plücker image for some scalar \(c\). That image spans \(V\), so \(a=cb\). This proves (6); the converse is immediate.

## A nonzero actual component at every level

For \(1\le r\le m\), consider

\[
\Phi_r:\Lambda^2(P_H^{2r})\longrightarrow\operatorname{End}(X),
\quad
\Phi_r(\alpha\wedge\delta)
=[J_{L^{m-r}\alpha},J_{L^{m-r}\delta}].
\tag{13}
\]

We now show that \(\Phi_r\) is nonzero on the component \(V_{\lambda_r}\) in (4). Partition symplectic pair indices into

\[
G\sqcup\{1,2\}\sqcup W,
\qquad |G|=2r-1,
\]

and put

\[
\alpha=E_Ge_1,
\qquad \delta=E_Ge_2,
\qquad a=L^{m-r}\alpha,
\qquad b=L^{m-r}\delta.
\]

Order the common indices before \(1,2\). Then \(\alpha\wedge\delta\) is precisely a highest-weight vector of type \(\lambda_r\).

Choose \(T\subset W\) with \(|T|=2(m-r)\), write \(w=E_T\), and let \(B\) be the remaining pair indices of \(W\). Its size is \(m+1\). Take

\[
u=F_Gf_1f_2w,
\qquad q=m-r+1,
\qquad \varepsilon=(-1)^{r-1}.
\]

Exterior signs give

\[
\delta u=\varepsilon f_1wZ_Gz_2,
\qquad
\alpha u=-\varepsilon f_2wZ_Gz_1.
\]

Thus \(J_bu=\varepsilon f_1w y\), where the pair polynomial \(y\), of degree \(r\), satisfies

\[
L^{m+1}y=L^qZ_{G\cup\{2\}}.
\]

The squarefree inverse formula from the [higher-test note](symplectic-higher-test-commutator-height.md) gives, for every \(I\subset B\) with \(|I|=r\),

\[
[Z_I]y
=\frac{(-1)^r(r)_r q!}{(m+r+1)!}.
\tag{14}
\]

The polynomial for \(J_au\) is obtained by exchanging \(1,2\). Consequently,

\[
D[J_a,J_b]u
=\varepsilon E_GwL^q(z_1y+z_2x).
\]

Only the first term contributes to the monomial \(E_Gwz_1Z_B\). Summing the \(r\)-subsets of \(B\), with their actual multiplication coefficient \(q!\), yields

\[
\boxed{
[E_Gwz_1Z_B]\bigl(D[J_a,J_b]u\bigr)
=-\binom{2r-1}{r}
\frac{(m-r+1)!(m+1)!}{(m+r+1)!}\ne0.
}
\tag{15}
\]

Therefore \(\Phi_r|_{V_{\lambda_r}}\) is nonzero and hence injective. At \(r=m\), this is the component whose exact minimum commutator rank \(4m+6\) was established in the [odd-common-factor note](symplectic-odd-common-factor-commutator.md). Equation (15) supplies its required analogue at every lower level without a finite-instance calculation.

## Centralizer in the full symbol space

Let \(a\notin\mathbb C a_0\), and let \(r\ge1\) be its highest primitive level, so \(a\in Y_r\setminus Y_{r-1}\). Suppose \([J_a,J_b]=0\).

If \(b\) is nonprincipal and has a different highest level, the [distinct-level commutator theorem](symplectic-higher-test-commutator-height.md) gives a nonzero commutator, a contradiction. Thus either \(b\in\mathbb C a_0\), or \(b\) has the same highest level \(r\).

In the latter case, write \(\alpha,\delta\in P_H^{2r}\) for the top primitive components of \(a,b\). If they were independent, (6) would give a nonzero \(V_{\lambda_r}\)-component of \(\alpha\wedge\delta\), and (15) would give a nonzero corresponding component of the actual commutator.

No lower-level term can cancel that component. The highest possible weight of a tensor involving one lower symbol level is \(\varpi_{2r}+\varpi_{2r-2}\); for \(r=1\), interpret \(\varpi_0=0\). One has

\[
\lambda_r-(\varpi_{2r}+\varpi_{2r-2})
=\varepsilon_{2r-1}+\varepsilon_{2r+1},
\]

a positive root. Thus the lower tensor products do not contain \(V_{\lambda_r}\). Within \(\Lambda^2(P_H^{2r})\), that type has multiplicity one, as proved above. Its nonzero image under \(\Phi_r\) cannot cancel with images of different irreducible types.

It follows that \(\delta=c\alpha\). Then \(b-ca\in Y_{r-1}\) still commutes with \(a\). Distinct-level noncommutativity forces \(b-ca\in\mathbb C a_0\). This proves (1). The reverse inclusion holds because \(J_{a_0}=I\).

## Full quadratic equation space

Every \(J_a\) is self-adjoint for \(\Omega\), so \([J_a,J_b]\) is skew-adjoint. The bilinear form

\[
(u,v)\longmapsto\Omega(u,[J_a,J_b]v)
\]

is symmetric. By polarization and nondegeneracy of \(\Omega\), its diagonal polynomial is identically zero exactly when the commutator vanishes. Hence the kernel of the full symbol-to-quadric map

\[
Y\longrightarrow\operatorname{Sym}^2(X^*),
\qquad b\longmapsto q_{a,b}
\]

is exactly \(\operatorname{span}(a_0,a)\), proving (3).

This identifies the number of independent actual equations for every symbol, including the highest primitive stratum. It does not identify their common-zero height. The same-level family contains the linear-rank operators described in the odd-common-factor note, so independence alone cannot supply the high-rank regular-sequence criterion used for distinct levels. The remaining full-radical problem is to control the rank strata, or an equivalent height invariant, of this now fully identified \((\dim Y-2)\)-dimensional quadric space as \(a\) varies.
