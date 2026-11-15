# Positive transfer moments and the zero-frequency obstruction

Status: a deterministic quantitative criterion shows that all fixed even probe-matrix moment limits to the actual atom-free Dyson laws would imply the original exact-state strong subsystem ETH statement. The criterion uses positive polynomial Gram matrices and does not require coherent source-window control. Its scalar constants are computed exactly from the established limiting law. The needed uniform probe-matrix moment estimates are not proved. This distinguishes that missing input from the weaker isotropic-moment counterexamples with a limiting zero atom. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The positive transfer measure comes from [majorana-transfer-rank.md](majorana-transfer-rank.md). The scalar law and its atom-free property come from [dynamical-limit.md](dynamical-limit.md) and [dyson-spectral-regularity.md](dyson-spectral-regularity.md). No completed finite-SYK diagnostic is repeated.

## Exact-state polynomial Gram

Let $K=\sqrt N H_N$ and let $K\psi=e\psi$ be any normalized selected-parity exact eigenstate. Choose odd Hermitian CAR probes $Q_1,\ldots,Q_s$. Their positive transfer measure is

$$
M_\psi(d\omega)_{ab}
=\langle Q_a\psi,\mathbf1_{K_--e\in d\omega}Q_b\psi\rangle,
\qquad
M_\psi(\mathbb R)=I_s-i\Gamma_\psi.
\tag{1}
$$

Here $\Gamma$ is real antisymmetric. Introduce the nonnegative frequency variable $x=\omega^2/16$ and moment matrices

$$
T_r(\psi)=\int x^r\,dM_\psi(\omega),\qquad r\ge0.
\tag{2}
$$

The factor sixteen only fixes the units used in the exact scalar calculation below. For real polynomials $p_a(x)=\sum_{r=0}^{k_a}c_{a,r}x^r$ with $c_{a,0}=1$, the matrix

$$
\mathcal G_{ab}
=\int p_a(x)p_b(x)\,dM_\psi(\omega)_{ab}
\tag{3}
$$

is positive. It is the ordinary Gram matrix of the target vectors
$p_a((K_--e)^2/16)Q_a\psi$.
Every nonconstant coefficient in (3) is a positive-order transfer moment; its constant coefficient is precisely $(I-i\Gamma)_{ab}$.

Suppose target probability laws $\sigma_a$ on $[0,\infty)$ have moments $a_{a,r}$ and that, for $1\le r\le2k$ with $k=\max k_a$,

$$
\|T_r(\psi)-\operatorname{diag}(a_{1,r},\ldots,a_{s,r})\|\le\epsilon.
\tag{4}
$$

Set

$$
\lambda_a=\int p_a(x)^2\,d\sigma_a(x),
\qquad C_a=\sum_r|c_{a,r}|,
\qquad \delta_{ab}=\epsilon(C_aC_b-1).
$$

Then the diagonal Gram entries are at most $\lambda_a+\delta_{aa}$, and for $a\ne b$,
$|\mathcal G_{ab}+i\Gamma_{ab}|\le\delta_{ab}$.
The positive two-by-two minor of (3) proves the deterministic bound

$$
\boxed{
|\Gamma_{ab}|
\le\sqrt{(\lambda_a+\delta_{aa})(\lambda_b+\delta_{bb})}
+\delta_{ab}.
}
\tag{5}
$$

The coefficient bound follows by convolution: the sum of absolute nonconstant coefficients of $p_ap_b$ is at most $C_aC_b-1$. Neither independence of the exact state nor a gap estimate is used.

For probes with a common target law and a common polynomial $p$, there is the stronger whole-matrix form

$$
\boxed{\|\Gamma_\psi\|\le\lambda+\epsilon(C_p^2-1).}
\tag{6}
$$

Indeed (3) is $\lambda I-i\Gamma+E$ with $\|E\|\le\epsilon(C_p^2-1)$. The Hermitian matrix $-i\Gamma$ has paired eigenvalues, so its smallest eigenvalue is $-\|\Gamma\|$. Positivity proves (6). This argument does not use the rank of the exact zero-frequency atom.

## The optimal scalar constant

For a probability law $\sigma$ with sufficiently many nonzero moments, define

$$
\lambda_k(\sigma;0)
=\min_{\substack{p(0)=1\\\deg p\le k}}
\int p(x)^2\,d\sigma(x).
\tag{7}
$$

This is the Christoffel value at zero. If $\sigma$ has infinite support, its moment matrix is positive definite and the minimizer is unique. With

$$
v=(a_1,\ldots,a_k)^{\mathsf T},
\qquad H=(a_{i+j})_{1\le i,j\le k},
$$

