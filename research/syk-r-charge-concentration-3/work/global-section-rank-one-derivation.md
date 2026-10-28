# Exclusion of an actual linear family of rank-one derivation defects

Date: 2026-10-28. Status: the uniform active-carrier incidence theorem, the projective family lemma, and exclusion of the complete derivation family left by the full beta boundary are proved below. The argument is new and has not received a separate independent review. It treats every conformal symplectic Jordan type, including nilpotent and resonant derivations. No assertion is made that a single arbitrary derivation with an arbitrary rank-one defect is excluded.

The unit [entry](../ENTRY.md) was reread in full. This proof uses the accepted simultaneous one-carrier theorem and the exterior Lie-action rank bound already proved in [global-section-derivation-closure.md](global-section-derivation-closure.md). It does not use finite physical parameter enumeration or numerical exterior rank certificates.

## Actual coefficient statement

Put

$$
p=2s\ge4,\qquad N=3p+2,\qquad E=\Lambda W,
\qquad D=L_W^{p/2},
$$

$$
V=E_p/\mathbb CD,\qquad T=E_{2p}/DE_p,
\qquad\bar T=T/CZ.
$$

The base $C$ is the actual four-channel base. The critical first-layer forms $\alpha,\beta\in V$ are independent actual coefficient slots.

**Theorem.** There is one nonempty Zariski open of the actual base and critical coefficient pair with the following property. There do not exist

* a linear subspace $\Delta\subseteq\mathfrak{csp}(W)$ with $\dim\Delta\ge2$;
* a linear map $\ell:\Delta\to E_p^*$; and
* vectors $t_0,t_1\in\bar T$

such that, for every $\delta\in\Delta$ and $\theta\in E_p$,

$$
\boxed{
\delta(\alpha\theta)=-\ell(\delta)(\theta)t_0,
\qquad
\delta(\beta\theta)=-\ell(\delta)(\theta)t_1
\quad\text{in }\bar T.
}
\tag{1}
$$

The same coefficient open works for all such spaces and maps simultaneously. Neither decomposability nor injectivity of $\ell$ is needed. The theorem does not regard the quotient $CZ$ as an independent target subspace.

## Active invariant carriers

For a $p$-plane $L\subset W$ and a nonzero generator $\theta_L\in\Lambda^pL$, write

$$
V_L=\theta_LE_p\subset T.
$$

A derivation $\delta\in\mathfrak{csp}(W)$ preserving $L$ preserves this carrier. Call the pair $(\delta,L)$ active when its induced action on $V_L$ is nonzero.

The simultaneous theorem (16) in [carrier-source-incidence.md](carrier-source-incidence.md) supplies one nonempty actual base open on which

$$
\boxed{CZ\cap V_L=0\quad\text{for every }L\in\operatorname{Gr}(p,W).}
\tag{2}
$$

The carrier is allowed to depend on the derivation. The simultaneous quantifier in (2) is essential.

The exact critical carrier calculation gives

$$
V_L\cong\Lambda^p(W/L)/\mathbb C\overline D.
\tag{3}
$$

Indeed, $\theta_LE_p\cap DE_p=\mathbb C D\theta_L$ follows by wedging with every vector of $L$ and using the central isomorphism $D:E_{p+1}\to E_{2p+1}$. The line in (3) is nonzero and invariant.

Let $Q=W/L$ and $\lambda=\operatorname{tr}(\delta|_L)$. The raw action inducing the carrier action is

$$
\rho_p(\delta_Q)+\lambda I
=\rho_p\left(\delta_Q+\frac\lambda pI_Q\right)
\quad\text{on }\Lambda^pQ,
\tag{4}
$$

where $\dim Q=2p+2$. The elementary rank bound from the derivation-closure note says that a nonzero exterior Lie action on this space has rank at least $\binom{2p}{p-1}$: a nonscalar matrix degenerates by conjugation and scaling to a rank-one nilpotent, whose action replaces one exterior factor; a nonzero scalar acts invertibly. Quotienting by the one invariant line in (3) loses at most one rank. Consequently every active pair satisfies

$$
\boxed{
\operatorname{rank}(\delta|_{V_L})
\ge R_p:=\binom{2p}{p-1}-1.
}
\tag{5}
$$

This applies to every active invariant carrier, not only to a specially chosen carrier for each derivation.

## The incidence has no extra Grassmannian dimension

Consider

$$
\mathfrak I=
\{([\delta],L)\in\mathbb P\mathfrak{csp}(W)\times\operatorname{Gr}(p,W):
\delta L\subseteq L\}.
\tag{6}
$$

