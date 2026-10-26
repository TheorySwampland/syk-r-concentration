# Hyperplane incidence and actual primitive alignment

Date: 2026-10-27. Author: Lacia research team.

Status: noncoordinate primitive alignment on the entire reduced decomposable section, with an explicit remaining span defect, awaiting independent review. If the actual multiplier rank satisfies $\rho(b)\le2q(q-3)$, one unique boundary normalization kills every decomposable multiplier in the kernel. No irreducibility, coordinate, proper-intersection, or reducedness assumption on the scheme-theoretic section is required. If those decomposable multipliers span the kernel, the full binomial rank bound follows. Otherwise their span must miss at least $\binom{2q-3}{q-3}-\rho(b)$ dimensions. The argument does not identify the reduced span with the scheme-theoretic kernel and does not prove the projected $9\rho$ inequality.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Pair-compatible quotient section

Let $V$ be a complex vector space of dimension $n$, let $1\le t<n$, and let $X\subset\operatorname{Gr}(t,V)$ be a reduced closed subvariety, possibly reducible. Write $Q$ for the universal quotient bundle. Suppose a regular section

$$
s\in H^0(X,Q|_X),\qquad s(S)=u_S\bmod S,
$$

satisfies

$$
u_S-u_T\in S+T\qquad(S,T\in X).
\tag{1}
$$

Assume also that every hyperplane contains at least one support in $X$:

$$
X\cap\operatorname{Gr}(t,H)\ne\varnothing
\qquad\text{for every hyperplane }H\subset V.
\tag{2}
$$

**Theorem.** There is a unique vector $u\in V$ with $u_S-u\in S$ for every $S\in X$.

Consider the projective incidence

$$
\mathcal I=\{(S,[\lambda])\in X\times\mathbb P(V^*):S\subset\ker\lambda\}.
\tag{3}
$$

The section $s$ defines a regular section of the pullback of $\mathcal O_{\mathbb P(V^*)}(1)$ on $\mathcal I$, whose value is $\lambda(u_S)$. This is independent of the representative of $u_S$ because $\lambda$ vanishes on $S$. If $S,T\subset\ker\lambda$, equation (1) gives

$$
\lambda(u_S)=\lambda(u_T).
\tag{4}
$$

