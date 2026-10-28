# Projective exclusion of the next fixed Cartan kernel

Date: 2026-10-28. Status: the actual quadratic Cartan potential is generically injective on every fixed invisible source subspace of dimension at most \(p+1\). The proof uses the sharp-component classification and the annihilating-functional transport exclusion. It does not strengthen the codimension bound for every individual source.

This is a new projective incidence argument. The same actual base and first layers are retained throughout; no finite exterior matrix, numerical rank certificate, or independent review campaign is used.

## Actual input

Put \(p=2s\ge4\). Fix the actual generic base and first layers on the common open supporting the following results:

* For every nonzero fixed \(k\in Z_{\mathrm{inv}}\), the zero locus of the actual homogeneous quadratic Cartan potential \(\mathcal P_k\) has codimension at least \(p\), by [global-section-cartan-codimension.md](global-section-cartan-codimension.md).
* Every irreducible codimension-\(p\) component is the linear subspace
  \[
  L_H=\{\tau:\tau_a|_H=0\},\qquad H\in\operatorname{Gr}(p,W^*),
  \]
  by [cartan-sharp-conormal.md](cartan-sharp-conormal.md).
* If \(\mathcal P_k\) vanishes on \(L_H\) and the decomposable volume functional \(\lambda_H\in\Lambda^pH\) satisfies
  \[
  \lambda_H(D)=\lambda_H(\alpha)=\lambda_H(\beta)=0,
  \]
  then \(k=0\), by the single-functional classification in [cartan-sharp-transport.md](cartan-sharp-transport.md) and [cartan-rankone-derivation.md](cartan-rankone-derivation.md).

Here \(\alpha,\beta\) are the critical components of the two fixed actual first layers. The last condition is independent of their representatives modulo \(D\), because \(\lambda_H(D)=0\).

Write

$$
\mathcal E=E_{p-1}\oplus E_p^2\oplus E_{p+1},
\qquad M=\dim\mathcal E,
$$

and let \(\mathcal C\) be the actual Cartan quotient. The map

$$
(k,\tau)\longmapsto\mathcal P_k(\tau)\in\mathcal C
$$

is linear in \(k\) and homogeneous quadratic in the actual omitted coefficient tuple \(\tau\).

All arguments may be made over an algebraic closure of the fixed coefficient field. The three inputs are uniform over nonzero sources and remain valid after that extension.

## Fixed-subspace theorem

**Theorem.** For every fixed subspace \(Z\subseteq Z_{\mathrm{inv}}\),

$$
\boxed{
\operatorname{rank}_{\mathrm{gen}}
\bigl[\mathcal P_\tau:Z\longrightarrow\mathcal C\bigr]
\ge\min\{\dim Z,p+1\}.}
\tag{1}
$$

In particular, \(\mathcal P_\tau|_Z\) is generically injective whenever \(\dim Z\le p+1\).

The case \(\dim Z\le p\) is already covered by the codimension theorem. It remains to prove injectivity for \(\dim Z=p+1\). The general rank statement then follows by selecting one fixed \((p+1)\)-dimensional subspace of \(Z\).

## The closed sharp-fiber incidence

Assume \(\dim Z=p+1\), and form

$$
Y=
\left\{
([k],H)\in
\mathbb P(Z)\times\operatorname{Gr}(p,W^*):
\mathcal P_k|_{L_H}=0
\right\}.
\tag{2}
$$

This is a closed projective variety. Indeed, the \(L_H\) form a vector bundle of constant rank \(M-p\) on the Grassmannian: restriction of the critical omitted form to \(H\) is surjective onto \(\Lambda^{p-1}H^*\), of dimension \(p\). Restricting \(\mathcal P_k\) to \(\operatorname{Sym}^2L_H\) gives a regular bundle map, linear in the projective source coordinate. Its zero locus is precisely (2).

For every fixed nonzero \(k\), the fiber \(Y_{[k]}\) is finite. Each of its \(H\)'s gives a linear subspace \(L_H\) of codimension \(p\) inside the zero locus of \(\mathcal P_k\). Since that zero locus has codimension at least \(p\), this \(L_H\) is an irreducible component. There are only finitely many components. Distinct \(H\)'s give distinct \(L_H\)'s, because their conormal spaces \(\Lambda^{p-1}H\) recover \(H\).

Consequently

$$
\boxed{\dim Y\le\dim\mathbb P(Z)=p.}
\tag{3}
$$

This finite-fiber fact is essential. No continuum of smaller linear subspaces inside a larger zero component is being counted: a larger zero component is prohibited by the fixed-source codimension bound.

## A moving evaluated kernel forces a full-dimensional support image

