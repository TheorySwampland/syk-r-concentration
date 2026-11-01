# A realized resonant-coupling obstruction

Status: proposed complete argument for the actual independent quartic/cubic ensemble. The realized cubic map has coherent near-kernel vectors in some central resonant energy windows, despite the strict contraction of its conditional covariance channel. The construction also gives polarized quasimodes of the original quartic Hamiltonian with residual $o_{\Pr}(N^{-1/2})$. These results do not concern exact eigenvectors and do not disprove strong diagonal ETH. Independent review has not been performed.

## Model and statement

Let $G_L$ be variance-one quartic SYK on $L=N-2$ bath Majoranas, and let $C_L=(Q_x+iQ_y)/\sqrt2$ be the independent normalized complex cubic map, restricted from one bath parity sector to the other. Put

$$
V=C_L^\dagger C_L,\qquad K_L=\sqrt L\,G_L,
\qquad
P_{E,w}=\mathbf1_{[E-w/\sqrt L,E+w/\sqrt L]}(G_L).
$$

Fix a nonempty bounded open interval $J$ and a constant $w>0$. Define

$$
b_L(w,J)=
\inf_{\substack{E\in J\\\operatorname{rank}P_{E,w}>0}}
\lambda_{\min}\left(
P_{E,w}VP_{E,w}\big|_{\operatorname{Ran}P_{E,w}}
\right),
$$

with value one if the set of nonempty windows is empty. Then

$$
\boxed{b_L(w,J)\xrightarrow{\Pr}0.}
\tag{1}
$$

The interval may be any fixed interior subinterval of the prescribed central band. The result is an infimum over centers, not a claim about every fixed center.

Thus no positive constant lower bound on the realized cubic coupling can hold uniformly over central resonant windows. This directly rules out the proposed intermediate estimate in [resonant-exception.md](resonant-exception.md). It is compatible with the [uniform channel gap](operator-channel-route.md): averaging over cubic coefficients before choosing a vector is a different operation.

## Dynamical input

The [cubic dynamical theorem](cubic-dynamical-compression.md) proves that for every fixed $S>0$ and every fixed bath interval $J_0$ with nonempty interior,

$$
\inf_{\substack{u\in\operatorname{Ran}\mathbf1_{J_0}(G_L)\\\|u\|=1}}
\langle u,V_Su\rangle\xrightarrow{\Pr}0,
\qquad
V_S=\frac1{2S}\int_{-S}^{S}e^{itK_L}Ve^{-itK_L}\,dt.
\tag{2}
$$

The chosen vector can depend on both bath and cubic disorder. The same cubic operator-norm bound used throughout this exploration supplies a fixed $M_0$ for which

$$
\Pr(\|V\|>M_0)\le Ce^{-cL}.
\tag{3}
$$

Only (2) for fixed $S$, together with (3), is used below. In particular, the proof does not exchange an uncontrolled increasing-time limit with $L\to\infty$.

## Positive time-frequency localization

Choose a real $h\in C_c^\infty((-1,1))$ with $\int h(x)^2\,dx=1$. For a physical-energy center $a\in\mathbb R$, define

$$
H_{a,w}=w^{-1/2}h\!\left(\frac{K_L-a}{w}\right).
$$

Functional calculus gives the exact resolution

$$
\int_{\mathbb R}H_{a,w}^2\,da=I.
$$

The completely positive map

$$
\Phi_w(V)=\int_{\mathbb R}H_{a,w}VH_{a,w}\,da
$$

is also a positive time average:

$$
\boxed{
\Phi_w(V)=
\int_{\mathbb R}k_w(t)e^{itK_L}Ve^{-itK_L}\,dt,
\qquad
k_w(t)=\frac{w}{2\pi}|\widehat h(wt)|^2.
}
\tag{4}
$$

Use the Fourier convention $\widehat h(t)=\int e^{-itx}h(x)\,dx$. To prove (4), in a $K_L$ eigenbasis the energy integral multiplies a matrix element by
$\int h(x)h(x+(\lambda_j-\lambda_i)/w)\,dx$.
Its Fourier transform is $|\widehat h|^2$. Since $h$ is real, $k_w$ is even; the sign convention in the unitary conjugation is immaterial.

Plancherel gives $\int k_w=1$, and $k_w\ge0$. There is a fixed $c_h$ with $\sup_t k_w(t)\le c_hw$. Define

$$
r_h(R)=\frac1{2\pi}\int_{|s|>R}|\widehat h(s)|^2\,ds.
$$

It tends to zero faster than any inverse power, although only convergence to zero is needed. For every unit vector $u$ and every $S>0$, positivity gives, on the event $\|V\|\le M_0$,

