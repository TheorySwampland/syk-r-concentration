# Correlated flow of the dephased odd-current square

Status: the Gaussian Ornstein–Uhlenbeck generator of every convex moment of the energy-dephased square $V_8^2$ has an exact positive-square decomposition. It retains the motion of the current and of the eigenspaces in the same formula. The intrinsic current-noise term has a useful positive bound by the known derivative frame; the coherent residual still contains the exact inverse Liouvillian. A polynomial-envelope extension of the existing cutoff argument gives a balanced expectation identity without assuming that its separate positive squares are integrable. This is a new exact reduction, not a closed central maximum estimate. The derivation awaits independent review.

The companion [mixed-resolvent frame estimate](odd-square-mixed-resolvent.md) bounds the regularized current-derivative part of the coherent residual and identifies the exact inverse-gap remainder. It does not control the geometric double-resolvent term.

The [entry](../ENTRY.md) was read in full. The fixed-observable calculation in [dephased-convex-flow.md](dephased-convex-flow.md) is used only as context; the moving-observable derivative is derived below.

## Definition

Work on the simple-spectrum locus in the selected parity sector. Write

$$
G=\sum_jE_jP_j,\qquad
\mathsf D(X)=\sum_jP_jXP_j,\qquad
\mathsf O=I-\mathsf D,
\qquad
\mathsf R(X)=\sum_{j\ne k}\frac{P_jXP_k}{E_j-E_k}.
\tag{1}
$$

The normalized trace is $\tau=D^{-1}\operatorname{Tr}$. Put

$$
V=V_8,\qquad X=V^2,\qquad B=\mathsf D(X)=\sum_jb_jP_j\ge0,
\qquad K=\mathsf R(X).
\tag{2}
$$

Thus $K^\dagger=-K$, $[G,K]=X-B$, and $[G,B]=0$. In particular $b_j=\|V\psi_j\|^2$ is the full current column square, not the square of the diagonal entry of $V$.

For the actual quartic Gaussian directions, write

$$
T_I=\partial_{g_I}G=\Gamma_I/\sqrt M,
\qquad A_I=\partial_{g_I}V,
\qquad \mathcal D_V=\sum_IA_I^2,
\qquad X_I=\partial_{g_I}X=VA_I+A_IV.
\tag{3}
$$

These matrices are Hermitian. Define

$$
W_I=[T_I,K],\qquad
M_I=-\mathsf R[T_I,B],\qquad
Z_I=X_I-W_I.
\tag{4}
$$

All three matrices in (4) are Hermitian, and $M_I$ is off diagonal.

For convex $C^2$ real $\phi$ on an interval containing the spectrum of $B$, set $\Phi_\phi=\tau\phi(B)$. In the energy basis define the nonnegative divided-difference weights

$$
\ell_{jk}=\begin{cases}
\displaystyle\frac{\phi'(b_j)-\phi'(b_k)}{b_j-b_k},&b_j\ne b_k,\\[5pt]
\phi''(b_j),&b_j=b_k,
\end{cases}
\qquad
\langle U,V\rangle_{\phi,B}
=\frac1D\sum_{j,k}\ell_{jk}\operatorname{Re}(\overline{U_{jk}}V_{jk}).
\tag{5}
$$

This is a positive semidefinite real inner product on Hermitian matrices. Diagonal and off-diagonal matrices are orthogonal in it; no complete-positivity claim about the divided-difference map is needed.

## Exact moving-observable derivative

Consider a coefficient line for which $G'=T$ is constant and $X$ varies. Define $W,M,Z$ as in (4), with $X'$ replacing $X_I$. Then

$$
\boxed{\qquad
B'=M+\mathsf D Z,
\qquad
\mathsf O K'=\mathsf R(\mathsf O Z-M),
\qquad
\Phi_\phi'=\tau\phi'(B)Z.
\qquad}
\tag{6}
$$

The off-diagonal part of the first formula follows by differentiating $[G,B]=0$. Its diagonal part follows from eigenvector differentiation: the basis motion contributes $-\mathsf D[T,K]$, while current motion contributes $\mathsf D X'$. Differentiating $[G,K]=X-B$ then proves the second formula. The last identity follows by taking the trace against the diagonal matrix $\phi'(B)$.

