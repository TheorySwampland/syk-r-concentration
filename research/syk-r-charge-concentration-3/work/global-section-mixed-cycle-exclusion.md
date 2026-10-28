# Exclusion of a mixed rank-one response at the next shadow size

Date: 2026-10-28. Status: the actual cycle-to-multiplier reduction and the mixed-response exclusion below are proved under the stated homogeneous first-kernel hypotheses. The argument permits one or both odd coefficient slots and varying essential supports. It does not supply the separate pointwise response classification or homogeneous-rank hypothesis needed to reach this case.

The unit [entry](../ENTRY.md) was reread in full. The actual base, paired source lift, ineffective coefficient relations, and endpoint normalization are retained. No finite physical parameter enumeration or numerical rank certificate is used. Earlier notes remain unchanged.

## Actual hypotheses

Put $p=2s\ge4$, $N=3p+2$, and retain

$$
\mathcal A=E_p\oplus E_{p+1}^{\oplus2}\oplus E_{p+2},
\qquad
\mathcal E=E_{p-1}\oplus E_p^{\oplus2}\oplus E_{p+1},
$$

$$
P=(E_p/\mathbb CD)\oplus E_{p-1}^{\oplus2}\oplus E_{p-2},
\qquad
\bar T=(E_{2p}/DE_p)/CZ,
\qquad D=L_W^s.
$$

All coefficient spaces are written raw so that common-vector intersections have their literal exterior meaning. Every actual action subsequently passes through the same prescribed $D$ and base quotients.

Let $L\subseteq K_1$ be a fixed source subspace of dimension $p+2$. Suppose

$$
\Gamma_k=q\otimes\lambda_k
\quad(k\in L)
\tag{1}
$$

for one fixed nonzero $q\in\bar T^2/JP$ and a linear tuple-valued map

$$
\lambda:L\longrightarrow
E_p^*\oplus(E_{p+1}^*)^{\oplus2}\oplus E_{p+2}^*.
$$

Assume the following specific mixed response type.

* For generic $k$, there is a $(p+1)$-dimensional joint essential support $U_k\subset W^*$ and a volume $\omega_k$ on it such that

    $$
    \lambda_k=(\alpha_k,c_b(k)\omega_k,c_c(k)\omega_k,0),
    \qquad\alpha_k\in\Lambda^pU_k,
    \tag{2}
    $$

    with at least one odd coefficient $c_b(k),c_c(k)$ nonzero.
* The critical component $k\mapsto\lambda_{k,a}$ is not the zero map.
* The homogeneous free family $E_\tau|_L$ has generic rank $p+1$, and its kernel-line map is dominant onto $\mathbb P(L)$.

The support $U_k$ need not be fixed, and the two odd coefficients need not have a fixed ratio.

**Theorem.** These actual data cannot have their homogeneous first-kernel line satisfy the leading global Cartan cycle. Consequently this mixed type cannot support a generic global section whose highest line value is governed by these data.

## The exact generalized transport

Choose one representative $t=(t_0,t_1)$ of $q$. With $k=xu_0(k)+yu_1(k)$, define the unique generalized transport by

$$
\boxed{
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda_k(\theta)t.
}
\tag{3}
$$

It is linear in both $k$ and $\theta$. Here $J$ is the same injective actual joint-column map for the two first layers $a,b$.

The actual response annihilates the two pencil directions and every ineffective coefficient. Since $q\ne0$, this gives

$$
\lambda_k(a)=\lambda_k(b)=0,
\qquad
\lambda_k(D\zeta\text{ in slot }g)=0.
\tag{4}
$$

Equation (3) and $J$-injectivity consequently imply

$$
T_k(a)=-u_0(k),\qquad T_k(b)=-u_1(k),
\qquad T_k(D\zeta\text{ in slot }g)=0.
\tag{5}
$$

The homogeneous kernel map being dominant also implies that $\lambda$ is injective. A nonzero vector in $\ker\lambda$ would be in every homogeneous first kernel. Since that kernel is generically one-dimensional, it would then be fixed, contrary to dominance. In particular $\lambda(L)$ has dimension at least two.

## Necessary consequence of the complete global equation

Let $\kappa_\tau$ denote the homogeneous kernel line. Suppose its necessary leading Cartan cycle vanishes:

$$
F_{v\tau}T_{\kappa_\tau}(v\tau)=0
\quad\text{for every }v\text{ and generic }\tau.
\tag{6}
$$

