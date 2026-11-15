# Body-chain selection at a repeated scalar cluster

Date: 2026-11-15. Status: the exact scalar body branching, chain-degree selection, and conditional second-order cluster estimate below have complete derivations. The required actual expansion is now established in [the subprincipal operator note](scalar-subprincipal-operator.md), with the stronger one-step chain selection. The [eventual scalar injection theorem](scalar-eventual-injection.md) supplies the resulting complete localization and normal argument. This precursor note retains the conditional criterion that led to that proof.

The [entry](../ENTRY.md) was reread in full. The exact finite-$h$ operator remains [the magnetic compression](scalar-magnetic-compression.md). The [classical cluster note](scalar-classical-cluster.md) supplies the comparison roots. This note places its path index inside the actual scalar body representation, rather than treating that index as only a triangular polynomial degree. No finite physical-instance rank or parameter enumeration is used.

## Actual scalar branching into balanced chains

Let $A_s=M_{s,0}=V_{\operatorname{Sp}_4}(s,s)$, with its actual three commuting quadratic multipliers. Choose two independent null coordinates $a,b$ for the body quadratic and a third coordinate $y$, so the quadratic is $ab+y^2$ after rescaling. The raising operators $a,b$ belong to the two commuting long-root $\mathfrak{sl}_2$ factors in $\mathfrak{sp}_4$.

The complete restriction is

$$
\boxed{A_s\big|_{\mathfrak{sl}_2\oplus\mathfrak{sl}_2}
=\bigoplus_{m=0}^s
\operatorname{Sym}^m\mathbb C^2\otimes
\operatorname{Sym}^m\mathbb C^2.}
\tag{1}
$$

The character telescope in [the actual body restriction](body-cross-kernel.md) remains valid at $c=0$: its sum over the second label consists of the single value zero, and the same lower endpoint vanishes by $\chi_{-1}=0$. Equivalently, the two-variable character is

$$
\sum_{m=0}^s\chi_m(z_1)\chi_m(z_2)
=\frac{\chi_{s+1}(z_1)\chi_s(z_2)-\chi_s(z_1)\chi_{s+1}(z_2)}
{z_1+z_1^{-1}-z_2-z_2^{-1}},
$$

which is the type-$C_2$ Weyl character of $(s,s)$. Complete reducibility gives (1), with no multiplicity omitted.

Each summand has the actual raising-module realization

$$
\operatorname{CI}_m=\mathbb C[a,b]/(a^{m+1},b^{m+1}),
$$

shifted in relative degree by $s-m$. Therefore the full critical and quadratic target degrees, $s-1$ and $s+1$, correspond to degrees $m-1$ and $m+1$ on $\operatorname{CI}_m$. The summand $m=0$ has no critical source.

For $m\ge1$, multiplication by $ab$ is an exact isomorphism between those two degrees. In the critical basis $a^ib^{m-1-i}$, $0\le i<m$, the normalized multiplier

$$
q_u=(u-2)ab-a^2-b^2
$$

is precisely

$$
\boxed{(ab)^{-1}q_u=(u-2)I_m-J_m,}
\tag{2}
$$

where $J_m$ has ones immediately above and below its diagonal and zero elsewhere. The inverse in (2) is the inverse of the displayed graded isomorphism, not ring localization. Thus the Chebyshev paths of lengths $m=1,\ldots,s$ are actual body summands.

For the real comparison coordinates $a=x+iz$, $b=x-iz$, one has $ab=x^2+z^2$ and $q_u=uz^2-(4-u)x^2$. The quadratic $ab$ has a positive definite critical Gaussian Gram form. Conjugation exchanges $a,b$, and the critical CI monomials have equal norms up to the positive scalar of their summand. Hence (2) can be taken in its actual self-adjoint path normalization.

## Exact degree of a complement word

Under the same long-root subalgebra,

$$
\mathfrak{sp}_4=
(\mathfrak{sl}_2\oplus\mathfrak{sl}_2)\oplus\mathfrak p,
\qquad\mathfrak p\cong
\operatorname{Sym}^1\mathbb C^2\otimes\operatorname{Sym}^1\mathbb C^2.
\tag{3}
$$

The third multiplier and the transverse flavor raising and lowering operators are components of this four-dimensional complement. An operator in $\mathfrak p$ sends the summand indexed by $m$ only into those indexed by $m-1$ and $m+1$:

