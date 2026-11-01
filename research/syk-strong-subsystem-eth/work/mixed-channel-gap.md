# Channel gap for the actual mixed cavity block

Status: the uniform cubic-channel contraction is extended from the pure quartic bath to both actual diagonal cavity blocks. The proof retains the independent quadratic perturbation at its physical scale. It does not invoke a pure-quartic local law for a mixed Hamiltonian, and it does not infer invertibility of a realized cubic coupling from its mean covariance. The new argument has not received independent review.

## Model and statement

Let $L=N-2=8k$, $M=\binom{L+2}{4}$, and let

$$
H=\frac1{\sqrt M}\sum_{|I|=4}g_I\Gamma_I,
\qquad
K=\frac1{\sqrt M}\sum_{|J|=2}h_J\Gamma_J,
$$

with independent standard real Gaussian coefficients and Hermitian Clifford involutions. Overall sign conventions can be absorbed into those independent coefficients. Define the two full bath operators

$$
T_\varepsilon=H+\varepsilon K,
\qquad \varepsilon\in\{+1,-1\}.
$$

The actual diagonal cavity blocks are $A_{\rm b}=(T_+)_+$ and $D_{\rm b}=(T_-)_-$, where the subscripts outside parentheses specify bath parity. Put

$$
\Sigma_3(X)=\binom L3^{-1}\sum_{|S|=3}\Gamma_SX\Gamma_S.
$$

**Proved.** For every fixed $E_*<\infty$ and $0\le w_0<\sqrt{48}$, there are constants $c,C,c'>0$ such that, for all sufficiently large $L$, with probability at least $1-Ce^{-c'L}$,

$$
\boxed{\quad
\sup_{\varepsilon=\pm1}\sup_{|E|\le E_*}\sup_{0\le w\le w_0}
\left\|\Sigma_3\!\left(
\mathbf1_{\{|T_\varepsilon-E|\le w/\sqrt L\}}
\right)\right\|
\le1-c.
\quad}
$$

The inequality is simultaneous in both parity directions and controls every coherent source vector. Restricting the target projection to the positive block of $T_+$ or the negative block of $T_-$ gives precisely the conditional covariance bound required for the actual cavity blocks.

## Common event

Write

$$
q_H=\tau(H^2),\qquad q_K=\tau(K^2),
\qquad R_H=P_4(H^2),
\qquad T_2=P_2\{H,K\}.
$$

The scalar means are

$$
\mathbb E q_H=a_0:=\frac{\binom L4}{M}
=\frac{(L-2)(L-3)}{(L+2)(L+1)}\to1,
\qquad
\mathbb E q_K=\frac{12}{(L+2)(L+1)}.
$$

The [quartic-square theorem](quartic-square-channel.md), the supplied Jacobian event used in [the fourth-moment proof](channel-fourth-moment.md), and Gaussian coefficient concentration give a common event of probability at least $1-Ce^{-cL}$ on which

$$
|q_H-a_0|\le CL^{-3/2},
\quad q_K\le CL^{-2},
\quad \|R_H\|\le CL^{-1/2},
\quad \|K\|\le CL^{-1/2},
\quad \|T_2\|\le CL^{-3/2}.
\tag{1}
$$

The quadratic norm estimate follows from canonical diagonalization:
$\|K\|^2\le(L/2)q_K$.

For completeness, the mixed contraction has exact mean square

$$
\mathbb E\|T_2\|_{2,\tau}^2
=\frac{24\binom L4}{M^2}=O(L^{-4}).
$$

Its stronger tail needed in (1) is proved in [mixed-channel-algebra.md](mixed-channel-algebra.md). Conditional on the quadratic coefficient vector, the quadratic Clifford coefficient vector of $T_2$ is Gaussian with effective rank of order $L^2$. Hence $\|T_2\|_{2,\tau}\le CL^{-2}$ except with probability $Ce^{-cL^2}$; the quadratic canonical inequality then gives its stated operator norm. No independence among the resulting quadratic coefficients is assumed.

All estimates below use this same event. No energy grid or source-vector net is introduced.

## Orthogonal channel variance

Let $\lambda_s$ denote the cubic-channel multiplier on even Clifford degree $s$:

$$
\lambda_s
=1-\frac{6s}{L}
+\frac{12s(s-1)}{L(L-1)}
-\frac{8s(s-1)(s-2)}{L(L-1)(L-2)}.
$$

The exact degree decompositions are

$$
H^2=q_HI+R_H+P_8(H^2),
\qquad K^2=q_KI+P_4(K^2),
\qquad \{H,K\}=T_2+P_6\{H,K\}.
$$

Since $\Sigma_3(T_\varepsilon)=\lambda_4H+\varepsilon\lambda_2K$, the completely positive variance

$$
\mathcal V_\varepsilon
=\Sigma_3(T_\varepsilon^2)
-\Sigma_3(T_\varepsilon)^2
$$

