# Scheme primitive alignment and the vertex defect

Date: 2026-10-27. Author: Lacia research team.

Status: actual primitive alignment on the whole projective Grassmannian section, including its nilpotents, in the range $\rho(b)\le(q-3)(q+3)$, awaiting independent review. The residual primitive can then be supported only by degree-one irrelevant torsion in the Plücker coordinate quotient. Its rank forces that torsion to have dimension at least $\binom{2q-3}{q-3}-\rho(b)$. A bound on this vertex-supported defect is not proved, and scheme-theoretic spanning is not assumed.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The input is the canonical normalization from [hyperplane incidence and actual primitive alignment](20261027-hyperplane-incidence-primitive-alignment.md), together with its uniform exclusion of decomposable $\gamma$-cycles. This strengthens reduced-support alignment in a narrower rank interval.

## Actual setup

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$. Work on the coefficient open where $\gamma\in E_q$ is balanced and has no nonzero decomposable cycle of degree at most $2q-5=2t+1$.

For $0\ne b\in H_\gamma^{q+1}$, let

$$
J=\ker(E_t\xrightarrow{b}H_\gamma^{2q-2}),\qquad
r=\operatorname{codim}J,
\qquad
X=\operatorname{Gr}(t,R)\cap\mathbb P(J),
\tag{1}
$$

where $X$ retains its scheme-theoretic linear-section structure. Assume

$$
\boxed{r\le t(q+3)=q^2-9.}
\tag{2}
$$

This implies $r\le2qt$, so the existing hyperplane-incidence theorem supplies the canonical representative $b^\circ$ and unique primitive map

$$
Fb^\circ=\gamma P(F),\qquad P:J\longrightarrow E_{t+1},
\tag{3}
$$

with $P(F)=0$ for every decomposable $F\in J$. Thus $P$ already vanishes on the reduced points of $X$.

Let $\mathcal S$ and $\mathcal Q$ be the tautological subbundle and quotient bundle on the Grassmannian. Equation (3) determines a section

$$
u\in H^0(X,\mathcal Q|_X),\qquad P(F)=Fu,
\tag{4}
$$

on the full scheme $X$. Indeed, if $x$ is a local section of $\mathcal S$, then $xF=0$ gives $\gamma xP(F)=0$. Balanced injection in degree $t+2=q-1$ remains injective after arbitrary scalar base change. Hence $xP(F)=0$ for every $x\in\mathcal S$, which is exactly the bundle condition $P(F)\in\det\mathcal S\wedge R$. This proves (4) without imposing reducedness.

## Pair compatibility across nilpotents

For a $2t$-plane $L\subset R$ and a nonzero volume $v_L$, the coefficient defines the linear map

$$
R/L\longrightarrow E_{q+2t+1},\qquad
\bar z\longmapsto\gamma v_Lz.
\tag{5}
$$

It is injective for every $L$. A nonzero kernel vector would give the forbidden nonzero decomposable cycle $v_Lz$ of degree $2t+1$. Globally, (5) is a fiberwise injective map of vector bundles on $\operatorname{Gr}(2t,R)$, with the volume line included in its source. It therefore has locally free cokernel and stays injective after every base change, including a nonreduced one.

Fix a closed support $T\in X_{\mathrm{red}}$ and its volume $G$. Canonical alignment gives $Gb^\circ=0$. On the open part of $X$ where the moving support $S$ is transverse to $T$, multiply (3) by $G$ to obtain

$$
\gamma FG u=0.
$$

Here $FG$ is a local volume on the rank-$2t$ subbundle $S+T$. Apply the base-change-stable injection (5). The conclusion is the scheme-theoretic identity

$$
\boxed{
u\bmod(S+T)=0
\quad\text{where }S\cap T=0.
}
\tag{6}
$$

The conclusion concerns the entire section, including nilpotent coefficients. Pointwise exclusion alone would not justify this step; the constant-rank vector-bundle injection in (5) does.

## Transverse anchor and scheme alignment

**Theorem.** Under (2), the canonical primitive vanishes on the entire projective scheme $X$:

$$
\boxed{u=0\text{ in }H^0(X,\mathcal Q|_X).}
\tag{7}
$$

Fix any closed support $S_0\in X_{\mathrm{red}}$ and any hyperplane $H\supset S_0$. Choose a complement $V_H$ to $S_0$ inside $H$. Then

$$
\dim V_H=n-1-t=2q,\qquad
\dim\operatorname{Gr}(t,V_H)=t(2q-t)=t(q+3).
$$

The restriction of $\mathbb P(J)$ cuts this Grassmannian by at most $r$ hyperplanes. The projective dimension theorem and (2) give a closed support

