# A central-band lower bound on absolute susceptibility

Status: a finite-$N$ argument gives a high-probability lower bound of order $\sqrt N\log N$ for the central-band average and maximum of the positive source-curvature susceptibility of the fixed bilinear $A=i\gamma_1\gamma_2$. This improves the lower bound obtainable from the slowly growing-time Liouvillian limit alone. It does not rule out a sufficient upper bound $B_N=o(N)$, nor does it control the source-odd signed curvature remainder.

## Statement

Let $\lambda_j,\psi_j$ be the eigenpairs in positive parity, $D=2^{N/2-1}$, and define the finite, punctured susceptibility

$$
\chi_j=\sum_{k\ne j}
\frac{|\langle\psi_j,A\psi_k\rangle|^2}{|\lambda_j-\lambda_k|}.
$$

Choose a fixed nonzero smooth function $f$ supported in $(-1,1)$, with $0\le f\le1$. There is a constant $c_f>0$ such that

$$
\boxed{\quad
\frac1D\sum_jf(\lambda_j)^2\chi_j
\ge c_f\sqrt N\log N
\quad}
$$

with probability tending to one. Consequently the average over the central-band eigenstates, and their maximum susceptibility, obey the same lower bound after changing the constant if needed.

The proof retains the exact diagonal pole and removes it explicitly. It does not require a local law at a microscopic energy scale or an assumed density for the limiting Liouvillian measure.

## A finite-dimensional Clifford character inequality

First use the full normalized trace $\tau$. Put $K_N=\sqrt N H$ and

$$
V_t=f(H)e^{-itK_N},\qquad q_f=\tau f(H)^2.
$$

Because $V_t$ is even, expand it in the full Clifford basis as

$$
V_t=\sum_{R:\,|R|\ {\rm even}}v_R(t)\Gamma_R,\qquad
p_R(t)=|v_R(t)|^2,\qquad
\sum_Rp_R(t)=q_f.
$$

For $s=1,2$, define the averaged correlation

$$
Z_s(t)=\binom Ns^{-1}\sum_{|S|=s}
\tau(V_t^\dagger\Gamma_SV_t\Gamma_S).
$$

Conjugation by $\Gamma_S$ multiplies the coefficient of an even $\Gamma_R$ by $(-1)^{|S\cap R|}$. The degree-one and degree-two Krawtchouk identities therefore give

$$
Z_1(t)=\sum_Rp_R(t)\frac{N-2|R|}{N},
$$

$$
Z_2(t)=\sum_Rp_R(t)
\frac{(N-2|R|)^2-N}{N(N-1)}.
$$

Cauchy–Schwarz in the nonnegative weights $p_R(t)$ yields, whenever $q_f>0$,

$$
\boxed{\quad
Z_2(t)\ge\frac{N}{N-1}\frac{Z_1(t)^2}{q_f}
-\frac{q_f}{N-1}.
\quad}
$$

This holds for every real $t$ and every realization. It is not a large-$N$ CAR approximation.

## A positive collision measure

For $f\ge0$, $Z_1$ is the Fourier transform of a symmetric positive measure $\nu_{1,f}$:

$$
\nu_{1,f}
=\frac1N\sum_{r=1}^N
\frac1{2^{N/2}}\sum_{j,k}
f(\lambda_j)f(\lambda_k)
|\langle\psi_j,\gamma_r\psi_k\rangle|^2
\delta_{\sqrt N(\lambda_j-\lambda_k)}.
$$

Here the spectral sum includes both parity sectors, as an odd Majorana changes parity. Let $q=\tau H^2=M^{-1}\sum_IJ_I^2$, $M=\binom N4$. The mass and second moment satisfy

$$
0\le q_f-\nu_{1,f}(\mathbb R)
=\frac1{2N}\sum_{r=1}^N\|[f(H),\gamma_r]\|_{2,\tau}^2
\le\frac{8\,\operatorname{Lip}(f)^2q}{N},
$$

$$
\int x^2\,d\nu_{1,f}(x)\le16q.
$$

The first estimate uses the Schatten-two Lipschitz functional-calculus inequality. Both estimates use the exact quartic identity

$$
\sum_{r=1}^N\|[H,\gamma_r]\|_{2,\tau}^2=16q.
$$

The supplied global Gaussian law and coefficient chi-square concentration imply that, with probability tending to one, $q\le2$ and $q_f\ge m_f>0$, for a fixed $m_f$. On this event $\nu_{1,f}$ has a uniformly positive mass and bounded second moment.

Every symmetric positive measure with these two properties has a uniform collision lower bound

$$
(\nu_{1,f}*\nu_{1,f})([-s,s])\ge c_fs,
\qquad 0<s\le1.
$$

Indeed, choose a fixed $R$ containing at least half the mass. Partition $[-R,R]$ into at most $2R/s+1$ intervals of length at most $s$. If two samples lie in one interval and its reflection, their sum lies in $[-s,s]$. Symmetry and Cauchy–Schwarz give the displayed lower bound. No regularity or density assumption is used.

## A positive-Fourier reciprocal kernel

For $0<\eta<1$, set

$$
k_\eta(x)=\int_\eta^1\frac{ds}{x^2+s^2},
\qquad
k_\eta(0)=\eta^{-1}-1.
$$

For $x\ne0$,

$$
0\le k_\eta(x)\le\frac{\pi}{2|x|}.
$$

It has the positive Fourier representation

$$
k_\eta(x)=\int_{\mathbb R}e^{itx}w_\eta(t)\,dt,
\qquad
w_\eta(t)=\frac12\int_\eta^1\frac{e^{-s|t|}}s\,ds\ge0.
$$

