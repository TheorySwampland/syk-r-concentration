# Discrete tracial law for the breaking block

Status: complete proposed iid growing-moment result and one-Majorana cavity extension, not independently reviewed. For a fixed odd Clifford support of size $d$, the physical symmetry-breaking block has limiting normalized spectral law $2\sum_{a=1}^d\varepsilon_a$, with independent uniform signs. Its spectral fraction in $(-1,1)$ is exponentially small with exponentially high probability. For $d=3$, the limiting atoms are $-6,-2,2,6$ with weights $1/8,3/8,3/8,1/8$. This is a rank-fraction statement, not an operator gap or an exact-eigenstate ETH theorem.

The [entry](../ENTRY.md) was reread in full. The new estimate uses the retained [growing cubic defect moments](cubic-spectral-flattening.md), without a numerical rerun. A separate witness below extends the positive leakage and exact mass-spreading theorem to the one-Majorana cavity relevant to the bilinear route.

## The actual iid block

Set $K=\sqrt N H_N$, let $Q$ be a fixed Hermitian coordinate Clifford monomial supported on $S$, and put

$$
d=|S|,\qquad L=N-d,\qquad
V=\frac12(K-QKQ).
\tag{1}
$$

The main statement assumes fixed odd $d$. The algebra below also identifies the different even-$d$ law. Since the Hamiltonian monomials have even degree four, their conjugation sign is $(-1)^{|I\cap S|}$. The breaking therefore has the exact decomposition

$$
\boxed{
V=c_{N,d}\sum_{a=1}^dW_a+E_N,
\qquad W_a=i\gamma_aX_a,
}
\tag{2}
$$

after a fixed coordinate permutation and harmless sign choices. Here $X_1,\ldots,X_d$ are independent variance-one Hermitian Gaussian cubics on the $L$ complementary Majoranas, and

$$
c_{N,d}^2
=\frac{N\binom L3}{\binom N4}
=\frac{4L(L-1)(L-2)}{(N-1)(N-2)(N-3)}
\longrightarrow4.
\tag{3}
$$

The remainder uses exactly the three-local/one-complementary-index terms. It is a sum of $\binom d3$ fixed local unitary factors multiplying Gaussian linear Majorana sums, with coefficient scale $\sqrt{N/\binom N4}$. A linear Majorana sum has norm equal to the Euclidean norm of its coefficients. Thus, for $r\ge1$,

$$
\bigl(\mathbb E\|E_N\|^r\bigr)^{1/r}
\le C_dN^{-1}(1+\sqrt{r/N}).
\tag{4}
$$

In particular $\|E_N\|=O_d(N^{-1})$ outside an event of probability $C_de^{-c_dN}$. For $d=1$, the remainder is absent and $c_{N,1}=2$ exactly.

The factors $W_a$ are Hermitian. Since every local Majorana anticommutes with every odd bath cubic,

$$
\boxed{
W_a^2-I=X_a^2-I,
\qquad
[W_a,W_b]=\gamma_a\gamma_b\{X_a,X_b\}\quad(a\ne b).
}
\tag{5}
$$

Thus the limiting factors commute rather than anticommute: the local and bath anticommutation signs cancel.

## Growing polynomial defect

Define the fixed-degree scalar polynomial

$$
f_d(x)=\prod_{j=0}^d\bigl(x-(d-2j)\bigr).
\tag{6}
$$

For the full normalized trace or either normalized parity trace, there are constants $C_d,c_d>0$ such that

$$
\boxed{
\mathbb E\tau\left|f_d(V/c_{N,d})\right|^{2p}
\le\left(\frac{C_dp}{N}\right)^p,
\qquad 1\le p\le c_dN.
}
\tag{7}
$$

The allowed range of $N$ starts sufficiently large depending on fixed $d$.

### Retained cubic input

The cubic defect theorem gives

$$
\mathbb E\tau|X_a^2-I|^{2p},\quad
\mathbb E\tau|\{X_a,X_b\}|^{2p}
\le(Cp/L)^p
\tag{8}
$$

for $p\le cL$, together with bounded operator-norm moments of each $X_a$ at every order $O_d(p)$ in that range. Although the preceding cubic record was phrased for even $L$, its anticommutator covariance counts, cubic square identity, Gaussian symmetrization, and Schatten inequalities use no parity of the number of labels: the same counts use $\binom L3$ for odd $L$. For the trace representation, adjoin one unused Majorana and work in the full spin representation of the resulting even Clifford algebra; no coupling involving that extra coordinate is introduced. All positive defect-moment operators are even in the bath Majoranas, so their normalized trace agrees with the one in the original full $N$-Majorana space. This proves the odd-$L$ extension of (8) with the same orders and harmless constants. Restricting a positive full-space trace to a parity sector costs at most a factor two.

### Finite word reduction

In the free algebra on $W_1,\ldots,W_d$, sort each word in $f_d(\sum_aW_a)$ by adjacent swaps and remove adjacent equal pairs. Each swap or removal gives one exact error containing either $[W_a,W_b]$ or $W_a^2-I$. Telescoping, without reducing these error terms further, gives

