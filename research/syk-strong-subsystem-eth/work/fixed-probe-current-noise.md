# Fixed-probe current Gram and its imaginary tensor

Status: the complete first transfer Gram concentrates uniformly on any exponentially large family of vectors independent of the incident quartic coefficients. This includes an independent cavity eigenbasis, but does not include the full Hamiltonian's adaptive eigenstates. For two fixed Majoranas, the degree-two imaginary term is globally negligible, whereas the remaining sextic imaginary tensor has order-one normalized squared size. The latter is the explicit fixed-probe tensor that still needs an exact-state estimate. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The analytic inputs are the [sharp cubic coefficient inequality](cubic-coefficient-norm.md), the supplied even-degree coefficient inequality recorded in [literature-route.md](literature-route.md), and the [scalar Hessian Gram identity](scalar-hessian-gram.md). No earlier calculation or diagnostic was rerun.

## Normalized complex Gram

Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom N4,
\qquad d_a=\frac12[\gamma_a,G],
\qquad X_a=\frac{i\sqrt N}{2}d_a.
$$

Every $X_a$ is Hermitian. For an exact eigenstate $G\psi=E\psi$, the first matrix moment in the frequency variable $x=\omega^2/16$, with physical Hamiltonian $K=\sqrt N G$, is exactly

$$
T_1(\psi)_{ab}
=\frac1{16}\langle\gamma_a\psi,(K-\sqrt N E)^2\gamma_b\psi\rangle
=\langle\psi,X_aX_b\psi\rangle.
\tag{1}
$$

For any state, define the corresponding current Gram by the last expression. Its two Hermitian operator parts are

$$
A_{ab}=\frac12\{X_a,X_b\},
\qquad Y_{ab}=\frac1{2i}[X_a,X_b],
\qquad X_aX_b=A_{ab}+iY_{ab}.
\tag{2}
$$

Thus controlling only the real current Gram does not control the matrix moment. The imaginary part is the expectation of $Y_{ab}$.

Put

$$
c_N=\frac{3}{N-1},\qquad B_{ab}=i\gamma_a\gamma_b\quad(a\ne b).
$$

A direct one-pair Gaussian contraction gives

$$
\mathbb E X_a^2=I,
\qquad
\mathbb E X_aX_b=c_N\gamma_a\gamma_b,
\qquad
\boxed{\mathbb E Y_{ab}=-c_NB_{ab}.}
\tag{3}
$$

For example, exactly $\binom{N-2}{2}$ quartets contain both $a,b$. For every such quartet the two Hermitian cubic factors have product $\gamma_a\gamma_b$. Their coefficient variance is $N/(4M)$, and

$$
\frac N{4M}\binom{N-2}{2}=c_N.
$$

For a fixed state with covariance $\Gamma_{ab}=\langle B_{ab}\rangle$, the expectation of its current Gram is therefore $I-i c_N\Gamma$, when that state is independent of the incident coefficients. The expectation in (3) is an operator identity and remains meaningful without that independence; substituting a disorder-dependent state inside the expectation does not preserve the fixed-state formula.

## Conditional complex concentration

Fix a set $S$ of $m$ probe labels, with $m$ independent of $N$. Let $G_0$ consist of the quartic terms whose supports avoid $S$, and let $g_{\rm inc}$ be all coefficients of quartets meeting $S$. These two Gaussian families are independent. Every $X_a$, $a\in S$, depends only on $g_{\rm inc}$.

Let $\mathcal U_N$ be a family of unit vectors measurable with respect to $G_0$ and any additional randomness independent of $g_{\rm inc}$. Suppose $|\mathcal U_N|\le e^{\kappa N}$ for fixed $\kappa$. Then for every fixed $b>0$ there is $C_{m,\kappa,b}$ such that, conditionally on the family,

$$
\boxed{\quad
\Pr\left[
\max_{\phi\in\mathcal U_N}
\left\|\bigl(\langle\phi,X_aX_b\phi\rangle\bigr)_{a,b\in S}
-I_m\right\|>\frac{C_{m,\kappa,b}}N
\,\middle|\,\mathcal U_N\right]
\le C_m e^{-bN}.
\quad}
\tag{4}
$$

The statement includes all vectors in a chosen cavity eigenbasis, simultaneously, and all complex off-diagonal Gram entries. It does not include arbitrary coherent combinations selected using the fresh incident coefficients. It also does not permit replacing $\mathcal U_N$ by the eigenstates of $G_0+(G-G_0)$.

### Gaussian quadratic-form norm

For fixed $\phi$ and a fixed unit vector $z\in\mathbb C^m$, put

$$
F_z(g)=\left\|\sum_{a\in S}z_aX_a\phi\right\|^2
=g^{\mathsf T}K_zg,
\qquad K_z\succeq0.
$$