This is a necessary consequence of a generic actual global section, not an additional replacement model. The complete first equation is affine, $c+E_\tau$, and the complete second map has degree at most two in the omitted coefficients. Clear denominators in a surviving global line value and take its highest homogeneous part. It lies in $\ker E_\tau$. In (3), the defect term is then zero on $v\tau$, so its highest first correction is $-T_k(v\tau)$. The highest second equation is the actual Cartan boundary; multiplying by $v$ gives (6). Constant first terms and all lower-degree second terms remain in the complete equations, but cannot cancel this highest homogeneous consequence.

For generic fixed $k\in L$, dominance says that $\ker E_k$ meets the maximal-rank homogeneous omitted open. Since the homogeneous first kernel is a line there, (6) and linearity in $k$ extend to

$$
\boxed{F_{v\tau}T_k(v\tau)=0
\quad(\tau\in\ker E_k,\ v\in W).}
\tag{7}
$$

The extension uses density in the fixed linear space $\ker E_k$. It does not make $k$ invisible to omitted tuples outside that space.

## The mixed shadow has the required one-dimensional intersection

For a generic $k$ as in (2), the annihilator of $\ker E_k$ is

$$
N_k=\{\iota_w\lambda_k:w\in W\}\subseteq\mathcal E^*.
$$

The nonzero top odd component makes this contraction map have rank $p+1$. For generic $v$,

$$
\boxed{
N_k\cap\operatorname{ann}(\ker\rho_v)
=\mathbf k\,\iota_v\lambda_k,
\qquad\rho_v(\tau)=v\tau.
}
\tag{8}
$$

Indeed, an element $\iota_w\lambda_k$ belongs to that annihilator precisely when $\iota_v\iota_w\lambda_k=0$. In the nonzero volume component of (2), this says that the projections of $v,w$ to $U_k^*$ are proportional. That condition makes the entire tuple contraction proportional to $\iota_v\lambda_k$, and proves (8).

Duality therefore gives

$$
\rho_v(\ker E_k)
=\ker(\lambda_k|_{\mathcal A_v}),
\qquad\mathcal A_v=\bigoplus_gvE_{a_g-1}.
\tag{9}
$$

Equations (7)--(9) imply that the quadratic response $F_\theta T_k(\theta)$ is divisible by $\lambda_k(\theta)$ on the raw slice $\mathcal A_v$.

## One common coefficient response

**Lemma.** There is a single coefficient-linear map $\mathcal R:\mathcal A\to\bar T$, independent of $k$, satisfying

$$
\boxed{
F_\theta T_k(\theta)=\lambda_k(\theta)\mathcal R(\theta)
\quad(k\in L,\ \theta\in\mathcal A_v,\ v\in W).
}
\tag{10}
$$

**Proof of a common slice factor.** Choose two independent tuple functionals in $\lambda(L)$. Their contractions by generic $v$ are independent. Otherwise the two linear maps $v\mapsto\iota_v\lambda_i$ would be pointwise proportional. Each nonzero one has rank at least $p\ge2$, so comparing two independent values and their sum forces one map to be a constant multiple of the other. Contractions determine the exterior tuple, contradicting independence.

Thus the restrictions of $\lambda(L)$ to a generic $\mathcal A_v$ have dimension at least two. On this slice, the quadratic response is linear in $k$ and divisible by its corresponding linear functional for generic $k$. These divisibilities have a common linear quotient. Explicitly, choose $k,l$ with independent functionals and write the two quotients as $R_k,R_l$. Divisibility for $k+tl$, for infinitely many scalars $t$, makes $R_k-R_l$ divisible by each of the distinct linear forms $\lambda_k+t\lambda_l$. Since that difference is linear, it is zero. Linearity extends the resulting common quotient $\mathcal R_v$ to every $k$.

**Proof of gluing.** Fix one nonzero tuple $\lambda_0\in\lambda(L)$. Its nonzero component has degree at least $p\ge2$, so $\iota_w\iota_v\lambda_0$ is nonzero for generic pairs $v,w$. Choose a basis $v_1,\ldots,v_N$ for which all these pairwise contractions are nonzero and for which the preceding slice independence holds. These are finitely many nonempty open conditions.

On every raw intersection

$$
\mathcal A_{v_i}\cap\mathcal A_{v_j}
=\bigoplus_gv_iv_jE_{a_g-2},
$$

the functional $\lambda_0$ is nonzero. The identities with the two slice quotients imply that $\mathcal R_{v_i}$ and $\mathcal R_{v_j}$ agree throughout that intersection. Exterior monomials in the chosen basis define a single linear map on each coefficient slot. For any further generic $v$, its intersections with the basis slices span $\mathcal A_v$, because every $a_g\ge2$ and

$$
vE_{a_g-1}=\sum_i vv_iE_{a_g-2}.
$$

