# Sixth-chaos Hessian decomposition

Status: the full degree-twelve part of the sixth Gaussian chaos of the sixth current has physical operator norm $O_{L^2}(L^{-5/2})$. An exact Hessian decomposition, finite Gaussian decoupling, and sparse quartet frames control every term. The scalar and degree-four parts of the full sixth chaos are also negligible at scale $L^{-2}$. The degree-eight sixth chaos and lower Gaussian chaoses require separate estimates; this note does not claim concentration of the entire sixth current. The new derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. The fixed-degree projections and sparse derivative-frame estimate from [fourth-chaos-operator.md](fourth-chaos-operator.md) are retained inputs.

## Setup

Let $G$ be variance-one quartic Gaussian SYK on $L$ Majoranas, with $M=\binom L4$. Put

$$
d_i=\partial_iG,\qquad x_i=[G,d_i],\qquad
y_i=[G,x_i],\qquad Q_3=-\sum_i y_i^2.
$$

Define the operator block matrices

$$
H_{ij}=\partial_jd_i,\qquad
C=[G,H],\qquad E=[G,C].
$$

Their auxiliary indices are antisymmetric. Their physical Clifford degrees are respectively $2$, $4$, and $2,6$. Write $P_s$ for Clifford degree and $\Pi_j$ for Gaussian chaos projection. In top-degree formulas, products of even Clifford components agree with their commutative exterior products; auxiliary matrix multiplication remains noncommutative.

The established bounds give

$$
\|H\|=O_{L^p}(L^{-1/2}),\qquad
\|C\|=O_{L^p}(L^{-1})
\tag{1}
$$

for each fixed $p$. The third Jacobian estimate gives
$\|(\partial_jy_i)_{ij}\|=O_{L^p}(L^{-3/2})$.

## Exact top derivative

Let $S_{ij}=\{d_i,d_j\}$ and $A_{ij}=\{d_i,x_j\}$. The exact derivative is

$$
\partial_jy_i=2A_{ji}+A_{ij}+E_{ij}.
\tag{2}
$$

The polarized one-contraction rule for the degree-three and degree-five odd components gives

$$
P_6A=2P_6H(S-C).
$$

Since $P_4S=-2P_4H^2$, this becomes

$$
P_6A=P_6(-4H^3-2HC).
$$

At the top exterior degree, transposition reverses matrix order and the factors commute as even exterior forms. Using $H^{\mathsf T}=-H$ and $C^{\mathsf T}=-C$ therefore yields

$$
P_6A^{\mathsf T}=P_6(4H^3-2CH).
$$

Consequently

$$
\boxed{\quad
P_6(\partial_jy_i)_{ij}
=P_6(E+4H^3-4CH-2HC).
\quad}
\tag{3}
$$

In particular, (1) and the third Jacobian bound imply the useful top-component estimate

$$
\|P_6E\|=O_{L^p}(L^{-3/2}).
\tag{4}
$$

The statement is for $P_6E$; no unproved bound on a different Clifford component is inferred.

## Exact degree-twelve square

Only the degree-seven component of $y_i$ contributes to $P_{12}(y_i^2)$. For an odd degree-seven Clifford polynomial $Y$, its one-contraction square obeys

$$
P_{12}(Y^2)=P_{12}\sum_j(\partial_jY)^2.
$$

This follows by polarization on pairs of monomials sharing one label; the corresponding sign is positive. Hence

$$
P_{12}Q_3=-P_{12}\sum_{i,j}(\partial_jy_i)^2.
$$

Decompose the matrix on the right of (3) into its top-degree antisymmetric and symmetric parts,

$$
F=P_6(E+4H^3+[H,C]),\qquad
Z=-3P_6\{H,C\}.
$$

The sum over auxiliary indices cancels the two mixed products because $F^{\mathsf T}=-F$ and $Z^{\mathsf T}=Z$ at this degree. Thus

$$
\boxed{\quad
P_{12}Q_3
=P_{12}\operatorname{Tr}_{\rm aux}
\left[(E+4H^3+[H,C])^2-9\{H,C\}^2\right].
\quad}
\tag{5}
$$

Equivalently, using cyclicity only for the top even exterior coefficients,

