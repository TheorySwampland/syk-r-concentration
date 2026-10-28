# Actual closure through the next rank-one joint support

Date: 2026-10-28. Status: the reusable common-response exclusion and the dense-first-line application below are proved. The application covers $p+3$ line generators with first rank $p+2$ and dense first-kernel image, including inactive critical components, active highest components, and nondecomposable critical forms. Proper first-image subvarieties and unrestricted RC require separate arguments. The new proofs have not received an independent review.

The unit [entry](../ENTRY.md) was reread in full. The pointwise input is the frozen [graded-shadow-next-support.md](graded-shadow-next-support.md). The actual base, full affine first term, paired source lift, and one global source are retained. No finite physical parameter enumeration or numerical rank certificate is used.

## Actual notation

Put $p=2s\ge4$, $N=3p+2$, $E=\Lambda W$, and $D=L_W^{p/2}$. Retain

$$
\mathcal A=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
\qquad
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1},
$$

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad
T=E_{2p}/DE_p,
\qquad\bar T=T/CZ.
$$

The four coefficient degrees are $a_g=(p,p+1,p+1,p+2)$ and the source degrees are $2p-a_g$. Raw coefficient spaces are displayed so that vector-slice intersections are literal exterior spaces; every action uses the same prescribed quotients.

For a fixed actual source subspace $K\subseteq K_1$, suppose

$$
\Gamma_k=q\otimes\lambda_k
\tag{1}
$$

with fixed $q\ne0$ and linear graded coefficient functionals $\lambda_k\in\mathcal A^*$. Choose a single representative $t=(t_0,t_1)$ of $q$. The actual injective joint-column map defines

$$
\boxed{JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda_k(\theta)t.}
\tag{2}
$$

Every transport is linear in $k$ and $\theta$. The actual pencil and ineffective directions give

$$
\lambda_k(a)=\lambda_k(b)=0,
\qquad\lambda_k(D\zeta\text{ in slot }g)=0,
\tag{3}
$$

$$
T_k(a)=-u_0(k),\qquad T_k(b)=-u_1(k),
\qquad T_k(D\zeta\text{ in slot }g)=0.
\tag{4}
$$

Here $a,b$ are the full actual first layers, with critical components $\alpha=a_a$ and $\beta=b_a$.

## A nested-carrier extension

The carrier-gauge theorem already treats a linear map preserving every decomposable carrier. Its nested-intersection argument extends to any two available coefficient degrees

$$
p\le a<b\le p+2.
$$

Let $L\subset W$ have dimension $b$ and $0\ne\eta\in\Lambda^bL$. If $y\in\bar T$ belongs to the projected carrier $\xi E_{2p-a}$ for every decomposable $\xi\in\Lambda^aL$, then

$$
\boxed{y\in\pi(\eta E_{2p-b}).}
\tag{5}
$$

To prove this, use the simultaneous one-carrier base open and restrict the degree-$a$ carrier bundle to $G=\operatorname{Gr}(a,L)$. With $W=L\oplus C_0$, its raw form is

$$
\det\mathcal S\otimes\Lambda^{2p-a}(\mathcal Q_L\oplus C_0).
$$

Put $d=b-a$. Since $\det\mathcal S=\det L\otimes(\det\mathcal Q_L)^{-1}$, its summands involve

$$
\Lambda^j\mathcal Q_L\otimes(\det\mathcal Q_L)^{-1}
\simeq\Lambda^{d-j}\mathcal Q_L^*.
$$

For $j<d$ these have no sections; for $j=d$ the contribution is

$$
\det L\otimes\Lambda^{2p-b}C_0=\eta E_{2p-b}.
$$

If $a=p$, passing to the actual critical carrier removes the line bundle $\det\mathcal S=\mathcal O(-1)$, whose $H^0,H^1$ vanish by the Grassmannian cohomology already used in [global-section-carrier-gauge.md](global-section-carrier-gauge.md). If $a>p$, the actual $D$-colon is zero and there is no removed line. Thus the same section calculation applies in both cases. A constant projected target $y$ lifts uniquely through the actual carrier bundle, proving (5).

## Every common response is an actual multiplier

Suppose there is one raw coefficient-linear map $\mathcal R:\mathcal A\to\bar T$ such that

$$
\boxed{F_\theta T_k(\theta)
=\lambda_k(\theta)\mathcal R(\theta)
\quad(k\in K,\ \theta\in\mathcal A_v,\ v\in W),}
\tag{6}
$$

where $\mathcal A_v=\bigoplus_gvE_{a_g-1}$. Assume $\lambda$ is not the zero map.

For any active slot $j$, meaning $k\mapsto\lambda_{k,j}$ is nonzero, a decomposable coefficient $\theta$ in that slot gives

$$
\mathcal R_j(\theta)
=\frac{\theta T_{k,jj}(\theta)}{\lambda_{k,j}(\theta)}
\in\pi(\theta P_j)
$$

on a dense decomposable open. The actual carrier-multiplier theorem makes $\mathcal R_j$ multiplication by one fixed source $w_j$.

Fix any active slot $j$ and consider an inactive slot $h$.

