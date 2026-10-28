# Closure of the first-rank p+1 branch with two first-compatible directions

Date: 2026-10-28. Status: the volume-shadow prolongation lemma, the hypersurface-cycle upgrade, and the complete fixed-source exclusion below are proved. The argument applies to any fixed actual $(p+3)$-dimensional subspace of $K_1$, with generic first rank $p+1$. It distinguishes the first image from the global image throughout. The new derivations have not received a separate independent review.

The unit [entry](../ENTRY.md) was reread in full. The actual shared base, all coefficient slots, affine constant term, unique paired lifts, and full Cartan equation are retained. No finite physical parameter enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## Fixed source and accepted input

Put $p=2s\ge4$. Let $K\subseteq K_1$ be a fixed subspace over the field of the generic actual base and first layers, with

$$
\dim K=p+3,\qquad
\Phi_\tau=\mathsf c+E_\tau,
\qquad\operatorname{rank}_{\mathrm{gen}}\Phi_\tau=p+1.
\tag{1}
$$

Thus its generic first-compatible space has dimension two. The global restriction space is a subspace of it, determined by the exact second Cartan obstruction.

We use the following completed uniform inputs on the same actual coefficient open.

* Every nonzero first free response has rank at least $p$, and a coefficient response of rank at least two has shadow at least $2p-1>p+1$.
* The evaluated quadratic Cartan map is generically injective on every fixed invisible source subspace of dimension at most $p+1$, by [cartan-fixed-subspace-incidence.md](cartan-fixed-subspace-incidence.md).
* The fixed-source first-rank-$p$ and first-rank-$(p+1)$ exclusions at source dimension $p+2$ are proved in [global-section-rank-p-closure.md](global-section-rank-p-closure.md) and [global-section-next-shadow.md](global-section-next-shadow.md). The earlier $p+1$-source boundary exclusion is also available.
* The pointwise graded support and vector-fiber statements are proved in [graded-shadow-next-support.md](graded-shadow-next-support.md). The common-response exclusion and propagation of an actual multiplier from any active slot are proved in [global-section-joint-support-closure.md](global-section-joint-support-closure.md).

**Theorem.** Under (1), there is no generic actual global kernel section with line value in $K$.

## The global line and its span

Suppose a generic global intersection were nonzero. Its dimension is at most one. Otherwise choose a fixed generic $(p+2)$-plane $L\subset K$ for which the restricted first rank remains $p+1$ and the global intersection is nonzero. Such fixed slices exist by the Grassmannian minor argument used in [global-section-rank-stratum-bound.md](global-section-rank-stratum-bound.md). The restricted first kernel would be a global line, contradicting the saved next-shadow slice exclusion.

Write $Y\subseteq\mathbb P(K)$ for the irreducible closure of this generic global line's image. It spans $K$. Indeed, if its fixed span $L$ were proper, then $\dim L\le p+2$. Its restricted first kernel has dimension one or two, since it contains the global line and lies in the full two-dimensional first kernel. If its first rank is below $p$, the constant-first-kernel lemma makes that kernel fixed, and the fixed Cartan theorem excludes it. The remaining ranks are $p$ or $p+1$, covered by the saved fixed-source exclusions in the preceding paragraph, including the earlier $p+1$-source case. Thus a proper span is impossible.

These arguments use fixed actual subspaces only. No whole-$K_1$ coefficient-plane theorem or raw coefficient-derivative closure of a slice is invoked.

## The first image and one common actual output

Let $Y_F$ be the closure of the projective image of the full first-compatible space. Its incidence is a projective-line bundle over the maximal-rank omitted open, of dimension $\dim\mathcal E+1$. If its generic source were invisible to all free directions, the complete first kernel would be a fixed two-dimensional space and the fixed Cartan theorem would already give a contradiction.

Otherwise the constant-rank derivative identity puts $\operatorname{im}E_k$ inside the rank-$(p+1)$ first image. The positive-rank floor gives a generic free rank

