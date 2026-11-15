# Schur damping for coherent spectral mass

Status: coherent exponential transfer tails improve global source localization to an error exponentially small in $\sqrt L$. An exact Stinespring Schur complement gives a resonant coercivity criterion that retains real-part detuning. Uniform positive damping on the entire broad source band is proved incompatible with off-resonant source states and is not proposed as a research target. The localized criterion remains unproved. A three-site example matches the established second and fourth moments while retaining a zero-frequency atom. These new derivations await independent review.

The [entry](../ENTRY.md) was read in full. The argument uses the [coherent exponential tail](channel-exponential-tail.md), without adding a moment-closure assumption.

## Channel and scale

Let $G$ be the variance-one quartic bath, set $K=\sqrt L G$, and write $\Phi_r=\Sigma_3^r$ for $r=1,2$. The source and target parity blocks are understood. Let

$$
P_{a,\delta}=\mathbf1_{[a-\delta,a+\delta]}(K),
\qquad Q_R=\mathbf1_{[-R,R]}(G).
$$

Thus $a,\delta$ are physical energy variables, while $R$ uses the variance-one normalization. Fix $E_*<R$ and a finite $\delta_0$. Consider $|a|\le E_*\sqrt L$ and $0\le\delta\le\delta_0$.

## Exponentially accurate source localization

On the one high-probability event supplying the exponential tails, there are constants $C,c>0$, depending on $R-E_*$ and $\delta_0$ but not on $a,\delta,L$, such that

$$
\boxed{\quad
\sup_{|a|\le E_*\sqrt L,\,0\le\delta\le\delta_0}
\|\Phi_r(P_{a,\delta})-Q_R\Phi_r(P_{a,\delta})Q_R\|
\le Ce^{-c\sqrt L},\qquad r=1,2.
\quad}
\tag{1}
$$

This improves the earlier first-commutator localization error $O(L^{-1/2})$. Broad source localization therefore imposes no polynomial floor on a prospective fine-resolution estimate.

Choose a Stinespring isometry $V_r$ with $\Phi_r(X)=V_r^\dagger(I\otimes X)V_r$. Partition the source spectrum outside $Q_R$ into disjoint unit-width physical bins, with projections $Q_j$ contained in $\mathbf1_{[j-1,j+1]}(K)$ and $|j|\ge R\sqrt L-1$. Boundary bins may be cut by $I-Q_R$. For one sufficiently small fixed $t>0$, the exponential-tail theorem gives

$$
Q_j\Phi_r(P_{a,\delta})Q_j
\le C\exp[-t(|j-a|-\delta-1)]Q_j.
\tag{2}
$$

Write $Y=(I\otimes P_{a,\delta})V_r(I-Q_R)$. Its input bins are orthogonal, so operator-row Cauchy–Schwarz gives

$$
\begin{aligned}
\|Y\|^2
&\le\sum_j\|YQ_j\|^2\\
&\le C\sum_{|j|\ge R\sqrt L-1}e^{-t(|j-a|-\delta-1)}
\le Ce^{-t(R-E_*)\sqrt L}.
\end{aligned}
\tag{3}
$$

The sum is geometric. No Hilbert-space dimension or number of energy levels is lost. With $Z=(I\otimes P_{a,\delta})V_r$ and $\|Z\|\le1$, expanding $Z^\dagger Z-Q_RZ^\dagger ZQ_R$ bounds its norm by $2\|Y\|$, proving (1). This controls off-diagonal source blocks as well as the outside diagonal block.

## Exact complementary operator

Work on $\mathcal H_R=\operatorname{Ran}Q_R$ and regard

$$
V=V_r|_{\mathcal H_R},\qquad B=I\otimes K_{\rm target},
\qquad \Pi=VV^\dagger
$$

as an isometry, an ambient self-adjoint operator, and its range projection. Define

$$
A_R=V^\dagger BV,\qquad
W_R=(I-\Pi)BV,\qquad
D_R=(I-\Pi)B(I-\Pi)|_{\operatorname{Ran}(I-\Pi)}.
\tag{4}
$$

The complementary operator $D_R$ is correlated with $W_R$, $Q_R$, and $G$. It is not an independent bath or a scalar limiting Dyson model.

Let $\lambda_s$ be the degree-$s$ eigenvalue of $\Sigma_3$. Since $G$ has degree four,

$$
A_R=\lambda_4^r K|_{\mathcal H_R}.
\tag{5}
$$

The exact square decomposition $G^2=qI+R_4+S_8$ gives

$$
\begin{aligned}
W_R^\dagger W_R
=LQ_R\bigl[&
(\lambda_8^r-\lambda_4^{2r})G^2
+(1-\lambda_8^r)qI\\
&+(\lambda_4^r-\lambda_8^r)R_4\bigr]Q_R.
\end{aligned}
\tag{6}
$$

