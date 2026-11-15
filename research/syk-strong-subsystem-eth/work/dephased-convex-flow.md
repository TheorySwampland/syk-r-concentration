# Positive-square flow for exact diagonal moments

Status: the exact quartic-disorder generator of every convex dephased observable is written as a difference of two positive weighted squares. This includes arbitrarily high even moments, with the coherent covariance terms and microscopic denominators retained. A complementary-support selection rule also extends to a signed adaptive worst eigenstate. No comparison that suppresses its amplitude is proved here. The new derivation has not received independent review.

The [entry](../ENTRY.md) was read in full. The source route's existing finite-response and regularization results are not repeated. This continuation instead uses an exact positive representation of the energy diagonal.

The subsequent [Gaussian cutoff theorem](ou-degeneracy-cutoff.md) uses the proved global codimension-two bound to remove the degeneracy and coefficient-norm boundary for these bounded smooth moments. It gives a cutoff balance without separately integrating the two positive forms; if either is integrable, both are and their expectations agree. Typical-event and discontinuous-selector boundaries remain separate, and the quantitative square comparison is still unproved.

## Setup

Work in the positive-parity sector, with normalized trace $\tau=D^{-1}\operatorname{Tr}$. At a simple spectrum write

$$
H=\sum_jE_jP_j,
\qquad
\mathcal D(X)=\sum_jP_jXP_j,
\qquad
\mathcal O=I-\mathcal D.
$$

For a fixed Hermitian observable $A$, define

$$
B=\mathcal D(A)=\sum_ja_jP_j,
\qquad C=A-B,
\qquad
\mathcal R(X)=\sum_{j\ne k}\frac{P_jXP_k}{E_j-E_k},
\qquad K=\mathcal R(A).
$$

Then $B,C$ are Hermitian, $K$ is anti-Hermitian, and

$$
[H,K]=C,
\qquad [H,B]=0,
\qquad \mathcal D(K)=0.
$$

The inverse gaps in $\mathcal R$ are exact. They are not replaced by a smooth spectral scale.

Let $\phi$ be a convex $C^2$ real function on an interval containing the spectrum of $B$, and put

$$
\Phi_\phi(H)=\tau\phi(B).
$$

For the local involution, $\|B\|\le1$. The choices $\phi(x)=x^{2p}$ give all positive diagonal moments, including $p$ depending on $N$.

## Positive divided-difference weight

In the energy eigenbasis define

$$
\ell_{jk}=\begin{cases}
\displaystyle\frac{\phi'(a_j)-\phi'(a_k)}{a_j-a_k},&a_j\ne a_k,\\[6pt]
\phi''(a_j),&a_j=a_k.
\end{cases}
$$

Convexity gives $\ell_{jk}\ge0$. For Hermitian matrices define the real weighted Hilbert–Schmidt inner product

$$
\langle X,Y\rangle_{\phi,B}
=\frac1D\sum_{j,k}\ell_{jk}
\operatorname{Re}(\overline{X_{jk}}Y_{jk}),
\qquad \|X\|_{\phi,B}^2=\langle X,X\rangle_{\phi,B}.
$$

This may be a seminorm. Its positivity is an entrywise quadratic-form fact; no claim that the divided-difference map is completely positive is needed. Diagonal and off-diagonal matrices are orthogonal in this inner product.

For a Hermitian perturbation direction $V$, set

$$
W_V=[V,K],
\qquad M_V=-\mathcal R([V,B]).
$$

Both are Hermitian, and $M_V$ is off diagonal.

## Exact convex-moment Hessian

**Proved.** On the simple-spectrum locus,

$$
\boxed{\quad
\Phi_\phi''[V,V]
=\|W_V\|_{\phi,B}^2
-\|M_V+\mathcal O(W_V)\|_{\phi,B}^2.
\quad}
\tag{1}
$$

Thus the entire second variation, including the coherent eigenvector terms, has an exact completion into two positive quantities. No assumption on the noise covariance enters this identity.

### Derivation