$$
\boxed{
\langle u,\Phi_w(V)u\rangle
\le 2c_hwS\,\langle u,V_Su\rangle
+M_0r_h(wS).
}
\tag{5}
$$

There is no cancellation estimate in (5): both integrands are nonnegative.

## Proof of the resonant-window theorem

Choose a closed interval $J_0$ with nonempty interior strictly inside $J$. Fix $\epsilon>0$ and choose a sufficiently large but fixed $S$ so that $M_0r_h(wS)<\epsilon/4$. Apply (2) at that fixed $S$. With probability tending to one, there is a unit vector $u$ supported in $J_0$ with

$$
2c_hwS\langle u,V_Su\rangle<\epsilon/4.
$$

Together with (3) and (5), this gives
$\langle u,\Phi_w(V)u\rangle<\epsilon/2$.

Put $u_a=H_{a,w}u$. Then

$$
\int\|u_a\|^2\,da=1,\qquad
\int\langle u_a,Vu_a\rangle\,da
=\langle u,\Phi_w(V)u\rangle.
$$

Thus the latter integral is a probability-weighted average of the Rayleigh quotients of the nonzero normalized vectors $u_a/\|u_a\|$. At least one such vector has Rayleigh quotient below $\epsilon$.

Its bath spectral support lies in

$$
[a/\sqrt L-w/\sqrt L,\ a/\sqrt L+w/\sqrt L]
$$

and also in $J_0$. A nonzero component has $a/\sqrt L$ within distance $w/\sqrt L$ of $J_0$, hence inside $J$ for all sufficiently large $L$. This proves (1).

The order of quantifiers is explicit: first fix the desired window width and error, then choose a finite averaging time, and only then take $L\to\infty$. The vectors selected from the energy filter are allowed to depend on the full realized coupling.

## A window chosen without the cubic disorder

The obstruction can be placed on a projection independent of $C_L$, although its center need not be a predetermined number.

Use a deterministic grid of centers in $J$ with spacing $w/(2\sqrt L)$, and retain windows of half-width $w/\sqrt L$. Applying (1) first with half-width $w/2$ and a smaller interior interval shows that the minimum over this grid also tends to zero: the smaller bad window fits inside the grid window with the nearest center. There are only $O_J(\sqrt L/w)$ grid centers.

Conditional on $G_L$, each nonempty grid projection is deterministic. For such a projection $P$, the function

$$
f_P(C)=s_{\min}(C|_{\operatorname{Ran}P})
$$

is Lipschitz in the real Gaussian cubic coefficient vector with constant $CL^{-3/4}$. Indeed, the deterministic cubic coefficient inequality in [cubic frame concentration](cubic-frame-concentration.md) gives