Suppose, toward a contradiction, that the generic evaluated map on \(Z\) is not injective. Its rank is at least \(p\) by the earlier codimension theorem, so its generic rank is exactly \(p\).

Consider

$$
I=\{([k],\tau)\in\mathbb P(Z)\times\mathcal E:
\mathcal P_k(\tau)=0\}.
$$

Over the generic omitted tuple its fiber is a single projective point. Thus an irreducible component \(I_0\) dominates \(\mathcal E\) and has dimension \(M\).

Every fiber over \([k]\) has dimension at most \(M-p\). Therefore the source image of \(I_0\) has dimension at least \(p\), and hence is dense in \(\mathbb P(Z)\). Its generic source fiber has dimension exactly \(M-p\). The sharp-component theorem identifies the components of that dimension with \(L_H\)'s.

Now let

$$
\widetilde Y=
\{([k],H,\tau):([k],H)\in Y,\ \tau\in L_H\}.
\tag{4}
$$

This is the total space of the rank-\((M-p)\) vector bundle \(L_H\) pulled back to \(Y\). Its projection to \(I\) is proper, because the extra Grassmannian parameter is projective. The image contains a dense part of \(I_0\), by the sharp-component classification, and therefore contains \(I_0\).

It follows that for some irreducible component \(Y_0\subseteq Y\), the corresponding part of (4) dominates \(\mathcal E\). Its dimension is \(\dim Y_0+M-p\), so (3) forces

$$
\dim Y_0=p.
$$

Let

$$
B=\operatorname{im}\left[
Y_0\longrightarrow\operatorname{Gr}(p,W^*)\right].
$$

It is a closed irreducible projective variety, since \(Y_0\) is projective. In fact,

$$
\boxed{\dim B=p.}
\tag{5}
$$

If \(\dim B=d<p\), the union of all \(L_H\) for \(H\in B\) would have dimension at most

$$
d+(M-p)<M.
$$

That union contains the omitted-coefficient image of (4), contradicting dominance. This is why a constant support, or any lower-dimensional support image, cannot account for a moving generic Cartan kernel.

## Three Plücker hyperplanes give the contradiction

Embed the Grassmannian by its Plücker map, so \(H\) corresponds to the line \([\lambda_H]\subset\Lambda^pW^*\). The three equations

$$
\lambda_H(D)=0,\qquad
\lambda_H(\alpha)=0,\qquad
\lambda_H(\beta)=0
\tag{6}
$$

cut out a projective linear subspace of codimension at most three. The support variety \(B\) has dimension \(p\ge4\). The projective dimension theorem therefore gives a point

$$
H_0\in B
$$

satisfying all three equations (6). No independence of these hyperplanes is needed; dependence or an equation vanishing identically only makes the intersection larger.

The proper surjective map \(Y_0\to B\) gives a point \(([k_0],H_0)\in Y_0\) above it. In particular \(k_0\ne0\), and closedness of (2) retains the full Cartan identity

$$
\mathcal P_{k_0}|_{L_{H_0}}=0.
$$

The annihilating-functional transport exclusion now gives \(k_0=0\), a contradiction.

This proves generic injectivity for \(\dim Z=p+1\), and hence (1).

## Consequence for the full second obstruction

The full exact second obstruction has homogeneous quadratic part \(\mathcal P_\tau\) and lower-degree terms. A nonzero maximal minor of the quadratic part is the highest homogeneous part of the corresponding full minor. It cannot be canceled by lower-degree terms. Therefore the same rank lower bound (1) holds for the full second obstruction on any fixed first-compatible subspace \(Z\).

In particular, if the first obstruction has rank below \(p\), its compatible kernel is the fixed space \(Z_c\) supplied by the actual constant-kernel lemma. The generic global section dimension is then at most

$$
\boxed{
\max\{0,\dim Z_c-(p+1)\}.}
\tag{7}
$$

For the next boundary \(h=\dim K_1=p+2\) with first rank \(r=1\), one has \(\dim Z_c=p+1\), so the second obstruction is generically injective. The moving first-kernel strata at ranks \(p\) and \(p+1\) require their separate arguments.

## Precise scope

The proof excludes a dominating projective family of sharp fibers. It does **not** show that an arbitrary fixed nonzero invisible source has zero-locus codimension at least \(p+1\). A sharp fiber with \(\lambda_H(D)\), \(\lambda_H(\alpha)\), or \(\lambda_H(\beta)\) nonzero has not been individually eliminated here.

The distinction matters: the projective source dimension and proper support projection force a family to meet the three annihilating hyperplanes, even when its generic member does not. All limits retain a nonzero projective source and the actual full Cartan boundary. No uniform bundle splitting or unproved coefficient-polynomial descent is used.
