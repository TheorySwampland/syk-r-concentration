# Quartic source derivative and disorder noise

Status: exact finite-size identities for every deterministic ordered eigenvalue index isolate the unavoidable quartic diagonal response and express its disorder-noise correlation as a positive weighted spectral-chaos sum. They retain exact eigenstates and require no inverse-gap integration. They do not bound the worst diagonal amplitude. The derivation has not received independent review.

The [entry](../ENTRY.md) was read in full. This route exploits a distinction from a bilinear source: a quartic source is a translation in the actual Gaussian coefficient space. The [source regularization record](source-regularization.md) already proves that the source widths useful for the existing near-evenness bound exceed the widths contiguous to the original law. The identities below concern the unchanged Gaussian law and describe precisely what eigenvalue variance does control.

## Setup

Let $N=8k+2\ge10$, $M=\binom N4$, and write the selected-sector Hamiltonian as

$$
H(J)=\frac1{\sqrt M}\sum_{|I|=4}J_I\Gamma_I,
\qquad \Gamma_I=-\gamma_{i_1}\gamma_{i_2}\gamma_{i_3}\gamma_{i_4}.
$$

Thus $\Gamma_I$ is a Hermitian involution. Fix a deterministic ordered index $j$, write $\lambda_j(J)$ for its eigenvalue, and define

$$
a_{I,j}(J)=\langle\psi_j(J),\Gamma_I\psi_j(J)\rangle.
$$

The selected spectrum is simple almost surely, as proved in [obstruction-route.md](obstruction-route.md). Values on the null exceptional set can be chosen arbitrarily. The elementary global bound

$$
\|H(J)-H(K)\|\le M^{-1/2}\sum_I|J_I-K_I|\le|J-K|
$$

and Weyl's inequality make each ordered eigenvalue globally one-Lipschitz on coefficient space, with at most linear growth. Thus $\lambda_j$ belongs to Gaussian $W^{1,2}$ even though its spectral projector need not have a square-integrable derivative. Almost-sure simplicity and Hellmann–Feynman identify its weak derivative as

$$
\partial_I\lambda_j=\frac{a_{I,j}}{\sqrt M}
\quad\text{almost everywhere},
\qquad |a_{I,j}|\le1.
\tag{1}
$$

For clarity, no derivative of $a_{I,j}$ is needed below. Consequently none of the arguments silently assumes integrability of an inverse-gap Hessian.

Write $\lambda_j^{[p]}$ for the degree-$p$ orthogonal Gaussian Hermite component of $\lambda_j$, and put

$$
v_{j,p}=\mathbb E|\lambda_j^{[p]}|^2,
\qquad p\ge1.
$$

All expectations are under the original independent standardized couplings.

## Exact low-chaos response

**Proved.** For every deterministic $j$,

$$
\boxed{
\lambda_j^{[1]}=0,
\qquad
\lambda_j^{[2]}(J)
=\frac{\mathbb E\lambda_j}{2M}\left(\sum_IJ_I^2-M\right),
\qquad
a_{I,j}^{[1]}(J)=\frac{\mathbb E\lambda_j}{\sqrt M}J_I.
}
\tag{2}
$$

Also $\mathbb E a_{I,j}=0$.

To prove the symmetry statements, choose signs $\epsilon_1,\ldots,\epsilon_N$ with $\prod_r\epsilon_r=1$. The corresponding special orthogonal Majorana transformation is implemented within the selected parity sector. It acts on the coefficients as $J_I\mapsto(\prod_{r\in I}\epsilon_r)J_I$ and leaves every ordered eigenvalue invariant. Every nonempty proper label subset can be assigned negative character by an even sign flip. Since $N\ge10$ and $|I\triangle K|\le8$, this kills $\mathbb E[\lambda_jJ_I]$ and $\mathbb E[\lambda_jJ_IJ_K]$ for $I\ne K$. Permutations of Majorana labels, with a compensating sign when needed to make the transformation special orthogonal, show that $\mathbb E[\lambda_j(J_I^2-1)]$ is the same for every $I$.

Positive radial homogeneity gives $\sum_IJ_I\partial_I\lambda_j=\lambda_j$. Gaussian integration by parts, justified by the global Lipschitz property, now gives

$$
\sum_I\mathbb E[(J_I^2-1)\lambda_j]
=\mathbb E\sum_IJ_I\partial_I\lambda_j
=\mathbb E\lambda_j.
$$

The variance of $J_I^2-1$ is $2$, so its Hermite coefficient is $(\mathbb E\lambda_j)/(2M)$. This proves the first two identities in (2). Differentiating the Sobolev Hermite expansion in (1) proves the third. Equivalently,

$$
\boxed{
\mathbb E[J_Ka_{I,j}]
=\frac{\mathbb E\lambda_j}{\sqrt M}\,\mathbf1_{I=K}.
}
\tag{3}
$$

Thus each deterministic ordered eigenstate has an exactly specified linear regression on its own quartic coupling. In particular,

$$
\mathbb E a_{I,j}^2\ge\frac{(\mathbb E\lambda_j)^2}{M}.
\tag{4}
$$

For a bulk index with a nonzero order-one limiting mean energy, this is a root-mean-square contribution of order $M^{-1/2}\asymp N^{-2}$. It is consistent with the desired convergence to zero. It is the fixed-index counterpart of the smoothed quartic spectral coefficient found in [spectral-coefficient.md](spectral-coefficient.md).

## Positive disorder-noise identity

Let

$$
J_t=e^{-t}J+\sqrt{1-e^{-2t}}J',
\qquad t\ge0,
$$

where $J'$ is an independent standardized Gaussian vector. Define the stationary correlation of one exact quartic diagonal by

