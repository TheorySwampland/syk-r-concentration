# The third shadow first-line branch is excluded

Date: 2026-10-28. Status: the actual branch $\dim K=p+3$, first rank $p+2$, is excluded below, including dense source image and source images of codimension one or two. The lower first ranks at this source dimension remain separate, so no stronger unrestricted global bound is claimed.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, affine first constant, all four coefficient slots, generalized transports, and one global source are retained. The new geometric and carrier inputs are the saved [graded shadow theorem](graded-shadow-next-support.md), [small-codimension output theorem](global-section-small-codimension-output.md), and [common-response exclusion](global-section-joint-support-closure.md). No finite physical instance or numerical rank certificate is used.

## Actual first-line hypothesis

Put $p=2s\ge4$. Work over the fixed generic actual base and first-layer coefficient field. Let $K\subseteq K_1$ be a fixed source with

$$
\dim K=p+3,\qquad
\Phi_\tau=c+E_\tau,\qquad
\operatorname{rank}_{\mathrm{gen}}\Phi_\tau=p+2.
\tag{1}
$$

Suppose for contradiction that its generic first-kernel line has a global extension. Let $Y\subseteq\mathbb P(K)$ be the closure of that line's source image. The final section of [global-section-small-codimension-output.md](global-section-small-codimension-output.md) proves all of the following from (1) and the assumed globality:

* $Y$ is irreducible, spans $\mathbb P(K)$, and has dimension $p$, $p+1$, or $p+2$.
* The response is nonzero and has coefficient rank one at a generic point of $Y$.
* There is one fixed nonzero actual output $q$ such that, for every $k\in K$,

    $$
    \Gamma_k=q\otimes\lambda(k),\qquad
    c(k)=q\otimes b(k),
    \tag{2}
    $$

    where $\lambda$ is linear with all four graded coefficient-dual slots retained and $b:K\to W^*$ is linear.

The generic tuple $\lambda(k)$ on $Y$ has joint support dimension at most $p+2$. No such support bound is imposed away from $Y$.

Choose one actual representative $t$ of $q$. The unique generalized transports are defined on the whole fixed source by

$$
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda(k)(\theta)t.
\tag{3}
$$

They are linear in $k$ and $\theta$ and retain the same injective joint-column map $J$. Put

$$
Q_k(\theta)=F_\theta T_k(\theta),
\qquad r=\dim\lambda(K).
\tag{4}
$$

## A small coefficient image is already impossible

First suppose $2\le r\le p+1$. Consider the homogeneous first map on the fixed tuple space $L=\lambda(K)$. Every nonzero tuple has contraction rank at least $p$. Incidence over $\mathbb P(L)$ shows that this homogeneous map is generically injective if $r\le p$.

More explicitly, at a fixed nonzero tuple $\ell$, the equation $f_\ell(\tau)=0$ has codimension at least $p$. Thus the incidence has dimension at most $\dim\mathcal E+(r-1)-p$. For $r\le p$ its image cannot fill $\mathcal E$.

For $r=p+1$, failure of generic injection requires a stratum with dimension at least its contraction rank. The source has projective dimension $p$, and every positive rank is at least $p$. Consequently the rank-$p$ stratum must have full dimension $p$. Its closure is all of $\mathbb P(L)$, so every nonzero tuple in $L$ is pure critical and decomposable.

A linear space of decomposable critical forms is alpha or beta. In an alpha space write $\ell=\rho\wedge a$, with one fixed decomposable $(p-1)$-factor $\rho$. Modulo the support of $\rho$, its homogeneous first response is $\tau_a(\rho)\,a$. Since $a$ parametrizes $L$ injectively and $\tau_a(\rho)$ is a nonzero actual linear coefficient, the homogeneous map is generically injective here too.

The remaining possibility is a full beta space $L=\Lambda^pH$, $\dim H=p+1$. Compatibility on the spanning variety $Y$ makes $b(k)\in H$ for every $k\in K$, since the support of every response on $Y$ lies in $H$. The entire first map then has target $H$ and rank at most $p+1$, contradicting (1).

We have proved homogeneous first injection on $L$ in every surviving case with $2\le r\le p+1$. A polynomial global source, obtained by clearing scalar denominators, has a nonzero highest homogeneous part $k_d(\tau)$ in

$$
Z=\ker\lambda,\qquad
\dim Z=p+3-r\le p+1.
$$

This is a fixed invisible source space. Its highest second equation is the evaluated actual Cartan map $\mathcal P_{k_d(\tau)}(\tau)=0$. The [fixed-subspace Cartan theorem](cartan-fixed-subspace-incidence.md) makes that evaluated map generically injective on every fixed invisible space of dimension at most $p+1$. Hence $k_d=0$, a contradiction.

