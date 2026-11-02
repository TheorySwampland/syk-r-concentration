# Joint contraction control for the low-excitation virial

Status: proposed complete derivation, not independently reviewed. Retaining the joint structure of the same quartic tensor improves the optimized-frame excitation cutoff from $N^{1/3}$ to $(N^3/\log N)^{1/4}$. All exact-eigenstate mass-propagation consequences of [low-excitation-virial.md](low-excitation-virial.md) extend to this larger cutoff. This record gives the joint operator identities used by the subsequent fixed-density extension; subextensive covariance remains unproved.

The subsequent [square closure](creation-derivative-bootstrap.md) and [positive-density application](positive-density-virial.md) now reach a fixed positive excitation density. The joint factorization and global boundary estimates proved here remain their common input. Subextensive covariance is still unproved.

The [entry](../ENTRY.md) was reread in full. This continuation does not audit the earlier proof. It replaces its separate degree-six coefficient estimates with one correlated operator product and a sharper random three-annihilator frame estimate.

## Result

Put $N=2n$, and retain the notation $\mathcal N_R$, $P_{R,r}=\mathbf1_{\{\mathcal N_R\le r\}}$, and $F_{\psi,R}(r)=\langle\psi,P_{R,r}\psi\rangle$ for an arbitrary orthogonal Majorana frame, including both orientation components. There are fixed $c,C,\alpha>0$ such that, with probability at least $1-Ce^{-cn}$, the following hold simultaneously for every exact normalized eigenstate at every energy and every frame. With

$$
R_*=\left\lfloor c\left(\frac{n^3}{\log n}\right)^{1/4}\right\rfloor,
$$

one has

$$
\boxed{
F_{\psi,R}(r)\le
C\left(\frac{r+24}{R_*+24}\right)^\alpha,
\qquad0\le r\le R_*.
}
\tag{1}
$$

Consequently,

$$
\boxed{
\min_R\langle\mathcal N_R\rangle_\psi\ge cR_*,
\qquad
\sup_R|\langle\Omega_R,\psi\rangle|^2\le C(R_*+1)^{-\alpha},
}
\tag{2}
$$

and the bilinear covariance satisfies

$$
\boxed{
\sum_{a<b}|\langle\psi,i\gamma_a\gamma_b\psi\rangle|^2
\le n-c\left(\frac{n^3}{\log n}\right)^{1/4}.
}
\tag{3}
$$

Every normalized vector supported in $\mathcal N_R\le r\le R_*$ also obeys

$$
\inf_{E\in\mathbb R}\|(H-E)\psi\|
\ge\frac c{\sqrt{r+4}}.
\tag{4}
$$

The statements allow arbitrary high-excitation tails in the exact eigenstates and include every vector in a degenerate eigenspace. No level-spacing estimate is used.

## The random three-annihilator frame

In a fixed frame let

$$
C^\dagger=\sum_{|I|=4}c_Ia_I^\dagger
$$

be the pure four-creation part of $H$. Its coefficients are independent circular complex Gaussians with

$$
\mathbb E|c_I|^2=\sigma^2=16/\binom{2n}{4}\asymp n^{-4}.
$$

Let $c_i^\dagger$ create the three-form $\iota_i c$, let $c_i=(c_i^\dagger)^*$, and define the column

$$
\mathcal A_c\psi=(c_i\psi)_{i=1}^n.
$$

On the $r$-particle sector this maps

$$
\mathcal A_c:\mathcal F_r\longrightarrow
\mathbb C^n\otimes\mathcal F_{r-3}.
$$

Its squared norm operator is precisely the previously problematic lifted three-body reduced matrix,

$$
\mathcal A_c^*\mathcal A_c=Q_{3,3}(\mathcal R_3(c)).
$$

### Exact Gaussian covariance

Write $\mathcal A_c=\sum_{|I|=4}\overline{c_I}B_I$, where, up to the fixed exterior signs,

$$
B_I\psi=\sum_{i\in I}\operatorname{sgn}(i,I)e_i\otimes a_{I\setminus\{i\}}\psi.
$$

