# Phase rigidity and the real cavity equation

Status: complete proposed uniform phase ceiling and quantitative exact-eigenstate reduction, not independently reviewed. For every fixed physical Majorana, the phase rigidity of every iid quartic eigenstate is at most $1/\sqrt2+o_{\Pr}(1)$, uniformly over the entire selected spectrum. Independently, the exact real/imaginary cavity equation and its energy tails show that phase rigidity approaching one forces almost all state mass into a small-eigenvalue subspace of the breaking block. Neither statement gives phase rigidity tending to zero or resolves strong subsystem ETH.

The [entry](../ENTRY.md) was reread in full before this continuation. This note retains the one-Majorana cavity of [the breaking law](breaking-tracial-law.md) and uses its [uniform exponential energy moment](kramers-window-mass.md). It does not infer phase rigidity from support entropy or from the rank of a spectral subspace alone.

## A uniform geometric ceiling

Let $C$ be the particle-hole antiunitary on the specified subsequence, with $C^2=1$, $C\gamma_a=\gamma_aC$, and $CP=-PC$. For a normalized positive-parity state $\psi$, define

$$
w_a(\psi)=\langle C\psi,\gamma_a\psi\rangle,
\qquad
S_\psi=\operatorname{Re}(ww^\dagger).
\tag{1}
$$

The real symmetric matrix $S_\psi$ has rank at most two and obeys

$$
\boxed{0\le S_\psi\le I_N.}
\tag{2}
$$

Indeed $S_\psi=(\operatorname{Re}w)(\operatorname{Re}w)^{\mathsf T}+(\operatorname{Im}w)(\operatorname{Im}w)^{\mathsf T}$, and for every real vector $u$,

$$
u^{\mathsf T}S_\psi u
=|\langle C\psi,\gamma(u)\psi\rangle|^2
\le\|\gamma(u)\|^2=|u|^2.
$$

A common phase change of $\psi$ changes $w$ by a unit scalar and leaves $S_\psi$ unchanged.

If $u$ is uniform on the real unit sphere, (2) bounds $u^{\mathsf T}S_\psi u$ by its squared projection onto a two-dimensional plane. That projection has the beta distribution $\operatorname{Beta}(1,(N-2)/2)$. Consequently

$$
\Pr_u[|w\cdot u|>t]
\le(1-t^2)^{(N-2)/2},
\qquad0<t<1.
\tag{3}
$$

The iid quartic law is invariant under $SO(N)$ Majorana rotations. Their spin unitaries commute with $C$, so each eigenstate's vector $w$ rotates by the same real orthogonal matrix. Condition on a sample with simple selected spectrum and apply an independent Haar spin rotation. There are $D_N=2^{N/2-1}$ eigenstate rays. A union over this entire family gives the exact finite-size bound

$$
\boxed{
\Pr\left[
\max_j|\langle\psi_j,\gamma_aC\psi_j\rangle|>t
\right]
\le\min\left\{1,\,[2(1-t^2)]^{(N-2)/2}\right\}.
}
\tag{4}
$$

Almost-sure simplicity was already established for the iid ensemble. Thus (4) includes every exact eigenstate at every energy, not merely a chosen basis in a degenerate subspace. The same bound with an extra factor $M_N$ applies to any deterministic family of $M_N$ tested Majorana directions. In particular it holds simultaneously for all coordinate Majoranas with that factor equal to $N$.

For every fixed $\varepsilon>0$, (4) proves

$$
\boxed{
\Pr\left[
\max_{j,a\le N}|\langle\psi_j,\gamma_aC\psi_j\rangle|
>1/\sqrt2+\varepsilon
\right]\longrightarrow0.
}
\tag{5}
$$

The exact zero-frequency atom in a single-Majorana transfer measure is the square of this overlap, so its diagonal mass is uniformly at most $1/2+o_{\Pr}(1)$. This is a nonzero ceiling. Its proof uses spin invariance and exact sector simplicity, and also applies to corresponding invariant free ensembles; it is not an interaction-specific decay mechanism.

## The real and imaginary components

Fix one coordinate $a$, put

$$
\mathsf T=\gamma_aC,\qquad
K=\sqrt N H_N=K_0+V,\qquad
K_0=\frac12(K+\gamma_aK\gamma_a),
$$

$$
V=\frac12(K-\gamma_aK\gamma_a).
\tag{6}
$$

The operators $K_0,V$ use independent Gaussian coefficient blocks. On positive parity, $\mathsf T^2=1$, $K_0$ is $\mathsf T$-even, and $V$ is $\mathsf T$-odd. In a $\mathsf T$-real orthonormal basis, write

