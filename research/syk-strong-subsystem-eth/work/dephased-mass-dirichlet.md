# A Dirichlet identity for the total dephased mass

Status: exact local identities combine the pair drift, observable diffusion, and coherent drift of the quartic disorder flow. The result is a difference of two nonnegative terms, with the actual quartic covariance channel retained. It does not yet give closed damping of the diagonal mass or its maximum. Independent review has not been performed.

The companion [convex-moment calculation](dephased-convex-flow.md) extends the completed square to every convex $C^2$ function using a positive divided-difference weight. It still supplies no quantitative comparison or maximum principle.

The later [Gaussian cutoff theorem](ou-degeneracy-cutoff.md) removes the degeneracy and coefficient-norm boundary for the bounded mass $f$. It preserves a cutoff balance even when the separate positive forms are not known integrable; if either is integrable, both are and their expectations agree. The remaining task is their quantitative comparison, with any additional typical-event boundary retained.

## Setup

Use the positive-parity sector and normalized trace $\tau=D^{-1}\operatorname{Tr}$. At a simple spectrum of $H$, let $\mathsf D=\mathsf D_H$ be energy dephasing and put

$$
A=i\gamma_1\gamma_2,\qquad
B=\mathsf D(A)=\sum_j a_jP_j,\qquad
C=A-B,\qquad
f=\tau B^2.
$$

The inverse Liouvillian on the off-diagonal subspace is

$$
\mathsf R(X)=\sum_{j\ne k}
\frac{P_jXP_k}{E_j-E_k}.
$$

It is zero on diagonal matrices. Define

$$
K=\mathsf R(A)=\mathsf R(C).
$$

Then $K^\dagger=-K$, $[H,K]=C$, and $\tau K=0$. Every microscopic gap is retained in $\mathsf R$; this is not a regularized inverse.

Write $V_I=\Gamma_I/\sqrt M$, $M=\binom N4$, and
$\Sigma(X)=\sum_IV_IXV_I=\Sigma_4(X)$, as in [diagonal-noise-flow.md](diagonal-noise-flow.md).

## Exact variation of the dephased observable

For a fixed Hermitian perturbation direction $V$, put

$$
M_V=-\mathsf R[V,B],\qquad
W_V=[V,K],\qquad
\mathsf O=I-\mathsf D.
$$

Both $M_V$ and $W_V$ are Hermitian, and $M_V$ is off diagonal. The derivative of the physical matrix $B(H)$ is