$$
\begin{aligned}
P_{12}Q_3=P_{12}\operatorname{Tr}_{\rm aux}\bigl[
&E^2+8EH^3+2E[H,C]+16H^6\\
&-16HCHC-20H^2C^2\bigr].
\end{aligned}
\tag{6}
$$

These identities hold before Gaussian chaos projection. Applying $\Pi_6$ preserves them. Ordinary partial traces of the full operator-valued products have not been cycled; the justification for the cyclic operations is restricted to the displayed top Clifford degree.

## Pure-cycle concentration

For every fixed positive integer $k$,

$$
\boxed{\quad
\mathbb E\left\|\Pi_{2k}P_{4k}
\operatorname{Tr}_{\rm aux}H^{2k}\right\|^2
\le C_k L^{1-2k}.
\quad}
\tag{7}
$$

In particular,

$$
\left\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}H^6\right\|_{L^2(\mathrm{op})}
=O(L^{-5/2}).
\tag{8}
$$

Here is the derivative proof. Let $E_I=\partial_{g_I}H$, supported on the twelve ordered pairs inside the quartet $I$, with nonzero blocks equal to signed quadratic Clifford monomials divided by $\sqrt M$. For

$$
U_I=k\operatorname{Tr}_{\rm aux}
(E_IH^{2k-1}+H^{2k-1}E_I),
$$

the sparse frame estimate from [fourth-chaos-operator.md](fourth-chaos-operator.md) gives

$$
\mathbb E\left\|\sum_IU_I^2\right\|
\le C_k\frac{L^3}{M}\,
\mathbb E\|H\|^{4k-2}
=O(L^{-2k}).
\tag{9}
$$

The $U_I$ are Hermitian. At Clifford degree $4k$, all $2k$ quadratic factors multiply by their top even exterior product. The cyclic derivative is therefore exact at that degree:

$$
\partial_{g_I}
\left[\Pi_{2k}P_{4k}\operatorname{Tr}_{\rm aux}H^{2k}\right]
=\Pi_{2k-1}P_{4k}U_I.
$$

Bounded fixed-degree Clifford projection and bounded Gaussian-chaos projection preserve the derivative column bound in (9), up to $k$-dependent constants. Applying the Gaussian matrix derivative inequality costs $\log(2d)=O(L)$ and proves (7). Projecting to the top Clifford degree before taking the derivative removes the need to estimate any lower-degree noncyclic correction.

Thus the $16H^6$ term in (6) has the desired smaller order for the sixth current. It is a full physical operator-norm estimate, so every disorder-dependent compression inherits it.

## Mixed trace and full top-degree closure

The two $H,C$ traces in (6) obey the same scale:

$$
\left\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(H^2C^2)\right\|_{L^2(\mathrm{op})}
+\left\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(HCHC)\right\|_{L^2(\mathrm{op})}
=O(L^{-5/2}).
\tag{9a}
$$

A direct decoupling proof is especially short. For a separately linear six-slot expression $\mathcal A$ with diagonal $A(g)=\mathcal A(g,\ldots,g)$, let $g_1,\ldots,g_6$ be independent standard Gaussian vectors and $z=(g_1+\cdots+g_6)/\sqrt6$. Conditional Gaussian Wick contraction gives

$$
\Pi_6A(z)=6^3\,\mathbb E[\mathcal A(g_1,\ldots,g_6)\mid z].
$$

Thus the diagonal highest chaos is bounded in operator $L^2$ by a constant times the decoupled expression. Use the symmetric bilinear polarization of $C$, whose block moments remain $O(L^{-1})$ by the ordinary polarization identity and the homogeneous bound (1).

Condition on all slots except one appearing in $H$. In the first trace the remaining weight is a product of one $H$ and two polarized $C$ blocks; in the second it is $CHC$. Both weights have block norm $O_{L^p}(L^{-5/2})$. The Gaussian coefficient is the sparse auxiliary trace of $E_I$ times that weight. The sparse Hessian frame gives both row and column variances at most

$$
C\frac{L^3}{M}\|{\rm weight}\|^2,
$$