has the exact expansion

$$
\begin{aligned}
\mathcal V_\varepsilon={}&
(\lambda_8-\lambda_4^2)H^2
+(1-\lambda_8)q_HI
+(\lambda_4-\lambda_8)R_H\\
&+(\lambda_4-\lambda_2^2)K^2
+(1-\lambda_4)q_KI\\
&+\varepsilon(\lambda_6-\lambda_4\lambda_2)\{H,K\}
+\varepsilon(\lambda_2-\lambda_6)T_2.
\end{aligned}
\tag{2}
$$

The cancellation in the mixed term is essential:

$$
\lambda_8-\lambda_4^2=O(L^{-2}),
\quad \lambda_4-\lambda_2^2=O(L^{-2}),
\quad \lambda_6-\lambda_4\lambda_2=O(L^{-2}).
$$

Also $1-\lambda_8=48/L+O(L^{-2})$, while $\lambda_4-\lambda_8$ and $\lambda_2-\lambda_6$ are $O(L^{-1})$.

For fixed $R<\infty$, put $Q_{\varepsilon,R}=\mathbf1_{[-R,R]}(T_\varepsilon)$. On its range,

$$
\|HQ_{\varepsilon,R}\|
\le R+\|K\|.
$$

Consequently the $H^2$ term in (2), after multiplication by $L$ and compression to this range, is $O_R(L^{-1})$. The quartic contraction contributes $O(L^{-1/2})$, the quadratic terms contribute $O(L^{-2})$, and the mixed terms contribute $O_R(L^{-3/2})$. The scalar term tends to $48$. Thus

$$
\boxed{\quad
\left\|Q_{\varepsilon,R}
\bigl(L\mathcal V_\varepsilon-48I\bigr)
Q_{\varepsilon,R}\right\|
\le C_RL^{-1/2},
\qquad \varepsilon=\pm1.
\quad}
\tag{3}
$$

This is uniform on the full broad central source space, including disorder-dependent coherent vectors.

## Centered second transfer moment

The same event gives the direct analogue of the pure-quartic centered moment. Let

$$
P^\varepsilon_{E,w}
=\mathbf1_{\{|T_\varepsilon-E|\le w/\sqrt L\}}.
$$

For fixed $E_*,w_*<\infty$, uniformly over $|E|\le E_*$, $0\le w\le w_*$ and both signs,

$$
\boxed{\quad
\left\|P^\varepsilon_{E,w}
\left[L\Sigma_3((T_\varepsilon-E)^2)
-L(T_\varepsilon-E)^2-48I\right]
P^\varepsilon_{E,w}\right\|
\le C_{E_*,w_*}L^{-1/2}.
\quad}
\tag{4}
$$

Indeed,

$$
\Sigma_3((T_\varepsilon-E)^2)
=\mathcal V_\varepsilon+
\bigl(\Sigma_3(T_\varepsilon)-E\bigr)^2.
$$

The drift

$$
D_\varepsilon:=\Sigma_3(T_\varepsilon)-T_\varepsilon
=(\lambda_4-1)H+\varepsilon(\lambda_2-1)K
$$

has $\|D_\varepsilon P^\varepsilon_{E,w}\|=O_{E_*,w_*}(L^{-1})$. Expanding the square relative to $T_\varepsilon-E$ changes the compressed expression by $O(L^{-3/2})$ before multiplication by $L$. Equation (3) completes the proof.

## First and second commutator column

The mixed Hamiltonian also satisfies the two column bounds needed by the high-rank channel argument. Write

$$
Y_{H,i}=[H,\eta_i],\qquad X_{H,i}=[H,[H,\eta_i]],
$$

and similarly for $K$ and $T_\varepsilon$. The supplied Jacobian argument, rescaled by $H=\sqrt{a_0}G$, gives

$$
\|Y_{H,\mathrm{col}}\|\le C,
\qquad \|X_{H,\mathrm{col}}\|\le CL^{-1/2}.
\tag{5}
$$

These are operator-column norms, so the first squared norm is $\|\sum_iY_{H,i}^\dagger Y_{H,i}\|$.

For the quadratic part, write $K=i\sum_{i<j}k_{ij}\eta_i\eta_j$ and extend $k$ antisymmetrically. There is a numerical matrix $B_K=-2ik$ such that

$$
Y_{K,\mathrm{col}}=B_K\eta_{\mathrm{col}},
\qquad
\|B_K\|\le\sqrt{8q_K}=O(L^{-1}).
$$

The scalar identity

$$
\sum_iY_{K,i}^\dagger Y_{K,i}=8q_KI
$$

follows by canceling the off-diagonal terms in the real symmetric matrix $k^{\mathsf T}k$. Therefore

$$
\|Y_{K,\mathrm{col}}\|=O(L^{-1}),
\qquad
\|X_{K,\mathrm{col}}\|
\le\|B_K\|\|Y_{K,\mathrm{col}}\|=O(L^{-2}).
$$

