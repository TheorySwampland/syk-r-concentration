# Orbital and transverse disorder noise

Status: complete proposed derivation, awaiting independent review. The isospectral rotation part of Gaussian coefficient noise has a uniformly controlled tangent frame and changes every exact bilinear diagonal at squared rate only $O(N^{-3})$. Its Casimir equation gives gap-free high-moment identities, but the maximum has an additional positive switching contribution. These results isolate the transverse disorder directions needed by a noise proof; they do not prove strong subsystem ETH.

The [entry](../ENTRY.md) was read in full. The [polarization envelope](polarization-envelope.md), [exact noise comparison](dephased-noise-comparison.md), and [chaos selection rule](hyperpfaffian-dephasing.md) are used at their stated scopes. No unchanged numerical calculation is repeated.

## Tangent frame of a Gaussian four-form

Write $M=\binom N4$ and regard the unnormalized coefficient vector $J$ as a standard Gaussian in $V=\Lambda^4\mathbb R^N$. For $a<b$, let $L_{ab}$ be the infinitesimal rotation of angle one in the $ab$ plane, and let $\rho_4(L_{ab})$ be its action on $V$. The matrices $L_{ab}$ are orthonormal for $-\tfrac12\operatorname{Tr}(XY)$. Define

$$
T_J:\mathfrak{so}(N)\longrightarrow V,
\qquad T_JX=\rho_4(X)J,
\qquad G_J=T_J^*T_J,
\qquad s_N=2\binom{N-2}{3}.
\tag{1}
$$

The image is the tangent space to the $SO(N)$ orbit of $J$. Conjugating the Hamiltonian by the corresponding spin rotation preserves its exact ordered spectrum and positive parity.

**Tangent-frame estimate.** For sufficiently large $N$, with probability at least $1-Ce^{-cN^2}$,

$$
\boxed{\quad
\left\|s_N^{-1}G_J-I\right\|\le\frac C{\sqrt N}.
\quad}
\tag{2}
$$

Moreover $G_J$ is invertible almost surely and

$$
\mathbb E\lambda_{\min}(G_J)^{-1}
\le\frac{1+O(N^{-1/2})}{s_N}.
\tag{3}
$$

### Proof

The operator $\rho_4(L_{ab})$ exchanges precisely the four-subsets containing one of $a,b$ and not the other. Thus its squared Hilbert–Schmidt norm is $s_N$. Distinct plane generators are orthogonal in this Hilbert–Schmidt inner product: on the wedge basis, two different exchanges never send the same basis vector to the same target. Consequently

$$
\|\rho_4(X)\|_{\mathrm{HS}}^2=s_N\|X\|^2.
\tag{4}
$$

For $\|X\|=1$, the exterior-power action also gives $\|\rho_4(X)\|\le4$. Hence the Gaussian quadratic form $Q_X=\|\rho_4(X)J\|^2$ has mean $s_N$, with defining positive matrix of norm at most $16$ and squared Hilbert–Schmidt norm at most $16s_N$. Diagonalizing that matrix and applying its product Gaussian moment generating function gives

$$
\Pr(|Q_X-s_N|>u)
\le2\exp[-c\min(u^2/s_N,u)].
\tag{5}
$$

A fixed $1/4$ net in the $d=N(N-1)/2$ dimensional unit sphere has at most $9^d$ points. With $u=K N^{5/2}$, choosing a sufficiently large fixed $K$ absorbs this net in (5). The usual quadratic-form net inequality $\|B\|\le2\max_{X\text{ in net}}|\langle X,BX\rangle|$ proves (2).

For completeness, the inverse moment in (3) requires a lower-tail argument and does not follow by multiplying an unbounded quantity by the exceptional probability in (2). If $B_X=\rho_4(X)^*\rho_4(X)$, then $0\le B_X\le16I$ and $\operatorname{Tr}B_X=s_N$. Concavity of $\log(1+2t x)$ on $[0,16]$ gives

$$
\mathbb E e^{-tQ_X}
\le(1+32t)^{-s_N/32}.
\tag{6}
$$

For $0<u<u_0$, this bounds $\Pr(Q_X\le4us_N)$ by $(C u)^{c s_N}$. Restrict first to $\|T_J\|\le u^{-1/4}\sqrt{s_N}$ and take a net of radius $u^{3/4}$. If $\lambda_{\min}(G_J)\le us_N$, some net point has $Q_X\le4us_N$. The net has at most $(C u^{-3/4})^d$ points. A constant net and the upper-tail counterpart of (5) bound the omitted event by $\exp[-c s_Nu^{-1/2}]$. Since $s_N\asymp N^3$ and $d\asymp N^2$, after reducing the fixed $u_0$ and increasing the fixed lower threshold for $N$,