whose expectation is $O(L^{-6})$. A conditional Gaussian matrix-series bound costs $\log(2d)=O(L)$, proving (9a). Non-Hermitian weights can be handled by Hermitian dilation; no operator-valued partial trace is cycled. The top Clifford projection is bounded and is applied after the series estimate.

The [mixed-current estimate](sixth-mixed-current-bound.md) proves the three remaining bounds

$$
\left\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(EB)\right\|_{L^2(\mathrm{op})}
=O(L^{-5/2}),
\qquad B=P_6E,\ P_6H^3,\ P_6[H,C].
\tag{9b}
$$

Its key identity is $P_6E=-2P_6\sum_kx_kT_{ij,k}+4P_6\sum_{kl}F_{ij,kl}d_kd_l$, where $T$ and $F$ are the third and fourth exterior derivatives of $G$. After decoupling six Gaussian slots, conditioning on the field in $T$ or $F$ gives a sparse coefficient series with variance $O(L^{-6})$. The proof uses the independently established block bound (4), including when $B=P_6E$, so there is no circular concentration assumption.

Combining (6), (8), (9a), and (9b) closes the entire top Clifford degree:

$$
\boxed{\quad
\mathbb E\|\Pi_6P_{12}Q_3\|^2=O(L^{-5}),
\qquad
\|L^2\Pi_6P_{12}Q_3\|_{L^2(\mathrm{op})}=O(L^{-1/2}).
\quad}
\tag{9c}
$$

The separate [weighted derivative Gram theorem](sixth-weighted-gram.md) supplies a stronger reusable intermediate estimate and an alternative proof of (9a). It is not needed by the shorter decoupling argument above.

## Lower Clifford degree in the sixth chaos

The sixth chaos $\Pi_6Q_3$ has Clifford degrees $0,4,8,12$. For six fixed quartic supports, its coefficient is $O(M^{-3})$: the root-index sum has at most twenty-four possible labels, and the nested commutator expansions have only a fixed number of terms. If the output degree is $s$, the union of the six supports has at most $(24+s)/2$ labels. Every label outside the symmetric difference occurs at least twice.

Wick orthogonality, with a bounded factorial for repeated quartets, therefore gives

$$
\mathbb E\|P_s\Pi_6Q_3\|_{2,\tau}^2
=O(L^{-12+s/2}),\qquad s=0,4,8,12.
\tag{10}
$$

In particular, the scalar and degree-four parts satisfy

$$
\boxed{\quad
\mathbb E\|P_0\Pi_6Q_3\|^2=O(L^{-12}),\qquad
\mathbb E\|P_4\Pi_6Q_3\|^2=O(L^{-8}).
\quad}
\tag{11}
$$

The degree-four bound uses the established deterministic estimate
$\|X_4\|\le CL\|X_4\|_{2,\tau}$.
For degree eight, the corresponding coefficient estimate gives only
$\mathbb E\|P_8\Pi_6Q_3\|^2=O(L^{-4})$,
which is not a vanishing error after multiplication by $L^2$. That term is not declared closed.

## Fresh algebra diagnostic

The new sparse integer-Clifford script [sixth_hessian_identity.py](../temp/sixth_hessian_identity.py) checks (3), the one-contraction square identity, and (5) on six-cycle, doubled-edge/four-pendant, and triangle/three-pendant incidence families, with six quartic supports and eighteen labels. All differences are exactly zero; the degree-twelve output is nonzero in each family. The retained [data](sixth-hessian-probe.json) list supports and results. The script imports basic Clifford multiplication from the earlier helper but does not rerun its previous diagnostic.

Reproduce with:

```sh
uv run --no-project python research/syk-strong-subsystem-eth/temp/sixth_hessian_identity.py
```

The exact derivations above establish the formulas; this diagnostic checks their signs on the new graph families.

## Completion of the sixth chaos

The full degree-twelve and low-grade bounds above combine with the [degree-eight contraction proof](sixth-middle-graph-bound.md) and its [mixed-column estimate](sixth-current-middle-grade.md) to give $\|\Pi_6Q_3\|_{L^2(\mathrm{op})}=O(L^{-5/2})$ on the full spin space. The [completed concentration theorem](sixth-current-concentration.md) combines this with the lower Gaussian chaoses. The scalar mean alone is not used to suppress any realization-dependent component.