ordinary quadratic minimization gives

$$
\boxed{
p_k(x)=1-\sum_{j=1}^k(H^{-1}v)_j x^j,
\qquad \lambda_k=1-v^{\mathsf T}H^{-1}v.
}
\tag{8}
$$

In particular $\int x^j p_k\,d\sigma=0$ for $1\le j\le k$, and $\int p_k\,d\sigma=\lambda_k$.

The scalar limiting laws relevant to a fixed degree-$d$ odd probe are the pushforwards $\sigma_d$ of $\mu_d=\mu^{*d}$ under $\omega\mapsto\omega^2/16$. Their frequency measures are symmetric and have a nonzero exponential moment. The latter follows directly from the established factorial moment bound: for a sufficiently small fixed $b_d>0$, the series for $\int\cosh(b_d\omega)d\mu_d$ converges. Symmetry then implies $\int e^{b_d|\omega|}d\mu_d<\infty$.

For these laws,

$$
\boxed{\lambda_k(\sigma_d;0)\downarrow\mu_d(\{0\})=0.}
\tag{9}
$$

Here is a direct proof of the limiting statement. Even polynomials in $\omega$ are dense in the even part of $L^2(\mu_d+\delta_0)$. If an even function $h$ were orthogonal to all of them, Cauchy–Schwarz and the exponential moment would make the Fourier transform of the finite signed measure $h(\mu_d+\delta_0)$ analytic in a strip. All derivatives at zero vanish: even ones by orthogonality and odd ones by symmetry. Analytic uniqueness and Fourier uniqueness imply $h=0$ almost everywhere. Approximate $\mathbf1_{\{0\}}$ in that space by even polynomials $q_j$. The added atom makes $q_j(0)\to1$, so $q_j/q_j(0)$ is admissible in (7) and its squared $\mu_d$ norm tends to $\mu_d(\{0\})$. The reverse inequality follows from the atom itself. Monotonicity in degree completes the proof. Absolute continuity of $\mu$ and its convolutions gives the final zero in (9).

The atom-free property is essential. Scalarity of every positive moment, without specification of the limiting law's zero mass, leaves exactly this obstruction.

## A sufficient estimate for the original target

For each fixed subsystem size $m$, take its finite even Hermitian Clifford basis. For each nonidentity basis observable $A$ of degree $2p$, choose a Majorana $\gamma_a$ in its support and set

$$
Q_1=\gamma_a,\qquad Q_2=i\gamma_a A.
\tag{10}
$$

These are odd Hermitian anticommuting unitaries of degrees $1$ and $2p-1$, and $iQ_1Q_2=-A$. Use target laws $\sigma_1,\sigma_{2p-1}$ in (4). A sufficient uniform hypothesis is: for every fixed $k$ and every such pair,

$$
\boxed{
\max_{1\le r\le2k}
\sup_{\substack{H_N\psi=E\psi,\ |E|\le1\\
P_N\psi=\psi,\ \|\psi\|=1}}
\left\|T_r(\psi)-
\begin{pmatrix}a_{1,r}&0\\0&a_{2p-1,r}\end{pmatrix}\right\|
\xrightarrow{\Pr}0.
}
\tag{11}
$$

Given any desired local error, first choose fixed polynomial degrees large enough that the product of the two Christoffel values in (5) is small, using (9). For those fixed degrees all coefficients are fixed, and (11) makes the error terms vanish in probability. Hence the maximum of $|\langle\psi,A\psi\rangle|$ over the entire central exact-state family tends to zero. Expansion in the finite local Clifford basis then gives the original fixed-subsystem trace-norm convergence. The already-proved vanishing empty-band probability handles that convention. The supremum in (11) includes every vector in a degeneracy; almost-sure simplicity is not needed for the deterministic implication.

This does not require the polynomial degree to grow with $N$, a microscopic spectral gap estimate, or a coherent source-window bound. The order of quantifiers is essential: every desired error selects a fixed degree, and the large-$N$ limit is then taken at that degree.

Hypothesis (11) is not established by the existing averaged-channel moments. Those average over all Majorana flavors, and scalar bath-channel moments also omit the mixed probe entries. Even the new eighth-current reduction retains a positive odd-current correction in that averaged hierarchy. The criterion identifies a sufficient target for exact-state ETH, rather than promoting a proved trace or flavor average to (11).

## Exact limiting-law computation

Let $a_r=16^{-r}\int\omega^{2r}d\mu(\omega)$, with $a_0=1$. Expanding the established scalar Dyson equation at infinity gives the exact recursion