$$
f_d\left(\sum_aW_a\right)
=\sum_\ell b_\ell U_\ell D_\ell Z_\ell,
\qquad
D_\ell\in\{W_a^2-I,[W_a,W_b]\}.
\tag{9}
$$

The surrounding words have total length at most $d-1$; the number of terms and their coefficients depend only on $d$. There is no remaining squarefree term. Indeed its coefficients are those of the same polynomial in commuting involutions, which vanishes at every sign assignment because $\sum_a\varepsilon_a\in\{d,d-2,\ldots,-d\}$. Independence of the sign characters then makes each squarefree coefficient zero.

Schatten Hölder and Cauchy–Schwarz in the Gaussian variables bound the joint normalized Schatten $2p$ norm of every term in (9) by $C_d\sqrt{p/L}$. The defect factor uses (8) at a fixed multiple of $p$, and the surrounding factors use the bounded operator-norm moments. Decrease $c_d$ to keep all those orders in the allowed range. Minkowski proves (7) first with $V/c_{N,d}$ replaced by $\sum_aW_a$.

For the actual block, telescope each power in the fixed polynomial difference

$$
f_d\left(\sum_aW_a+E_N/c_{N,d}\right)
-f_d\left(\sum_aW_a\right).
$$

Every term contains one remainder and finitely many bounded operator-moment factors. Equation (4) bounds its joint Schatten $2p$ norm by $C_d/N$, which is absorbed by $C_d\sqrt{p/N}$. This completes (7) without discarding the three-local terms or assuming an operator-norm flattening of the cubics.

For $d=3$, one may write the polynomial defect explicitly as

$$
f_3(x)=(x^2-1)(x^2-9).
$$

Consequently, after adjusting constants, (7) is also

$$
\mathbb E\tau
\left|(V^2-c_{N,3}^2I)(V^2-9c_{N,3}^2I)\right|^{2p}
\le(Cp/N)^p.
\tag{10}
$$

## Exponentially small spectral fraction between the atoms

Let

$$
\mathcal A_{N,d}=c_{N,d}\{d,d-2,\ldots,-d\}.
$$

The roots in (6) are separated by two. For $0<\delta\le1$, there is a fixed $b_d>0$ such that

$$
\operatorname{dist}(x,\mathcal A_{N,d})>\delta
\quad\Longrightarrow\quad
|f_d(x/c_{N,d})|\ge b_d\delta
$$

for sufficiently large $N$. Apply (7), divide by $(b_d\delta)^{2p}$, and choose $p$ a sufficiently small multiple of $N\delta^2$. This gives

$$
\boxed{
\mathbb E\tau\mathbf1_{\{\operatorname{dist}(V,\mathcal A_{N,d})>\delta\}}
\le C_de^{-c_dN\delta^2},
\quad0<\delta\le1,\quad N\delta^2\ge C_d.
}
\tag{11}
$$

For odd $d$, the closest limiting atoms to zero are $\pm2$. In particular, there are $\kappa_d,c_d,C_d>0$ such that

$$
\boxed{
\mathbb E\tau_\pm\mathbf1_{\{|V|<1\}}
\le C_de^{-c_dN},
\qquad
\Pr\left[\tau_\pm\mathbf1_{\{|V|<1\}}>e^{-\kappa_dN}\right]
\le C_de^{-\kappa_dN}.
}
\tag{12}
$$

A union gives the same event for both parity sectors. In a selected sector of dimension $D_N=2^{N/2-1}$, (12) bounds the absolute rank by $D_Ne^{-\kappa_dN}$. That number can still be exponential. Neither (7) nor (12) asserts a lower bound on the least singular value of $V$.

## The atom weights

For every fixed integer $r\ge0$,

$$
\boxed{
\mathbb E\left|
\tau_\pm V^r
-2^{-d}\sum_{j=0}^d\binom dj[2(d-2j)]^r
\right|\le C_{d,r}N^{-1/2}.
}
\tag{13}
$$

To see this, apply the same finite word reduction to $(\sum_aW_a)^r$. The error has expected trace norm $O_{d,r}(N^{-1/2})$. A squarefree nonempty product $\prod_{a\in A}W_a$ retains the nonempty local support $A$, so its full trace is exactly zero. Its Clifford degree is at most $4d$; for $N>4d$ its parity trace is also zero. The scalar coefficient is therefore exactly

$$
2^{-d}\sum_{\varepsilon\in\{\pm1\}^d}
\left(\sum_a\varepsilon_a\right)^r.
$$

Equation (4), $c_{N,d}=2+O_d(N^{-1})$, and bounded fixed operator moments give (13). This proves the binomial atom weights using actual trace identities, without assuming that approximate commuting involutions are already independent classical variables.

Thus the normalized spectral measures in both parity sectors converge in probability to

$$
\mu_d=2^{-d}\sum_{j=0}^d\binom dj\delta_{2(d-2j)}.
\tag{14}
$$

For $d=3$, the second moment is $12$, consistent with the [exact breaking variance](kramers-cavity-leakage.md). The fourth moment is $336$. For $d=1$, the law is $(\delta_{-2}+\delta_2)/2$.