For the two cross terms,

$$
\|([H,[K,\eta_i]])_i\|
=\|B_KY_{H,\mathrm{col}}\|=O(L^{-1}),
$$

$$
\|([K,[H,\eta_i]])_i\|
\le2\|K\|\|Y_{H,\mathrm{col}}\|=O(L^{-1/2}).
$$

Expanding $\operatorname{ad}_{T_\varepsilon}^2$ and applying the triangle inequality now yields, simultaneously for both signs,

$$
\boxed{\quad
\|Y_{T_\varepsilon,\mathrm{col}}\|\le C,
\qquad
\|X_{T_\varepsilon,\mathrm{col}}\|\le CL^{-1/2}.
\quad}
\tag{6}
$$

No Jacobian theorem for a mixed ensemble is being assumed.

The cubic product rule and ordered-index summation in [channel-fourth-moment.md](channel-fourth-moment.md) depend only on these two column bounds. Hence (6) gives

$$
\binom L3^{-1}\sum_{|S|=3}
[T_\varepsilon,\Gamma_S]^\dagger[T_\varepsilon,\Gamma_S]
\le\frac{C_2}{L}I,
$$

$$
\boxed{\quad
\binom L3^{-1}\sum_{|S|=3}
(\operatorname{ad}_{T_\varepsilon}^2\Gamma_S)^\dagger
(\operatorname{ad}_{T_\varepsilon}^2\Gamma_S)
\le\frac{C_4}{L^2}I.
\quad}
\tag{7}
$$

It also gives the coherent-window fourth-moment bound

$$
P^\varepsilon_{E,w}\Sigma_3((T_\varepsilon-E)^4)P^\varepsilon_{E,w}
\le\frac{3(w^4+4C_2w^2+C_4)}{L^2}P^\varepsilon_{E,w},
$$

uniformly for all real $E$ and $w\ge0$.

## Global channel contraction

The deterministic Stinespring argument from [operator-channel-route.md](operator-channel-route.md) now applies with $T=T_\varepsilon$. Its hypotheses have all been verified for the mixed bath:

* The scaled first intertwiner has bounded norm by the first line of (7).
* The scaled second intertwiner has bounded norm by the second line of (7).
* Its orthogonal first-derivative variance is at least $48-o(1)$ on every fixed broad central source block by (3).

More explicitly, for the Stinespring isometry $V\psi=\binom L3^{-1/2}(\Gamma_S\psi)_S$, put

$$
A=\sqrt L\,T_{\rm source},\qquad
B=I\otimes\sqrt L\,T_{\rm target},\qquad
W_1=BV-VA,
\quad W_2=BW_1-W_1A.
$$

Then $\|W_1\|\le\sqrt{C_2}$ and $\|W_2\|\le\sqrt{C_4}$. The identity

$$
W_1^\dagger(I-VV^\dagger)W_1
=L\bigl[\Sigma_3(T^2)-\Sigma_3(T)^2\bigr]
$$

is exact without any assumption that $\Sigma_3(T)$ is a scalar multiple of $T$. This observation permits the mixed extension.

Choose $v_0\in(w_0^2,48)$ and then a sufficiently small fixed $t>0$ so that

$$
a_t:=\sqrt{v_0}-\frac t2\sqrt{C_4}>w_0.
$$

The operator-norm Taylor estimate for $e^{itB}Ve^{-itA}$ gives, on each broad central source space,

$$
\|\Sigma_3(e^{it\sqrt LT})Q_R(T)\|
\le\sqrt{1-t^2a_t^2}<\cos(tw_0).
$$

The positive cosine majorant of the target interval produces a strict constant contraction there. The unscaled first intertwiner is $O(L^{-1/2})$; the Sylvester localization argument consequently bounds all sources outside a fixed larger central band by $O(L^{-1/2})$. Combining these two parts proves the global norm statement at the beginning, uniformly over both signs, energies and widths.

## Consequence for the actual cavity

The channel gap now applies directly to spectral windows of $A_{\rm b}$ and $D_{\rm b}$, with their physical quadratic perturbation included. Conditional on these blocks, the covariance of the independent normalized cubic coupling is still the corresponding cubic channel. Thus the earlier qualification restricting the channel theorem to a pure quartic bath is removed.

The next distinction remains unchanged: a strict contraction of this conditional covariance does not by itself yield a lower singular-value bound for the realized cubic map, or mass balance for every eigenvector of the full block Hamiltonian. Those conclusions are not claimed here.

Subsequent continuation: [resonant-kernel-obstruction.md](resonant-kernel-obstruction.md) proves that the proposed uniform realized-coupling lower bound on these windows is false, including for the actual mixed blocks. The channel theorem above remains valid. The resulting polarized quasimodes do not decide exact eigenstate ETH.