$$
T_H\in X_{\mathrm{red}}\cap\operatorname{Gr}(t,V_H).
\tag{8}
$$

In particular, $T_H\subset H$ and $T_H\cap S_0=0$.

Choose a basis $\lambda_1,\ldots,\lambda_{n-t}$ of $S_0^\perp$, and choose an anchor $T_i$ as in (8) inside $\ker\lambda_i$. Then

$$
\bigcap_i(S_0+T_i)=S_0.
\tag{9}
$$

On a Grassmannian neighborhood of $S_0$, all moving supports remain transverse to the finitely many $T_i$. On that neighborhood consider the bundle map

$$
R/S\longrightarrow\bigoplus_i R/(S+T_i).
\tag{10}
$$

Equation (9) makes (10) injective at $S_0$. Shrinking the neighborhood makes it an injective bundle map with locally free cokernel, so its restriction to $X$ remains injective even across nilpotents. By (6), every component of the image of $u$ in (10) is zero. Hence $u$ vanishes on this scheme neighborhood of $S_0$.

Such neighborhoods cover all closed points and therefore all of $X$. This proves (7). Equivalently, the linear map $P:J\to E_{t+1}$ restricts to zero on the whole tautological line over $X$, not merely over $X_{\mathrm{red}}$.

## Residual primitive is supported at the vertex

Let

$$
\mathcal A=\operatorname{Sym}(E_t^*)/I_{\mathrm{Pl}}
$$

be the homogeneous Plücker coordinate ring, and put

$$
\mathcal B_J=\mathcal A/(J^\perp),\qquad
\mathfrak m=(\mathcal B_J)_{>0},\qquad
T_J=H^0_{\mathfrak m}(\mathcal B_J)_1.
\tag{11}
$$

Here $J^\perp$ denotes the ideal generated by the $r$ defining linear equations. Since the Grassmannian has no linear equations, $(\mathcal B_J)_1=J^*$. Explicitly,

$$
T_J=\{\ell\in J^*: \mathfrak m^N\ell=0\text{ for some }N\}.
$$

This is exactly the kernel of the restriction map $(\mathcal B_J)_1\to H^0(X,\mathcal O_X(1))$. One may see this directly by localizing at the finitely many standard projective charts: vanishing on all charts is equivalent to annihilation by a sufficiently high power of the irrelevant ideal.

Every scalar component of $P$ is a linear form on $J$. Equation (7) makes it zero as a section of $\mathcal O_X(1)$, so

$$
\boxed{
\operatorname{im}P^*\subseteq T_J,
\qquad
\operatorname{rank}P\le\dim T_J.
}
\tag{12}
$$

Thus projective nilpotent directions alone cannot carry the residual primitive in the range (2). Any remaining component must belong to the degree-one module supported at the affine cone's vertex.

Write $\mathcal R(b^\circ)$ for literal multiplication rank by $b^\circ$ on $E_t$. The exact primitive equation and balanced injectivity give

$$
\operatorname{rank}P
=\dim\bigl(b^\circ E_t\cap\gamma E_{t+1}\bigr)
=\mathcal R(b^\circ)-r.
$$

Since $b^\circ\ne0$, the established diagonal-minor bound gives $\mathcal R(b^\circ)\ge R_q=\binom{2q-3}{q-3}$. Therefore the actual survivor must satisfy

$$
\boxed{
\dim H^0_{\mathfrak m}(\mathcal B_J)_1
\ge\operatorname{rank}P
\ge R_q-r.
}
\tag{13}
$$

This is stronger than locating the residual map in the reduced-span defect. Indeed, with $J_{\mathrm{dec}}$ the span of all decomposable elements of $J$,

$$
\operatorname{rank}P
\le\dim T_J
\le\dim(J/J_{\mathrm{dec}}).
\tag{14}
$$

The second inequality follows because every irrelevant-torsion linear form vanishes on all reduced projective points.

## Conditional closure and remaining requirement

A direct consequence is

$$
\boxed{
r\le q^2-9,\qquad H^0_{\mathfrak m}(\mathcal B_J)_1=0
\quad\Longrightarrow\quad r\ge R_q.
}
\tag{15}
$$

Positive depth of $\mathcal B_J$ at the irrelevant ideal is one sufficient condition, but only the displayed degree-one vanishing is needed. Neither condition has been established for the actual $J$ in general.

The projective scheme may still be nonreduced, and its reduced span may still be smaller than $\mathbb P(J)$. The theorem does not identify the projective scheme with its affine homogeneous coordinate quotient or assume that the latter has no vertex torsion. Its new constraint is that, throughout (2), a low-rank actual primitive requires at least $R_q-r$ dimensions of that specific degree-one torsion. Bounding this remaining vertex defect, rather than the entire reduced-span defect, would close this rank interval.