The same proof for fixed even $d$ has a zero atom of weight $2^{-d}\binom d{d/2}$. In particular, $d=2$ produces the half-dimensional zero branch of the bilinear pinching. The absence of a zero atom for odd $d$ is therefore a real distinction between the actual breaking blocks; it does not by itself control their orientation relative to full eigenvectors.

## One-Majorana cavity extension

The case $Q=\gamma_a$ also supplies a positive extension of the exact-state cavity results. Here $\mathsf T=\gamma_aC$ preserves parity and satisfies $\mathsf T^2=+1$. The cavity $K_0=(K+\gamma_aK\gamma_a)/2$ uses precisely the quartics omitting $a$, and $V$ uses the independent incident quartics. Its variance is exactly

$$
\mathbb E_VV^2=4I.
\tag{15}
$$

### A simple-spectrum witness

Choose a second spectator Majorana $\beta$ and orient the remaining $N-2=8k$ coordinates so that

$$
P=Z_{\rm sp}P_{\rm b},\qquad
Z_{\rm sp}=-i\gamma_a\beta.
$$

Divide the remaining coordinates into blocks of eight. On each block take the four Hermitian quartics with supports

$$
1234,\qquad1256,\qquad1357,\qquad5678.
\tag{16}
$$

Their pair intersections are even, so they commute. Their support rows are independent over $\mathbb F_2$: the coordinates $8,4,6$, and then any remaining coordinate isolate their four coefficients in turn. The first and fourth generators multiply to the block parity. Across all blocks there are $4k$ independent commuting involutions, with one-dimensional joint eigenspaces on the $8k$-Majorana bath. Each joint sign assignment fixes $P_{\rm b}$, and the positive total-parity condition fixes the unique spectator occupation $Z_{\rm sp}=P_{\rm b}$.

Give these $4k$ generators distinct successive powers of two as coefficients. All signed sums are distinct, so the selected-sector spectrum is simple. Every term omits $\gamma_a$ and hence belongs to the one-Majorana cavity. The selected characteristic discriminant is therefore a nonzero polynomial in its coefficients, proving almost-sure simplicity for the actual Gaussian $K_0$.

### Exact diagonal cancellation and mass spreading

Let $P_j$ be a rank-one cavity eigenprojection. Since $K_0$ commutes with $\mathsf T$ and its spectrum is simple, its eigenvector can be chosen $\mathsf T$-real. Since $\mathsf TV\mathsf T^{-1}=-V$, its real expectation satisfies

$$
\boxed{P_jVP_j=0\quad\text{exactly}.}
\tag{17}
$$

The conditional Gaussian estimates in [the leakage proof](kramers-cavity-leakage.md) use only the one-local cubic and three-local linear decomposition. They apply at $d=1$, where the latter family is absent. Fixed-dimensional sphere nets now use rank-one levels instead of rank-two doublets. Thus, with failure at most $Ce^{-cN}$,

$$
\boxed{
\max_j\|P_jV(I-P_j)VP_j-4P_j\|\le C/N.
}
\tag{18}
$$

The same conditional nets over intervals and sparse supports, combined with the general fixed-probe cocycle in [the exact mass note](kramers-window-mass.md), consequently give constants $\kappa,\widetilde\kappa,\beta,c,C>0$ such that every exact full positive-parity eigenstate, at every energy, has mass at least $\beta$ outside every one-Majorana cavity interval of rank at most $\kappa N^2$, and outside every arbitrary set of at most $\widetilde\kappa N$ cavity eigenvectors. Its cavity measurement entropy is at least $\beta\log N-O(1)$. The probability is at least $1-Ce^{-cN}$.

The antiunitary distinction remains relevant to the original transfer question. For $d=1$, $\mathsf T^2=+1$ does not force $\langle\psi,\mathsf T\psi\rangle$ to vanish for a full eigenstate. The exact zero-frequency Majorana partner atom is therefore still present. The cavity cancellation (17) is not a claim that this full-eigenstate atom vanishes.

## Relevance and limit

The odd-support breaking has an exponentially small near-zero spectral fraction, in contrast to the macroscopic zero branch for an even-support pinching. This gives a new high-probability rank input for approaches that compare the independent cavity with the breaking block. It is stronger than bounded operator norm or its scalar second moment.

The spectral projection in (12) depends on $V$, and a full eigenvector of $K_0+V$ depends on the same coefficients. Its mass in that projection is not bounded by the rank fraction. Even outside that projection, the eigenvalue equation involves $K_0-e$ and permits energy-dependent cancellation with $V$. No operator gap, full-eigenstate near-zero-mass bound, or uniform imaginary current estimate follows from the tracial law alone. The original strong subsystem ETH proposition remains unresolved.

The subsequent [uniform strength theorem](uniform-breaking-strength.md) independently gives fixed positive mass outside a sufficiently small interval $|V_a|\le\delta_*$ for every exact full eigenstate and every coordinate Majorana. It does not control the larger interval $|V_a|<1$ or make its weight vanish. The [phase-rigidity reduction](phase-rigidity-reduction.md) connects nearly real full eigenstates to the unresolved near-zero projection weight and gives a separate nonzero geometric rigidity ceiling.