**Lemma.** One has

$$
\boxed{\dim\mathfrak I
=d_p:=\dim\mathbb P\mathfrak{csp}(W)
=\frac{(3p+2)(3p+3)}2.}
\tag{7}
$$

**Proof.** The symplectic group has finitely many orbits on $\operatorname{Gr}(p,W)$, classified by the rank of the restricted symplectic form. This follows directly by extending a symplectic basis of its nondegenerate part and an isotropic basis of its radical to a Darboux basis of $W$.

On an orbit of dimension $e$, the stabilizer Lie algebra in $\mathfrak{sp}(W)$ has dimension $\dim\mathfrak{sp}(W)-e$. Adding the scalar endomorphisms gives the conformal symplectic stabilizer. Its projectivization therefore has dimension $\dim\mathfrak{sp}(W)-e$. The incidence over that orbit has dimension $e+\dim\mathfrak{sp}(W)-e=d_p$. Taking the finite union proves (7). $\square$

The same upper bound holds for the open subset $\mathfrak I_{\mathrm{act}}$ of active pairs.

## A uniform generic exclusion on every active carrier

Fix a base satisfying (2). For an active pair, multiplication $V\to V_L$, $\alpha\mapsto\alpha\theta_L$, is surjective. Thus

$$
\alpha\longmapsto\delta(\alpha\theta_L)\in\bar T
$$

has rank exactly $\operatorname{rank}(\delta|_{V_L})$: the final projection is injective on $V_L$ by (2). The two equations

$$
\delta(\alpha\theta_L)=0,
\qquad\delta(\beta\theta_L)=0
\tag{8}
$$

therefore impose at least $2R_p$ independent conditions on the actual pair $(\alpha,\beta)$.

The uniform scalar inequality already proved in the derivation-closure note is

$$
\boxed{2R_p>d_p\qquad(p\ge4).}
\tag{9}
$$

For clarity, the starting closed expressions give $2(\binom83-1)=110>105$. The successive binomial ratio is greater than three, while $d_{p+1}/d_p<2$ for $p\ge4$, so the strict inequality persists uniformly. These are inequalities in formulas, not exterior-instance computations.

By (7)--(9), the incidence of active pairs satisfying (8) has dimension at most

$$
2\dim V-2R_p+d_p<2\dim V.
$$

Its image in $V^2$ consequently has proper Zariski closure. The active incidence need not be proper for this argument; its dimension and the dimension of its image closure are sufficient. Removing that closure gives a nonempty coefficient open on which

$$
\boxed{
\delta L\subseteq L,\quad \delta|_{V_L}\ne0
\quad\Longrightarrow\quad
\bigl(\delta(\alpha\theta_L),\delta(\beta\theta_L)\bigr)\ne(0,0).
}
\tag{10}
$$

All bounds are uniform over the base open (2). Applying the same incidence in the joint base-pair parameter space gives one nonempty actual coefficient open satisfying (10). It can be intersected with the inherited coefficient opens.

## Exact description of the inactive carrier

The next lemma prevents the projective argument from placing all its zeros on carriers where the derivation action is already zero.

**Lemma.** For a nonzero conformal symplectic derivation preserving $L$,

$$
\boxed{
\delta|_{V_L}=0
\quad\Longleftrightarrow\quad
\delta\in\mathfrak{sp}(W)\ \text{and}\ \operatorname{im}\delta\subseteq L.
}
\tag{11}
$$

**Proof.** If the carrier action is zero, the raw operator (4) has rank at most one. The exterior Lie-action bound is greater than one for every nonzero such operator, so (4) is zero. Hence $\delta_Q=cI_Q$ and $\operatorname{tr}(\delta|_L)=-pc$.

Put $n=\delta-cI_W$. Then $\operatorname{im}n\subseteq L$ and $\operatorname{rank}n\le p<N/2$. The conformal scalar of $n$ must be zero. Otherwise its kernel would be isotropic: for $u,v\in\ker n$, the conformal symplectic identity forces the symplectic pairing of $u,v$ to vanish. But $\dim\ker n\ge N-p>N/2$, which is impossible for an isotropic subspace. Thus $n\in\mathfrak{sp}(W)$ and $\operatorname{tr}n=0$.

Since $n$ induces zero on $W/L$, one has $\operatorname{tr}(n|_L)=0$. Therefore $\operatorname{tr}(\delta|_L)=pc$, while the first paragraph gave $-pc$. Characteristic zero gives $c=0$, proving the forward implication. Conversely, if $\delta\in\mathfrak{sp}(W)$ and its image is contained in $L$, its quotient action and its trace on $L$ are both zero. Equation (4) then gives zero carrier action. $\square$