There is no extra term from removing the source band: $V_r^\dagger BV_r=\lambda_4^rK$ commutes with $Q_R$, so the matrix element between $V_r\mathcal H_R$ and $V_r\mathcal H_R^\perp$ vanishes. The established bounds $q=1+O_{\Pr}(L^{-2})$, $\|R_4\|=O_{\Pr}(L^{-1/2})$, and the explicit channel eigenvalues imply

$$
\boxed{\quad
W_R^\dagger W_R=48rI_{\mathcal H_R}
+O_{\Pr,R}(L^{-1/2}),\qquad r=1,2.
\quad}
\tag{7}
$$

The first coupling out of the Stinespring range is therefore uniformly nondegenerate. Its spectral distribution under $D_R$ remains a separate issue.

## Exact self-energy and broad-band obstruction

For $z=a+i\eta$, $\eta>0$, put

$$
S_R(z)=W_R^\dagger(D_R-z)^{-1}W_R,
\qquad
F_R(z)=Q_R\Phi_r((K-z)^{-1})Q_R.
$$

The finite-dimensional Schur complement is exact on $\mathcal H_R$:

$$
\boxed{\quad
F_R(z)=\bigl(A_R-z-S_R(z)\bigr)^{-1}.
\quad}
\tag{8}
$$

Its positive self-energy representation is

$$
\operatorname{Im}S_R(a+i\eta)
=\int_{\mathbb R}\frac{\eta}{(x-a)^2+\eta^2}
\,W_R^\dagger E_{D_R}(dx)W_R\ge0.
\tag{9}
$$

Uniform damping on the entire fixed broad source band is too strong. In particular, a lower bound $\operatorname{Im}S_R(a+i\eta)\ge gI_{\mathcal H_R}$ with fixed $g>0$ across a physical interval of length comparable to $\sqrt L$ is impossible. The exact identity

$$
\int_{\mathbb R}\operatorname{Im}S_R(a+i\eta)\,da
=\pi W_R^\dagger W_R
\tag{10}
$$

and (7) would force $g=O(L^{-1/2})$. The following pointwise obstruction is stronger and retains the resolution.

Suppose $v\in\mathcal H_R$ is a unit source eigenvector with original bath energy $E'$ and $|E'-a/\sqrt L|\ge d_0>0$. For every fixed positive integer $m$,

$$
\boxed{\quad
\langle v,\operatorname{Im}S_R(a+i\eta)v\rangle
\le \frac{C\eta}{L}+\frac{C_m}{\eta L^m}.
\quad}
\tag{11}
$$

The constants may depend on $R,d_0,m$. Consequently, at every fixed polynomial resolution range $L^{-b}\le\eta\le\eta_0$, choosing $m>2b+1$ gives an $O_b(\eta/L)$ upper bound. Whenever the broad source band contains such a separated eigenvalue, a full-band lower bound $g_L(\eta)I$ must therefore have $g_L(\eta)=O_b(\eta/L)$; it cannot satisfy $g_L(\eta)\gg\eta$. The central global law supplies separated source intervals with high probability when a fixed broad band is used. The obstruction is detuning of the source, not a failure of the positive first coupling (7).

### Complementary current moment

Here is a derivation of (11) which keeps the actual correlated complementary compression. Let

$$
U_j=(B\,\cdot-\cdot\, A_R)^jV,\qquad Q=I-\Pi.
$$

For every fixed $j$, $\|U_j\|\le C_{j,R}$ on the established Jacobian event. Indeed, the physical commutator columns for $\Phi_r$ have dimension-independent bounds by [channel-exponential-tail.md](channel-exponential-tail.md). Replacing the right generator $K|_{\mathcal H_R}$ by $A_R=\lambda_4^rK|_{\mathcal H_R}$ changes it by the commuting operator $(1-\lambda_4^r)K|_{\mathcal H_R}=O_R(L^{-1/2})$, so a finite binomial expansion preserves each fixed-order bound.

Since $U_1=W_R$, the rectangular derivative $\mathfrak d X=D_RX-XA_R$ satisfies

$$
\mathfrak d(QU_j)=QU_{j+1}-W_RV^\dagger U_j.
\tag{12}
$$

Right coefficient matrices obey

$$
[A_R,U_i^\dagger U_j]
=-U_{i+1}^\dagger U_j+U_i^\dagger U_{j+1}.
\tag{13}
$$

These formulas and the product rule show inductively that $\mathfrak d^mW_R$ is a fixed finite sum of products of $QU_j$ and Gram factors $U_i^\dagger U_j$. Thus $\|\mathfrak d^mW_R\|\le C_{m,R}$. If $A_Rv=a_0v$, then

$$
(D_R-a_0)^mW_Rv=(\mathfrak d^mW_R)v,\qquad
a_0=\lambda_4^r\sqrt L E'.
$$

The complementary measure of $W_Rv$ consequently has every fixed centered moment bounded uniformly in $L$. Its mass outside $|x-a_0|\le |a-a_0|/2$ is at most $C_m|a-a_0|^{-2m}$. On the inside region the Poisson kernel in (9) is at most $4\eta/|a-a_0|^2$; on the outside it is at most $1/\eta$. Since $|a-a_0|\ge(d_0/2)\sqrt L$ for large $L$, this proves (11).