Consequently the Clifford character inequality can be integrated without changing its direction. The collision estimate gives

$$
\int k_\eta(x)\,d(\nu_{1,f}*\nu_{1,f})(x)
\ge c_f\log(1/\eta),
$$

because at every $s$ the mass in $[-s,s]$ contributes at least $c_f/(2s)$ to the resolvent integral.

Let $\nu_{2,f}$ denote the corresponding positive transition measure averaged over all bilinears. On the preceding high-probability event,

$$
\int k_\eta\,d\nu_{2,f}
\ge c_f'\log(1/\eta)-\frac{q_f}{N-1}k_\eta(0).
$$

The exact zero-energy atom must still be removed. Within each parity sector the quartic spectrum is almost surely simple, and an even bilinear has no matrix element between opposite parity sectors. Thus its zero atom consists precisely of the diagonal terms. The deterministic anticommuting-family bound gives, for every normalized state,

$$
\binom N2^{-1}\sum_{|S|=2}
|\langle\psi,\Gamma_S\psi\rangle|^2\le\frac1{N-1}.
$$

After weighting by $f(\lambda_j)^2$, the diagonal atom of the averaged measure is at most $q_f/(N-1)$. Hence the actual off-diagonal lower bound is

$$
\boxed{\quad
\int_{x\ne0}k_\eta(x)\,d\nu_{2,f}(x)
\ge c_f'\log(1/\eta)-\frac{2q_f}{N-1}k_\eta(0).
\quad}
$$

Taking $\eta=N^{-1}$ already proves an order-$\log N$ lower bound averaged over the bilinear family, on the stated realization event.

## A fixed bilinear in positive parity

To obtain a high-probability result for the prescribed $A$, use $\eta=N^{-1/2}$ and define the positive-parity random variable

$$
F_\eta(A)=\frac1D\sum_{j,k}
f(\lambda_j)f(\lambda_k)|A_{jk}|^2
k_\eta(\sqrt N(\lambda_j-\lambda_k)).
$$

Signed-permutation invariance makes its expectation independent of the chosen bilinear support. An unused-flavor reflection preserves that bilinear, preserves the ensemble, and swaps parity sectors. Its positive-parity expectation therefore equals the full-trace expectation used above. Positivity on the complement of the realization event then gives

$$
\mathbb EF_\eta(A)\ge c_f''\log N
$$

for all sufficiently large $N$. Only the global law's convergence of the event probability is needed here.

This smoothed positive trace has a small Gaussian Lipschitz constant even though the Fourier integral extends to long times. For
$Z_{A,f}(t)=\tau_+(f(H)A(t)f(H)A)$, Duhamel's formula and Clifford orthogonality give

$$
\operatorname{Lip}_J Z_{A,f}(t)
\le M^{-1/2}
\left[2\operatorname{Lip}(f)+2|t|\sqrt N\right].
$$

Since

$$
\int w_\eta(t)\,dt=\eta^{-1}-1,\qquad
\int|t|w_\eta(t)\,dt=\frac{\eta^{-2}-1}{2},
$$

we obtain

$$
\operatorname{Lip}_J F_\eta(A)
\le M^{-1/2}
\left[
2\operatorname{Lip}(f)(\eta^{-1}-1)
+\sqrt N(\eta^{-2}-1)
\right].
$$

At $\eta=N^{-1/2}$ this is $O_f(N^{-1/2})$. Gaussian concentration therefore implies

$$
\Pr\bigl[F_\eta(A)<c_f'''\log N\bigr]
\le e^{-c_f''''N(\log N)^2}
$$

after reducing the positive constants.

For this fixed observable, let

$$
\beta_f=\frac1D\sum_jf(\lambda_j)^2|A_{jj}|^2.
$$

The established weak diagonal estimate gives $\mathbb E\beta_f\le1/(N-1)$. Therefore

$$
\Pr\bigl[\beta_fk_\eta(0)>\epsilon\log N\bigr]
\le\frac{C_\epsilon}{\sqrt N\log N}.
$$

Subtracting this exact pole leaves the same logarithmic lower bound for the off-diagonal kernel, with probability tending to one.

Finally, symmetry of the matrix-element weights and
$f(\lambda_j)f(\lambda_k)\le(f(\lambda_j)^2+f(\lambda_k)^2)/2$ imply

$$
\frac1D\sum_jf(\lambda_j)^2\chi_j
\ge\frac{2\sqrt N}{\pi}
\left[F_\eta(A)-\beta_fk_\eta(0)\right].
$$

This proves the claimed central-band lower bound.

## Consequence for the source route

Any high-probability bound uniform over central eigenstates and a source interval containing zero must satisfy

$$
B_N\ge c_f\sqrt N\log N
$$

with probability tending to one. The proof applies to the actual static Gaussian quartic ensemble, including the exact parity sector and diagonal-pole subtraction.

The new source near-evenness scale $N^{-1}$ makes $B_N=o(N)$ a sufficient absolute-curvature hypothesis. The present lower bound is compatible with that hypothesis; it also would not exclude the earlier $o(N^{3/4})$ hypothesis. Thus no failure of the absolute-curvature method at all admissible smaller source widths is proved here.

The finite character inequality loses $k_\eta(0)/(N-1)$, and the fixed-observable diagonal estimate has the same inverse-resolution cost. They prevent this argument from pushing the reciprocal kernel to exponentially small $\eta$. At such scales a regular limiting collision density would suggest a much larger susceptibility, but that conclusion requires additional microscopic input and is not asserted.

This result is at zero source. It does not by itself give a lower bound for the source-integrated curvature remainder: an estimate on how the susceptibility persists along the source path would be needed. Signed source-odd curvature can also cancel even when the positive susceptibility is large.