## A projective linear family must have an active zero

**Lemma.** Let $\Delta\subseteq\mathfrak{csp}(W)$ have dimension at least two, and let $\ell:\Delta\to E_p^*$ be linear. There are $0\ne\delta\in\Delta$ and an invariant $p$-plane $L$ such that

$$
\boxed{\ell(\delta)(\theta_L)=0,
\qquad\delta|_{V_L}\ne0.}
\tag{12}
$$

**Proof if an inactive carrier occurs.** Suppose some nonzero $\delta\in\Delta$ has an inactive invariant carrier. By (11), it lies in $\mathfrak{sp}(W)$ and has rank $1\le r\le p$. Every plane in

$$
Y=\operatorname{Gr}(p,\ker\delta)
$$

is invariant, and $Y$ is positive-dimensional because $\dim\ker\delta=N-r\ge2p+2$.

If $\operatorname{im}\delta\not\subseteq\ker\delta$, no member of $Y$ is inactive. Otherwise the inactive locus in $Y$ consists of planes containing the fixed $r$-dimensional image. Its codimension is

$$
\boxed{r(N-r-p)=r(2p+2-r)\ge2.}
\tag{13}
$$

The equation $\ell(\delta)(\theta_L)=0$ is a Plücker hyperplane section of $Y$. It is either all of $Y$, or a nonempty divisor, because the Plücker line bundle is ample on this positive-dimensional projective Grassmannian. In either case its zero locus cannot be contained in the inactive subset of codimension at least two. This gives (12).

**Proof if no inactive carrier occurs.** Consider the closed projective incidence

$$
\mathfrak I_\Delta=
\{([\delta],L)\in\mathbb P\Delta\times\operatorname{Gr}(p,W):
\delta L\subseteq L\}.
$$

Every complex endomorphism has an invariant subspace of each dimension, by an invariant full flag. Therefore this incidence surjects onto $\mathbb P\Delta$ and has a positive-dimensional irreducible component. By the case assumption, every point of it is active.

The function $\ell(\delta)(\theta_L)$ is a section of the restriction of

$$
\mathcal O_{\mathbb P\Delta}(1)\boxtimes
\mathcal O_{\operatorname{Gr}(p,W)}(1).
$$

This line bundle is ample, by the Segre and Plücker embeddings. Its restriction to the positive-dimensional projective component cannot have a nowhere-zero section: such a section would trivialize it, whereas an ample line bundle has positive degree on a projective curve in that component. Hence it has a zero. That zero is active, proving (12). $\square$

## Exclusion of the actual family

Choose the actual base and pair on the open (10). If (1) held for a family of dimension at least two, the projective family lemma would supply an active invariant carrier with $\ell(\delta)(\theta_L)=0$. Both right sides of (1) would then vanish at $\theta_L$, contradicting (10). This proves the theorem.

The argument does not require a choice of invariant carrier varying algebraically with $\delta$. The incidence dimension handles all such carriers simultaneously, and the projective lemma only establishes existence of an active zero. It also does not assume that generic members of the derivation family are semisimple.

## Application to the remaining full beta branch

The exact [carrier-gauge reduction](global-section-carrier-gauge.md) gives, on a putative surviving full beta branch, an injective linear map

$$
K\longrightarrow\mathfrak{csp}(W),\qquad k\longmapsto\delta_k,
\qquad\dim K=p+1,
$$

and an isomorphism $\lambda:K\to\Lambda^pH\subset E_p^*$. With the same actual base and the same representative of the nonzero quotient class $q$, it gives

$$
\delta_k(\alpha\theta)=-\lambda_k(\theta)t_0,
\qquad
\delta_k(\beta\theta)=-\lambda_k(\theta)t_1.
$$

Set $\Delta=\delta(K)$ and transport $\lambda$ to the linear map $\ell$ on $\Delta$. Since $p+1\ge2$, this is precisely the forbidden family (1). Thus

$$
\boxed{\text{The full beta moving-first-kernel boundary has no generic global survivor.}}
\tag{14}
$$

This closes the rank-one derivation defect left open by the carrier-gauge note. It retains the entire actual base and all original coefficient slots; the new good open depends only on the base and the critical coefficient pair and pulls back to a nonempty full coefficient open. The conclusion concerns the specified minimal remaining line-kernel boundary, not an unrestricted universal RC theorem.