The same agreement proves $\mathcal R_v=\mathcal R|_{\mathcal A_v}$. Polynomial dependence extends the identity to all slices and proves (10). $\square$

No fixed common support for the family $U_k$ was used in this gluing argument.

## Every active response slot is an actual multiplier

Call a coefficient slot $g$ active if $k\mapsto\lambda_{k,g}$ is not zero. For a decomposable coefficient $\theta$ supported in an active slot, on the dense open where some $\lambda_{k,g}(\theta)\ne0$, equation (10) gives

$$
\mathcal R_g(\theta)
=\frac{\theta T_{k,gg}(\theta)}{\lambda_{k,g}(\theta)}
\in\pi(\theta P_g).
$$

The simultaneous one-carrier theorem and the actual carrier-multiplier theorem in [global-section-carrier-gauge.md](global-section-carrier-gauge.md) then supply a fixed source $w_g\in P_g$ such that

$$
\mathcal R_g(\eta)=F_\eta w_g
\quad\text{throughout that coefficient slot}.
\tag{11}
$$

The multiplier is independent of $k$. It may depend on the fixed actual base and first layers.

## The active critical slot detects every inactive slot

By hypothesis the critical slot is active. Let $h$ be an inactive noncritical slot, of degree $p+t$ with $t=1$ or $2$. Take a generic decomposable $\eta$ in it. Within its support choose a decomposable critical subcarrier $\xi$ such that $\lambda_{k,a}(\xi)\ne0$ for some $k$. Such subcarriers form a dense open for generic $\eta$, since the critical functional map is nonzero.

The inputs $\xi,\eta$ share a vector factor. Polarizing (10) on that slice gives the exact identity

$$
\xi T_{k,ah}(\eta)+\eta T_{k,ha}(\xi)
=\lambda_{k,a}(\xi)\mathcal R_h(\eta),
\tag{12}
$$

because the $h$ functional is inactive. Both left products belong to the critical carrier $\xi E_p$: the support of $\xi$ is contained in the support of $\eta$.

Closedness extends membership to every critical subcarrier of that support. The nested-carrier intersection theorem from the carrier-gauge note then gives

$$
\mathcal R_h(\eta)\in\pi(\eta P_h).
$$

Applying the carrier-multiplier theorem in slot $h$ produces a fixed $w_h\in P_h$. This step uses only polarization on nested common-factor carriers. It does not assert a response identity for arbitrary disjoint input pairs.

Combining all active and inactive slots yields

$$
\boxed{\mathcal R(\theta)=F_\theta w
\quad\text{for one fixed }w\in P.}
\tag{13}
$$

## Gauge and the actual contradiction

Change the representative of the same quotient class and the transports by

$$
t'=t+Jw,
\qquad T'_k(\theta)=T_k(\theta)-\lambda_k(\theta)w.
\tag{14}
$$

Then (3) becomes

$$
JT'_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda_k(\theta)t'.
\tag{15}
$$

By (4), every $T'_k$ still kills every ineffective input. By (10) and (13), it satisfies the common-vector cycle identity

$$
F_{v\tau}T'_k(v\tau)=0
\quad\text{for every }v,\tau.
$$

The completed [Cartan product factorization](cartan-product-factorization.md) therefore forces every $T'_k$ to be pure critical: all noncritical input columns and output rows vanish. This conclusion precedes the critical derivation classification; that classification is not needed for the contradiction here.

Since $\lambda_k(a)=\lambda_k(b)=0$, equations (5) and (14) give

$$
T'_k(a)=-u_0(k),\qquad T'_k(b)=-u_1(k).
$$

Both endpoints are consequently pure critical. Evaluate (15) on a tuple supported only in one noncritical slot $h$. Its left side is zero, because $T'_k$ has no such input column. The two endpoint evaluations are zero, because neither endpoint has a source in slot $h$. Thus

$$
\lambda_{k,h}(\theta_h)t'=0
\quad\text{for every }k,\theta_h.
\tag{16}
$$

The representative $t'$ cannot be zero: it still represents $q\ne0$ in $\bar T^2/JP$. Equation (16) forces every noncritical component of $\lambda$ to vanish. This contradicts the nonzero odd volume component in (2), and proves the theorem.

## Scope

The exclusion applies equally when one odd slot is active and when both are active with varying ratio, provided the stated mixed shadow, dominant homogeneous kernel, and active critical-slot hypotheses hold. It retains the full actual omitted coefficient family and one common paired representative throughout.

The first-response classification and the proof that a particular affine family reaches these homogeneous hypotheses are separate obligations. No arbitrary odd matrix kernel is promoted to an actual global survivor, and no unrestricted RC conclusion is made.