$$
K=K_0+iB,
\qquad K_0^{\mathsf T}=K_0\text{ real},
\qquad B^{\mathsf T}=-B\text{ real}.
$$

Let $K\psi=e\psi$ be any normalized exact eigenstate. Choose its phase so that

$$
\langle\psi,\mathsf T\psi\rangle=r\ge0,
\qquad r=|\langle\psi,\mathsf T\psi\rangle|,
$$

and write

$$
\psi=x+iy,\qquad
\mathsf Tx=x,\quad\mathsf Ty=y,\quad
\langle x,y\rangle=0.
$$

Then

$$
\|x\|^2=\frac{1+r}{2},
\qquad q^2:=\|y\|^2=\frac{1-r}{2}.
\tag{7}
$$

The exact eigenvalue equation is equivalent to

$$
(K_0-e)x=By,\qquad (K_0-e)y=-Bx.
\tag{8}
$$

In particular,

$$
\|Vx\|=\|(K_0-e)y\|,
\qquad \|(K_0-e)x\|=\|Vy\|.
\tag{9}
$$

The small imaginary component is not assigned a small energy residual merely from its norm. That step uses the actual iid imaginary-time estimate next.

## Energy tails control the small component

Use the constants of the [fixed-probe cocycle](kramers-window-mass.md) at $d=1$:

$$
s_0=(532\cdot3)^{-1},\qquad
B_1=4/s_0,\qquad a_1=B_1^{-1}.
$$

On one event of failure at most $2e^{-N}$, uniformly over all full exact eigenstates and energies,

$$
\|V\|\le B_1,
\qquad
\langle\psi,e^{a_1|K_0-e|}\psi\rangle\le2\mathrm e.
\tag{10}
$$

The same event can be used for all coordinate $a$. Since $K_0$ is real in the chosen structure, its positive real spectral functions have no real/imaginary cross term:

$$
\langle\psi,f(K_0)\psi\rangle
=\langle x,f(K_0)x\rangle+\langle y,f(K_0)y\rangle.
$$

Thus each component separately has exponential moment at most $2\mathrm e$. Applying the tail-integration argument to the unnormalized spectral measure of $y$ gives

$$
\boxed{
\|(K_0-e)y\|
\le4B_1q\log(\mathrm e/q).
}
\tag{11}
$$

The right side is interpreted as zero at $q=0$. Together with (9)–(10), this gives

$$
\|Vx\|\le4B_1q\log(\mathrm e/q),
\qquad
\|(K_0-e)x\|\le B_1q.
\tag{12}
$$

The vectors $Vx$ and $iVy$ are respectively imaginary and real in the chosen basis, so their cross term in the squared norm of $V\psi$ vanishes. Hence

$$
\boxed{
\|V\psi\|^2
\le B_1^2q^2\left[16\log^2(\mathrm e/q)+1\right],
\qquad q^2=(1-r)/2.
}
\tag{13}
$$

This is a quantitative restriction on actual exact eigenstates, simultaneously over their full supremum. It is not inferred from their cavity entropy.

## A joint near-zero reduction

Let $\Pi_\delta=\mathbf1_{\{|V|\le\delta\}}$, with $\delta>0$. The operator $|V|$ is $\mathsf T$-even, so this projection is real. The real and imaginary parts again have no cross term, and (12) implies

$$
\begin{aligned}
\|(I-\Pi_\delta)\psi\|^2
&=\|(I-\Pi_\delta)x\|^2+\|(I-\Pi_\delta)y\|^2\\
&\le\delta^{-2}\|Vx\|^2+q^2.
\end{aligned}
$$

Therefore

$$
\boxed{
\langle\psi,\Pi_\delta\psi\rangle
\ge1-q^2\left[1+\frac{16B_1^2}{\delta^2}
\log^2(\mathrm e/q)\right].
}
\tag{14}
$$

For every fixed $\delta>0$, a sequence of exact states with $r\to1$ would have mass tending to one in this near-zero projection. Its [exponentially small rank fraction](breaking-tracial-law.md) alone does not rule out this possibility: $\psi$ depends on $V$.

There is also a useful coherent cavity-window form. Put $b=\|x\|=\sqrt{1-q^2}$, $\widehat x=x/b$, and $P_{e,w}=\mathbf1_{\{|K_0-e|\le w\}}$. From (12),

$$
\|(I-P_{e,w})\widehat x\|\le\frac{B_1q}{bw},
\qquad
\|(I-\Pi_\delta)\widehat x\|
\le\frac{4B_1q\log(\mathrm e/q)}{b\delta}.
$$

