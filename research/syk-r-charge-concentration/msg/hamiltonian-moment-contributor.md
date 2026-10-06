# Exterior Hamiltonian moment and concentration obstruction

Contributor: Lacia, `casimir_form`. Date: 2026-10-06. This note studies the actual single-coefficient exterior Hamiltonian. The moment and core-state arguments received an independent algebraic check from `hamiltonian_moment_check`; no numerical experiment enters any claim below.

## Convention

Let $V=\mathbb C^N$ have its standard Hermitian structure and orthonormal exterior basis. Fix odd $q\ge3$ with $N\ge q$, and put

$$
C=\sum_{|I|=q}c_Ie_I,\qquad Q=L_C=C\wedge-,\qquad H=QQ^\dagger+Q^\dagger Q.
$$

The same coefficient $c_I$ appears in both terms of $H$. Unless explicitly stated otherwise, the coefficients are independent circular complex Gaussians with $\mathbb Ec_I=0$ and $\mathbb E(c_I\overline{c_J})=v\delta_{IJ}$, where $v>0$. Write $H_p=H|_{\Lambda^pV}$, $D_p=\binom Np$, and $\tau_p=D_p^{-1}\operatorname{Tr}$. Out-of-range binomial coefficients are zero.

Because $q$ is odd, $Q^2=0$. Finite-dimensional Hodge theory identifies $\ker H_p$ with the cohomology of $L_C$ in degree $p$.

## Exact mean

Set

$$
X_p=\binom pq,\qquad Y_p=\binom{N-p}{q},\qquad A_p=X_p+Y_p,\qquad \mu_p=vA_p.
$$

For $L_I=e_I\wedge-$, the operators $L_IL_I^\dagger$ and $L_I^\dagger L_I$ are the projectors onto states with all modes in $I$ occupied and all modes in $I$ empty, respectively. Therefore

$$
\sum_{|I|=q}L_IL_I^\dagger=X_pI,\qquad
\sum_{|I|=q}L_I^\dagger L_I=Y_pI
\quad\text{on }\Lambda^pV,
$$

and

$$
\boxed{\mathbb EH_p=\mu_pI.}
$$

## Exact second moment

Nilpotence gives $(QQ^\dagger)(Q^\dagger Q)=(Q^\dagger Q)(QQ^\dagger)=0$, hence

$$
H^2=(QQ^\dagger)^2+(Q^\dagger Q)^2.
$$

The two circular-Gaussian Wick contractions yield the following operator identities on $\Lambda^pV$:

$$
\mathbb E(QQ^\dagger)^2
=v^2\left[X_p^2+X_p\binom{N-p+q}{q}\right]I,
$$

$$
\mathbb E(Q^\dagger Q)^2
=v^2\left[Y_p^2+Y_p\binom{p+q}{q}\right]I.
$$

For example, the exchange contraction in the first identity is $\sum_{I,J}L_IL_J^\dagger L_JL_I^\dagger$. The middle sum acts on degree $p-q$ as $\binom{N-p+q}{q}I$, and the remaining sum is $X_pI$. This proves the formula directly, including its normalization.

Consequently

$$
\boxed{
\mathbb E(H_p-\mu_pI)^2=v^2S_pI,
\qquad
S_p=X_p\binom{N-p+q}{q}+Y_p\binom{p+q}{q}-2X_pY_p.
}
$$

In particular $\mathbb E\tau_p(H_p-\mu_pI)^2=v^2S_p$. An independently derived overlap expression is

$$
S_p=\sum_{t=1}^q\left[
\binom pt\binom{p-t}{q-t}\binom{N-p}{q-t}
+\binom{N-p}{t}\binom{N-p-t}{q-t}\binom p{q-t}
\right].
$$

Here $t=|I\cap J|$. Disjoint $I,J$ cancel in $\{L_I,L_J^\dagger\}$ because $q$ is odd. For $t>0$, the two terms have disjoint input supports: the common modes are respectively all occupied or all empty. Vandermonde summation gives the displayed closed formula for $S_p$. This also checks that the shared-coefficient correlation has not been replaced by independence between the two maps.

For fixed $q$ and $\alpha_N=p/N$ staying in a compact subset of $(0,1)$,