Hence the proper image of $\mathcal I$ in the total space of $\mathcal O(1)$, given its reduced structure and denoted $Z$, has exactly one point over every $[\lambda]$. Surjectivity uses (2). The morphism $Z\to\mathbb P(V^*)$ is proper with finite fibers, and therefore finite; one may use [Stacks Project, Lemma 30.21.2](https://stacks.math.columbia.edu/tag/02OH). Since it is bijective on complex points, $Z$ is integral and the finite map has degree one in characteristic zero. It is thus birational. Normality of $\mathbb P(V^*)$ makes it an isomorphism by [Stacks Project, Lemma 29.55.8](https://stacks.math.columbia.edu/tag/0AB1).

Consequently $Z$ is the graph of a global regular section of $\mathcal O(1)$, hence of a vector $u\in V$. For every fixed $S\in X$ and every $\lambda\in S^\perp$, equation (4) gives $\lambda(u_S-u)=0$. Therefore $u_S-u\in S$.

For uniqueness, a difference of two such vectors lies in every $S\in X$. If a nonzero vector $v$ lay in all those supports, a hyperplane avoiding $v$ would contain none of them, contradicting (2).

This is a global descent argument. Pairwise intersection of affine spaces alone does not imply the theorem; projectivity, regularity of the quotient section, and coverage of all hyperplanes are used essentially.

## Actual incidence coverage

Let $q\ge5$ be odd, $\dim R=n=3q-2$, $t=q-3$, and $E=\Lambda R$. Work on the balanced coefficient open intersected with the coefficient open excluding all nonzero decomposable $\gamma$-cycles of degrees at most $2q-5$, as in [decomposable primitive gluing](20261025-decomposable-primitive-gluing.md#decomposable-cycle-exclusion). This is one open independent of $b$ and all support planes.

Fix $0\ne b\in H_\gamma^{q+1}$, choose a cycle representative $\widetilde b$, and write

$$
J=\ker(E_t\xrightarrow{b}H_\gamma^{2q-2}),\qquad
r=\operatorname{codim}_{E_t}J,
$$

$$
F\widetilde b=\gamma P(F),\qquad P:J\longrightarrow E_{t+1}.
\tag{5}
$$

Balanced injectivity makes $P$ unique and linear. For a decomposable $F\in J$ supported on $S$, the established factor argument gives $P(F)=Fu_S$. This defines a regular section of $Q$ on

$$
X=\bigl(\operatorname{Gr}(t,R)\cap\mathbb P(J)\bigr)_{\mathrm{red}}.
\tag{6}
$$

The regularity can be seen from the bundle injection $Q\hookrightarrow\operatorname{Hom}(\det S,\Lambda^{t+1}R)$, $u\mapsto(F\mapsto Fu)$: the linear map $P$ gives a section of the latter bundle and its values lie in this subbundle. On the reduced variety this pointwise condition is the required bundle factorization.

The actual primitive calculation gives (1). Namely, multiply the two equations (5) to the same volume on $S+T$. Their difference is a decomposable $\gamma$-cycle, if nonzero, of degree at most $2t+1=2q-5$. The chosen coefficient open excludes it.

For any hyperplane $H\subset R$, the Grassmannian $\operatorname{Gr}(t,H)$ has dimension

$$
t(n-1-t)=2q(q-3).
$$

Its intersection with $\mathbb P(J)$ is defined by at most $r$ hyperplanes in its Plücker embedding. The projective dimension theorem therefore makes this intersection nonempty whenever

$$
\boxed{r\le2q(q-3).}
\tag{7}
$$

Thus the preceding theorem applies simultaneously to all actual classes satisfying (7).

## Canonical actual representative

Let

$$
J_{\mathrm{dec}}=\operatorname{span}\{F\in J:F\text{ is decomposable}\}.
$$

**Corollary.** Under (7), there is a unique $u\in R$ with

$$
\boxed{P(F)=Fu\qquad(F\in J_{\mathrm{dec}}).}
\tag{8}
$$

Consequently

$$
b^\circ=\widetilde b-\gamma u
\tag{9}
$$

is the unique representative of $b$ satisfying $F b^\circ=0$ for every decomposable $F\in J$. It is nonzero because $b\ne0$, and it remains a literal $\gamma$-cycle. Changing the initial representative changes $u$ by the same boundary vector and leaves $b^\circ$ unchanged.

The normalization has an additional exact property. For every decomposable $G\in E_s$ with $1\le s\le t$,

$$
\boxed{Gb=0\text{ in }H_\gamma
\quad\Longleftrightarrow\quad Gb^\circ=0\text{ in }E.}
\tag{10}
$$

Only the forward implication needs proof. Every decomposable product $FG$ of degree $t$ belongs to $J$, so $FGb^\circ=0$. Decomposable $F$ span $E_{t-s}$, hence $E_{t-s}(Gb^\circ)=0$. Since $\deg(Gb^\circ)+(t-s)=2q-2\le n$, nondegeneracy of exterior multiplication implies $Gb^\circ=0$.

In particular the canonical representative realizes the entire cohomological linear annihilator literally:

$$
\operatorname{Ann}_R(b^\circ)=\operatorname{Ann}_R^1(b).
\tag{11}
$$

On the further generic open from the [sharp annihilator theorem](actual-cycle-support-and-model-exclusion-20261027.md), the dimension in (11) is at most four for odd $q\ge7$.

## Required span defect

Put $J_{\mathrm{lit}}=\operatorname{Ann}_E(b^\circ)^t$. Then

$$
J_{\mathrm{dec}}\subseteq J_{\mathrm{lit}}\subseteq J,
\tag{12}
$$

and the two linear sections have exactly the same reduced support:

$$
\boxed{
\bigl(\operatorname{Gr}(t,R)\cap\mathbb P(J)\bigr)_{\mathrm{red}}
=
\bigl(\operatorname{Gr}(t,R)\cap\mathbb P(J_{\mathrm{lit}})\bigr)_{\mathrm{red}}.
}
\tag{13}
$$

Every nonzero degree-$(q+1)$ form has degree-$t$ multiplication rank at least

$$
R_q=\binom{2q-3}{q-3}.
$$

Indeed, select a nonzero coordinate coefficient on a $(q+1)$-set and use the degree-$t$ monomials on its complement as columns and their unions with that fixed support as rows. The resulting minor is diagonal with nonzero diagonal entries. Applying this to $b^\circ$ gives

$$
\boxed{
\operatorname{codim}_{E_t}J_{\mathrm{dec}}\ge R_q,
\qquad
\dim(J/J_{\mathrm{dec}})\ge R_q-r.
}
\tag{14}
$$

If $J_{\mathrm{dec}}=J$, this proves $r\ge R_q$. More generally, every rank in the range $r\le2q(q-3)$ and $r<R_q$ forces a large failure of the reduced Grassmannian section to span $\mathbb P(J)$: at least $R_q-r$ vector dimensions are absent from that span.

Equation (14) does not contradict the projective dimension lower bound $\dim X\ge t(n-t)-r$. A large subvariety of a Grassmannian can have a small Plücker span. Nor does (13) identify the scheme structures of its two linear sections. Nilpotent structure, embedded structure, and the directions of $J/J_{\mathrm{dec}}$ have not been removed.

## Family and image motion

The normalization (9) is regular on any smooth constant-rank family of nonzero actual classes satisfying (7). Choose a fixed linear lift from $H_\gamma^{q+1}$ to its cycle representatives. Over the family, $J$ is a vector subbundle and the primitive map in (5) varies regularly. The same reduced incidence and proper-image construction is now performed over the product of the smooth parameter variety with $\mathbb P(R^*)$. Its finite bijective image is birational to that normal base, so it is the graph of a relative section of $\mathcal O(1)$. This supplies the regular vector $u$ in (9).

There is a useful linear version. Fix $J=J_b$ satisfying (7), and let

$$
V_J=\{v\in H_\gamma^{q+1}:Jv=0\}.
$$

Every nonzero $v\in V_J$ has rank at most $r$. Its canonical representative is therefore defined. All decomposable multipliers of the fixed $J$ annihilate it literally. Uniqueness of the gauge from this common hyperplane-covering family then gives

$$
\boxed{
V_J\longrightarrow\operatorname{Ann}(\gamma)^{q+1}
\cap\operatorname{Ann}_E(J_{\mathrm{dec}})^{q+1},
\qquad v\longmapsto v^\circ,
\quad\text{linearly and injectively}.
}
\tag{15}
$$

This realizes the actual constant-kernel motion considered in [principal module rigidity](20261027-principal-module-rigidity-and-cyclic-extension.md) by one linear family of literal cycles after normalization. It does not bound the dimension of that family. In particular, neither the remaining span defect in (14) nor the moving-image part of the projected conormal is presently controlled by this descent.