$$
\Pr[\lambda_{\min}(G_J)\le us_N]
\le u^{c' s_N},\qquad 0<u<u_0.
\tag{7}
$$

Changing absolute constants absorbs the two terms and their prefactors. This proves almost-sure invertibility and bounds every fixed negative moment. To obtain (3), integrate the lower tail below $u_0$, use (2) between $u_0$ and $1-C/\sqrt N$, and bound the inverse by $(1-C/\sqrt N)^{-1}$ on the remaining event. The exceptional contribution is exponentially small, and the stated relative error follows.

## Exact diagonal variation without an inverse gap

At simple spectrum let $P_j(J)$ be the ordered rank-one eigenprojector, and set

$$
a_j(J)=\operatorname{Tr}(i\gamma_1\gamma_2P_j),
\qquad (\Gamma_j)_{ab}=\operatorname{Tr}(i\gamma_a\gamma_bP_j)
\quad(a\ne b).
$$

The real antisymmetric covariance satisfies $\|\Gamma_j\|\le1$. Let

$$
\mathscr X_{ab}f(J)
=\left.\frac d{dt}f(e^{t\rho_4(L_{ab})}J)\right|_{t=0},
\qquad \mathscr C=\sum_{a<b}\mathscr X_{ab}^2.
\tag{8}
$$

Along this orbit $P_j$ is exactly spin-conjugated. Differentiation therefore acts only on the two-form covariance; no perturbative eigenvalue denominator occurs. Directly rotating its two indices gives

$$
\boxed{\quad
\mathscr C a_j=-2(N-2)a_j,
\qquad
\sum_{a<b}(\mathscr X_{ab}a_j)^2
=\|\Gamma_j e_1\|^2+\|\Gamma_j e_2\|^2-2a_j^2
\le2(1-a_j^2).
\quad}
\tag{9}
$$

The sum consists of the coordinates $\Gamma_{j,1r}^2+\Gamma_{j,2r}^2$, $r\ge3$. For a fixed degree-$q$ Clifford coefficient the analogous first identity is $\mathscr C a_{j,S}=-q(N-q)a_{j,S}$; the sharp second identity here is specific to the bilinear.

At a differentiability point of $a_j$, let

$$
\mathsf P_J=T_JG_J^{-1}T_J^*,
\qquad \nabla_{\mathrm{tan}}a_j=\mathsf P_J\nabla a_j,
\qquad \nabla_\perp a_j=(I-\mathsf P_J)\nabla a_j.
$$

The column $v_j=(\mathscr X_{ab}a_j)_{a<b}$ is $T_J^*\nabla a_j$. Thus

$$
\boxed{\quad
\|\nabla_{\mathrm{tan}}a_j\|^2
=v_j^{\mathsf T}G_J^{-1}v_j
\le\frac{2(1-a_j^2)}{\lambda_{\min}(G_J)}.
\quad}
\tag{10}
$$

In particular (2) yields, simultaneously for every eigenstate and without a gap restriction,

$$
\|\nabla_{\mathrm{tan}}a_j\|^2
\le\frac{2+O(N^{-1/2})}{s_N}(1-a_j^2).
\tag{11}
$$

The inverse-moment estimate also gives the unconditional bound

$$
\boxed{\quad
\mathbb E\max_j\|\nabla_{\mathrm{tan}}a_j\|^2
\le\frac{2+O(N^{-1/2})}{s_N}=O(N^{-3}).
\quad}
\tag{12}
$$

The maximum causes no derivative of a selector in (12): the bound is for the separately differentiated functions followed by their maximum. It must not be confused with a Sobolev assertion for a signed maximizing selector. Almost-sure simplicity and invertibility suffice to define these pointwise quantities.

## Transverse energy forced by the chaos character

The complementary-support sign rule puts every deterministic-index bilinear $a_j$ in Gaussian chaos orders at least $p_0=(N-2)/4$. If $a_j$ belongs to the Gaussian Sobolev space $W^{1,2}$, orthogonality of the two gradient projections and the Gaussian chaos energy identity imply

$$
\boxed{\quad
\mathbb E\|\nabla_\perp a_j\|^2
\ge p_0\mathbb E a_j^2-O(N^{-3}).
\quad}
\tag{13}
$$

Thus any diagonal variance larger than $N^{-4}$ forces a quantitatively larger transverse than tangential energy. This is a necessary disorder-sensitivity statement; large sensitivity does not bound the variance above. Formula (13) does not assert unproved integrability of inverse eigenvalue gaps.

There is a version without a Sobolev assumption. Let $J_t=e^{-t}J+\sqrt{1-e^{-2t}}Z$ with independent standard Gaussian $Z$. The bounded function $a_j$ always obeys

$$
\frac{\mathbb E a_j(J)^2-\mathbb E[a_j(J)a_j(J_t)]}{1-e^{-t}}
\ge\frac{1-e^{-p_0t}}{1-e^{-t}}\mathbb E a_j^2.
\tag{14}
$$

This is the exact Mehler chaos formula. Its limit is the possibly infinite Gaussian Dirichlet form. If one instead uses a smooth cutoff away from degeneracy, the ordinary identity splitting its gradient remains valid, but gradients of that cutoff must be retained. Neither (12) nor (14) discards a singular or switching boundary.

## Casimir moment and the cost of a maximum

Gaussian coefficient measure is invariant under every $\mathscr X_{ab}$. Conditional Haar integration on an orbit therefore gives $\mathbb E[w\mathscr C f]=0$ for every integrable orbit-smooth $f$ and bounded invariant weight $w$. No inverse-gap integrability is needed. In particular $w$ can restrict an ordered eigenvalue to the prescribed central band.

For $m_{2p}=\mathbb E[w a_j^{2p}]$, $w\ge0$, equation (9) and the diffusion product rule give

$$
\boxed{\quad
(N+2p-3)m_{2p}\le(2p-1)m_{2p-2},
\qquad p\ge1.
\quad}
\tag{15}
$$

Thus $m_{2p}\le m_0\prod_{r=1}^p(2r-1)/(N+2r-3)$. These are the even moments of one sphere coordinate in dimension $N-1$. Their large-deviation rate recovers the positivity-only orientation bound $-\tfrac12\log(1-\epsilon^2)$ and its nonzero $1/\sqrt2$ ceiling after a union over $2^{N/2-1}$ eigenstates. The sharper fractional-covariance envelope uses additional invariant information; Casimir integration alone does not improve it.

The obstruction to applying the favorable single-branch drift directly to the maximum is explicit. Fix any nonempty spectral index set invariant along the orbit, let $f_j=a_j^2$, and use

$$
F_\beta=\frac1\beta\log\sum_j e^{\beta f_j},
\qquad \pi_j=\frac{e^{\beta f_j}}{\sum_k e^{\beta f_k}}.
$$

Writing $\nabla_{\mathrm{orb}}f=(\mathscr X_{ab}f)_{a<b}$, exact differentiation gives

$$
\boxed{\quad
\mathscr C F_\beta
=\sum_j\pi_j\mathscr C f_j
+\beta\left[
\sum_j\pi_j\|\nabla_{\mathrm{orb}}f_j\|^2
-\left\|\sum_j\pi_j\nabla_{\mathrm{orb}}f_j\right\|^2
\right].
\quad}
\tag{16}
$$

The bracket is nonnegative. Each branch satisfies $\mathscr C f_j\le4-4(N-1)f_j$, but the added variance compensates this drift when maximizing branches change. At $\beta\to\infty$ it becomes the nonnegative distributional switching term for the maximum. The smooth finite-$\beta$ identity already exhibits it, so no assertion about a regular limiting switching hypersurface is necessary. Deleting it would incorrectly infer an $O(N^{-1})$ mean maximum from rotation symmetry alone.

## Consequence for the next argument

The coefficient orbit has dimension $O(N^2)$ inside $\binom N4=O(N^4)$ coefficient directions. Its nearly isotropic tangent frame, gap-free Casimir equation, and $O(N^{-3})$ diagonal energy are now explicit. Every covariance invariant is constant along this motion. A proof based on the iid disorder generator must use transverse changes of those invariants or control how the full eigenstate family switches under orientation; favorable drift of one rotating diagonal cannot substitute for either step.

The separate [orbital noise comparison](orbital-noise-comparison.md) calibrates a stationary rotation process to have the same two-time coefficient covariance as OU noise. It compares their exact diagonal correlations and supplies a finite-noise counterpart to the tangent/transverse separation above.