$$
\frac{S_p}{A_p^2}
=\frac{q^2}{N}
\frac{[\alpha_N(1-\alpha_N)]^{q-1}}
{[\alpha_N^q+(1-\alpha_N)^q]^2}
+O_q(N^{-2}).
$$

At $\alpha_N=1/2$ the leading coefficient is $q^2/N$. Thus the normalized spectral second moment concentrates around the scalar mean, even though the operator norm need not do so. For example, the expected fraction of eigenvalues outside $[(1-\varepsilon)\mu_p,(1+\varepsilon)\mu_p]$ is at most $S_p/(\varepsilon^2A_p^2)$ when $\mu_p>0$. This bound does not exclude a kernel or establish a gap.

## Core-state obstruction at every bulk filling

The following argument proves a lower bound on relative operator fluctuations for every fixed filling fraction, including fractions separated from one half. It does not assume the concentration conjecture or any location theorem for cohomology.

Put $M=\min(p,N-p)$ and split $V=V_0\oplus W$ with $\dim V_0=M$. Decompose the random form as $C=C_0+C_{\mathrm{ext}}$, where $C_0\in\Lambda^qV_0$ contains precisely the coefficients supported in the core. The remaining coefficients are independent of $C_0$.

For every $C_0$, the core complex has nonzero cohomology in at least one degree $h$. Indeed, its residue Euler characteristics are the coefficients of the remainder of $(1+t)^M$ modulo $1+t^q$. They cannot all vanish: the polynomial $1+t^q$ has a root other than $-1$, whereas $(1+t)^M$ does not. Choose a unit core harmonic vector $\psi(C_0)\in\Lambda^hV_0$. A measurable selection is available by choosing the first degree with a nonzero kernel and normalizing the first nonzero column of its orthogonal kernel projector.

Since $0\le h\le M$, the spectator degree $p-h$ belongs to $[0,N-M]$. Choose a fixed spectator Slater vector $\eta_{p-h}$ in that degree and put $u=\psi\wedge\eta_{p-h}$. It has norm one and degree $p$. Both $Q_0u$ and $Q_0^\dagger u$ vanish, including the harmless tensor-product signs. Thus its Rayleigh energy $R=\langle u,H_pu\rangle$ depends only on the external action, with no core-external cross term.

Conditional on $C_0$, Gaussian covariance and the occupied/empty counting identities give exactly

$$
\mathbb E_{\mathrm{ext}}R
=v\left[
\binom pq-\binom hq
+\binom{N-p}{q}-\binom{M-h}{q}
\right].
$$

This remains valid when $\psi$ is a superposition of core Slater vectors: each sum of core occupation projectors is scalar on a fixed core degree.

Define

$$
b_M=\binom{\lfloor M/2\rfloor}{q}
+\binom{\lceil M/2\rceil}{q}.
$$

Discrete convexity of $h\mapsto\binom hq$ gives $\binom hq+\binom{M-h}{q}\ge b_M$. Therefore

$$
\boxed{\mathbb E\lambda_{\min}(H_p)\le\mathbb ER\le\mu_p-vb_M,}
\qquad
\boxed{\mathbb E\|H_p-\mu_pI\|\ge vb_M.}
$$

Suppose $\mu_p>0$ and write $c_{N,p}=vb_M/\mu_p=b_M/A_p$. Markov's inequality for the nonnegative variable $R$ implies

$$
\begin{aligned}
\Pr\!\left(\|H_p-\mu_pI\|\ge\frac{c_{N,p}\mu_p}{2}\right)
&\ge\Pr\!\left(R\le(1-c_{N,p}/2)\mu_p\right)\\
&\ge\frac{c_{N,p}}{2-c_{N,p}}.
\end{aligned}
$$

For fixed odd $q\ge3$ and $p/N\to\alpha\in(0,1)$,

$$
c_{N,p}\longrightarrow
c_q(\alpha)=
\frac{2^{1-q}\min(\alpha,1-\alpha)^q}
{\alpha^q+(1-\alpha)^q}>0.
$$