Differentiate the last formula in (6). The derivative of $\phi'(B)$ multiplies the $(j,k)$ matrix entry of $B'$ by $\ell_{jk}$. Also

$$
[\phi'(B),T]_{jk}=\ell_{jk}(E_j-E_k)M_{jk}.
$$

Since $Z'=X''-[T,K']$, cyclicity and the second formula in (6) give

$$
-\tau\phi'(B)[T,K']
=\langle M,\mathsf O Z-M\rangle_{\phi,B}.
$$

The derivative of the first factor contributes
$\langle M,\mathsf O Z\rangle_{\phi,B}+\|\mathsf D Z\|_{\phi,B}^2$.
Consequently

$$
\boxed{\qquad
\Phi_\phi''
=\tau\phi'(B)X''
+\|Z\|_{\phi,B}^2
-\|M-\mathsf O Z\|_{\phi,B}^2.
\qquad}
\tag{7}
$$

When $X$ is fixed, $Z=-W$, and (7) reduces to the prior fixed-observable formula. The new terms from $X'$ have therefore not been hidden in an independent-noise approximation.

## Gaussian generator and positive mixing

Let $\mathcal L=\Delta_g-g\cdot\nabla_g$. The current is pure third Gaussian chaos, so $\mathcal LV=-3V$. The product rule gives the exact matrix identity

$$
\mathcal LX=-6X+2\mathcal D_V.
\tag{8}
$$

The radial perturbation of $G$ leaves its spectral projectors unchanged. Thus the radial part of $\Phi_\phi$ differentiates $X$ only. Summing (7) over the coefficient directions and using (8) proves

$$
\boxed{\begin{aligned}
\mathcal L\Phi_\phi
={}&-6\tau[B\phi'(B)]+2\tau[\phi'(B)\mathcal D_V]\\
&+\sum_I\left(
\|Z_I\|_{\phi,B}^2
-\|M_I-\mathsf O Z_I\|_{\phi,B}^2
\right).
\end{aligned}}
\tag{9}
$$

The positive-square difference can equivalently be written

$$
\boxed{\qquad
\sum_I\|\mathsf D Z_I\|_{\phi,B}^2
-\sum_I\|M_I\|_{\phi,B}^2
+2\sum_I\langle M_I,\mathsf O Z_I\rangle_{\phi,B}.
\qquad}
\tag{10}
$$

The first term is the positive diagonal noise. The second is an explicit positive mixing form with a negative sign. Indeed, with
$c_{jk}=\sum_I|(T_I)_{jk}|^2\ge0$,

$$
\sum_I\|M_I\|_{\phi,B}^2
=\frac1D\sum_{j\ne k}
\ell_{jk}\frac{(b_j-b_k)^2}{(E_j-E_k)^2}\,c_{jk}.
\tag{11}
$$

The remaining coherent term has the exact inverse-Liouvillian form

$$
\boxed{\qquad
2\sum_I\langle M_I,\mathsf O Z_I\rangle_{\phi,B}
=-2\tau\left[\phi'(B)\sum_I
[T_I,\mathsf R(\{V,A_I\}-[T_I,K])]\right].
\qquad}
\tag{12}
$$

All denominators are actual energy differences. In particular the mixed current derivative $A_I$ is correlated with $T_I$, $V$, $B$, and $\mathsf R$ throughout (9)–(12). The bare mixed frame $\sum_IT_IA_I$ is not substituted for the resolvent-inserted covariance in (12).

## Controlled intrinsic noise

The part of diagonal noise caused directly by the current polynomial has a useful bound. In an energy eigenvector,

$$
(X_I)_{jj}=2\operatorname{Re}\langle V\psi_j,A_I\psi_j\rangle.
$$

Cauchy–Schwarz, summed over the Gaussian directions, gives the deterministic estimate

$$
\boxed{\qquad
\sum_I|(X_I)_{jj}|^2
\le4b_j(\mathcal D_V)_{jj}.
\qquad}
\tag{13}
$$

Multiplying by $\phi''(b_j)\ge0$ and summing yields