$$
C_j(t)=\mathbb E[a_{I,j}(J)a_{I,j}(J_t)].
$$

It does not depend on $I$, by the same coefficient-permutation symmetry. The source derivative (1) and orthogonality of Hermite degrees imply

$$
\boxed{
C_j(t)=\sum_{p\ge2}p\,e^{-(p-1)t}v_{j,p}\ge0,
\qquad
\operatorname{Var}(\lambda_j)
=\int_0^\infty e^{-t}C_j(t)\,dt.
}
\tag{5}
$$

Indeed, permutation symmetry also holds after projection onto a Hermite degree, and the Gaussian gradient identity gives

$$
\|a_{I,j}^{[p-1]}\|_2^2
=\frac1M\sum_K\|a_{K,j}^{[p-1]}\|_2^2
=\sum_K\|\partial_K\lambda_j^{[p]}\|_2^2
=p\,v_{j,p}.
$$

The Gaussian noise operator multiplies degree $p-1$ by $e^{-(p-1)t}$. Summing proves the first identity in (5); termwise integration is valid by positivity and gives the second. Equivalently, if

$$
F_j(t)=\operatorname{Cov}(\lambda_j(J),\lambda_j(J_t)),
$$

then $-F_j'(t)=e^{-t}C_j(t)$ for $t>0$. Every formula extends to $t=0$ in the appropriate monotone limit because (1) places $\lambda_j$ in Gaussian $W^{1,2}$.

Several immediate consequences are

$$
\begin{aligned}
C_j(0)&=\mathbb E a_{I,j}^2=\sum_{p\ge2}p\,v_{j,p},\\
C_j(t)&\ge e^{-t}\frac{(\mathbb E\lambda_j)^2}{M},\\
C_j(0)&\ge3\operatorname{Var}(\lambda_j)-\frac{(\mathbb E\lambda_j)^2}{2M},\\
C_j(t)&\le\frac{\operatorname{Var}(\lambda_j)}{1-e^{-t}},\qquad t>0.
\end{aligned}
\tag{6}
$$

The third inequality uses the exact value $v_{j,2}=(\mathbb E\lambda_j)^2/(2M)$ and $p\ge3$ for the remaining degrees. For the last inequality, $C_j$ is nonincreasing and the integral in (5) restricted to $[0,t]$ is at least $(1-e^{-t})C_j(t)$.

These are identities under a stationary perturbation of the whole quartic coefficient family. Unlike adding a random bilinear source, this perturbation remains exactly within the target disorder law at every $t$.

## Exact radial and angular separation

There is a second positive decomposition which does not involve a chaos expansion. Put $R=|J|$ and regard $a_j=(a_{I,j})_I$ as a real coefficient vector. Euler homogeneity reads $J\cdot a_j=\sqrt M\lambda_j$. Define

$$
b_j(J)=a_j(J)-\frac{\sqrt M\lambda_j(J)}{R^2}J.
$$

Then $J\cdot b_j=0$, and

$$
\boxed{
\mathbb E a_{I,j}^2
=\frac{\mathbb E\lambda_j^2}{M}
+\frac1M\mathbb E|b_j|^2.
}
\tag{7}
$$

To prove this, first use pointwise orthogonality:

$$
|a_j|^2=\frac{M\lambda_j^2}{R^2}+|b_j|^2.
$$

Coefficient-permutation symmetry makes $\mathbb E a_{I,j}^2=M^{-1}\mathbb E|a_j|^2$. Since $\lambda_j/R$ depends only on $J/R$, it is independent of $R$ under the Gaussian law, and $\mathbb E R^2=M$. Hence $\mathbb E[\lambda_j^2/R^2]=(\mathbb E\lambda_j^2)/M$. Substitution proves (7).

The nonnegative remainder is the response tangent to a sphere in coupling space. It is not controlled by the energy or by its first regression coefficient. In particular, (7) improves the lower bound (4) to $\mathbb E a_{I,j}^2\ge(\mathbb E\lambda_j^2)/M$.

## What spectral rigidity would still need

Equation (5) gives a precise distinction between two positive quantities:

$$
\operatorname{Var}(\lambda_j)=\sum_{p\ge2}v_{j,p},
\qquad
\mathbb E a_{I,j}^2=\sum_{p\ge2}p\,v_{j,p}.
\tag{8}
$$

A small eigenvalue variance controls an integrated correlation of the exact diagonal under disorder noise. It does not by itself control the diagonal at zero noise, because differentiation weights each spectral chaos degree by $p$. A usable upper bound would need a quantitative high-degree tail estimate such as

$$
\sum_{p>L}p\,v_{j,p}\le r_{j,L},
\qquad
\mathbb E a_{I,j}^2\le L\operatorname{Var}(\lambda_j)+r_{j,L}.
\tag{9}
$$

The subsequent [convex tail bound](quartic-chaos-tail-bound.md) proves $r_{j,L}\le CB_j/\sqrt L$ with an explicit adjacent Ky Fan budget $B_j$. The later [common-curvature subtraction](adjacent-cut-cancellation.md) replaces it by a smaller budget $\mathcal B_j$. The [global degeneracy theorem](global-degeneracy-curvature.md) now removes its singular term, leaving exactly the expected weighted row susceptibility. A useful large-$N$ upper bound for that reduced budget remains unproved. A fixed-index second-moment estimate would in addition need sufficiently strong tails or a separate mechanism to address the exponential supremum in the research target. The index in (2)–(9) is deterministic; substituting an adaptive maximizer is invalid without treating the discontinuities of that selector.

The quartic translation structure therefore yields an exact regression, a positive stationary-noise representation, and a radial lower bound, while exposing the unresolved high-chaos and worst-index costs. It supplies neither a proof nor a counterexample for strong subsystem ETH.
