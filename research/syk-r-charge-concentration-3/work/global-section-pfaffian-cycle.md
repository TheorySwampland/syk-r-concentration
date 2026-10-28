# The pure critical Pfaffian cycle is already excluded

Date: 2026-10-28. Status: the homogeneous Pfaffian-cycle exclusion below is proved by isolating the exact input used by the completed Cartan and derivation arguments. Its application to a full mixed beta response gives a uniform exclusion, with the actual constant first term retained through leading degree. No assertion is made for every mixed response stratum.

The unit [entry](../ENTRY.md) was read in full. Completed proofs are used as inputs without re-review. No finite parameter instance or numerical exterior rank is used.

## Actual pure critical source subspace

Use $p=2s\ge4$, $\dim W=3p+2$, and the same actual base, first layers, and injective joint-column map

$$
J:P\hookrightarrow\bar T^2.
$$

Let $L\subseteq K_1$ be a fixed coefficient-field subspace of dimension $p+1$. Suppose its actual response has the full pure critical beta form

$$
\Gamma_k(\theta)=q\,\lambda_k(\theta_a),
\qquad
0\ne q\in\bar T^2/JP,
\qquad
\lambda:L\xrightarrow{\sim}\Lambda^pH,
\quad\dim H=p+1.
\tag{1}
$$

No condition is imposed on the constant term of the first obstruction on $L$. The subspace need not be closed under the raw coefficient derivatives or covariant under binary-pencil basis changes.

Choose one representative $t\in\bar T^2$ of $q$. The unique generalized transport is

$$
JT_k(\theta)
=(F_\theta u_0(k),F_\theta u_1(k))
-\lambda_k(\theta_a)t.
\tag{2}
$$

Volume duality identifies the homogeneous first free map on $L$ with an unrestricted odd skew matrix $S_\tau$ of size $p+1$, formed from the critical omitted coefficient. Let $k_{\mathrm{Pf}}(\tau)$ be its signed maximal-Pfaffian kernel vector. Its generic line is intrinsic, up to a nonzero scalar normalization.

**Theorem.** On the common actual generic coefficient open of the completed derivation-family theorem, the polynomial identity

$$
\boxed{
F_{v\tau}T_{k_{\mathrm{Pf}}(\tau)}(v\tau)=0
\quad\text{for every }v,\tau
}
\tag{3}
$$

is impossible.

**Proof.** The argument in [global-section-boundary-cartan.md](global-section-boundary-cartan.md) starts its algebraic part with precisely (3), its equation (8). The preceding discussion of an actual global section and the affine constant term in that note is used only to obtain this homogeneous identity. From (3), its fixed-source linear-fiber argument and vector-slice gluing produce one common response $\mathcal R$ satisfying

$$
F_\theta T_k(\theta)=\lambda_k(\theta_a)\mathcal R(\theta)
\quad\text{on every common-vector coefficient slice}.
$$

The [carrier gauge theorem](global-section-carrier-gauge.md) then gives $\mathcal R(\theta)=F_\theta w$ for one fixed actual source $w$. Changing the representative of $q$ by $Jw$ yields pure critical conformal symplectic derivations $\delta_k$, with an injective linear map $L\to\mathfrak{csp}(W)$, satisfying

$$
\delta_k(\alpha\theta)=-\lambda_k(\theta)t'_0,
\qquad
\delta_k(\beta\theta)=-\lambda_k(\theta)t'_1.
$$

Their image has dimension $p+1\ge2$. This contradicts [global-section-rank-one-derivation.md](global-section-rank-one-derivation.md). These steps use (1)--(3), the actual paired lift, and the common base; they do not use a compatible affine first kernel on $L$. $\square$

The theorem also excludes (3) after multiplication of $k_{\mathrm{Pf}}$ by any nonzero rational function of the omitted coefficients, since the response is linear in the source and the identity can be checked over the omitted coefficient field.

## Application to a full mixed beta support