$$
b_r=\sum_{i+j+\ell=r}
\frac{(2r)!}{(2i)!(2j)!(2\ell)!}a_i a_j a_\ell,
\qquad
a_r=\sum_{j=0}^{r-1}b_j a_{r-1-j}.
\tag{12}
$$

Thus $a_1=1$, $a_2=4$, $a_3=37$, and $a_4=640$. Repeated even-moment convolution yields the laws of degree-three, degree-five, and degree-seven probes. The new [exact rational calculation](transfer_christoffel.py) and [certificate](transfer-christoffel.json) compute the minimizers in (8), check every orthogonality equation and the equality $\int p_k^2=\int p_k$, and retain all coefficients.

| Degree $k$ in $x=\omega^2/16$ | $\lambda_k(\sigma_1;0)$ | $\lambda_k(\sigma_3;0)$ | $\lambda_k(\sigma_5;0)$ | $\lambda_k(\sigma_7;0)$ |
| ---: | ---: | ---: | ---: | ---: |
| 1 | 0.750000 | 0.700000 | 0.687500 | 0.681818 |
| 2 | 0.657431 | 0.587316 | 0.567413 | 0.558120 |
| 4 | 0.571021 | 0.484689 | 0.457576 | 0.444210 |
| 8 | 0.497487 | 0.401469 | 0.369308 | 0.352622 |
| 12 | 0.460846 | 0.361974 | 0.328102 | 0.310136 |
| 16 | 0.437480 | 0.337584 | 0.302989 | 0.284419 |

For example, the first two one-Majorana minimizers are

$$
p_1(x)=1-\frac{x}{4},\qquad\lambda_1=\frac34,
$$

$$
p_2(x)=1-\frac{164}{397}x+\frac7{397}x^2,
\qquad\lambda_2=\frac{261}{397}.
$$

A degree-$k$ certificate needs frequency moments through order $4k$. The table shows why a few scalar moments do not force a small covariance, even if their stronger full matrix analogues were available. No asymptotic rate in $k$ is inferred from this finite table.

## Sharpness with a finite moment list

For the equal-law two-probe criterion, $\lambda_k$ is optimal given only the positive measure, CAR total mass, and moments through order $2k$ in $x$. This can be shown without a limiting argument.

The minimizing $p_k$ is orthogonal to polynomials of degree below $k$ for the positive measure $x\,d\sigma(x)$. Its $k$ roots are simple and lie in $(0,\infty)$: otherwise the product of its sign-changing positive roots would have degree below $k$ and a nonzero integral against $p_k x\,d\sigma$, contradicting orthogonality. Let the roots be $x_1,\ldots,x_k$ and add $x_0=0$. For the Lagrange polynomials $\ell_j$ at these nodes, set $w_j=\int\ell_j^2d\sigma>0$.

Polynomial division by $xp_k$ shows that this quadrature is exact through degree $2k$. Indeed the quotient has degree at most $k-1$ and its integral vanishes by orthogonality; also $\int(\ell_j^2-\ell_j)d\sigma=0$ by the same division. The zero-node weight is exactly $w_0=\int p_k^2d\sigma=\lambda_k$.

Use matrix weight $w_jI_2$ at each positive node, but replace the zero weight by

$$
\lambda_k\begin{pmatrix}1&-i\\i&1\end{pmatrix}.
\tag{13}
$$

This weight is positive of rank one. The resulting measure has all positive moments through degree $2k$ equal to $a_rI_2$, total diagonal mass one, and $|\Gamma_{12}|=\lambda_k$. Splitting every positive $x_j$ equally between frequencies $\pm4\sqrt{x_j}$ also makes its odd frequency moments vanish. Thus positivity and a finite exact moment list cannot improve the equal-law bound (6).

This last construction is a matrix-measure sharpness statement, not a claim of an iid quartic realization. It explains the earlier collapsing-frequency examples: their scalar limiting measure retains a zero mass. For the actual atom-free Dyson laws, every fixed full matrix moment limit would remove that loophole by (9)–(11). Proving those limits uniformly over exact eigenstates remains the substantive unresolved task.

The subsequent [Majorana corrector reduction](fixed-probe-stationary-corrector.md) and [cubic-probe extension](fixed-cubic-probe-corrector.md) identify the first two entire matrix moments, including their imaginary entries, in terms of positive five-form and seven-form current Grams. A separate [conditional noise theorem](fixed-probe-current-noise.md) gives isotropy for vectors selected independently of the incident coefficients. The adaptive exact-state corrector expectations remain uncontrolled; none of these identities is substituted for hypothesis (11).