If $r=1$, write $\lambda(k)=\alpha(k)\lambda_0$ and let $S$ be the joint support of $\lambda_0$. Compatibility on $Y$ gives $b(K)\subseteq S$. Thus (1) and $\dim S\le p+2$ force $\dim S=p+2$.

Put $Z=\ker\alpha$. A nonzero kernel of $b|_Z$ would be a fixed first-compatible vector and hence the whole generic first line, contradicting generic global extension by fixed-cycle faithfulness. Therefore $b|_Z:Z\to S$ is an isomorphism. Let $j:S\to Z$ be its inverse, and choose $k_*$ with $\alpha(k_*)=1$ and $b(k_*)=0$. The complete first generator is

$$
k_\tau=k_*-j(f_{\lambda_0}(\tau)).
\tag{5}
$$

The highest global Cartan equation gives

$$
\mathcal P_{j(f_{\lambda_0}(\tau))}(\tau)=0.
$$

For each fixed nonzero $s\in S$, the same fixed-source potential therefore vanishes on the whole affine fiber $f_{\lambda_0}(\tau)=s$. The [graded affine-fiber projection](graded-shadow-next-support.md), equation (11), projects that fiber to

$$
\lambda_0(\theta)=s(v)
\quad\text{inside }\mathcal A_v
$$

for generic $v$. Choose also $s(v)\ne0$. The homogeneous quadratic $Q_{j(s)}$ vanishes on this nonzero affine hyperplane, so scaling makes it vanish on all of $\mathcal A_v$. Varying $v$ gives the fixed-cycle identity for $j(s)$, contradicting $j(s)\ne0$.

Thus the only remaining range is

$$
\boxed{r\ge p+2.}
\tag{6}
$$

## Every generic source on the image gives a homogeneous slice identity

Fix a generic $[k]\in Y$. Its complete first-compatible omitted fiber is the nonempty affine space

$$
\mathcal F_k=\{\tau:f_{\lambda(k)}(\tau)=-b(k)\}.
\tag{7}
$$

It meets the open where the first kernel is a line and that line is global. Consequently the exact second obstruction of this fixed $k$ vanishes on a dense open of (7), hence on the entire affine fiber. Its first correction on that fiber is the unique affine correction supplied by the same $J$.

Take the highest quadratic part in a translation direction $\sigma\in\ker f_{\lambda(k)}$. The genuine second equation supplies

$$
F_{v\sigma}T_k(v\sigma)=0
\quad\text{for every }v.
\tag{8}
$$

This is the affine-fiber leading extraction proved in [global-section-joint-support-closure.md](global-section-joint-support-closure.md). It uses the full first line and the same fixed source; it does not assume dominance of a homogeneous first-kernel map.

The generic double-contraction theorem in [graded-shadow-next-support.md](graded-shadow-next-support.md), equations (8)--(11), applies to $\lambda(k)$ on $Y$. For generic $v$, it turns (8) into

$$
\boxed{Q_k(\theta)=0
\quad\text{if }\theta\in\mathcal A_v
\text{ and }\lambda(k)(\theta)=0.}
\tag{9}
$$

After choosing a generic $v$, this holds for all $k$ in one dense open of $Y$. The open can depend on $v$; the remaining argument takes $v$ fixed until polynomial extension at the end.

## A hyperplane section lemma with a small base locus

**Lemma.** Let $Y\subseteq\mathbb P(K)$ be irreducible and spanning, and let $U\subseteq K^*$ be a linear system whose projective base locus has intersection with $Y$ of codimension at least two. For a general $\ell\in U$, the reduced hyperplane section $Y\cap\{\ell=0\}$ spans the hyperplane $\{\ell=0\}$.

**Proof.** Normalize $Y$. Its normalization is projective and finite over $Y$, so the pulled-back linear system still has no divisorial base locus. A general member has a reduced divisor: away from the base locus this is the elementary generic-reducedness part of Bertini in characteristic zero. One may see it from the universal hyperplane incidence, which is a projective bundle over the base-point-free open; generic smoothness makes its general fiber reduced at every generic divisor point. There is no divisor in the base locus to contribute a fixed multiplicity.

Suppose another linear form $m\in K^*$ vanishes on the reduced section. On the normalization, its divisor contains the reduced divisor of $\ell$. Hence $m/\ell$ has no divisorial pole. Normality extends this rational function regularly across codimension two; projectivity and irreducibility make it constant. Thus $m-a\ell$ vanishes on all of $Y$ for a scalar $a$. Since $Y$ spans $\mathbb P(K)$, the linear forms themselves satisfy $m=a\ell$. This proves the spanning assertion. $\square$

