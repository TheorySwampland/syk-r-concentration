# Actual obstruction and factor rank

Date: 2026-10-27. Author: Lacia research team. Status: exact identification of the actual obstruction rank and its transpose image, together with an algebraic form of the lifting condition. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The obstruction map in the primitive-extension argument and the quadratic factor family have the same rank at every nonzero vector. Their saturated dual images agree. Thus the [higher-rank lifting obstruction](actual-kernel-sheaf-lifting-obstruction-20261027.md) concerns the transpose of the same actual quadratic family used in the [improved multiplier-rank bound](low-degree-primitive-rank-and-high-strand-20261027.md); there is no replacement by an unrelated bundle.

## Pointwise identity

Let $q\ge5$ be odd, let $\dim R=m=3q-2$, put $\ell=q-3$, and let $\gamma$ be balanced. Write

\[
\Gamma=\gamma\wedge:\Lambda^{q-1}R\xrightarrow{\sim}\Lambda^{2q-1}R,
\qquad A=H_\gamma^q.
\]

Fix $0\ne b\in H_\gamma^{q+1}$ and an actual cycle representative $\widetilde b$. Put

\[
W=\Lambda^\ell R\,b\subset A^*,\qquad
J=\ker(\Lambda^\ell R\xrightarrow{b}A^*),
\qquad B=J^\perp\cong W^*.
\]

For $0\ne v\in R$, the actual obstruction has fiber map

\[
\Psi_v:\Lambda^\ell(R/\mathbb Cv)\longrightarrow
\Lambda^{q-1}(R/\mathbb Cv),
\qquad
\Psi_v([F])=-\bigl[\Gamma^{-1}(vF\widetilde b)\bigr].
\tag{1}
\]

The displayed formula uses a choice of representative $v$ of the projective point; the bundle twist is the one in the cited lifting note. Multiplication by $v$ identifies $\Lambda^{q-1}(R/\mathbb Cv)$ with the literal $v$-factored subspace of $\Lambda^qR$. On the image of (1), this gives cycle representatives, because

\[
\gamma\,v\Gamma^{-1}(vF\widetilde b)
=-v(vF\widetilde b)=0.
\]

The resulting map from $\operatorname{im}\Psi_v$ to $A$ is injective. Indeed, an incoming boundary in degree $q$ is a scalar multiple of $\gamma$. If it is divisible by $v$, then $v\gamma=0$, contrary to balanced injection in degree one.

The actual factor map is

\[
\kappa_v(u)=\bigl[v\Gamma^{-1}(vu)\bigr],\qquad u\in A^*.
\]

Consequently, for every $F\in\Lambda^\ell R$,

\[
\boxed{\qquad
\kappa_v(Fb)=-\bigl[v\Psi_v([F])\bigr].
\qquad}
\tag{2}
\]

Both sides factor through the quotient by $v\Lambda^{\ell-1}R$. Since multiplication $\Lambda^\ell R\to W$ is onto and the map on the image of (1) is injective, (2) proves the pointwise equality

\[
\boxed{\qquad
\operatorname{rank}\Psi_v
=\operatorname{rank}(\kappa_v|_W)
=\dim bK_v,
\qquad K_v=\ker(v:A\to H_\gamma^{q+1}).
\qquad}
\tag{3}
\]

The final equality is the established symmetry and surjectivity of $\kappa_v$. Equation (3) holds at every nonzero $v$, including rank-drop points.

## Saturated transpose image

Let $S=\operatorname{Sym}(R^*)$, and regard the quadratic factor family as the matrix

\[
\Theta_b:W\otimes S\longrightarrow A\otimes S(2),
\qquad \Theta_b(v)(w)=\kappa_v(w).
\]

Its transpose has image in $B\otimes S$:

\[
\Theta_b^*:A^*\otimes S(-2)\longrightarrow B\otimes S.
\tag{4}
\]

The actual literal-factor identity implies that every column of (4) is annihilated by contraction with the universal vector. Thus its saturated image belongs to the full contraction kernel