If $a_j\ge a_h$, a generic decomposable $\xi$ in slot $h$ extends to a decomposable $\eta$ in slot $j$ with $\lambda_{k,j}(\eta)\ne0$ for some fixed $k$. This follows from nonvanishing of the contraction of a nonzero alternating form by a generic decomposable subspace. Polarizing (6) on their common vector gives

$$
\xi T_{k,hj}(\eta)+\eta T_{k,jh}(\xi)
=\lambda_{k,j}(\eta)\mathcal R_h(\xi).
\tag{7}
$$

Both left products lie in the $\xi$ carrier, because $\eta$ is divisible by $\xi$. Thus $\mathcal R_h$ preserves its decomposable carriers. The case of equal degrees uses the same exterior form in the two different slots.

If $a_j<a_h$, instead vary the degree-$a_j$ subcarriers inside a generic decomposable coefficient $\xi$ of slot $h$. Equation (7), with the slot labels interchanged, puts $\mathcal R_h(\xi)$ in all corresponding projected degree-$a_j$ carriers. The nested-intersection result (5) puts it in the full $\xi$ carrier.

In either case the carrier-multiplier theorem supplies a fixed $w_h$. Combining all slots gives

$$
\boxed{\mathcal R(\theta)=F_\theta w
\quad\text{for one fixed }w\in P.}
\tag{8}
$$

No active critical slot was required. In particular an active highest slot detects every lower inactive slot by extension, and an active odd slot detects an inactive highest slot by the nested intersection.

## Reusable common-response exclusion

**Theorem.** On the common actual coefficient open, no fixed source subspace $K\subseteq K_1$ of dimension at least two can satisfy (1)--(6) with one common $q\ne0$ and one common coefficient-linear response $\mathcal R$.

The theorem has no joint-support, decomposability, first-image, or homogeneous-kernel hypothesis once (6) has been established for all $k$.

**Proof.** Use the fixed multiplier from (8) and change

$$
t'=t+Jw,\qquad
T'_k(\theta)=T_k(\theta)-\lambda_k(\theta)w.
\tag{9}
$$

Equations (3)--(4) retain every ineffective-input relation and endpoint normalization. Equation (6) becomes $F_{v\tau}T'_k(v\tau)=0$ for all $v,\tau,k$.

The completed [Cartan product factorization](cartan-product-factorization.md) makes every $T'_k$ pure critical, and [critical-product-derivation.md](critical-product-derivation.md) identifies its critical block with a conformal symplectic exterior derivation $\delta_k$. The map $k\mapsto\delta_k$ is linear. Endpoint normalization makes it injective: if $\delta_k=0$, both endpoint sources are zero and hence $k=0$.

If any noncritical component of $\lambda$ is active, evaluate the paired identity on that slot. The pure critical transport and both pure critical endpoints give zero, while the defect is $-\lambda_{k,h}(\theta_h)t'$. Since $t'$ still represents $q\ne0$, this is impossible. Thus only the critical component of $\lambda$ can remain.

The actual paired identities now become

$$
[\delta_k(\alpha\theta)]=-\lambda_k(\theta)t'_0,
\qquad
[\delta_k(\beta\theta)]=-\lambda_k(\theta)t'_1.
$$

They are a linear derivation family of dimension $\dim K\ge2$ with one linear coefficient functional. The theorem [global-section-rank-one-derivation.md](global-section-rank-one-derivation.md) excludes it. That theorem does not require the functional to be decomposable. This proves the claim. If $\lambda=0$ initially, fixed-cycle faithfulness already excludes every nonzero source, without the multiplier step. $\square$

## Dense affine first lines give whole linear fibers

Now assume

$$
\dim K=p+3,\qquad
\operatorname{rank}_{\mathrm{gen}}(\mathsf c+E_\tau)=p+2,
\tag{10}
$$

and the generic first-kernel line maps densely onto $\mathbb P(K)$. Suppose a generic actual omitted tuple has a global section. Since the first kernel is a line, it is then itself the global line on a nonempty omitted open. This is the step that identifies first and global image here; it would fail for higher first corank.

For generic fixed $k$, the complete affine first fiber

$$
\mathcal F_k=\{\tau:\mathsf c(k)+E_k(\tau)=0\}
$$

meets that global open. The full second equation, using its unique actual first correction, therefore vanishes on all of this affine fiber by polynomiality.

Choose any $\tau_0\in\mathcal F_k$ and write $\tau=\tau_0+\sigma$, $\sigma\in\ker E_k$. The unique first correction is affine in $\sigma$. In the common-output case (1), the generalized transport (2) gives its highest part as $-T_k(v\sigma)$, because $\lambda_k(v\sigma)=0$ on $\ker E_k$. Taking the degree-two part of the full Cartan boundary, and then its cycle, yields

$$
\boxed{F_{v\sigma}T_k(v\sigma)=0
\quad(\sigma\in\ker E_k,\ v\in W).}
\tag{11}
$$

This argument retains the complete constant map $\mathsf c$ and every lower-degree second term. It does not assume that the homogeneous free family has a dominant kernel map.

## The next joint-support input