## Resonant coercivity with real-part detuning

A viable sufficient criterion must allow off-resonant source directions to be controlled by the real part of the Schur denominator. At the point $a+i\eta$, define the Hermitian matrices

$$
T=A_R-a-\operatorname{Re}S_R(a+i\eta),\qquad
\mathcal D=\eta I+\operatorname{Im}S_R(a+i\eta),
\qquad M_{\mathcal D}=\|\mathcal D\|.
$$

Then $F_R=(T-i\mathcal D)^{-1}$ and

$$
0<\mathcal D,\qquad M_{\mathcal D}\le\eta+\|W_R\|^2/\eta.
\tag{14}
$$

Let $P=\mathbf1_{[-w,w]}(T)$. Suppose one can establish the localized Loewner inequality

$$
\boxed{\qquad \mathcal D\ge gP,\qquad g>0,\quad w>0.\qquad}
\tag{15}
$$

This is damping on the resonant spectral subspace of the full real pencil, including $\operatorname{Re}S_R$. It does not require damping of detuned source states. The inequality is an explicit sufficient hypothesis, currently unproved for SYK. A lower bound only on $P\mathcal D P$ does not imply (15), and is not silently substituted for it.

The following deterministic estimate does not require $T$ and $\mathcal D$ to commute:

$$
s_{\min}(T-i\mathcal D)
\ge c\min\{g,w,w^2/M_{\mathcal D}\}.
\tag{16}
$$

For a unit $u$, write $\epsilon=\|(T-i\mathcal D)u\|$. Its imaginary quadratic form gives $\langle u,\mathcal D u\rangle\le\epsilon$, and hence

$$
\|Pu\|^2\le\epsilon/g,\qquad
\|\mathcal D u\|^2\le M_{\mathcal D}\epsilon,\qquad
\|(I-P)u\|\le\frac{\epsilon+\sqrt{M_{\mathcal D}\epsilon}}{w}.
$$

Combining the first and third estimates yields
$1\le\epsilon/g+2\epsilon^2/w^2+2M_{\mathcal D}\epsilon/w^2$, which proves (16) with an absolute constant.

Finally use the positive resolvent majorant
$\mathbf1_{[a-\eta,a+\eta]}(x)\le2\eta\operatorname{Im}(x-a-i\eta)^{-1}$ and exponential localization (1). On the event $\|W_R\|=O_R(1)$, (14)–(16) give, for $0<\eta\le1$,

$$
\boxed{\quad
\|\Phi_r(P_{a,\eta})\|
\le C_R\left(\frac{\eta}{g}+\frac{\eta}{w}+\frac1{w^2}\right)
+Ce^{-c\sqrt L}.
\quad}
\tag{17}
$$

Thus a proved family of localized bounds (15) with $g_L/\eta_L\to\infty$ and $w_L\to\infty$ would give shrinking-interval mass. Unlike uniform broad damping, the criterion retains real-part detuning and is not ruled out by (10)–(11). No such family is asserted here; its Loewner comparison and the full real self-energy remain substantive unresolved inputs.

## A matching finite-chain obstruction

The need for complementary damping persists even when the established second and fourth transfer moments are exact. Consider

$$
\mathsf B=
\begin{pmatrix}
0&\sqrt{48}&0\\
\sqrt{48}&0&\sqrt{112}\\
0&\sqrt{112}&0
\end{pmatrix}
$$

with root vector $e_1$. Its second and fourth root moments are $48$ and $48(48+112)=7680$, and the first hopping square is exactly $48$. Its spectral measure is nevertheless

$$
\frac7{10}\delta_0+
\frac3{20}\delta_{\sqrt{160}}+
\frac3{20}\delta_{-\sqrt{160}}.
\tag{18}
$$

Every shrinking interval around zero retains mass $7/10$, despite bounded support and those exact moments. The complementary block has eigenvalues $\pm\sqrt{112}$, and its self-energy is

$$
S(z)=\frac{48z}{112-z^2},\qquad
\operatorname{Im}S(i\eta)=\frac{48\eta}{112+\eta^2}\longrightarrow0.
$$

This is an elementary spectral model, not a SYK counterexample. It isolates the missing information: first-hop coercivity, low moments, and exponential tails do not prevent complementary damping from vanishing.

## Remaining input

The actual Gaussian ensemble has exponentially accurate broad-source localization and an exact matrix self-energy with asymptotically scalar positive coupling square. A shrinking-width estimate requires a resonant comparison such as (15), retaining the real-part self-energy, or an equivalent coherent characteristic-function estimate. A uniform lower damping bound across the full broad source band is incompatible with (11) and must not be used as a plausible substitute. The separate [radial spectral average](radial-channel-spectral-average.md) gives a conditional averaged bound but does not control this adaptive operator norm.
