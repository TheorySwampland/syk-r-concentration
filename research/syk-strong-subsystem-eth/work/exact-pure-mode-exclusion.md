# Excluding an exactly pure optimized mode

Status: proposed complete fixed-size algebraic result, not independently reviewed. For every $N=8k+2\ge42$, iid Gaussian quartic SYK almost surely has no positive-parity eigenstate with an exactly pure fermionic mode in any optimized Majorana frame. This supplies no quantitative gap below purity as $N$ grows and does not prove strong subsystem ETH.

The [entry](../ENTRY.md) was reread in full. This route addresses a distinction left open by the global excitation theorem: a state may have extensive optimized excitation and still have one pure mode. It does not repeat the global virial argument.

## Statement

For a normalized positive-parity eigenstate, let

$$
\Gamma(\psi)_{ab}=\langle\psi,i\gamma_a\gamma_b\psi\rangle,
\qquad a\ne b,
$$

with zero diagonal. Then for every fixed $N=8k+2\ge42$,

$$
\boxed{
\Pr\left[
\max_{\substack{H\psi=E\psi\\P\psi=\psi,\ \|\psi\|=1}}
\|\Gamma(\psi)\|_{\mathrm{op}}<1
\right]=1.
}
\tag{1}
$$

No energy restriction is necessary. The selected block is simple almost surely, so the displayed maximum is over a finite family almost surely.

A covariance singular value equal to one is equivalent to an exactly pure optimized fermionic mode. Indeed a real orthogonal transformation puts the corresponding covariance block in canonical form. The associated number projection then has expectation zero or one, forcing the pure global state into a single occupation of that mode, with an arbitrary bath state.

The restriction to sufficiently large $N$ matters. At $N=10$, every pure even-parity state has a covariance singular value equal to one, by the [five-mode argument](numerical-route.md). This proof makes no claim for $N=18,26,34$.

## A quartic witness whose eigenspaces have zero covariance

Write $N=42+8t$. Partition the Majoranas into six blocks of seven and $t$ blocks of eight.

On each seven-Majorana block use the three quartic supports

$$
4567,\qquad2367,\qquad1357.
$$

Their three-bit incidence columns are the seven distinct nonzero vectors of $\mathbb F_2^3$. On each eight-Majorana block use

$$
1234,\qquad1256,\qquad1357,\qquad5678.
$$

Their four-bit incidence columns are distinct and nonzero. Within each block, any two supports meet in an even number of indices; supports in different blocks are disjoint. The resulting Hermitian quartic involutions $S_1,\ldots,S_\ell$ therefore commute. The support rows are independent, with

$$
\ell=18+4t=n-3.
$$

Every Majorana coordinate has a distinct nonzero incidence column in the complete generator matrix. Consequently, for every pair $a\ne b$, some generator contains exactly one of $a,b$. That generator anticommutes with $i\gamma_a\gamma_b$.

If $P_\xi$ projects onto any joint eigenspace of all $S_j$, this proves

$$
\boxed{P_\xi(i\gamma_a\gamma_b)P_\xi=0\quad(a\ne b).}
\tag{2}
$$

The assertion holds for every vector in the joint eigenspace, not just a preferred basis. In particular every such vector has zero bilinear covariance.

Give the generators weights $1,2,4,\ldots,2^{\ell-1}$ and form the quartic Hamiltonian

$$
H_*=\sum_{j=1}^{\ell}2^{j-1}S_j.
$$

Its distinct eigenspaces are precisely the joint sign eigenspaces, because the signed sums are distinct. Each positive-parity eigenspace has dimension four. To see that parity does not impose a generator relation, every product support of the quartic generators has weight divisible by four, whereas $N\equiv2\pmod4$. The all-Majorana parity support is therefore outside their span. The degeneracy is harmless for (2).

## A nearby simple witness

Let $g>0$ be the finite gap between distinct eigenvalues of $H_*$. There is a quartic matrix $V$ with simple positive-parity spectrum. An elementary example is

$$
V=\sum_{j=1}^{n-1}2^{j-1}Z_jZ_n.
$$