$$
\boxed{P_{m'}XP_m=0
\quad(X\in\mathfrak p,\ |m'-m|\ne1).}
\tag{4}
$$

Indeed tensoring $(m,m)$ by $(1,1)$ gives only $(m\pm1,m\pm1)$, and the actual restriction (1) retains only equal pairs. The long-root subalgebra preserves each $m$ exactly. Consequently any word with at most $k$ complement factors, interspersed with arbitrary long-root operators and their degreewise functions, has

$$
\boxed{P_{m'}WP_m=0\quad\text{if }|m'-m|>k.}
\tag{5}
$$

These are actual representation-selection rules. They remain valid after taking the stated critical degrees whenever the whole word preserves that degree. They do not by themselves say that a coefficient in a large-$h$ expansion has such a word expression.

## Repeated path roots cannot couple at degree two

The spectrum of $2I_m+J_m$ is

$$
u_{m,k}=2+2\cos\frac{k\pi}{m+1},\qquad1\le k\le m.
$$

Reflection of the path has eigenvalue $(-1)^{k+1}$. Fix one reflection parity. If the same root occurs in two different paths, reduce $k/(m+1)=a/b$. The complete parity count from the cluster note gives:

* If $a$ is odd, the allowed multiplier of $(a,b)$ has fixed parity, so the path lengths differ by at least $2b\ge4$.
* If $a$ is even, $b$ is odd and at least three, so different path lengths differ by at least $b\ge3$.

Thus, in either fixed reflection sector,

$$
\boxed{u_{m,k}=u_{m',k'},\ m\ne m'
\quad\Longrightarrow\quad |m-m'|\ge3.}
\tag{6}
$$

Each path eigenvalue is simple. Let $P_u$ be the complete projection onto a repeated eigenvalue $u$ of the direct sum of paths, in one fixed reflection parity. If an operator $A_1$ has body-chain degree at most two, equation (6) kills every inter-path block of $P_uA_1P_u$. If additionally each diagonal path block is a commutator

$$
(A_1)_{mm}=[J_m,R_m],
\tag{7}
$$

then its diagonal expectation on that path eigenline is zero. Hence

$$
\boxed{P_uA_1P_u=0\quad\text{for every classical cluster }u.}
\tag{8}
$$

The same conclusion holds if the diagonal expectations are proved zero by another actual identity. Equation (8) does not require the comparison roots to be simple across all paths; it retains their full repeated eigenspaces.

## Conditional Casimir localization from the first correction

Here is the exact perturbation implication that would use (8). Suppose an actual self-adjoint finite-dimensional spectral model has the form

$$
\mathcal A_H=H A_0+\sqrt H\,A_1+A_2(H),
\qquad A_0=\bigoplus_{m=1}^s(2I_m+J_m)
\tag{9}
$$

on one fixed reflection parity, with $\|A_1\|\le A$, $\|A_2(H)\|\le B$, and (8). Neither (9) nor its identification with the matched scalar kernel is asserted in this note. Set $g$ equal to the least separation between distinct eigenvalues of $A_0$; if there is only one, the complement argument below is unnecessary. The cluster theorem gives $g\ge8/(s+1)^3$ otherwise.

Put $\epsilon=H^{-1/2}$. For $\epsilon\le1$ and $\epsilon(A+B)<g/4$, Weyl's inequality places every eigenvalue of $A_0+\epsilon A_1+\epsilon^2A_2(H)$ within $g/4$ of exactly one cluster $u$. On its orthogonal complement, the resolvent at that eigenvalue has norm at most $2/g$. The Schur complement on $P_u$ has diagonal perturbation only $\epsilon^2P_uA_2P_u$ by (8), and off-diagonal norm at most $\epsilon(A+B)$. Therefore

$$
\boxed{|\lambda(\mathcal A_H)-Hu|
\le B+\frac{2(A+B)^2}{g}
\le B+\frac{(s+1)^3}{4}(A+B)^2.}
\tag{10}
$$

This is precisely an $H$-independent Casimir error, including at repeated clusters. The integer-spin gap criterion in [the cluster note](scalar-classical-cluster.md) would then apply with the right side of (10) as $C_s$.

## Remaining actual calculation

The new exact facts are the body interpretation (1)–(2) and the selection rule (4)–(8). To use them for the matched finite-$h$ scalar spectrum, one must construct a complete spectral model of the actual magnetic compression, establish its first-correction degree and zero diagonal expectation, and bound its higher remainder. A formal first-order symbol or the rank-two nature of the original multiplier does not supply those statements: highest-vector and source-metric corrections also enter.

In particular, a band-two statement in an uncorrected monomial basis is insufficient unless it is transported to the actual CI summands in (1). Likewise the exact magnetic carrier's low-total-spin cutoff cannot simply be replaced by the positive magnetic triangle. Those identifications remain the missing bridge, and no uniform scalar gap is claimed here.