Differentiate $[H,B]=0$. Its off-diagonal part gives $\mathcal O(B'[V])=M_V$. The ordinary eigenvector perturbation formula gives

$$
a_j'[V]=2\operatorname{Re}\sum_{k\ne j}
\frac{A_{jk}V_{kj}}{E_j-E_k}
=-(W_V)_{jj}.
$$

Hence

$$
B'[V]=M_V-\mathcal D(W_V).
\tag{2}
$$

Differentiating $[H,K]=A-B$ and using (2) gives

$$
\mathcal O(K'[V])
=-\mathcal R\bigl(M_V+\mathcal O(W_V)\bigr).
\tag{3}
$$

The diagonal part of $K'[V]$ will not contribute below, because it is paired with a commutator with the diagonal matrix $\phi'(B)$.

Since the trace against $\phi'(B)$ kills the off-diagonal term in (2),

$$
\Phi_\phi'[V]=-\tau\bigl(\phi'(B)W_V\bigr).
\tag{4}
$$

The Fréchet derivative of $\phi'(B)$ multiplies matrix entry $(j,k)$ by $\ell_{jk}$. Differentiating (4), substituting (2)–(3), and using

$$
[\phi'(B),V]_{jk}
=\ell_{jk}(E_j-E_k)(M_V)_{jk}
$$

therefore gives

$$
\Phi_\phi''[V,V]
=\|\mathcal D(W_V)\|_{\phi,B}^2
-\|M_V\|_{\phi,B}^2
-2\langle M_V,\mathcal O(W_V)\rangle_{\phi,B}.
$$

Completing the square, and using the weighted orthogonality of diagonal and off-diagonal parts, proves (1).

For $\phi(x)=x^2$, the weight is identically $2$, recovering the quadratic identity independently derived in [dephased-mass-dirichlet.md](dephased-mass-dirichlet.md).

As a finite-dimensional diagnostic, one fixed-seed complex Hermitian $5\times5$ example compared (1) with a centered source finite difference of step $10^{-4}$. For $\phi=x^2,x^4,x^6$, the absolute discrepancies were approximately $4.0\times10^{-8}$, $8.6\times10^{-7}$, and $3.7\times10^{-6}$, respectively. This checks the implementation of the signs and divided differences; the proof is the exact derivation above.

## Actual quartic Gaussian generator

Let

$$
H(J)=\sum_{|I|=4}J_IV_I,
\qquad V_I=\Gamma_I/\sqrt{\binom N4},
\qquad
\Sigma_4(X)=\sum_IV_IXV_I.
$$

Under stationary Gaussian Ornstein–Uhlenbeck noise,

$$
dJ_I=-J_I\,dt+\sqrt2\,dB_I,
\qquad
\mathcal L=\sum_I\partial_I^2-\sum_IJ_I\partial_I.
$$

Scaling $J$ by a positive scalar leaves the eigenprojectors, $B$, and $\Phi_\phi$ unchanged. Thus the radial part of the generator annihilates $\Phi_\phi$ locally. Equation (1) yields the exact identity

$$
\boxed{\quad
\mathcal L\Phi_\phi
=\sum_{|I|=4}
\left[
\|[V_I,K]\|_{\phi,B}^2
-\|M_I+\mathcal O[V_I,K]\|_{\phi,B}^2
\right],
\qquad M_I=-\mathcal R[V_I,B].
\quad}
\tag{5}
$$

This formula uses the actual correlated quartic directions $V_I$. It does not replace them by matrix-entry noise or drop off-diagonal covariance.

For $\phi(x)=x^{2p}$, its left side is the generator of

$$
\Phi_p=\frac1D\sum_ja_j^{2p}.
$$

The formula is exact for every positive integer $p$; there is no fixed-word or finite-order expansion range. The coefficient weights are

$$
\ell_{jk}=2p\frac{a_j^{2p-1}-a_k^{2p-1}}{a_j-a_k},
\qquad
\ell_{jj}=2p(2p-1)a_j^{2p-2}.
$$

The first positive term of (5) is a weighted noise Dirichlet form. At $p=1$ it simplifies to

$$
\sum_I\|[V_I,K]\|_{x^2,B}^2
=4\langle K,(I-\Sigma_4)K\rangle_{2,\tau}.
$$

For general $p$, $|a_j|\le1$ implies $\ell_{jk}\le2p(2p-1)$ and hence the safe upper bound

$$
\sum_I\|[V_I,K]\|_{\phi,B}^2
\le4p(2p-1)\langle K,(I-\Sigma_4)K\rangle_{2,\tau}.
$$

This retains $K$ and its inverse gaps. It is not a closed estimate in $\Phi_p$.

## Stationarity without discarding a boundary

The identities above are valid locally wherever the spectrum is simple. For a smooth cutoff $\chi$ compactly supported in that locus and in bounded coefficient norm, Gaussian integration by parts gives

$$
\boxed{\quad
\mathbb E\chi\sum_I
\left[
\|W_I\|_{\phi,B}^2
-\|M_I+\mathcal O W_I\|_{\phi,B}^2
\right]
=-\mathbb E\bigl[\nabla\chi\cdot\nabla\Phi_\phi\bigr].
\quad}
\tag{6}
$$

Almost-sure simplicity alone would not justify sending the cutoff to one, because the two positive terms can contain nonintegrable inverse-gap factors. The later [cutoff theorem](ou-degeneracy-cutoff.md) supplies a specific sequence for which this boundary tends to zero. When neither positive form is known integrable, the result is a cutoff balance, not subtraction of two finite expectations. The same theorem removes pathwise stopping at degeneracy for the coefficient OU diffusion, without asserting unconditioned squared-gap integrability.

The completed square makes the required comparison concrete. Suppressing high diagonal moments requires control of the negative weighted square relative to the positive weighted Dirichlet term. A comparison on only a typical-disorder region still needs its additional boundary or complement controlled. Neither term has an established comparison of the needed strength. Their positivity does not determine the sign of their difference.

## What the bilinear channel eigenrelation adds

For the bilinear $A$, $\Sigma_4(A)=\mu_2A$, where $\mu_2$ is the largest nonidentity channel eigenvalue for sufficiently large $N$. Put $B=\mathcal D(A)$ and $C=A-B$ as above. The exact unweighted identity from [dephased-mass-dirichlet.md](dephased-mass-dirichlet.md) is

$$
\langle B,\Sigma_4(C)\rangle
=\langle C,(\mu_2I-\Sigma_4)C\rangle
=\langle B,(\mu_2I-\Sigma_4)B\rangle\ge0.
$$

Equivalently, with $c_{jk}=\operatorname{Tr}(P_k\Sigma_4(P_j))$,

$$
\frac1{2D}\sum_{j,k}c_{jk}(a_j-a_k)^2
=(1-\mu_2)\tau B^2
+\langle C,(\mu_2I-\Sigma_4)C\rangle.
$$

The sign is genuine before inserting inverse gaps. Formula (5) shows precisely why it cannot be transferred unchanged to the disorder flow: $M_I$ and $K$ place the reduced resolvent between different covariance factors. The channel eigenrelation has not been assumed to commute with those resolvents.

## The chaos character reaches an adaptive worst eigenstate

There is an unconditional extension of the earlier fixed-index selection rule. Let $\mathcal J(H)$ be the set of ordered indices in the prescribed central band. If it is nonempty, choose the least index $j_*(J)$ maximizing $|a_j(J)|$ there, and set

$$
F_*(J)=a_{j_*(J)}(J).
$$

Set $F_*=0$ for an empty band, and use zero for an empty maximum below. This auxiliary convention does not replace the task's empty-band failure convention; that probability is already known to vanish. The squared amplitude is exactly

$$
F_*^2=\max_{j\in\mathcal J(H)}|a_j|^2
$$

on the nonempty event.

Every antiunitary coupling reflection $J\mapsto J^{(r)}$ used in the complementary-support argument preserves the ordered spectrum, the band, and every $|a_j|$, while multiplying all $a_j$ by the same character $\chi_r$. The deterministic tie rule is therefore invariant, and

$$
F_*(J^{(r)})=\chi_rF_*(J).
$$

The Hermite-incidence proof from [hyperpfaffian-dephasing.md](hyperpfaffian-dephasing.md) now applies to this bounded adaptive function. Its Gaussian chaos rank is at least $p_0=(N-2)/4$, and for correlated Gaussian disorders $J_\rho$,

$$
\boxed{\quad
0\le\mathbb E[F_*(J)F_*(J_\rho)]
\le\rho^{p_0}\mathbb E\max_{j\in\mathcal J(H)}|a_j|^2.
\quad}
\tag{7}
$$

The same conclusion holds for any bounded odd function of $F_*$. This is a constraint directly on the signed worst-state statistic, without an eigenvalue-index union bound.

Its limitation is explicit. High chaos rank still does not bound the amplitude on the right. Moreover $F_*$ can jump when two opposite-sign diagonals exchange the largest absolute value, or when the selected state crosses a band boundary. A Gaussian Sobolev or generator argument for this selector therefore requires additional switching-boundary control. One cannot replace its gradient by the gradient of a single selected eigenstate and discard those switching sets.

## Current consequence

The full correlated moment drift has now been converted into two specified positive weighted forms for every even moment, and the high-chaos symmetry extends to the adaptive worst-state statistic itself. These are exact-eigenstate statements with no source averaging or coherent-window replacement.

What remains is a quantitative comparison or cancellation of the weighted forms in (5), together with control of inverse-gap and selector boundaries when taking unconditioned expectations. The formulas neither supply that comparison nor infer thermal amplitudes merely from fast disorder motion. No proof of the original supremum assertion is claimed.