The conjugation on $c_I$ is immaterial to its circular Gaussian law. Counting each triple by its $n-3$ possible fourth indices gives the exact column covariance

$$
\boxed{
\sum_I B_I^*B_I=(n-3)\binom r3 I_{\mathcal F_r}.
}
\tag{5}
$$

The row covariance also has a short exact form. Put $s=r-3$ and let $F_s=(a_i^\dagger a_j)_{ij}$ act on $\mathbb C^n\otimes\mathcal F_s$. CAR expansion gives

$$
\boxed{
\sum_I B_IB_I^*
=\binom{n-s-1}{3}I
+\binom{n-s-1}{2}F_s.
}
\tag{6}
$$

For the diagonal block, the triple being created must avoid the occupied modes and the distinguished index. The count is $\binom{n-s-1}{3}$ when that index is empty and $\binom{n-s}{3}$ when it is occupied; their difference gives the diagonal $a_i^\dagger a_i$ term. For an off-diagonal block, the two distinguished indices leave two further empty indices to choose, giving $\binom{n-s-1}{2}a_i^\dagger a_j$, with the exterior signs included by CAR.

The matrix $F_s=L_s^*L_s$ for $L_s(e_j\otimes\phi)=a_j\phi$. For $s\ge1$, $L_sL_s^*=(n-s+1)I$ on $\mathcal F_{s-1}$; for $s=0$, $F_s=0$. Hence

$$
\left\|\sum_I B_IB_I^*\right\|
\le4\binom{n-r+3}{3}.
\tag{7}
$$

After multiplication by $\sigma^2$, (5)–(7) show that the Gaussian column variance is $O((r/n)^3)$ and its row variance is $O(n^{-1})$.

### Fixed-frame operator estimate

The rectangular Gaussian matrix-series bound, applied through a Hermitian dilation, now yields

$$
\mathbb E\|\mathcal A_c|_{\mathcal F_r}\|^2
\le C\ell_r\left(\frac1n+\frac{r^3}{n^3}\right),
\qquad
\ell_r=\log\left(2\binom nr+2n\binom n{r-3}\right).
\tag{8}
$$

For $3\le r\le n/2$, $\ell_r\le Cr\log(en/r)$. This is an operator bound on the whole sector; it does not use a net of its unit sphere.

### Optimization over every fermionic frame

The operator norm in (8) has a much smaller scalar Gaussian Lipschitz constant than its matrix-series variance scale might suggest. For a deterministic four-form $b$ and a unit vector $\psi\in\mathcal F_r$,

$$
\|\mathcal A_b\psi\|^2
=\sum_i\langle\iota_i b,\mathcal R_{3,\psi}\,\iota_i b\rangle
\le C r^{3/2}\|b\|_2^2.
$$

Here $\|\mathcal R_{3,\psi}\|\le\|\mathcal R_{3,\psi}\|_{\mathrm{HS}}\le Cr^{3/2}$ is the supplied fermionic reduced-density-matrix estimate, and $\sum_i\|\iota_i b\|^2=4\|b\|^2$. Thus

$$
\|\mathcal A_b|_{\mathcal F_r}\|\le Cr^{3/4}\|b\|_2.
$$

The linear map from the standard real coupling vector $J$ to $c$ has Euclidean norm $Cn^{-2}$. Gaussian concentration therefore gives a Lipschitz constant $Cr^{3/4}n^{-2}$ for the operator norm in (8). A deviation

$$
t_r=C\frac{r^{3/4}\sqrt{\log n}}n
$$

has probability at most $\exp(-cn^2\log n)$ after choosing the fixed constant sufficiently large. This absorbs a polynomial-mesh net of all orthogonal frames, whose cardinality is $\exp(O(n^2\log n))$, and a union over $r$.

On $\|J\|_2\le C\sqrt{\binom{2n}{4}}$, the coefficient vector $c$ is $C$-Lipschitz in the frame. A mesh $n^{-6}$ and the preceding deterministic bound extend the conclusion to all frames. Taking the maximum over sectors up to $r$ gives, with failure $Ce^{-cn^2\log n}$,