$$
m_F\in\{p,p+1\}.
$$

The source fiber of first compatibility is affine of codimension $m_F$. The incidence dimension therefore gives

$$
\boxed{\dim Y_F=m_F+1\in\{p+1,p+2\}.}
\tag{2}
$$

The global image lies in $Y_F$ and spans $K$, so $Y_F$ spans $K$ as well. On its generic source the coefficient response has rank one, since a rank-two response would have shadow larger than $p+1$.

Adjoin the constant first columns to the coefficient response:

$$
\widetilde\Gamma_k=(\Gamma_k,\mathsf c(k)).
$$

It has rank one on $Y_F$. The tangent lemma in [global-section-small-codimension-output.md](global-section-small-codimension-output.md), specialized to codimension one, says that either its entire linear image has rank at most one, or that image has dimension at most four. The specialization follows from the same proof: the quotient of the tangent space has dimension at most one, so both essential tensor factors have dimension at most two.

The second alternative would leave a fixed joint kernel of dimension at least $(p+3)-4=p-1\ge3$, contained in every first kernel. This contradicts first corank two. Thus the augmented image has rank at most one throughout $K$.

If it has a common column factor, the first family is $Q(k)\otimes(b_0+f_{\lambda_0}(\tau))$ and its generic two-dimensional kernel is fixed, already excluded. Hence there is one common actual output

$$
\boxed{\Gamma_k=q\otimes\lambda(k),\qquad
\mathsf c(k)=q\otimes b(k),\qquad q\ne0.}
\tag{3}
$$

All four coefficient-dual slots are retained in $\lambda$. Choose one representative $t$ of $q$ and define the full generalized transports

$$
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda(k)(\theta)t.
\tag{4}
$$

They are linear in $k,\theta$, use the same injective $J$, and kill every ineffective input. The actual identities also give $\lambda(k)(a)=\lambda(k)(b)=0$.

## Only a volume-type tuple occurs on the generic global image

If $m_F=p$, the generic tuple on $Y_F$ is pure critical and decomposable. Every noncritical component is linear in $k$ and vanishes on the spanning $Y_F$, hence vanishes on all $K$. The generic nonzero tuple on $Y$ is therefore a critical volume on a $p$-dimensional support.

If $m_F=p+1$, then $Y_F=\mathbb P(K)$. Every tuple has shadow at most $p+1$, and a generic one has a nonzero odd component. The pure critical locus is a proper linear subspace of $K$, so the spanning $Y$ is not contained in it. Its generic tuple has joint support $U$ of dimension $p+1$ and an odd component which is a nonzero volume on $U$.

Thus for generic $[k]\in Y$, its graded tuple is supported on an $m$-plane and has a volume component of degree $m$, where

$$
\boxed{m=m_F\in\{p,p+1\}.}
\tag{5}
$$

Its complete first-compatible omitted fiber has codimension $m$. The global line gives a rational map from the omitted open to $Y$, so its generic source fiber has dimension $\dim\mathcal E-\dim Y$. Comparing with the first fiber and using $Y\subseteq Y_F$ gives

$$
\boxed{\dim Y\in\{m,m+1\}.}
\tag{6}
$$

The global locus inside a generic fixed-source first fiber therefore has codimension zero or one. The latter case is not identified with the entire first fiber.

## A volume-shadow prolongation lemma

Let $\lambda$ be any tuple supported on an $m$-plane $U\subset W^*$ with a nonzero volume component $\Omega\in\Lambda^mU$, where $m\ge3$. Let

$$
N=\partial\lambda=\{\iota_w\lambda:w\in W\}\subseteq\mathcal E^*.
$$

**Lemma.** If a tuple $\mu\in\mathcal E^*$ satisfies

$$
\iota_v\mu\in\iota_vN\quad\text{for generic }v\in W,
$$

then $\mu\in N$.