The matrix $K_z$ is real symmetric on the real coefficient space. With $s_N=\sqrt N/(2\sqrt M)$, every $X_a$ is a signed Hermitian cubic sum with coefficient scale $s_N$. The map from $g$ to the coefficients of $\sum_a z_aX_a$ has Euclidean norm at most $C_m s_N$: a quartic variable can occur at only the fixed number $m$ of probe placements. The sharp cubic inequality therefore gives

$$
\left\|\sum_a z_aX_a\right\|
\le C_m\sqrt N\,s_N\|g\|_2
\le C_mN^{-1}\|g\|_2.
$$

Consequently

$$
\boxed{\|K_z\|\le C_mN^{-2}.}
\tag{5}
$$

This is the quadratic-form operator-norm bound, not its variance estimate.

### The stronger variance count

The entries of $K_z$ are finite sums of $s_N^2$ times matrix elements of products of two Hermitian cubic monomials. Cauchy–Schwarz over the fixed probe indices, followed by dropping restrictions that a cubic support omit its distinguished root, gives

$$
\operatorname{Tr}K_z^2
\le C_m s_N^4
\sum_{|U|=|V|=3}
|\langle\phi,\Gamma_U\Gamma_V\phi\rangle|^2.
\tag{6}
$$

If $|U\triangle V|=2k$, then $|U\cap V|=3-k$. For a fixed output support $R$ of size $2k$, the number of ordered pairs $(U,V)$ is

$$
\binom{2k}{k}\binom{N-2k}{3-k}\le C N^{3-k}.
$$

The supplied fixed-even-degree coefficient inequality, by duality, gives

$$
\sum_{|R|=2k}|\langle\phi,\Gamma_R\phi\rangle|^2
\le C_kN^k,\qquad 0\le k\le3.
$$

Clifford phases have modulus one. Summing over $k$ in (6) yields

$$
\boxed{\operatorname{Tr}K_z^2\le C_m s_N^4N^3\le C_mN^{-3}.}
\tag{7}
$$

This is smaller by $N^{-1}$ than the bound obtained from $\|K_z\|\operatorname{Tr}K_z$ alone. It holds for every fixed unit vector, with no assumption on its Clifford correlations.

The Gaussian quadratic-form inequality applied to (5) and (7) now gives

$$
\Pr\left[|F_z-\mathbb EF_z|
>C_m(N^{-3/2}\sqrt t+N^{-2}t)\right]\le2e^{-t}.
\tag{8}
$$

Use the finitely many polarization vectors $e_a$, $(e_a\pm e_b)/\sqrt2$, and $(e_a\pm i e_b)/\sqrt2$. Taking $t=(\kappa+b+1)N$ and a union over $\mathcal U_N$ proves a $C/N$ bound for the entire complex Gram minus its conditional mean. By (3), that mean is $I_m-i c_N\Gamma_\phi$. The CAR covariance has $\|\Gamma_\phi\|\le1$, so this additional mean error is at most $c_N$. This proves (4).

## The leading imaginary tensor

For fixed distinct $a,b$, the cubic commutator in (2) has only Clifford degrees two and six. The degree-two component is negligible on the whole spin space:

$$
\boxed{\quad
\|\mathsf P_2Y_{ab}-\mathbb EY_{ab}\|_{L^p(\mathrm{op})}=O_p(N^{-1/2}),
\qquad
\|\mathsf P_2Y_{ab}\|_{L^p(\mathrm{op})}=O_p(N^{-1/2})
\quad}
\tag{9}
$$

for every fixed finite $p$. To see this, each Gaussian quadratic coefficient has scale $N/M=O(N^{-3})$. Its quartet supports $I,J$ contain the fixed labels $a,b$, respectively. If the resulting cubic-product support has size two, then

$$
I\triangle J=R\triangle\{a,b\},\qquad |R|=2,
$$

so $|I\cup J|\le6$. Since both fixed root labels are in that union, at most four labels are free. Wick orthogonality therefore gives

$$
\mathbb E\|\Pi_2\mathsf P_2Y_{ab}\|_{2,\tau}^2
\le C N^4(N/M)^2=O(N^{-2}).
$$

The deterministic quadratic coefficient inequality costs only $C\sqrt N$ in norm. Fixed-degree Hilbert-space-valued Gaussian hypercontractivity gives every fixed $p$. The mean term in (3) has norm $O(N^{-1})$, completing (9). Equivalently, because the anticommutator of the two cubics has no degree-two component,

$$
\mathsf P_2(d_ad_b)=-\frac{4i}{N}\mathsf P_2Y_{ab},
\qquad
\|\mathsf P_2(d_ad_b)-\mathbb E(d_ad_b)\|_{L^p(\mathrm{op})}
=O_p(N^{-3/2}).
\tag{9a}
$$

Define the centered sextic operator

$$
\boxed{\mathcal Y_{ab}=\mathsf P_6Y_{ab}
=\Pi_2\mathsf P_6Y_{ab}.}
\tag{10}
$$

