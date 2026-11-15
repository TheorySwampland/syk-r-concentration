# Radial spectral averaging for the cubic channel

Status: Gaussian radial averaging gives a conditional matrix-valued interval bound away from zero energy, with a sharp coefficient-dimension loss. It does not control the norm after an adaptive choice of source vector or window center. The worst-center statistic has an exact radial covariance that makes this limitation explicit. A quartic angular witness also rules out a uniform conditional radial estimate at zero energy. These are new deductions awaiting independent review, not a counterexample to the iid SYK target.

The [entry](../ENTRY.md) was read in full. This calculation tests spectral averaging directly, following the coherent transfer-tail result in [channel-exponential-tail.md](channel-exponential-tail.md).

## Gaussian radius

Let $M=\binom L4$ and write the independent standard Gaussian quartic coefficient vector as

$$
g=\sqrt M\,s\theta,\qquad s=|g|/\sqrt M,\qquad \theta=g/|g|.
$$

The direction $\theta$ is uniform on the coefficient sphere, independent of $s$. With the signs absorbed in the Hermitian quartic basis, write

$$
G=sG_\theta,\qquad G_\theta=\sum_{|I|=4}\theta_I\Gamma_I,
\qquad \tau G_\theta^2=1.
$$

For $u=\log s$, the density is

$$
h_M(u)=\frac{2(M/2)^{M/2}}{\Gamma(M/2)}
\exp\!\left(Mu-\frac M2e^{2u}\right).
$$

Its maximum is at $u=0$, and the standard elementary Stirling bound gives

$$
\|h_M\|_\infty\le\sqrt{M/\pi},
\qquad h_M(0)=\sqrt{M/\pi}\,(1+O(M^{-1})).
\tag{1}
$$

The concentration scale of $s$ is $M^{-1/2}=O(L^{-2})$.

## Conditional matrix interval bound

Let $\Phi$ be any deterministic completely positive unital map between the target and source matrix algebras. It may be $\Sigma_3$, $\Sigma_3^2$, or a fixed iterate. For $E\ne0$ and $0<h<|E|$, define

$$
b_M(E,h)=\min\left\{1,\sqrt{M/\pi}
\log\frac{|E|+h}{|E|-h}\right\}.
$$

Then, for every fixed coefficient direction $\theta$,

$$
\boxed{\quad
\mathbb E_s\!\left[\Phi\!\left(\mathbf1_{[E-h,E+h]}(sG_\theta)\right)\mid\theta\right]
\le b_M(E,h)I.
\quad}
\tag{2}
$$

To prove this, diagonalize $G_\theta$ before integrating $s$. For a nonzero eigenvalue $\epsilon$ with the sign of $E$, the event $s\epsilon\in[E-h,E+h]$ restricts $\log s$ to an interval of length

$$
\log\frac{|E|+h}{|E|-h}.
$$

The other eigenvalues give zero probability. Equation (1) therefore bounds each coefficient of the averaged spectral projection by $b_M(E,h)$. Positivity and unitality of $\Phi$ preserve that matrix inequality. No eigenvector net or eigenvalue simplicity is required.

For $h\le|E|/2$, (2) implies the simpler estimate

$$
\mathbb E_s\!\left[\Phi(\mathbf1_{[E-h,E+h]}(G))\mid\theta\right]
\le \min\{1,C\sqrt M\,h/|E|\}I.
\tag{3}
$$

At the physical transfer width $h=\delta/\sqrt L$, its right side is $\min\{1,CL^{3/2}\delta/|E|\}I$. Thus it is a useful conditional expectation estimate only below that scale, and it is not uniform as $E\to0$.

## Sharpness of the radial scale

The factor $\sqrt M$ cannot be removed from a bound uniform over $\theta$. Choose $G_\theta=\Gamma_I$, a single quartic involution, and take $E=1$. For $h=o(M^{-1/2})$,

$$
\Pr_s(|s-1|\le h)=2h\sqrt{M/\pi}\,(1+o(1)).
$$

The positive-energy projector is $P_+=(I+\Gamma_I)/2$. On even Clifford degree four, $\Sigma_3$ has eigenvalue

$$
\lambda_4=1-\frac{24}{L}
+\frac{144}{L(L-1)}
-\frac{192}{L(L-1)(L-2)}.
$$

Consequently, for $r=1,2$,

$$
\|\Sigma_3^r(P_+)\|=\frac{1+|\lambda_4|^r}{2}\longrightarrow1.
$$

The norm of the conditional average in (2) is therefore asymptotic to $2h\sqrt{M/\pi}$ in this example. This is an angular witness for sharpness of radial averaging, not a typical iid disorder realization.

## Zero-energy obstruction

For $L>8$, choose the commuting quartic involutions $U=\Gamma_{1234}$ and $V=\Gamma_{1256}$ and set

$$
G_\theta=\frac{U+V}{\sqrt2},\qquad
P_0=\frac{I-UV}{2}.
$$

The product $UV$ is a Hermitian degree-four Clifford involution. The displayed $G_\theta$ has unit coefficient norm, and $P_0$ is its zero-energy projector. For every $s>0$ and $h>0$,

$$
\mathbf1_{[-h,h]}(sG_\theta)\ge P_0.
$$

It follows that

$$
\boxed{\quad
\left\|\mathbb E_s\Sigma_3^r(\mathbf1_{[-h,h]}(sG_\theta))\right\|
\ge\frac{1+|\lambda_4|^r}{2}\longrightarrow1,
\qquad r=1,2.
\quad}
\tag{4}
$$

This excludes every vanishing conditional estimate uniform in the angular disorder at zero energy, regardless of how small $h$ is. Gaussian angular averaging or a high-probability angular event would have to supply additional information. The witness is exceptional in the iid law and does not contradict the established high-probability constant channel gap.

## Adaptive center is unaffected by radial averaging

Define the full worst-center modulus

$$
\rho_r(h;A)=\sup_{E\in\mathbb R}
\|\Sigma_3^r(\mathbf1_{[E-h,E+h]}(A))\|.
$$

Positive scaling changes it exactly by

$$
\boxed{\quad \rho_r(h;sG_\theta)=\rho_r(h/s;G_\theta).\quad}
\tag{5}
$$

This follows by changing the center variable to $E/s$. Hence on the event $1-\varepsilon\le s\le1+\varepsilon$,

$$
\rho_r(h/(1+\varepsilon);G_\theta)
\le\rho_r(h;G)
\le\rho_r(h/(1-\varepsilon);G_\theta).
\tag{6}
$$

The Gaussian radial fluctuation only changes the tested width by a relative $O_{\Pr}(L^{-2})$. It does not average the center after that center has been optimized. A bounded center range rescales in the same identity and has the same limitation.

The matrix expectation in (2) must also remain before an adaptive source supremum. It bounds every source vector selected from $\theta$ before observing $s$, but it is not an upper bound for $\mathbb E_s\|\Sigma_3^r(P_I)\|$. Exchanging those operations would reverse the relevant Jensen inequality.

## Remaining requirement

Radial Gaussian spectral averaging is therefore fully explicit: it gives a sharp conditional interval bound away from zero, fails uniformly at zero, and cannot reduce the worst-center modulus except by a negligible relative change of scale. A useful Wegner argument for the original channel problem must exploit angular Gaussian directions and retain control of the resulting coherent operator, rather than use only the one-dimensional radial density or a disorder-averaged scalar spectral law.