It follows that $\|H_p-\mathbb EH_p\|/\mu_p$ does **not** converge to zero in probability at any fixed bulk filling. Small $M$ may give $b_M=0$, but this does not affect the asymptotic conclusion. The probability bound only obstructs vanishing relative fluctuations; it does not exclude a fixed estimate $\|H_p-\mu_pI\|\le\delta\mu_p$ with a sufficiently large constant $\delta<1$ outside the forced-cohomology region.

## Exact normal-order identity

For an ordered subset $A$, let $a_A^\dagger=L_A$ and $a_A=(a_A^\dagger)^\dagger$. For $0\le r\le q$, define the actual flattening $F_r:\Lambda^{q-r}V\to\Lambda^rV$ by

$$
(F_r)_{A,B}=
\begin{cases}
\operatorname{sgn}(A,B)c_{A\cup B},&A\cap B=\varnothing,\\
0,&A\cap B\ne\varnothing,
\end{cases}
\qquad |A|=r,\quad |B|=q-r,
$$

where $\operatorname{sgn}(A,B)$ sorts the concatenation of the individually sorted subsets. Put $G_r=F_rF_r^\dagger$ and

$$
\mathcal L_r(G)=\sum_{|A|=|B|=r}G_{A,B}a_A^\dagger a_B.
$$

There is no factorial in these definitions. Repeated use of the canonical anticommutation relations, collecting terms with $q-r$ contractions, gives

$$
Q^\dagger Q=\sum_{r=0}^q(-1)^r\mathcal L_r(G_r).
$$

Equivalently, the normal-ordered coefficient of $a_A^\dagger a_B$ is $(-1)^r\sum_{|K|=q-r}\operatorname{sgn}(A,K)\operatorname{sgn}(B,K)c_{A\cup K}\overline{c_{B\cup K}}$, with zero assigned to overlapping concatenations. This is precisely $(-1)^r(G_r)_{A,B}$. The term $r=q$ equals $-QQ^\dagger$ for odd $q$, and therefore

$$
\boxed{H=\sum_{r=0}^{q-1}(-1)^r\mathcal L_r(G_r),\qquad G_0=\|C\|^2.}
$$

As a sign check, for a unit decomposable cubic on modes $1,2,3$, this reads $H=I-(n_1+n_2+n_3)+(n_1n_2+n_1n_3+n_2n_3)$, the projector onto the empty and fully occupied configurations of those modes.

Let $\Delta_{p,r}:\Lambda^pV\to\Lambda^rV\otimes\Lambda^{p-r}V$ be the signed sum over all $r$-subsets of an exterior basis vector. Then

$$
\Delta_{p,r}^\dagger\Delta_{p,r}=\binom prI,
\qquad
\mathcal L_r(G)|_{\Lambda^pV}
=\Delta_{p,r}^\dagger(G\otimes I)\Delta_{p,r}.
$$

Thus $G\ge0$ implies $0\le\mathcal L_r(G)\le\binom pr\|G\|I$, and dropping the positive even terms gives the deterministic bound

$$
\boxed{H_p\ge\left[\|C\|^2-
\sum_{\substack{1\le r\le q-2\\r\text{ odd}}}\binom pr\|G_r\|\right]I.}
$$

## Flattening concentration and a finite gap criterion

Write $F_r=\sum_{|I|=q}c_IA_I^{(r)}$. Each $A_I^{(r)}$ is a signed partial permutation matrix: its rows are the $r$-subsets of $I$, paired with their complementary $(q-r)$-subsets. Direct counting gives

$$
\sum_I A_I^{(r)}(A_I^{(r)})^\dagger
=a_rI,\quad a_r=\binom{N-r}{q-r},
\qquad
\sum_I(A_I^{(r)})^\dagger A_I^{(r)}
=b_rI,\quad b_r=\binom{N-q+r}{r}.
$$

Set $s_r=\max(a_r,b_r)$ and $d_r=\binom Nr+\binom N{q-r}$. The rectangular Gaussian series inequality applies to these dependent-entry flattenings because the scalar coefficients $c_I$ are independent; it does not require independent matrix entries. In the complex case, write $c_I=\sqrt{v/2}(x_I+iy_I)$ and apply the self-adjoint dilation to the two real Gaussian series. The dilation variance is exactly $vs_r$. Consequently

