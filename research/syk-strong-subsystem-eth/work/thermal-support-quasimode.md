# Polarized quasimodes supported on thermal eigenstates

Status: complete consequence of the established weak subsystem bound and quasimode multiplicity theorem, awaiting independent review. Large, nearly maximally polarized subspaces can be chosen to use only exact eigenstates whose fixed-subsystem defect is at most $N^{-a}$, for every fixed $a<1/4$. Thus the coherent obstruction persists after removing every eigenstate failing that shrinking threshold. It also forces many large singular values of the exact inverse-commutator current on the retained thermal spectral space. This does not decide whether any exceptional exact eigenstate exists.

The subsequent [selected-eigenstate concentration theorem](selected-subsystem-eth.md) improves the retained threshold to $\epsilon_N=\sqrt{2K_m\gamma\log N/(N-2m+1)}$, for any fixed $\gamma>1/2$ and $K_m=2^{2m-1}-1$. Every conclusion below remains valid at that threshold. The original weaker-threshold proof is retained; the improvement replaces only its exceptional-state count, using an exponential fixed-index tail.

The [entry](../ENTRY.md) was reread in full. The inputs are the [weak subsystem estimate](literature-route.md), equation (4), and the [quantitative quasimode theorem](quasimode-multiplicity.md), equations (15)–(16). Their unchanged proofs are not repeated.

## Statement

Fix a subsystem size $m$, constants $0<a<1/4$ and $0<c<1$, and an interval $J$ with closure contained in $(-1,1)$. Let $D_N=2^{N/2-1}$ and

$$
\epsilon_N=N^{-a},\qquad
\delta_N=\frac{C_{m,c,J}}{\sqrt N(\log N)^c}.
$$

At the almost-surely simple selected-sector spectrum, define the exact thermal spectral projector

$$
G_N=\sum_{\substack{j:\,E_j\in[-1,1]\\
\|\rho_{j,[m]}-2^{-m}I\|_1\le\epsilon_N}}P_j.
\tag{1}
$$

With probability tending to one, there exist a common center $e_N\in J$ and a subspace $\mathcal W_N\subset\operatorname{Ran}G_N$ such that

$$
\boxed{
\dim\mathcal W_N\ge D_NN^{-1/2-o(1)},\qquad
\|(H_N-e_N)|_{\mathcal W_N}\|\le\delta_N,
}
\tag{2}
$$

and, uniformly over unit vectors $\phi\in\mathcal W_N$,

$$
\boxed{
\langle\phi,(|0^m\rangle\langle0^m|\otimes I)\phi\rangle
\ge1-C\delta_N^2,
\qquad
\|\rho_{\phi,[m]}-2^{-m}I\|_1
\ge2(1-2^{-m})-C\delta_N^2.
}
\tag{3}
$$

The $o(1)$ in the dimension exponent can be chosen deterministic. Every energy eigenstate appearing in these superpositions is $\epsilon_N$-thermal on the prescribed subsystem. No assertion is made about eigenstates excluded from $G_N$.

## Removing the exceptional spectral direction

Let $B_N$ count the positive-parity central eigenstates whose subsystem defect exceeds $\epsilon_N$. The weak bound, uniform in each deterministic index, gives

$$
\mathbb E B_N
\le \epsilon_N^{-2}\sum_{j=1}^{D_N}\mathbb E\delta_m(\psi_j)^2
\le C_mD_NN^{-1+2a}.
\tag{4}
$$

The prior quasimode theorem provides, on an event of probability tending to one, a pure-subsystem space of dimension at least $r_N=D_NN^{-1/2-\zeta_N}$, with $\zeta_N\downarrow0$, residual at most a constant times $N^{-1/2}(\log N)^{-c}$, and center in $J$. Its projection into the exact central band is injective. Denote the image by $\mathcal V_N$. Adjusting the constant in $\delta_N$ gives

$$
\dim\mathcal V_N\ge r_N,\qquad
\|(H_N-e_N)|_{\mathcal V_N}\|\le\delta_N,
\qquad
\|(I-P_0)|_{\mathcal V_N}\|\le C\delta_N,
\tag{5}
$$

where $P_0=|0^m\rangle\langle0^m|\otimes I$. These are uniform operator restrictions, not only basis-vector bounds.

Set $\theta=1/4-a>0$ and $h_N=N^{-\theta}$. Markov's inequality and (4) yield

$$
\Pr(B_N>h_Nr_N)
\le C_mN^{-1/2+2a+\zeta_N+\theta}
=C_mN^{-\theta+\zeta_N}\longrightarrow0.
\tag{6}
$$

Inside the central band, the codimension of $\operatorname{Ran}G_N$ is exactly $B_N$. Consequently

$$
\mathcal W_N=\mathcal V_N\cap\operatorname{Ran}G_N,
\qquad
\dim\mathcal W_N\ge\dim\mathcal V_N-B_N
\ge(1-h_N)r_N.
\tag{7}
$$

There is no independence assumption between the two spaces. Intersection, rather than projection onto $G_N$, preserves every residual and purity estimate in (5) without amplifying an error. Equations (5)–(7) prove (2)–(3).