**Proof.** In the volume slot, every contraction of $\mu$ lies in $\Lambda^{m-2}U$. Hence that component of $\mu$ lies in $\Lambda^{m-1}U$: a component with a factor outside $U$ would retain such a factor in some contraction. This uses $m-1\ge2$.

Write this component as $\iota_{w_0}\Omega$ and subtract $\iota_{w_0}\lambda$ from $\mu$. Its volume-slot component is now zero. For generic $v$, the assumed relation writes the remaining contraction as $\iota_v\iota_w\lambda$, with $\iota_v\iota_w\Omega=0$. The projected vectors $v,w$ on $U^*$ are therefore proportional. Since every component of $\lambda$ is supported on $U$, all components of $\iota_v\iota_w\lambda$ are zero. Thus every generic contraction of the remaining tuple is zero, and the tuple itself is zero. $\square$

## A quadratic cycle cannot have a hypersurface zero on the free fiber

Put $F=N^\perp=\ker f_\lambda$. Consider any vector-valued homogeneous quadratic collection $Q_v(\tau)$, polynomial in $v$, such that each $Q_v$ factors through the actual raw map $\rho_v(\tau)=v\tau$.

**Lemma.** If the common zero locus of $Q_v|_F$ contains a hypersurface in $F$, then

$$
\boxed{Q_v|_F=0\quad\text{for every }v.}
\tag{7}
$$

**Proof.** Take an irreducible hypersurface in the common zero locus and a general smooth point on it. Let $\mu$ lift its nonzero conormal to $\mathcal E^*/N$. Every scalar differential of $Q_v$ at that point lies in $\operatorname{ann}(\ker\rho_v)$, and its restriction to $F$ is a scalar multiple of the conormal.

If any restricted differential is nonzero, polynomial dependence makes this occur for generic $v$. Then $\mu\in N+\operatorname{ann}(\ker\rho_v)$ for generic $v$, or equivalently $\iota_v\mu\in\iota_vN$. The preceding lemma forces $\mu\in N$, contradicting its nonzero conormal class. Thus every restricted cycle gradient is zero at a general point of the hypersurface.

Since these gradients are linear in $\tau$, their common radical $R\subseteq F$ is a linear subspace containing that hypersurface. Hence $\operatorname{codim}_F R\le1$. Symmetry of each polarized quadratic makes every gradient value annihilate $R$. If the codimension is zero, (7) follows. If it is one, all restricted gradients everywhere lie in one fixed conormal line $R^\perp$. Applying the same prolongation lemma to a lift of that line forces every gradient to vanish again. Homogeneous quadraticity gives (7). $\square$

The statement is about the cycles. It does not identify a cycle with a Cartan boundary.

## The full Cartan equation now gives a whole linear-fiber cycle

Fix a generic source $k\in Y$ and its affine first fiber

$$
\mathcal F_k=\{\tau:f_{\lambda(k)}(\tau)=-b(k)\}.
$$

On this fiber the genuine first correction is unique and affine in its translation variables. The complete second obstruction is polynomial of degree at most two. Its homogeneous quadratic part is the actual potential associated with $T_k$ on $F_k=\ker f_{\lambda(k)}$, and its cycle is

$$
Q_{k,v}(\sigma)=F_{v\sigma}T_k(v\sigma).
\tag{8}
$$

If $\dim Y=m$, the global locus is dense in the whole affine first fiber by (6); the full second equation vanishes there, so (8) is zero on $F_k$.

If $\dim Y=m+1$, its closure has a hypersurface component in that affine fiber. Unless all second coordinates are zero already, an irreducible equation of that hypersurface divides every coordinate of the full second matrix column restricted to the fiber. Its leading homogeneous part consequently divides every homogeneous quadratic coordinate, including their cycles. Their common zero set on $F_k$ contains a hypersurface. The lemma (7), with the volume-type tuple from (5), forces the same conclusion.

Thus in both cases,