$$
\boxed{
\|\mathcal A_cP_r\|^2
\le C\left[
(r+1)\log\frac{en}{r+1}
\left(\frac1n+\frac{r^3}{n^3}\right)
+\frac{(r+1)^{3/2}\log n}{n^2}
\right]
}
\tag{9}
$$

simultaneously for every frame and $0\le r\le n/2$. The cases $r<3$ are trivial. In particular the norm tends to zero uniformly for $r=o((n^3/\log n)^{1/4})$, and at $r=\kappa(n^3/\log n)^{1/4}$ its square is at most $C\kappa^4+o(1)$.

## Retaining the full degree-six term jointly

Let

$$
D_i=[H,a_i^\dagger],\qquad D=(D_i)_{i=1}^n,
\qquad Q=i(C-C^\dagger),\qquad K=i[H,Q].
$$

Expanding $[H,C^\dagger]$ by the product rule and moving each odd $D_i$ to the right gives the exact decomposition

$$
\boxed{
[H,C^\dagger]
=-\mathcal A_c^*D+\|c\|_2^2I+E_4+E_2.
}
\tag{10}
$$

The first term includes every single-contraction term, including its lower-degree contributions from the linear part of $D_i$. Moving $D_i$ past another creator produces further contractions. The terms with at least two contractions are denoted by $E_4$ and $E_2$ according to their remaining normal degree. A complete fourfold contraction occurs only between the pure four-annihilation and four-creation parts of $H$ and gives the displayed scalar. For the special case $H=C+C^\dagger$, (10) reads the exact identity

$$
[C,C^\dagger]
=\|c\|^2I-Q_{3,3}(\mathcal R_3)
+Q_{2,2}(\mathcal R_2)-Q_{1,1}(\mathcal R_1),
$$

which also fixes the sign of the first term.

The established optimized-frame coefficient event in [low-excitation-virial.md](low-excitation-virial.md) bounds the normal-ordered coefficient Hilbert–Schmidt norms by

$$
\|E_4\|_{\mathrm{coeff}}
\le C\frac{\sqrt{\log n}}n,
\qquad
\|E_2\|_{\mathrm{coeff}}\le Cn^{-1/2}.
\tag{11}
$$

Indeed two contractions use the $2|2$ flattening of $c$, while three use its $1|3$ flattening. Quadratic normal-order coefficients of $H$ contribute only smaller terms. This step does not separate the degree-six term into individual coefficient tensors.

### The full derivative current

Write $q_0=\tau(H^2)$ and $R_4=\mathsf P_4(H^2)$. The exact current identity from [quartic-square-channel.md](quartic-square-channel.md) is

$$
\sum_{j=1}^{2n}[H,\gamma_j]^*[H,\gamma_j]
=16q_0I+8R_4.
$$

The prior operator theorem gives $q_0=1+o(1)$ and $\|R_4\|=O(n^{-1/2})$ with failure $Ce^{-cn}$. Taking the appropriate complex linear combinations of the Majorana columns yields

$$
\boxed{
\|D\|^2\le8q_0+4\|R_4\|\le C.
}
\tag{12}
$$

The same bound holds for the column $([H,a_i])_i$. It is simultaneous for every orthogonal frame: changing frame is an isometry of the full Majorana column before taking the complex projection. No independence between $D$ and $c$ is needed.

Since $K=[H,C^\dagger]+[H,C^\dagger]^*$, equations (10)–(12) give

$$
\boxed{
\left\|P_r(K-2\|c\|^2I)P_r\right\|
\le C\left[
\|\mathcal A_cP_r\|
+\frac{(r+4)\sqrt{\log n}}n
+\sqrt{\frac{r+4}{n}}
\right].
}
\tag{13}
$$