More generally, the same proof permits any deterministic threshold satisfying

$$
\epsilon_N^2N^{1/2-\zeta_N}\longrightarrow\infty.
\tag{8}
$$

The fixed power $a<1/4$ is a simple sufficient choice. The endpoint $a=1/4$ is not proved by this argument.

## Exact narrow energy support

Fix additionally $0<d<c$ and put

$$
w_N=\frac1{\sqrt N(\log N)^d},\qquad
P_{e_N,w_N}=\mathbf1_{[e_N-w_N,e_N+w_N]}(H_N).
$$

The spectral theorem gives

$$
\|(I-P_{e_N,w_N})\phi\|
\le\frac{\delta_N}{w_N}=O((\log N)^{d-c})=o(1)
\quad(\phi\in\mathcal W_N,\ \|\phi\|=1).
$$

Thus $P_{e_N,w_N}$ is injective on $\mathcal W_N$ and commutes with $G_N$. Its image $\mathcal W_N'$ has the same dimension and lies inside both exact spectral subspaces. For a normalized image vector, the triangle inequality in the complement of $P_0$ gives

$$
\|(I-P_0)|_{\mathcal W_N'}\|
\le\frac{C\delta_N+\delta_N/w_N}
{\sqrt{1-\delta_N^2/w_N^2}}.
$$

Therefore every unit vector of $\mathcal W_N'$ satisfies

$$
\boxed{
\|\rho_{\phi,[m]}-2^{-m}I\|_1
\ge2(1-2^{-m})-O((\log N)^{-2(c-d)}).
}
\tag{9}
$$

This is an exactly energy-supported coherent subspace, of dimension $D_NN^{-1/2-o(1)}$, within a window narrower than the resonant $N^{-1/2}$ scale. Every eigenstate used by that subspace obeys (1). The shrinking window alone does not remove coherent local polarization.

## Dephasing and persistence

Let $\mathcal D_H$ be exact energy dephasing in the selected sector. For every density matrix $\rho$ supported on $G_N$, convexity of trace distance gives

$$
\boxed{
\left\|\operatorname{Tr}_{\bar A}\mathcal D_H(\rho)-2^{-m}I\right\|_1
\le\epsilon_N.
}
\tag{10}
$$

For every unit vector $\phi\in\mathcal W_N$, its coherent reduction instead has the nearly maximal defect (3). The energy residual gives the deterministic evolution estimate

$$
\|e^{-itH_N}\phi-e^{-ite_N}\phi\|\le |t|\delta_N.
$$

Contractivity of partial trace and the pure-state trace-distance bound then yield

$$
\|\rho_{\phi(t),[m]}-2^{-m}I\|_1
\ge2(1-2^{-m})-C\delta_N^2-2|t|\delta_N.
\tag{11}
$$

Hence this entire large subspace stays nearly maximally nonthermal for every prescribed $T_N=o(\sqrt N(\log N)^c)$, uniformly for $|t|\le T_N$, although its dephased subsystem is $N^{-a}$-thermal. This is a dynamical statement about coherent states, not a violation of diagonal ETH.

## Large energy participation and late time fluctuation

The polarized space also contains an orthonormal basis whose energy participation is exponentially large. This strengthens the distinction from an exceptional energy eigenstate, without placing a bound on the time needed to reach the late-time regime.

Here is a deterministic subspace lemma. If $\mathcal W$ has dimension $r\ge2$ inside a $D$-dimensional space with an arbitrary fixed orthonormal energy basis, then it has an orthonormal basis $\{\phi_\ell\}_{\ell=1}^r$ such that

$$
\max_{j,\ell}|\langle\psi_j,\phi_\ell\rangle|^2
\le\min\left\{1,\frac{\log(2Dr)}{r-1}\right\}.
\tag{12a}
$$

To prove it, choose a Haar orthonormal basis of $\mathcal W$. For each fixed $j,\ell$, put $q_j=\|P_{\mathcal W}\psi_j\|^2\le1$. If $q_j>0$, the squared overlap divided by $q_j$ is a coordinate of a Haar vector in $\mathbb C^r$, with tail $(1-x)^{r-1}$. Thus for $0<u<1$ the overlap has tail at most $e^{-(r-1)u}$. A union bound over $Dr$ pairs at $u=\log(2Dr)/(r-1)$ has failure at most $1/2$ when this value is below one. Otherwise the bound one is automatic. This proves existence. Independence between different basis columns is not needed.

Apply the lemma conditionally to the already constructed $\mathcal W_N$. With $r_N'=\dim\mathcal W_N\ge D_NN^{-1/2-o(1)}$, every vector in the resulting basis still satisfies (2)–(3), and its energy weights $p_j=|\langle\psi_j,\phi_\ell\rangle|^2$ obey

$$
\max_jp_j\le C\frac{N}{r_N'},\qquad
d_{\mathrm{eff}}:=\left(\sum_jp_j^2\right)^{-1}
\ge\frac{r_N'}{CN}
\ge D_NN^{-3/2-o(1)}.
\tag{12b}
$$

Its energy Shannon entropy is at least $\log D_N-(3/2+o(1))\log N$. The basis is selected after the disorder; no preparation-complexity claim is made.

The [nonresonance theorem](late-time-car-floor.md) gives distinct nonzero energy gaps within the selected parity sector almost surely. Therefore, for any norm-one Hermitian observable $O$, exact phase averaging at fixed $N$ gives

$$
\begin{aligned}
\lim_{T\to\infty}\frac1T\int_0^T
\left|\langle\phi_\ell(t),O\phi_\ell(t)\rangle
-\operatorname{Tr}(O\mathcal D_H(P_{\phi_\ell}))\right|^2dt
&=\sum_{j\ne k}p_jp_k|O_{jk}|^2\\
&\le\max_jp_j\le\frac{CN}{r_N'}.
\end{aligned}
\tag{12c}
$$

The last inequality uses $\sum_j|O_{jk}|^2\le1$ and $\sum_kp_k=1$. Applying this to the finite even Clifford basis on the first $m$ modes, and using the same trace-to-Hilbert–Schmidt inequality as in the weak subsystem theorem, gives

$$
\lim_{T\to\infty}\frac1T\int_0^T
\|\rho_{\phi_\ell(t),[m]}-\bar\rho_{\ell,[m]}\|_1^2dt
\le\frac{C_mN}{r_N'},
\qquad
\bar\rho_\ell=\mathcal D_H(P_{\phi_\ell}).
\tag{12d}
$$

Since $\|\bar\rho_{\ell,[m]}-2^{-m}I\|_1\le\epsilon_N$, for every $\varepsilon>\epsilon_N$ this implies

$$
\limsup_{T\to\infty}\frac1T
\left|\left\{t\in[0,T]:
\|\rho_{\phi_\ell(t),[m]}-2^{-m}I\|_1>\varepsilon
\right\}\right|
\le\frac{C_mN}{r_N'(\varepsilon-\epsilon_N)^2}.
\tag{12e}
$$

For fixed $\varepsilon>0$, this fraction is exponentially small in $N$, simultaneously for the constructed basis. Nevertheless, every one of those basis states retains nearly maximal local defect throughout the initial interval in (11). The time average in (12c)–(12e) takes $T\to\infty$ at fixed $N$; it does not supply an upper bound on equilibration time. Large energy participation and small late-time fluctuations therefore do not remove the early coherent obstruction.

## Large inverse-commutator current

Take $A=Z_1=-i\gamma_1\gamma_2$, so $A=+1$ on the vacuum subsystem. On $\operatorname{Ran}G_N$, write $H_G=G_NH_NG_N$, $A_G=G_NAG_N$, and

$$
B_G=\sum_{j:\,P_j\le G_N}\operatorname{Tr}(AP_j)P_j,
\qquad
K_G=\sum_{\substack{j\ne k\\P_j,P_k\le G_N}}
\frac{P_jAP_k}{E_j-E_k}.
\tag{12}
$$

These are exact finite-dimensional operators. Simplicity makes every denominator nonzero, and $K_G^\dagger=-K_G$. No expectation of an inverse gap is taken. Since $A$ is local, traceless and norm one, (1) gives $\|B_G\|\le\epsilon_N$, while

$$
[H_G,K_G]=A_G-B_G.
\tag{13}
$$

For a unit vector $\phi\in\mathcal W_N$, put $r=(H_G-e_N)\phi$. Equations (2)–(3) and anti-Hermiticity give

$$
1-C\delta_N^2-\epsilon_N
\le\langle\phi,(A_G-B_G)\phi\rangle
=2\operatorname{Re}\langle r,K_G\phi\rangle
\le2\delta_N\|K_G\phi\|.
$$

Thus

$$
\boxed{
\inf_{\substack{\phi\in\mathcal W_N\\\|\phi\|=1}}
\|K_G\phi\|\ge\frac{1-C\delta_N^2-\epsilon_N}{2\delta_N}.
}
\tag{14}
$$

By the min–max principle, at least $D_NN^{-1/2-o(1)}$ singular values of $K_G$ are at least

$$
c_{m,c,J}\sqrt N(\log N)^c
\tag{15}
$$

with probability tending to one. This lower bound remains valid if any energy-diagonal anti-Hermitian operator is added to $K_G$: its commutator is unchanged and the same argument applies. It is therefore a restriction on every anti-Hermitian solution of (13), not on one gauge choice.

In particular, a proof of strong ETH based on solving an operator commutator equation cannot expect a uniformly $O(\sqrt N)$ current, even after removing all eigenstates that fail the threshold $N^{-a}$. A large inverse-commutator norm is compatible with small exact diagonals. The estimate does not locate the smallest energy gap or rule out a proof retaining a larger current with further cancellation.

## Remaining distinction

The dimension comparison is stronger than the bare compatibility of quasimodes and ETH: the polarized spaces survive inside the span of already-controlled thermal eigenstates. Their exceptional behavior cannot be attributed to the small fraction of uncontrolled eigenstates. Conversely, removing that fraction to obtain (1) does not prove it is empty, which remains the original supremum problem.