$$
\boxed{F_{v\sigma}T_k(v\sigma)=0
\quad(\sigma\in F_k,\ v\in W)
\quad\text{for generic }k\in Y.}
\tag{9}
$$

This is where the genuine codimension-one global condition is used. It has not been replaced by density of the first image.

## Elimination of two or three coefficient functionals

Put $r=\dim\lambda(K)$. If $r=2$ or $3$, the homogeneous free map on the fixed tuple space $\lambda(K)$ is generically injective. Every nonzero tuple has contraction rank at least $p$, while its projective source has dimension $r-1<p$; the corresponding zero incidence cannot dominate the omitted space.

Clear denominators of a generic global source. The highest nonzero homogeneous source then belongs to the fixed space $Z=\ker\lambda$, because its homogeneous first image is zero. Here

$$
\dim Z=p+3-r\le p+1.
$$

Its highest second equation is the evaluated actual Cartan equation on $Z$. The fixed-subspace Cartan theorem is generically injective on this space, a contradiction. The value $r=0$ is already incompatible with the nonzero generic first response.

## A mixed zero fiber is faithful for an invisible source

The scalar-image case $r=1$ needs one additional actual observation. Let $\lambda_0$ be a fixed mixed volume-type tuple of support $p+1$ satisfying the actual ineffective-input and pencil annihilations. If $0\ne z$ is invisible, then

$$
\boxed{\mathcal P_z\text{ cannot vanish on }
\ker f_{\lambda_0}.}
\tag{10}
$$

Indeed, the volume-slice projection turns such vanishing into divisibility of $F_\theta T_z(\theta)$ by $\lambda_0(\theta)$ on every generic common-vector slice. Its linear quotients glue, using the nonzero double contraction of the same fixed tuple on generic pairwise slice intersections. This gives one raw linear map $\mathcal R$ with $Q_z(\theta)=\lambda_0(\theta)\mathcal R(\theta)$ on those slices.

The multiplier argument from [global-section-joint-support-closure.md](global-section-joint-support-closure.md) applies to this one map as well: any active slot propagates its carrier condition to every inactive slot, so $\mathcal R(\theta)=F_\theta w$. Gauge $T'_z=T_z-\lambda_0\otimes w$. The actual ineffective-input annihilations retain its descent, and product factorization makes it pure critical.

Since $\lambda_0(a)=\lambda_0(b)=0$, both endpoints are pure critical. Evaluate its paired equation on an active odd slot of $\lambda_0$. Both the pure critical transport and endpoint evaluations are zero, so $\lambda_{0,h}(\theta_h)Jw=0$. Hence $Jw=0$ and $w=0$. The original transport now has every common-vector cycle zero, contradicting fixed-cycle faithfulness of $z$. This proves (10).

## One coefficient functional is also excluded

If $r=1$, write $\lambda(k)=\alpha_0(k)\lambda_0$. Let $S$ be the joint support of $\lambda_0$. Compatibility on the spanning first image forces $b(K)\subseteq S$, so the first rank $p+1$ rules out $\dim S=p$. Thus $S$ has dimension $p+1$ and $\lambda_0$ is mixed with an active odd component.

Let $Z=\ker\alpha_0$, of dimension $p+2$. If $b|_Z$ is not onto $S$, its kernel has dimension at least two and is the whole generic first kernel, already excluded. Otherwise let $z_0$ span its one-dimensional kernel, choose $j:S\to Z$ with $b\circ j=\operatorname{id}$, and normalize $k_*$ by $\alpha_0(k_*)=1$, $b(k_*)=0$. The complete first kernel is

$$
\operatorname{span}\{z_0,k_*-j(f_{\lambda_0}(\tau))\}.
$$

The full column $\Theta_\tau(z_0)$ is primitive, because its leading quadratic potential has zero-locus codimension at least $p$. Generic globality consequently gives a polynomial cancellation