The graph of the first-kernel line has dimension $\dim\mathcal E$. A generic source fiber is an affine space of codimension $\operatorname{rank}E_k$. Since the image is all $\mathbb P(K)$ of dimension $p+2$, the fiber-dimension formula gives

$$
\operatorname{rank}E_k=p+2\quad\text{for generic }k.
\tag{12}
$$

The accepted rank-two shadow minimum is $2p-1>p+2$, so the coefficient response has rank one generically, and hence rank at most one throughout the linear source space. Its linear image has either a common output factor or a common coefficient functional, as in the earlier elementary rank-one-space classification.

In the common-output case, (12) means that the graded tuple $\lambda_k$ has joint support dimension $p+2$. Theorem (8) of [graded-shadow-next-support.md](graded-shadow-next-support.md) supplies

$$
\partial\lambda_k\cap\operatorname{ann}(\ker\rho_v)
=\mathbf k\,\iota_v\lambda_k
\quad\text{for generic }k,v.
\tag{13}
$$

It covers every concise tuple on that support: a nonzero highest volume component, two independent odd components, one odd component completed by the critical form, and a pure critical form whose volume-dual bivector has rank at least four. No active component or skew-rank case is omitted.

By (13), the image under $\rho_v$ of $\ker E_k$ is exactly $\ker(\lambda_k|_{\mathcal A_v})$. Thus (11) makes its quadratic response divisible by that linear functional on each generic vector slice.

## A varying functional supplies the common response

Suppose $\dim\lambda(K)\ge2$. Two independent graded tuples have independent contractions for generic $v$: otherwise their linear contraction maps would be pointwise proportional, and a nonzero contraction map has rank at least $p\ge2$, forcing constant proportionality of the original tuples.

On a fixed generic slice, the quadratic response is linear in $k$ and divisible by its corresponding $\lambda_k$. Comparing two independent functionals and all their linear combinations therefore gives one common linear quotient, as proved in [global-section-mixed-cycle-exclusion.md](global-section-mixed-cycle-exclusion.md). The pairwise-overlap argument there also applies without change: choose a basis of vectors with nonzero double contractions of one fixed tuple, use uniqueness to glue the quotients on intersections, and use those intersections to span every further vector slice.

It gives precisely one $\mathcal R$ satisfying (6) for all $k$. The reusable exclusion theorem above gives the contradiction, including the pure critical nondecomposable case.

## A fixed functional also cannot survive

If $\lambda(K)$ is a line, write $\lambda_k=\alpha(k)\lambda_0$. Let $S$ be the joint support of $\lambda_0$, of dimension $p+2$, and let $f_{\lambda_0}:\mathcal E\twoheadrightarrow S$ be its actual free map. Density forces $\mathsf c(K)\subseteq q\otimes S$.

If $\mathsf c|_{\ker\alpha}$ has a kernel, the generic first line is fixed and the fixed Cartan theorem excludes a global section. Otherwise it is an isomorphism, since both spaces have dimension $p+2$. Let $z:S\to\ker\alpha$ be its inverse and normalize a source $k_*$ so that $\alpha(k_*)=1$, $\mathsf c(k_*)=0$. The complete first generator is

$$
k_\tau=k_*-z(f_{\lambda_0}(\tau)).
$$

Generic globality gives the highest equation $\mathcal P_{z(f_{\lambda_0}(\tau))}(\tau)=0$. Hence every fixed nonzero $z(t)$ has its potential zero on the entire affine fiber $f_{\lambda_0}(\tau)=t$.

The exact affine projection (11) in the graded-support note makes that fiber a nonzero-offset hyperplane $\lambda_0(\theta)=t(v)$ on a generic vector slice. Homogeneous quadraticity then forces every cycle of the fixed source $z(t)$ to vanish. Uniform fixed-cycle faithfulness contradicts $z(t)\ne0$.

Finally, consider the other rank-one-space alternative, with one fixed functional and varying output factor $Q(k)$ of rank at least two. Density and linearity force $\mathsf c(k)=Q(k)\otimes t_0$ for one fixed vector $t_0$ in that functional's shadow image. The first map is $Q(k)\otimes(t_0+f_{\lambda_0}(\tau))$, whose generic kernel is fixed. Its one-dimensional kernel is again excluded by the fixed Cartan theorem. This treats the entire fixed-functional alternative.

## Dense-first-line conclusion

Every rank-one response alternative under (10) is excluded. Therefore

$$
\boxed{\dim K=p+3,\quad\operatorname{rank}_{\mathrm{gen}}\Phi=p+2,
\quad\text{dense first-kernel image}
\quad\Longrightarrow\quad\text{no generic global section in }K.}
\tag{14}
$$

The actual coefficient open is the common intersection of the previously established uniform carrier, product, fixed-cycle, and derivation-family opens. The proof works for any fixed actual source subspace $K$ satisfying the displayed conditions; it does not require $K=K_1$ or invoke a raw coefficient-connection closure.

When the first-kernel image is proper, equation (11) initially holds only for source points on that image. Extending its slice factors to all of $K$ is a separate obligation. The reusable common-response exclusion remains available once that extension has been proved, but no such extension or unrestricted RC theorem is inferred here.