$$
\boxed{\quad B'[V]=M_V-\mathsf D(W_V).\quad}
$$

Its off-diagonal part follows by differentiating $[H,B]=0$. For the diagonal part, direct eigenvector differentiation gives

$$
(B'[V])_{jj}
=2\operatorname{Re}\sum_{k\ne j}
\frac{A_{jk}V_{kj}}{E_j-E_k}
=-[V,K]_{jj}.
$$

In particular, the diagonal observable noise and the change of its diagonalizing basis are separate orthogonal pieces of $B'[V]$.

The scalar mass has the first derivative

$$
f'[V]=2\tau(ZV),\qquad
Z=\mathsf R[B,A]=[B,K].
$$

Here $Z$ is Hermitian, with

$$
Z_{jk}=\frac{a_j-a_k}{E_j-E_k}A_{jk},\qquad j\ne k.
$$

Thus the ordinary Gaussian gradient of the total dephased mass also retains the gap-weighted difference of diagonal values. Clifford Bessel orthogonality yields

$$
\sum_I(\partial_If)^2\le\frac4M\|Z\|_{2,\tau}^2.
$$

## Completed square for the Hessian

The exact second variation is

$$
\boxed{\quad
f''[V,V]
=2\|W_V\|_{2,\tau}^2
-2\|M_V+\mathsf O(W_V)\|_{2,\tau}^2.
\quad}
$$

A short derivation uses the variational residual $B=A-[H,K]$. Orthogonality of $B$ to commutators with $H$ gives

$$
f'[V]=-2\tau(B[V,K]).
$$

Differentiating $[H,K]=A-B$ gives
$[H,K'[V]]=-B'[V]-[V,K]$. Cyclicity then gives

$$
f''[V,V]=-2\|B'[V]\|_{2,\tau}^2
-4\tau(B'[V]W_V).
$$

Insert $B'[V]=M_V-\mathsf D(W_V)$ and use diagonal/off-diagonal orthogonality. Completing the square proves the boxed formula. Equivalently,

$$
M_V+\mathsf O(W_V)=-[H,K'[V]].
$$

The second square is therefore the energy-weighted variation of the exact inverse-Liouvillian solution.

## Quartic Ornstein–Uhlenbeck generator

The radial derivative of $f$ vanishes, because positive rescaling of $H$ leaves dephasing unchanged. Consequently the local OU generator is the sum of the directional Hessians. The identity

$$
\sum_I\|[V_I,K]\|_{2,\tau}^2
=2\langle K,(I-\Sigma)K\rangle_{2,\tau}
$$

gives

$$
\boxed{\quad
\mathcal Lf
=4\langle K,(I-\Sigma_4)K\rangle_{2,\tau}
-2\sum_I
\|M_{V_I}+\mathsf O[V_I,K]\|_{2,\tau}^2.
\quad}
$$

Both displayed terms are nonnegative before their subtraction. This combines all three components of the projector-flow calculation. Expanding the square makes that correspondence explicit:

$$
\mathcal Lf
=-2\sum_I\|M_{V_I}\|_2^2
+2\sum_I\|\mathsf D[V_I,K]\|_2^2
-4\sum_I\langle M_{V_I},\mathsf O[V_I,K]\rangle_2.
$$

The first term is the positive pair-drift dissipation with its minus sign; the second is the diagonal observable's carré-du-champ; the last is exactly the coherent aggregate. In particular, the coherent contribution is not being discarded or replaced by independent matrix-entry noise.

One can locate its remaining obstruction algebraically. Define

$$
\mathcal T_{\mathsf R}
=\sum_I\operatorname{ad}_{V_I}\,
\mathsf R\,\operatorname{ad}_{V_I}.
$$

Then the coherent aggregate equals $4\langle B,\mathcal T_{\mathsf R}K\rangle_2$. Since $\mathsf R B=0$, it is also

$$
4\sum_I
\left\langle B,
[\operatorname{ad}_{V_I},\mathsf R]\,
\operatorname{ad}_{V_I}K\right\rangle_2.
$$

Thus it measures the failure of quartic-noise commutators to commute with the inverse Liouvillian. The scalar eigenoperator relation for $\Sigma_4(A)$ does not eliminate these resolvent commutators.

## A positive use of the exact channel eigenoperator

For sufficiently large $N$, the largest nonidentity eigenvalue of the quartic channel on a parity sector is its degree-two multiplier

$$
\mu_2=1-\frac{16(N-4)}{N(N-1)}.
$$

The fixed observable obeys $\Sigma_4(A)=\mu_2A$. Because $B,C$ are traceless, $\mu_2I-\Sigma_4$ is nonnegative on them. The dephasing orthogonality $\langle B,A\rangle=\|B\|_2^2=f$ gives the exact identity

$$
\boxed{\quad
\langle B,\Sigma_4(C)\rangle_2
=\langle B,(\mu_2I-\Sigma_4)B\rangle_2
=\langle C,(\mu_2I-\Sigma_4)C\rangle_2
\ge0.
\quad}
$$

Let $c_{jk}=\operatorname{Tr}(P_k\Sigma_4(P_j))$. Then

$$
\boxed{\quad
\frac1{2D}\sum_{j,k}c_{jk}(a_j-a_k)^2
=(1-\mu_2)f
+\langle C,(\mu_2I-\Sigma_4)C\rangle_2.
\quad}
$$

The last term is a nonnegative excess over the lowest nontrivial channel degree. It vanishes only when the relevant component lies in the top nonidentity channel eigenspace. This identifies an exact positive coherent term for the unweighted channel.

The OU pair drift instead contains $(E_j-E_k)^{-2}$. Its coherent term is the inverse-Liouvillian commutator above, rather than $\langle B,\Sigma_4(C)\rangle$. Transferring the unweighted sign to that different expression would require an additional comparison theorem.

For a nonlinear diagonal weight $B_\phi=\sum_j\phi'(a_j)P_j$, the analogous exact cross term is

$$
\langle B_\phi,\Sigma_4(C)\rangle_2
=\langle B_\phi,(\mu_2I-\Sigma_4)B\rangle_2.
$$

Positivity of $\mu_2I-\Sigma_4$ alone does not assign a sign to this mixed quadratic form. Thus this unweighted channel simplification does not supply a high-moment maximum principle. The companion convex-moment record gives an exact weighted completed square, with the unresolved comparison retained.

## Stationarity and remaining comparison

All formulas are local on the simple-spectrum locus. For a smooth cutoff $\chi$ compactly supported there, Gaussian integration by parts retains the safe identity

$$
\mathbb E[\chi\,\mathcal Lf]
=-\mathbb E[\nabla\chi\cdot\nabla f].
$$

Inserting the completed square gives a balance between two positive quantities and this boundary term. The subsequent cutoff theorem supplies a sequence for which the boundary tends to zero, without assuming squared-gap integrability. It does not make the separate positive quantities integrable automatically.

The useful new reduction is therefore explicit: a closed diagonal-mass argument would need to compare
$\sum_I\|M_{V_I}+\mathsf O[V_I,K]\|_2^2$
with the quartic-channel Dirichlet energy of $K$, retaining a remainder controlled by $f$ or its higher moments. The present identities do not establish that comparison. They show exactly where the known eigenoperator relation supplies positivity, and where the noncommuting microscopic resolvents prevent the same cancellation in the actual disorder generator.