Suppose a source $K\subseteq K_1$ of dimension $p+2$ has a common response output $q$, and its coefficient functionals use the critical slot and one fixed linear combination of the two degree-$(p+1)$ slots. Introduce a formal one-dimensional covector space $\mathbf k e$. With fixed sign conventions, write their exterior encoding as

$$
\widetilde\lambda_k=\lambda_{k,\mathrm{odd}}+e\wedge\lambda_{k,a}
\in\Lambda^{p+1}(W^*\oplus\mathbf k e).
$$

Assume that this encoding identifies $K$ with a full beta space

$$
\boxed{
K\xrightarrow{\sim}\Lambda^{p+1}H',
\qquad H'\subset W^*\oplus\mathbf k e,
\qquad \dim H'=p+2.
}
\tag{4}
$$

The actual critical and selected odd omitted coefficients combine into an unrestricted degree-$p$ exterior coefficient on the extended vector space. Thus the homogeneous first response is the contraction of (4) by an arbitrary even skew map on $H'^*$, followed by projection to $W^*$; the formal $e$ output is not part of the actual first target. The other omitted slots stay free.

**Corollary.** A generic global kernel cannot survive on the full mixed beta branch (4).

**Proof when $e\notin H'$.** Projection $H'\to W^*$ is injective. The unrestricted skew matrix has even size $p+2$ and is generically invertible. Hence the homogeneous first map on $K$ is injective. A highest-degree minor remains nonzero after adding the actual constant first term, so the full first obstruction is generically injective.

**Proof when $e\in H'$.** Choose $H'=H\oplus\mathbf k e$, with $H\subset W^*$ of dimension $p+1$. The homogeneous first map has the block form

$$
E_\tau=(B_\tau\ \ t_\tau):H^*\oplus\mathbf k\longrightarrow H,
\tag{5}
$$

where $B_\tau$ is an unrestricted odd skew matrix on $H^*$ and $t_\tau\in H$ is unrestricted independently. For generic $\tau$, $B_\tau$ has a one-dimensional Pfaffian kernel. The independent last column makes (5) have full row rank $p+1$.

Let $z_\tau$ be the signed maximal-Pfaffian vector of $B_\tau$. Its kernel is exactly

$$
\ker E_\tau=\mathbf k(z_\tau,0).
\tag{6}
$$

Indeed, multiplying $B_\tau u+c t_\tau=0$ by the kernel covector $z_\tau$ gives $c\langle z_\tau,t_\tau\rangle=0$. The displayed pairing is generically nonzero, so $c=0$ and $u$ belongs to the Pfaffian line. This uses the actual independence of the omitted coefficients.

The fixed subspace

$$
L=H^*\oplus0\subset K
$$

has pure critical response (1): in the exterior encoding, its functionals contain the formal factor $e$ and have no odd-slot component. Its homogeneous kernel in (6) is $k_{\mathrm{Pf}}$.

If the full actual global kernel were generically nonzero, clear denominators in the exact polynomial reconstruction to obtain a polynomial line value $k(\tau)\in K$. Its highest homogeneous nonzero term $k_d$ lies in $\ker E_\tau$. By (6), it is a nonzero rational multiple of $(z_\tau,0)$. The highest Cartan equation supplies its cycle identity

$$
F_{v\tau}T_{k_d(\tau)}(v\tau)=0.
$$

The unique leading first correction is the same actual paired lift on this kernel. Dividing by the nonzero rational scalar gives the forbidden pure critical identity (3). This proves the corollary.

The arbitrary constant first term has not been assumed skew or removed by a translation. It is retained in the full equation and disappears only from its highest homogeneous part. Nor is a scalar odd skew matrix asserted to provide an actual global survivor: its leading Pfaffian source is precisely what the completed actual Cartan theorem excludes.

## Scope

The corollary addresses the full mixed beta image with one common odd-slot direction and injective coefficient-functional encoding (4). A proper beta image, a nonzero kernel in that encoding, the other mixed common-support configuration, and a nonlinear rank-$p$ kernel-image hypersurface require separate arguments. No conclusion about those strata or unrestricted RC is included here.