$$
\Pr\!\left(\|G_r\|>2vs_r\log(d_r/\delta_r)\right)\le\delta_r.
$$

This application uses Theorem 1.5, or its self-adjoint dilation proof, in [Joel A. Tropp, *User-Friendly Tail Bounds for Sums of Random Matrices*](https://tropp.caltech.edu/papers/Tro11-User-Friendly-preprint.pdf). This is the only external probability theorem used here.

Let $K=\binom Nq$ and $\ell_r=\log(d_r/\delta_r)$. Since $\|C\|^2/v$ is a sum of $K$ independent mean-one exponentials,

$$
\Pr(\|C\|^2<vK/2)\le\exp[-K(\log2-1/2)].
$$

With probability at least $1-\exp[-K(\log2-1/2)]-\sum_{r\text{ odd}}\delta_r$, the same actual form satisfies, simultaneously for every $p$,

$$
H_p\ge v\left[\frac K2-
2\sum_{\substack{1\le r\le q-2\\r\text{ odd}}}\binom pr s_r\ell_r\right]I.
$$

Any positive bracket is a quantitative gap. For fixed odd $q\ge5$, this guarantees a gap when $p=o((N^2/\log N)^{1/(q-2)})$, with fixed positive failure allowances. The highest odd index $r=q-2$ controls that scale. For $q=3$, the corresponding sufficient scale is $p=o(N/\log N)$.

There is also a dense sign-form consequence without a scalar-norm tail. Take independent real Rademacher coefficients $c_I=\pm1$. Then $\|C\|^2=K$ exactly. The same cited theorem applies to the actual signed flattenings. There are $m=(q-1)/2$ odd indices. Choosing $\delta_r=1/(2m)$ and using a union bound shows that with probability at least $1/2$, simultaneously for every $p$,

$$
\boxed{H_p\ge\left[K-
2\sum_{\substack{1\le r\le q-2\\r\text{ odd}}}
\binom pr s_r\log((q-1)d_r)\right]I.}
$$

Thus a dense sign form satisfying every positive instance of this bracket exists. This is an existence and probability statement, not an algorithmically exhibited sign vector.

These bounds give quantitative random or dense-design gaps, but no new generic vanishing range. The elementary disjoint-volume form already gives a stronger generic range: with $b=\lfloor N/q\rfloor$ disjoint unit $q$-volumes, $H$ is the sum of their empty-or-full projectors, and $H_p\ge(b-p)I$ for $p<b$. The sublinear flattening bound should not be presented as new generic coverage.

## Obstruction to an exactly scalar charge Hamiltonian

For odd $q\ge3$ and $N\ge q+1$, a nonzero form cannot have $H_p$ scalar for every $p$.

The number-preserving normal-ordered monomials $a_A^\dagger a_B$, with $|A|=|B|$, form a basis of the number-preserving operator algebra. Their independence follows by restricting successively to $\Lambda^0V,\Lambda^1V,\ldots$: after the lower-order coefficient matrices vanish, restriction to $\Lambda^rV$ identifies the order-$r$ coefficient matrix itself. Moreover, each fixed normal-ordered order is preserved by $U(N)$, since creation and annihilation operators transform separately.

If $H$ is scalar on every charge space, it commutes with $U(N)$. Uniqueness of the normal-ordered expansion makes its top coefficient $G_{q-1}$ an invariant operator on the irreducible module $\Lambda^{q-1}V$. Therefore $G_{q-1}=\lambda I$. But

$$
\operatorname{rank}G_{q-1}\le\dim\Lambda^1V=N
<\binom N{q-1}
\qquad(N\ge q+1,\ q\ge3).
$$

Hence $\lambda=0$, so $F_{q-1}=0$ and then $C=0$. The exclusion of $N=q$ is necessary: a top-degree volume form has an empty-or-full projector Hamiltonian, which is scalar on each charge space.

## Scope

The exact mean, second moment, bulk operator-concentration obstruction, normal-order identity, finite flattening gap criterion, and exact-scalar no-go above are proved statements. They do not resolve the full charge-concentration conjecture. The bulk obstruction leaves open a constant relative operator bound strictly below one outside the cohomology window, and the quantitative flattening gap loses the cancellations required to reach that window.