$$
\Theta_\tau(k_*-j(f_{\lambda_0}(\tau)))
=(a_0+\ell(\tau))\Theta_\tau(z_0),
$$

where $\ell$ is linear. The highest equation is

$$
\mathcal P_{j(f_{\lambda_0}(\tau))}(\tau)
+\ell(\tau)\mathcal P_{z_0}(\tau)=0.
$$

On $F=\ker f_{\lambda_0}$, the first term is zero. By (10), $\mathcal P_{z_0}|_F$ is nonzero, so $\ell|_F=0$ and $\ell=L\circ f_{\lambda_0}$ for a fixed linear $L:S\to\mathbf k$.

The global candidate therefore lies in the fixed $(p+2)$-dimensional source

$$
K'=\operatorname{span}\{k_*-a_0z_0\}
\oplus\{j(t)+L(t)z_0:t\in S\}.
$$

Its restricted first rank is $p+1$, and its first kernel is the same generic global line. This contradicts the saved next-shadow fixed-source exclusion. Thus $r=1$ is impossible.

## Four or more functionals give one common response

It remains that $r\ge4$. For generic $v$, the restriction of $\lambda(K)$ to $\mathcal A_v$ has rank at least $\min\{r,p\}\ge4$. This is the contraction incidence estimate: on any fixed subspace of at most $p$ coefficient tuples, every nonzero tuple has vector-annihilator codimension at least $p$, so a generic vector contracts that subspace injectively.

The resulting linear system on $\mathbb P(K)$ has projective base locus of dimension at most

$$
(p+3)-4-1=p-2.
$$

Since $\dim Y\ge p$, that base locus contains no divisor of $Y$. The hyperplane-section lemma in [global-section-third-shadow-cartan.md](global-section-third-shadow-cartan.md) applies: a general reduced section $Y\cap\{\lambda(-)(\theta)=0\}$ spans that hyperplane in $\mathbb P(K)$, and each component meets the dense open on which (9) holds.

For generic $v$, the volume-slice projection turns (9) into

$$
Q_k(\theta)=0\quad\text{when }
\theta\in\mathcal A_v,\quad\lambda(k)(\theta)=0,
\quad k\text{ generic in }Y.
$$

The spanning hyperplane section and linearity in $k$ make this identity hold for all $k$ in that hyperplane of $K$. Thus $Q_{(-)}(\theta)$ is proportional to $\lambda(-)(\theta)$. Two independent restricted functionals and polynomial coprimality make the quotient linear in $\theta$. Pairwise vector-slice gluing then gives one common coefficient-linear map on all four slots:

$$
\boxed{F_\theta T_k(\theta)
=\lambda(k)(\theta)\mathcal R(\theta)
\quad\text{for every }k\in K
\text{ on every common-vector slice}.}
\tag{11}
$$

The reusable common-response exclusion in [global-section-joint-support-closure.md](global-section-joint-support-closure.md) now gives the contradiction. After (11), it requires no support bound or decomposability away from $Y$, and no density of a homogeneous kernel image.

## Conclusion and fixed-subspace scope

All coefficient-image dimensions and both first-image types have been included. Therefore

$$
\boxed{\dim K=p+3,\qquad
\operatorname{rank}_{\mathrm{gen}}\Phi|_K=p+1
\quad\Longrightarrow\quad
\text{no generic actual global intersection in }K.}
\tag{12}
$$

Every source restriction is fixed over the base-layer coefficient field. The proof uses only actual source vectors, the same $J$ and base quotient, uniform fixed Cartan and carrier results, and omitted-variable equations. No raw coefficient-connection closure or whole-$K_1$ action theorem is applied to a proper subspace.

In particular, the generic global locus was allowed to be a hypersurface inside each first-compatible affine fiber. The volume-shadow lemma, rather than an identification of first and global images, supplied the necessary upgrade. This is the stated first-rank branch closure; no unrestricted RC theorem is claimed.