Each term is a quartic Majorana monomial. Since $n$ is odd, the signs $t_j=z_jz_n$ are independent labels in the positive-parity sector: the parity constraint gives $z_n=\prod_{j<n}t_j$. Their weighted signed sums are distinct.

The discriminant of $H_*+\varepsilon V$ is a polynomial in $\varepsilon$ with nonzero leading coefficient, because $V$ has simple selected spectrum. It is therefore nonzero for arbitrarily small nonzero $\varepsilon$.

For $|\varepsilon|\|V\|\ll g$, every eigenvector of $H_*+\varepsilon V$ is close to one joint eigenspace of $H_*$. More explicitly, if its eigenvalue lies near an eigenvalue of $H_*$ with projector $P_\xi$, then

$$
\|(I-P_\xi)\psi\|
\le\frac{|\varepsilon|\|V\|}{g-|\varepsilon|\|V\|}.
$$

For every orthonormal real pair $u,v$, the Hermitian bilinear $B=i\gamma(u)\gamma(v)$ has norm one, and (2) implies $P_\xi BP_\xi=0$. If $\eta=\|(I-P_\xi)\psi\|$, then

$$
|\langle\psi,B\psi\rangle|\le2\eta+\eta^2.
$$

Taking $\varepsilon$ small enough gives $\|\Gamma(\psi)\|_{\mathrm{op}}<1/2$ for every selected eigenvector. Choose such an $\varepsilon$ with nonzero discriminant. We have thus constructed a quartic coefficient point with simple selected spectrum and no pure optimized mode in any eigenvector.

This is a fixed-$N$ witness; its coefficient sizes and the required perturbation are not uniform in $N$.

## Algebraic transfer to iid coefficients

Let $D=2^{N/2-1}$, and write the selected characteristic polynomial as

$$
p(z,J)=\det(zI_D-H_+(J)).
$$

For $a\ne b$, define the skew matrix of polynomial entries

$$
T_{ab}(z,J)=
\operatorname{Tr}_+\!\left[
(i\gamma_a\gamma_b)\operatorname{adj}(zI_D-H_+(J))
\right],
\qquad T_{aa}=0.
$$

At a simple eigenvalue $E_j$,

$$
\operatorname{adj}(E_jI_D-H_+)=p'(E_j,J)P_j,
\qquad
T(E_j,J)=p'(E_j,J)\Gamma(\psi_j).
$$

Set

$$
F(z,J)=\det\big(p'(z,J)I_N-iT(z,J)\big).
$$

The Gram matrix $(\langle\gamma_a\psi_j,\gamma_b\psi_j\rangle)_{ab}$ is $I_N-i\Gamma(\psi_j)$. Therefore

$$
F(E_j,J)=p'(E_j,J)^N\det(I_N-i\Gamma(\psi_j)).
$$

Its determinant vanishes exactly when a covariance singular value is one. Thus, on the simple-spectrum locus, the event that any eigenstate has a pure optimized mode implies

$$
\mathcal R(J):=\operatorname{Res}_z(p(z,J),F(z,J))=0.
\tag{3}
$$

The resultant is a polynomial in the real quartic coefficients. At the nearby simple witness just constructed, every $F(E_j,J)$ is nonzero, so $\mathcal R$ is not the zero polynomial. Its zero set has Lebesgue measure zero. The iid Gaussian coefficient law has a density, and the discriminant-zero event also has probability zero. This proves (1).

## What the result does and does not exclude

The argument uses the full-dimensional coefficient law to exclude an exact algebraic partial-mode condition. It rules out a feature present in the [projected quartic countermodel](projected-quartic-countermodel.md), whose states can obey every global excitation bound while retaining a pure first mode.

It gives no useful estimate for $\Pr[\max_j\|\Gamma(\psi_j)\|_{\mathrm{op}}>1-\delta]$ with $\delta$ fixed or depending on $N$. A nonzero polynomial alone does not prevent its values from becoming extremely small as the dimension grows. In particular, (1) does not imply that the maximum covariance norm tends to zero, or even that it stays a fixed distance below one. The [exactly polarized quasimodes](resonant-kernel-obstruction.md) remain compatible with this fixed-size statement because their residuals are not zero.
