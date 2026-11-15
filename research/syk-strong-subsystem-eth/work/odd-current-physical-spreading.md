# Physical derivative frame and central-source spreading

Status: the physical Clifford derivative frame of $V_8$ has full operator size $O(L^{-2})$. Clifford heat flow then gives a quantitative spreading theorem: a bad exact central source column forces exponentially many bad coherent source directions in a larger fixed central band. The retained current amplitude decays too quickly with heat time for the resulting rank bound to contradict the known exceptional-fraction estimate. Thus this is a sharper implication for a hypothetical bad column, not a proof that the maximum vanishes. The new deduction awaits independent review.

The [entry](../ENTRY.md) was read in full. Write

$$
V=V_8,
\qquad B=LV^2\ge0,
\qquad \mathcal T_{16}=\Pi_6\mathsf P_{16}(V^2),
\qquad F=V^2-\mathcal T_{16}.
$$

The [two-path reduction](odd-tree-square-reduction.md) proves
$\|F\|_{L^p(\mathrm{op})}=O_p(L^{-2})$ for every fixed finite $p$. The target remains $\sup_{|E|\le R}\|P_EBP_E\|\to0$, where $P_EBP_E=L(VP_E)^\dagger(VP_E)$ retains the full output column.

## Physical derivative frame

Let $\mathcal N$ be the Clifford degree operator and let $\partial_iV=\tfrac12[\gamma_i,V]$. These are physical Clifford derivatives, distinct from the Gaussian-coordinate derivatives in the earlier frame estimate. Since $\mathcal NV=8V$, the exact product rule gives

$$
\mathcal N(V^2)=16V^2-2\sum_i(\partial_iV)^\dagger\partial_iV.
$$

The component $\mathcal T_{16}$ is annihilated by $8-\mathcal N/2$. Hence

$$
\boxed{\quad
\sum_i(\partial_iV)^\dagger\partial_iV
=\left(8-\frac12\mathcal N\right)F,
\qquad
\left\|\sum_i(\partial_iV)^\dagger\partial_iV\right\|_{L^p(\mathrm{op})}
=O_p(L^{-2}).
\quad}
\tag{1}
$$

The operator bound follows from boundedness of fixed-degree Clifford multipliers on polynomials of degree at most sixteen. In particular the physical derivative column of $V$ has norm $O_{L^p}(L^{-1})$. Equation (1) is stronger than estimating each commutator separately and summing its norm.

## Exact heat identities

On the even Clifford algebra, define $\mathcal H_t=e^{-t\mathcal N}$. A completely positive trace-preserving extension to the whole matrix algebra is

$$
\mathcal H_t
=\prod_{i=1}^L\exp\left[\frac t2(\operatorname{Ad}_{\gamma_i}-I)\right]
=\sum_{I\subseteq[L]}w_I\operatorname{Ad}_{\Gamma_I},
\qquad
w_I=p^{|I|}(1-p)^{L-|I|},
\quad p=\frac{1-e^{-t}}2.
\tag{2}
$$

The conjugation maps commute. For an even monomial, conjugation by $\gamma_i$ changes its sign exactly when $i$ belongs to its support, proving the first equality on the even algebra. Its action on odd Clifford monomials is not used. The extension is self-adjoint for the trace pairing.

Since $\mathcal T_{16}$ has Clifford degree sixteen,

$$
\boxed{\quad
\mathcal H_t B=e^{-16t}B+\mathcal E_t,
\qquad
\|\mathcal E_t\|\le2L\|F\|,
\qquad t\ge0.
\quad}
\tag{3}
$$

This estimate is uniform in heat time. For $G^2=qI+R_4+S_8$, with $q=\tau G^2$, the energy identity is exact:

$$
\boxed{\quad
\mathcal H_t(G^2)
=e^{-8t}G^2+(1-e^{-8t})qI
+(e^{-4t}-e^{-8t})R_4.
\quad}
\tag{4}
$$

It preserves the correlation between the heat-evolved state, $G$, and $V$.

## Heat-kernel rank bound

Let $D=2^{L/2}$ be the full spin dimension. The full Clifford twirl is

$$
\sum_{I\subseteq[L]}\Gamma_I\rho\Gamma_I^\dagger=DI
$$

for every density matrix $\rho$. Since $w_I\le(1-p)^L$, equation (2) implies the elementary operator bound

$$
\boxed{\quad
\|\mathcal H_t(\rho)\|_\infty
\le\min\left\{1,
\left(\frac{1+e^{-t}}{\sqrt2}\right)^L\right\}.
\quad}
\tag{5}
$$

Thus for $t>\log(1+\sqrt2)$, put

$$
s(t)=\frac{\log2}{2}-\log(1+e^{-t})>0.
$$

The output density has norm at most $e^{-s(t)L}$. No assertion about Gaussian optimizing states or multiplicativity of this channel is needed.