\[
M=\ker\bigl[S\otimes B\xrightarrow{\iota_v}
S(1)\otimes\Lambda^{\ell-1}R^*\bigr].
\]

Let $N$ be the saturation of the image of (4) in $S\otimes B$. Then

\[
\boxed{\qquad
\widetilde N=
\operatorname{sat}_{\Lambda^\ell\mathcal Q^*}\operatorname{im}\Psi^*,
\qquad
\operatorname{rank}N=h,
\qquad}
\tag{5}
\]

where $h$ is the generic rank of the actual quadratic family. To verify the image equality, dualize (2) at the generic point. The injection from $\operatorname{im}\Psi_v$ to $A$ makes the dual restriction onto its full dual space surjective. Hence the two dual images in $W^*=B$ coincide over the fraction field. Taking their intersections with the same free module proves (5).

The saturated image $F\subset S\otimes A$ of the original factor family and the saturated transpose image $N\subset S\otimes B$ have equal rank $h$. They are not identified as modules, and equality of their projective dimensions does not follow from (5).

In particular the lifting theorem gives the exact implication

\[
\rho(b)<\binom{2q-3}{q-3}
\quad\Longrightarrow\quad
\operatorname{pd}_S N\ge2q-2,
\tag{6}
\]

for the actual transpose quadratic family (4). The positive-degree syzygies of this family, rather than an abstract bundle with the same rank, are the remaining homological target.

## Linear primitive space

The degree-one part of the full contraction kernel has a direct constant-form description. Define

\[
\mathcal L(B)=
\{\phi\in\Lambda^{\ell+1}R^*:
\iota_v\phi\in B\text{ for every }v\in R\}.
\tag{7}
\]

Polarizing $\iota_v\lambda(v)=0$ for a linear polynomial $\lambda$ proves

\[
M_1\cong\mathcal L(B),\qquad \phi\longmapsto(v\mapsto\iota_v\phi).
\tag{8}
\]

It is useful to write the actual extension problem entirely in this space. Define the constant linear operator

\[
L_b:\Lambda^{q-2}R\longrightarrow\Lambda^{q-1}R,
\qquad L_b(C)=-\Gamma^{-1}(C\widetilde b).
\tag{9}
\]

Then the canonical lifting class in the cited theorem vanishes exactly when there are $u\in R$ and a tensor

\[
T\in\Lambda^{q-1}R\otimes\mathcal L(B)
\]

such that

\[
\boxed{\qquad L_b(C)=Cu+T(C)\quad\text{for every }C\in\Lambda^{q-2}R.\qquad}
\tag{10}
\]

Indeed, the global lift has rows in $M_1$, which are exactly (8). Subtracting it from the actual map $\Xi$ leaves the global quotient-bundle map given by multiplication by $u$. Products $vF$ span $\Lambda^{q-2}R$, yielding (10). Conversely, (10) supplies that global lift and hence kills the canonical class. This is the algebraic expression of the exact lifting criterion, not a condition imposed on an arbitrary polynomial matrix.

Since $q-2$ is odd, (10) gives

\[
\Gamma^{-1}\bigl(C(\widetilde b-\gamma u)\bigr)=-T(C).
\]

The normalized representative is nonzero. Its literal multiplication rank in degree $q-2$ is at least $\binom{2q-3}{q-2}$, while the rank of $T$ is at most $\dim\mathcal L(B)$. Therefore every aligned actual primitive satisfies the additional condition

\[
\boxed{\qquad
\dim M_1=\dim\mathcal L(B)\ge\binom{2q-3}{q-2}.
\qquad}
\tag{11}
\]

No splitting assumption is needed for (11). It extends the degree-one summand count in the split-kernel theorem to the full linear primitive space. The obstruction may remain nonzero when this space is small; (11) is a necessary condition for its vanishing, not a proof that it vanishes.

The rank identities and the linear-space formulation retain the same actual coefficient, class, primitive map, and factor tensor. They supply no automatic bound on the long syzygies in (6), and do not by themselves resolve the projected conormal estimate or the RC proposition.