The last two terms follow by lifting (11) with the particle-number reduced-density-matrix estimate. Crucially, the first term uses the product $\mathcal A_c^*D$ of the actual correlated operators. Replacing that product by separate Hilbert–Schmidt coefficient estimates would restore the old $r^{3/2}/\sqrt n$ loss.

At $r\le2R_*+12$, (9) makes the first term in (13) arbitrarily small by choosing the fixed constant in $R_*$ small enough. The two remaining terms tend to zero. The same coefficient event gives $\|c\|^2=1+o(1)$ uniformly. Hence

$$
\boxed{P_rKP_r\ge P_r,\qquad0\le r\le2R_*+12.}
\tag{14}
$$

The overall event has failure $Ce^{-cn}$ because of the full-current bound. All other events above have stronger tails.

## Boundary norms from the same current

The old number-changing bound also had a cutoff-dependent loss. The full current removes it directly.

Set $F_i=[H,a_i]$, so $D_i^*=-F_i$, and use

$$
[H,\mathcal N]=\sum_i(D_i a_i+a_i^\dagger F_i).
\tag{15}
$$

The first sum is the row $D$ times the annihilation column. The row norm equals the norm of the column $(-F_i)_i$ and is bounded by (12), while the annihilation column has norm at most $\sqrt r$ on $P_r$. The second sum has output number at most $r+4$, because $F_i$ is an odd cubic plus a linear term. The corresponding creation row has norm at most $\sqrt{r+4}$. Therefore

$$
\|[H,\mathcal N]P_r\|\le C\sqrt{r+4}
\tag{16}
$$

throughout the particle range.

Let $H_s$ be the component changing number by $s\in\{0,\pm2,\pm4\}$. Fourier projection under $e^{i\theta\mathcal N}$ is contractive on each block with input $P_r$, and

$$
([H,\mathcal N])_s=-sH_s.
$$

Since $C^\dagger=H_4$ and $C=H_{-4}$, this proves the global bounds

$$
\boxed{
\|H_{\mathrm{chg}}P_r\|+\|QP_r\|
\le C\sqrt{r+4}.
}
\tag{17}
$$

They do not require an excitation restriction or a recurrence for $[C,C^\dagger]$.

## Transfer to exact eigenstates

Use the same localized virial observable $Q_r=P_rQP_r$ as in the earlier proof. The exact boundary identity remains

$$
i[H,Q_r]=P_rKP_r+
i\big([H,P_r]QP_r+P_rQ[H,P_r]\big).
$$

The second term is supported in the fixed-width number boundary $[r-8,r+4]$ and has norm at most $C(r+4)$ by (17). An exact eigenstate has zero expectation of the left side. Combining with (14) yields

$$
F(r)\le C(r+4)[F(r+4)-F(r-9)],
\qquad0\le r\le R_*.
$$

The dyadic summation in [low-excitation-virial.md](low-excitation-virial.md) applies with only a change of absolute constants and gives (1). Its mean-number, Gaussian-overlap, and covariance consequences give (2)–(3). Finally (14) and $\|QP_r\|\le C\sqrt{r+4}$ give (4) by the ordinary virial residual inequality.

## Remaining rate loss

The optimized-frame net is no longer the leading restriction. In (9), its contribution is

$$
\frac{r^{3/2}\log n}{n^2},
$$

which is already $o(1)$ at the new cutoff. The leading term is

$$
\log\dim(\mathcal F_r)\times\text{column variance}
\asymp r\log(en/r)\left(\frac rn\right)^3.
$$

The generic Gaussian matrix-series estimate reaches order one when $r^4\log n\asymp n^3$. A sharper operator estimate exploiting the same tensor's fermionic structure beyond its row and column covariances could improve this. The row covariance term $r\log(en/r)/n$ would then become relevant, but no such improvement is claimed here.

The full degree-six cross terms are now included in the joint estimate (13); they are not left as an additional separate obstruction. A small fixed positive excitation density is nevertheless outside the proved range of (9). Accordingly the covariance deficit grows like $N^{3/4}$ up to a logarithm, while total covariance may still be extensive. The original worst-eigenstate subsystem ETH proposition remains unresolved.