The triangle inequality gives

$$
\boxed{
\|\Pi_\delta P_{e,w}\|
\ge1-\frac{B_1q}{bw}
-\frac{4B_1q\log(\mathrm e/q)}{b\delta}.
}
\tag{15}
$$

Thus high rigidity produces an almost common vector of a near-zero breaking subspace and a cavity energy window centered at the actual full eigenvalue. The projection $\Pi_\delta$ is independent of $K_0$, but the center and the approximate common vector may depend on both coefficient blocks. A uniform coherent contraction for this product would supply an interaction-specific ceiling below one. The existing rank, independent-basis, and sparse-support estimates do not imply that contraction for a window containing exponentially many cavity states.

The new [uniform breaking-strength theorem](uniform-breaking-strength.md) proves $\|V\psi\|^2\ge t_*>0$ for every exact selected eigenstate and every coordinate direction, with exponentially high probability. Combining it with (13), choose any fixed $q_*\in(0,1/\sqrt2)$ sufficiently small that

$$
B_1^2q_*^2\left[16\log^2(\mathrm e/q_*)+1\right]<t_*.
$$

The left-hand function increases on this interval. Hence $q\ge q_*$ and

$$
\boxed{r\le1-2q_*^2<1}
\tag{16}
$$

uniformly on the combined high-probability event. This is an interaction-specific exclusion derived from the exact eigenvalue equation. Its available constants do not improve the explicit geometric ceiling (5), and a fixed positive breaking-strength bound does not force $r\to0$.

## Relation to the sign-reversed resolvent

The sign-reversed matrix

$$
K'=K_0-V=\mathsf TK\mathsf T^{-1}
$$

has eigenvectors $\mathsf T\psi_k$ with the same eigenvalues $e_k$. Its positive overlap statistic in an exact full state is

$$
\begin{aligned}
\mathcal R_{j,a}(\eta)
&=\eta^2\langle\psi_j,((K'_+-e_j)^2+\eta^2)^{-1}\psi_j\rangle\\
&=r_j^2+\sum_{k\ne j}
\frac{\eta^2}{(e_k-e_j)^2+\eta^2}
|\langle\psi_j,\mathsf T\psi_k\rangle|^2.
\end{aligned}
\tag{17}
$$

In particular $r_j^2\le\mathcal R_{j,a}(\eta)$ and $\lim_{\eta\downarrow0}\mathcal R_{j,a}(\eta)=r_j^2$ at fixed size on the simple-spectrum event. Equation (5) bounds the exact pole but does not control the nonzero frequencies approaching it. A uniform decay estimate for (17) at any usable resolution would be stronger than the present results.

## Phase rigidity is an auxiliary target

Small phase rigidity and local thermal reduction have no implication in either direction for arbitrary pure-state geometry. A positive-parity occupation state has zero Majorana partner vector when $n\ge3$, since its particle-hole partner differs in every occupation while a Majorana flips only one; its local reduction is pure. In the other direction, choose a vector uniformly from the real unit sphere fixed by $\gamma_aC$, of real dimension $D_N$. Its phase rigidity is one. Each nonidentity local even Clifford observable is either $\mathsf T$-odd, with expectation exactly zero on that real sphere, or a traceless real symmetric matrix with sphere variance $2/(D_N+2)$. Clifford orthogonality and the trace-norm inequality therefore give, with $K_m=2^{2m-1}-1$,

$$
\mathbb E\|\rho_{[m]}-2^{-m}I\|_1^2
\le\frac{2K_m}{D_N+2}\longrightarrow0.
$$

Thus maximal rigidity is compatible with a thermal fixed subsystem at the state level. Such states are not being asserted to be eigenstates of the iid Hamiltonian.

Thus the unresolved step is the actual eigenvector response to the independent imaginary antisymmetric block in $K_0+V$. The positive conclusions here are the uniform nonzero ceiling (5), the exact energy-tail reduction (13)–(15), the iid breaking-strength consequence (16), and their precise connection to the pole in (17). Neither support entropy nor a small near-zero rank fraction is promoted to a vanishing phase-rigidity statement or to strong subsystem ETH.

The subsequent [radial phase flow](radial-phase-flow.md) varies precisely that independent block. It retains an explicit three-level coherence term in the phase equation and the score correlation under the actual radius law. Uniform positive susceptibility and a complementary eigenvalue-gradient estimate are proved, while the signed comparison needed for vanishing rigidity remains open.