The same general member has no component contained in any prescribed proper closed subset of $Y$ unless that subset contains a divisorial base component. Therefore an identity known on a fixed dense open of $Y$ extends to every component of its general reduced hyperplane section in this situation.

## The actual vector-slice linear system has no divisorial base

For generic $v$, the restriction map

$$
L\longrightarrow\mathcal A_v^*,
\qquad\ell\longmapsto\ell|_{\mathcal A_v},
$$

has rank at least $\min\{r,p\}$. Indeed, every nonzero graded tuple in $L$ has vector-annihilator codimension at least $p$. Incidence over $\mathbb P(L)$ shows that the kernel of restriction for generic $v$ has dimension at most $\max\{0,r-p\}$.

By (6), the linear system

$$
U_v=\{\lambda(-)(\theta):\theta\in\mathcal A_v\}
\subseteq K^*
$$

therefore has dimension at least $p$. Its projective base locus $B_v$ has

$$
\dim B_v\le(p+3)-p-1=2.
\tag{10}
$$

On the other hand $\dim Y\ge p\ge4$. Thus $B_v\cap Y$ contains no divisor of $Y$, and the preceding lemma applies.

For generic $\theta\in\mathcal A_v$, put

$$
H_\theta=\{k:\lambda(k)(\theta)=0\}\subset K.
$$

Equation (9) makes the linear map $Q_{(-)}(\theta):K\to\bar T$ vanish on a dense open of every component of $Y\cap\mathbb P(H_\theta)$. The lemma makes this section span $\mathbb P(H_\theta)$, so that linear map vanishes on all of $H_\theta$. Consequently it is proportional to the row $\lambda(-)(\theta)$.

## One common coefficient response on the entire source

The preceding proportionality gives a rational coefficient response $\mathcal R_v(\theta)$ with

$$
Q_k(\theta)=\lambda(k)(\theta)\mathcal R_v(\theta)
\quad(k\in K,\ \theta\in\mathcal A_v).
\tag{11}
$$

It is actually linear and polynomial in $\theta$. Choose two source vectors whose restricted functionals $\ell_1,\ell_2$ are linearly independent, possible since $\dim U_v\ge p$. The polynomial relation

$$
\ell_2 Q_{k_1}-\ell_1 Q_{k_2}=0
$$

and coprimality of the two linear forms show, coordinate by coordinate in the target, that $Q_{k_1}$ is divisible by $\ell_1$. Its quotient is linear and equals the quotient of every other row. This proves (11) as a polynomial identity for all $k$.

The responses glue on raw vector-slice intersections. Choose a nonzero tuple $\lambda(k_0)$. A nonzero component has degree at least $p$, so its double contraction by a generic pair $v,w$ is nonzero. On the corresponding intersection, (11) for $k_0$ forces $\mathcal R_v=\mathcal R_w$. Choosing a generic basis of vectors and assigning each exterior monomial its value from any containing slice gives one coefficient-linear map $\mathcal R$ on all four raw slots. The intersections with those basis slices span any further generic vector slice, so polynomial continuation gives

$$
\boxed{F_\theta T_k(\theta)
=\lambda(k)(\theta)\mathcal R(\theta)
\quad\text{for every }k\in K
\text{ on every common-vector coefficient slice}.}
\tag{12}
$$

The extension from $Y$ to all of $K$ used the spanning hyperplane sections. It did not replace a proper global image by a dense one, or infer arbitrary mixed-input equations merely from common-vector tests.

## The actual common-response contradiction

The reusable common-response exclusion in [global-section-joint-support-closure.md](global-section-joint-support-closure.md) applies directly to (3) and (12). Its hypotheses after (12) require no common support, no decomposability of $\lambda(k)$, and no density of a homogeneous kernel image.

That theorem first makes every component of $\mathcal R$ an actual fixed multiplier, using the available carrier theorem and its nested-carrier propagation from any active coefficient slot. The resulting common gauge makes every transport pure critical. An active noncritical response then contradicts the paired noncritical-input equations. If all responses are critical, the critical product theorem gives an injective linear family of conformal symplectic derivations on $K$, contradicted by the actual rank-one derivation-family exclusion. The same fixed base and first layers enter every step.

Thus (12) is impossible. Together with the small-image cases, this proves:

**Theorem.** On the common actual generic coefficient open, no fixed source $K\subseteq K_1$ of dimension $p+3$ with generic first rank $p+2$ has a generic global kernel section.

The proof covers all three possible source-image dimensions in (9), not only the dense case. It does not exclude first ranks $1$, $p$, or $p+1$ on the full $K_1$ of dimension $p+3$, and it does not improve the saved unrestricted global bound without those remaining branches.

No RESULT edit or commit was made.