It is a real-Gaussian quadratic polynomial with Hermitian sextic Clifford coefficients. Equations (2) and (9) give, uniformly over every state and every disorder-dependent compression,

$$
\operatorname{Im}\langle X_aX_b\rangle
=\langle\mathcal Y_{ab}\rangle+O_{L^p}(N^{-1/2}).
\tag{11}
$$

Thus the imaginary part of the actual exact-state first transfer moment is reduced to one specified sextic tensor. This step is global; its error does not require independence of the state.

## Nonvanishing uncompressed size

The sextic tensor is not a globally vanishing remainder. In fact,

$$
\boxed{\qquad
\mathbb E\tau(\mathcal Y_{ab}^2)=1-\frac9N+O(N^{-2}).
\qquad}
\tag{12}
$$

Here is an exact finite-size Wick formula implying (12). For two independent uniform cubic supports $U\subset[N]\setminus\{a\}$ and $V\subset[N]\setminus\{b\}$, define

$$
\nu_N=\mathbb E(-1)^{|U\cap V|}
=\sum_{t=0}^3(-2)^t\binom{N-2}{t}
\left(\frac{(3)_t}{(N-1)_t}\right)^2.
$$

For two uniform two-element subsets of $[N]\setminus\{a,b\}$, put

$$
\mu_N=1-\frac8{N-2}+\frac8{(N-2)(N-3)}.
$$

The three Gaussian pairings in the two ordered trace products give

$$
\begin{aligned}
\mathbb E\tau(X_a^2X_b^2)&=1+c_N^2(1+\mu_N),\\
\mathbb E\tau(X_aX_bX_aX_b)&=-\nu_N-2c_N^2.
\end{aligned}
\tag{13}
$$

For the shared-quartet pairings, write $I=\{a,b\}\cup U_2$ and $J=\{a,b\}\cup V_2$. Their cubic factors obey $A_{aI}A_{bI}=\gamma_a\gamma_b$, and their interchange sign is $(-1)^{|U_2\cap V_2|}$. This gives $\mu_N$. For the unshared pairing in the alternating product, two degree-three monomials have interchange sign $-(-1)^{|U\cap V|}$, giving $-\nu_N$. The remaining shared pairings contribute the displayed signs. These computations retain the Clifford signs rather than replacing the cubic factors by scalars.

By trace cyclicity,

$$
\boxed{\quad
\mathbb E\tau Y_{ab}^2
=\frac12\left[1+\nu_N+c_N^2(3+\mu_N)\right]
=1-\frac9N+O(N^{-2}).
\quad}
\tag{14}
$$

The degree-two Hilbert–Schmidt square from the preceding support count is $O(N^{-2})$. Clifford orthogonality between degrees two and six now proves (12).

In particular $\|\mathcal Y_{ab}\|_{L^2(\mathrm{op})}\ge1-o(1)$. The retained [uniform breaking norm](uniform-breaking-strength.md) also gives $\|X_a\|_{L^p(\mathrm{op})}=O_p(1)$ for every fixed $p$, hence $\|\mathcal Y_{ab}\|_{L^4(\mathrm{op})}=O(1)$ by bounded Clifford projection. Paley–Zygmund applied to $\tau(\mathcal Y_{ab}^2)$ therefore yields constants $c_0,c_1>0$ such that

$$
\Pr[\|\mathcal Y_{ab}\|\ge c_0]\ge c_1
\tag{15}
$$

for every sufficiently large $N$. Thus this tensor is not $o_{\Pr}(1)$ in full operator norm. The statement does not imply a nonzero expectation in a full central eigenstate. It rules out closing the imaginary matrix-moment entry by a global small-operator estimate for this tensor alone.

## Scope of the iid estimate

Equation (4) is uniform over exponentially many vectors because they were selected before the incident coefficients were revealed. Equation (11) holds for actual full eigenstates, but leaves $\langle\psi,\mathcal Y_{ab}\psi\rangle$ unestimated. The full eigenstate depends on precisely the Gaussian quadratic noise defining that tensor. The conditional theorem cannot be applied after that dependence is introduced.

The [scalar Hessian result](scalar-hessian-gram.md) similarly leaves the real entry $N\langle\mathsf P_4(H^2)_{ab}\rangle/4$ at leading order. The exact-state stationarity identities must therefore control these correlated quartic and sextic expectations, or provide a different relation that forces their matrix combination to become scalar. The real-part trace bound, the small coefficient mean in (3), and the independent-cavity estimate each address weaker quantities. None establishes the full matrix-moment hypothesis of [transfer-christoffel-criterion.md](transfer-christoffel-criterion.md).

The companion [stationary-corrector reduction](fixed-probe-stationary-corrector.md) uses (9a) to express the exact-state covariance itself through a specified sextic tensor, and quantifies the quasimode error that prevents an immediate transfer from the independent cavity basis.