## Spreading a bad central column

Here is a deterministic version that records all thresholds. Fix $R,\epsilon,M>0$, a time $t>\log(1+\sqrt2)$, and set $\lambda=e^{-16t}$. Consider a realization satisfying

$$
\|B\|\le M,
\qquad q\le2,
\qquad\|R_4\|\le1,
\qquad L\|F\|\le\frac{\lambda\epsilon}{8}.
\tag{6}
$$

Suppose a unit vector $\psi\in\operatorname{Ran}P_E$, $|E|\le R$, has

$$
\langle\psi,B\psi\rangle\ge\epsilon.
\tag{7}
$$

Choose

$$
A\ge\frac{12M\sqrt{R^2+3}}{\lambda\epsilon},
\qquad P_A=\mathbf1_{[-A,A]}(G).
\tag{8}
$$

Then

$$
\boxed{\quad
\operatorname{rank}\mathbf1_{(\lambda\epsilon/4,\infty)}(P_ABP_A)
\ge\frac{\lambda\epsilon}{4M}\,e^{s(t)L}.
\quad}
\tag{9}
$$

To prove it, put $\rho_t=\mathcal H_t(|\psi\rangle\langle\psi|)$. Equations (3), (6), and (7) give

$$
\operatorname{Tr}(\rho_t B)\ge\frac34\lambda\epsilon.
\tag{10}
$$

Equation (4) gives $\operatorname{Tr}(\rho_tG^2)\le R^2+3$, hence
$\delta:=\operatorname{Tr}[\rho_t(I-P_A)]\le(R^2+3)/A^2$.
For $\sigma=P_A\rho_tP_A$, positivity of $\rho_t$ and $\|B\|\le M$ give

$$
\left|\operatorname{Tr}(\rho_tB)-\operatorname{Tr}(\sigma B)\right|
\le M(\delta+2\sqrt\delta)
\le\frac14\lambda\epsilon,
$$

where (8) is used and $\delta\le1$. Thus $\operatorname{Tr}(\sigma P_ABP_A)\ge\lambda\epsilon/2$. Let $Q$ be the spectral projection on the left of (9). Since $\operatorname{Tr}\sigma\le1$ and $\|\sigma\|\le e^{-s(t)L}$ by (5),

$$
\frac12\lambda\epsilon
\le\operatorname{Tr}(\sigma P_ABP_A)
\le\frac14\lambda\epsilon+M e^{-s(t)L}\operatorname{rank}Q.
$$

This is (9). It yields a subspace of coherent source vectors inside the wider central band on which $\|\sqrt L V\phi\|^2>\lambda\epsilon/4$. It does not assert that these vectors are exact eigenvectors of $G$.

For fixed $R,\epsilon,t$, the assumptions in (6) hold with probability tending to one for a sufficiently large fixed universal $M$. The first assertion follows from the [growing trace-moment theorem](odd-current-gaussian-moment.md): take moment order $m=\lceil L\rceil$ in

$$
\mathbb P\{\|B\|>M\}
\le D M^{-m}\mathbb E\tau B^m
\le D\left[\frac{Cm}{ML}\left(1+\frac m{L^2}\right)^2\right]^m.
$$

A fixed sufficiently large $M$ makes this exponentially small. The other assertions follow from $q\to1$, $\|R_4\|\to0$, and $L\|F\|=O_{L^p}(L^{-1})$. Thus (9) is a high-probability implication, uniform over every exact source satisfying (7), without a union bound over eigenstates.

## Why the spreading does not close the maximum

Dividing (9) by $D$ gives the lower fraction

$$
\frac{\lambda\epsilon}{4M}
\exp\bigl[-L\log(1+e^{-t})\bigr].
\tag{11}
$$

The [existing exceptional-fraction bound](odd-current-central-moment-barrier.md), also valid for a positive compression by Schatten contraction, has upper form $C\exp(-c hL)$ at threshold $h=\lambda\epsilon/4$. These estimates are compatible for sufficiently small fixed $\epsilon$, which prevents a vanishing-threshold conclusion: the ratio $e^{16t}\log(1+e^{-t})$ has a positive minimum on $t\ge\log(1+\sqrt2)$ and grows as $e^{15t}$. Increasing the heat time makes the retained current signal smaller much faster than it improves this rank fraction. Depending on constants, the comparison could at most refine a fixed upper cap; it cannot force every positive threshold to disappear.

The physical frame and energy identity therefore do spread a bad central column, with a precise exponentially large coherent consequence. They do not spread it with enough retained amplitude to contradict the established trace information. An additional mechanism preserving the current amplitude during near-complete mixing, or a stronger correlated central upper bound on the spread subspace, remains missing. No full-column decay or exact-state maximum theorem is inferred from (1)–(11).