$$
\|C(\xi)-C(\xi')\|_{\mathrm{op}}
\le CL^{-3/4}\|\xi-\xi'\|_2,
$$

and a least singular value is one-Lipschitz in operator norm. Gaussian concentration therefore gives

$$
\Pr_C\bigl(|f_P-\mathbb E_Cf_P|>t\mid G_L\bigr)
\le2e^{-cL^{3/2}t^2}.
$$

Take $t=L^{-1/2}$ and union bound over the grid. Uniformly in the bath, the grid singular values differ from their conditional means by at most $L^{-1/2}$ except with probability tending to zero. Since their realized minimum tends to zero, the minimum of their conditional means does too.

Choose the first grid center attaining that conditional-mean minimum. It is a measurable function of $G_L$ alone. Denoting its projection by $\widehat P_L$,

$$
\boxed{
s_{\min}(C_L|_{\operatorname{Ran}\widehat P_L})
\xrightarrow{\Pr}0,
\qquad \widehat P_L\ \text{is independent of }C_L.
}
\tag{6}
$$

This is an existence statement for a bath-selected center, not an efficient prescription for evaluating its conditional mean. Empty grid projections are omitted; the construction above ensures that a nonempty one exists with probability tending to one.

For $w<\sqrt{48}$, (6) and the uniform channel theorem hold simultaneously. Thus even this actual quartic-bath family has a strict conditional row-covariance gap together with a realized near-kernel. The generic Gaussian-comparison obstruction is not merely a hypothetical substitute ensemble.

## Polarized quasimodes of the original Hamiltonian

The fixed-$w$ convergence also gives a nonquantitative shrinking-width consequence. A standard diagonal choice provides deterministic sequences $w_L\downarrow0$ and $\epsilon_L\downarrow0$ such that, with probability tending to one, there are a central center $E_L$ and a normalized bath vector $u_L$ with

$$
\|(G_L-E_L)u_L\|\le\frac{w_L}{\sqrt L},
\qquad
\|C_Lu_L\|\le\epsilon_L.
\tag{7}
$$

For example, for each integer $j$, choose a sufficiently large size threshold so that (1) at $w=1/j$ gives coupling square below $j^{-2}$ with failure below $1/j$, then let $j$ increase stepwise with $L$. No explicit rate for these sequences is asserted. A measurable approximate minimizer can be selected by finite-dimensional spectral calculus. Choose the vector using only $G_L,C_L$.

Return to the exact cavity decomposition on positive total parity:

$$
H_+=
\begin{pmatrix}
\sqrt{a_0}G_+ +K_+&B\\
B^\dagger&\sqrt{a_0}G_- -K_-
\end{pmatrix},
\qquad
a_0=\frac{\binom L4}{\binom{L+2}4}.
$$

Choose the cubic convention so that on the positive bath sector
$B^\dagger=\sqrt{v_N}\,C_L$, where
$v_N=2\binom L3/\binom{L+2}4=O(L^{-1})$.
The quadratic bath $K$ is independent of $G_L,C_L$ and satisfies

$$
\mathbb E_KK^2=a_2I,
\qquad a_2=\frac{\binom L2}{\binom{L+2}4}=O(L^{-2}).
$$

Conditional on the selected $u_L$,

$$
\mathbb E_K\|Ku_L\|^2=a_2,
\qquad L\|Ku_L\|^2\xrightarrow{\Pr}0.
$$

Set $\psi_L=|0\rangle\otimes u_L$ and $e_L=\sqrt{a_0}E_L$. Then $\psi_L$ has positive total parity and an exactly pure first mode, while

$$
\begin{aligned}
\|(H_N-e_L)\psi_L\|^2
&=\|(\sqrt{a_0}(G_L-E_L)+K)u_L\|^2
+v_N\|C_Lu_L\|^2\\
&\le\frac{2a_0w_L^2}{L}
+2\|Ku_L\|^2+v_N\epsilon_L^2.
\end{aligned}
$$

Consequently,

$$
\boxed{
\|(H_N-e_L)\psi_L\|=o_{\Pr}(N^{-1/2}),
\qquad
\langle\psi_L,Z_1\psi_L\rangle=1.
}
\tag{8}
$$

The energy centers can be chosen in any fixed interior interval such as $(-1/2,1/2)$. Projection onto the full central band then loses norm squared only $o_{\Pr}(N^{-1})$. After normalizing that projection, one obtains a positive-parity central-band vector with the same residual order and first-mode polarization $1-o_{\Pr}(N^{-1})$.

These are quasimodes, not exact eigenvectors. Their residuals remain uncontrolled relative to exponentially small level spacings, so (8) gives no counterexample to the requested eigenstate statement.

## Actual mixed bath windows and the positive-operator proposal

The same construction rules out the proposed uniform lower bound for the actual mixed diagonal bath. Put $A_{\rm b}=\sqrt{a_0}G_+ +K_+$. Equation (7) and independence of $K$ give

$$
\|(A_{\rm b}-e_L)u_L\|=o_{\Pr}(L^{-1/2}).
$$

For any fixed $w>0$, projecting $u_L$ onto
$\mathbf1_{|A_{\rm b}-e_L|\le w/\sqrt L}$
loses norm $o_{\Pr}(1)$. Since $\|C_L\|$ is bounded with high probability, the normalized projected vector still has cubic coupling norm tending to zero. The opposite bath sector follows by the same argument with the other complex cubic convention and the sign of $K$ reversed; a finite union gives both statements simultaneously.

For every fixed $\beta>0$, positivity and (7) also imply

$$
\boxed{
L\,\inf_{e\in J}
\lambda_{\min}\left((A_{\rm b}-e)^2+\frac{\beta}{L}C_L^\dagger C_L\right)
\xrightarrow{\Pr}0
}
\tag{9}
$$

for a fixed central interval containing the constructed centers. Thus the proposed uniform $\kappa/L$ gap for this mixed positive operator is false for every $\kappa>0$. A lower bound at a parametrically smaller scale is not addressed.

## Research consequence

The new positive channel gap remains valid, including its extension to the actual mixed blocks. What fails is the attempted promotion of that conditional covariance information into a uniform realized-coupling lower bound across all resonant energy windows. The realized near-kernel vectors are coherent and depend on the cubic disorder, or occur in bath-selected windows whose conditional least singular value is small.

This removes one proposed intermediate route to strong ETH. It does not decide the original proposition, because all constructions still use coherent combinations of exact bath or full-system energy eigenstates. Future work must retain a finer energy resolution or use an argument specific to the exact eigenvalue equation rather than a uniform bound on whole resonant windows.