$$
\boxed{\qquad
\sum_I\|\mathsf D X_I\|_{\phi,B}^2
\le4\tau[B\phi''(B)\mathcal D_V].
\qquad}
\tag{14}
$$

For $\phi(b)=b^m$, $m\ge2$, the right side is
$4m(m-1)\tau[B^{m-1}\mathcal D_V]$.
The known [growing derivative-frame estimate](odd-current-gaussian-moment.md) controls $\mathcal D_V$. However the actual first term in (10) contains $\mathsf D Z_I=\mathsf D X_I-\mathsf D W_I$. Equation (14) does not control the inverse-gap motion $W_I$, nor does it compare the coherent term (12) with (11).

## Cutoff moment balance

For $\phi(b)=b^m$, $m\ge1$, put

$$
\mathcal P_m=\sum_I\|Z_I\|_{b^m,B}^2,
\qquad
\mathcal Q_m=\sum_I\|M_I-\mathsf O Z_I\|_{b^m,B}^2.
$$

Both are nonnegative. For a smooth cutoff $\chi$ compactly supported away from degeneracy and at bounded coefficient norm, Gaussian integration by parts gives

$$
\boxed{\begin{aligned}
6m\,\mathbb E[\chi\tau B^m]
={}&2m\,\mathbb E[\chi\tau(B^{m-1}\mathcal D_V)]
+\mathbb E[\chi(\mathcal P_m-\mathcal Q_m)]\\
&-\mathbb E[\Phi_m\mathcal L\chi],
\qquad \Phi_m=\tau B^m.
\end{aligned}}
\tag{15}
$$

Equivalently the last term is $\mathbb E[\nabla\Phi_m\cdot\nabla\chi]$. It cannot be discarded for an arbitrary typical-event cutoff.

On the target symmetry subsequence covered by the cited codimension-two theorem, there is a sequence removing only degeneracy and coefficient infinity for which that last term tends to zero. This extends the [existing Gaussian cutoff theorem](ou-degeneracy-cutoff.md) from bounded observables to the present polynomial envelope. At fixed finite $L,m$, $V$ is a matrix polynomial of degree three, so

$$
0\le\Phi_m\le C_{L,m}(1+\|g\|)^{6m}.
$$

In the cutoff theorem's construction $\chi=\eta_R(1-v)$, choose the radial radius $R$ first. The polynomially weighted Gaussian tail controls
$\mathbb E[|\Phi_m|\,|\mathcal L\eta_R|]$ and tends to zero. On the ball supporting $\eta_R$, $\Phi_m$ is bounded independently of the spectral gap. The near-degeneracy cutoff $v$ can then have arbitrarily small absolute-generator integral and Dirichlet energy. These control, after multiplication by that finite local bound, the remaining terms
$\eta_R\mathcal Lv$ and $2\nabla\eta_R\cdot\nabla v$ in $\mathcal L\chi$. A diagonal choice gives $\chi_k\to1$ almost everywhere and $\mathbb E[\Phi_m\mathcal L\chi_k]\to0$.

Both $\Phi_m$ and $\tau(B^{m-1}\mathcal D_V)$ have integrable polynomial envelopes. Therefore (15) gives the specified balanced limit

$$
\boxed{\qquad
\lim_{k\to\infty}\mathbb E[\chi_k(\mathcal P_m-\mathcal Q_m)]
=6m\,\mathbb E\tau B^m
-2m\,\mathbb E\tau(B^{m-1}\mathcal D_V).
\qquad}
\tag{16}
$$

No size-uniform cutoff rate is claimed. If either positive form is integrable, (16), Fatou, and dominated convergence imply that both are integrable and the limit is their ordinary expectation difference. Otherwise (16) is a cutoff balance and does not subtract two infinite expectations.

The formulas apply to full energy dephasing on the simple-spectrum locus, with microscopic gaps retained. A discontinuous central-band selector would introduce a separate boundary, and the polynomial-envelope argument does not erase it. The direct intrinsic-noise forcing is controlled; the comparison of the exact mixing and coherent terms remains open. No unweighted trace-moment argument or central full-column estimate is inferred from this identity alone.
