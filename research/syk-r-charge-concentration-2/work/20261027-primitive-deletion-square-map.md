# Primitive deletion and a square-map criterion

Date: 2026-10-27. Author: Lacia research team.

Status: deleting one variable from the primitive coefficient gives an exact direct sum decomposition of the critical paired map. The smaller block is generically injective. The remaining block is square and is the differential of a quadratic map on Boolean harmonics. Dominance of that quadratic map is not proved, so this note does not assert critical paired injection.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used. The proof applies the invariant tensor estimate from the [primitive harmonic kernel bound](20261027-primitive-paired-harmonic-kernel-cap.md) after an exact branching calculation.

## Deleted coefficient

Put $p=s+1\ge2$, $n=3p$, $m=n-1$, and

$$
U=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
T=U[z]/(z^2),\qquad
\ell=\sum_{i=1}^m z_i,\quad L=\ell+z.
$$

Write $P_j(U)$ and $P_j(T)$ for the respective Boolean harmonic spaces. A coefficient $h\in P_p(U)$ is also in the full primitive coefficient space $P_p(T)$. The actual critical paired tensor is

$$
(u,t)\longmapsto\operatorname{top}_T(hut),
\qquad
u\in T_{p-1}/\mathbb CL^{p-1},\quad
t\in P_{p+1}(T).
\tag{1}
$$

The target primitive branching is

$$
P_{p+1}(T)
=P_{p+1}(U)\oplus
\bigl(\ell-(p-1)z\bigr)P_p(U).
\tag{2}
$$

Indeed, lowering sends $\ell k$ to $(m-2p)k=(p-1)k$ for $k\in P_p(U)$, so the second summand is harmonic. The two summands are independent, and their dimensions sum to $\dim P_{p+1}(T)$. When $p=2$, the first summand is zero.

Write a source as $u=x+zy$ with $x\in U_{p-1}$ and $y\in U_{p-2}$. Introduce the independent source coordinate

$$
v=\ell y-(p-1)x.
$$

The removed scalar source $L^{p-1}$ has coordinates $(y,v)=((p-1)\ell^{p-2},0)$. Hence this change of variables gives an isomorphism

$$
T_{p-1}/\mathbb CL^{p-1}
\simeq
\bigl(U_{p-2}/\mathbb C\ell^{p-2}\bigr)
\oplus U_{p-1}.
\tag{3}
$$

For $t\in P_{p+1}(U)$ and $k\in P_p(U)$, the two pairings in (1) are exactly

$$
\begin{aligned}
\operatorname{top}_T\bigl(h(x+zy)t\bigr)
&=\operatorname{top}_U(hyt),\\
\operatorname{top}_T\bigl(h(x+zy)(\ell-(p-1)z)k\bigr)
&=\operatorname{top}_U(hvk).
\end{aligned}
\tag{4}
$$

Thus the original paired map is the direct sum of the actual maps

$$
\begin{aligned}
F_{1,h}:U_{p-2}/\mathbb C\ell^{p-2}&\longrightarrow P_{p+1}(U)^*,
&y&\longmapsto\bigl[t\mapsto\operatorname{top}_U(hyt)\bigr],\\
F_{2,h}:U_{p-1}&\longrightarrow P_p(U)^*,
&v&\longmapsto\bigl[k\mapsto\operatorname{top}_U(hvk)\bigr].
\end{aligned}
\tag{5}
$$

In particular there is no image-intersection issue between these two blocks. The first pairing is well defined on its quotient because $\ell^{p-2}P_{p+1}(U)=0$.

## Smaller block

For generic $h\in P_p(U)$, the first map in (5) is injective for every $p\ge2$.

For $p=2$ its source is zero. Suppose $p\ge3$, and put

$$
V=\binom{3p-1}{p-1},\qquad
a=\dim P_p(U)=V,\quad
c=\dim P_{p+1}(U)=\frac{2(p-2)}{p+1}V,
\quad
b=\dim\bigl(U_{p-2}/\mathbb C\ell^{p-2}\bigr)
=\frac{p-1}{2p+1}V-1.
\tag{6}
$$

The coefficient and target slots are irreducible symmetric-group representations. The source decomposes without multiplicity as

$$
\bigoplus_{j=1}^{p-2}\ell^{p-2-j}P_j(U).
$$

Every source summand couples nontrivially to the coefficient and target. The primitive degrees are $p,j,p+1$, so the triangle condition is $j\ge1$; their sum $2p+j+1$ is at most $m=3p-1$. The disjoint two-variable and three-variable harmonic blocks from the [paired stabilization proof](20261027-diagonal-paired-stabilization.md#actual-tensor) give a nonzero product on those $2p+j+1$ variables. The remaining $p-2-j$ variables are supplied by the source power of $\ell$.

Rescaling each nonzero source Gram block therefore gives slot Gram operators $I$, $(b/a)I$, and $(b/c)I$. The invariant rank-stratum estimate applies, and its coefficient is strictly below one:

$$
\begin{aligned}
\frac ba+\frac bc
&<\frac{3(p-1)^2}{2(2p+1)(p-2)}<1,\\
2(2p+1)(p-2)-3(p-1)^2&=p^2-7>0.
\end{aligned}
\tag{7}
$$

For completeness, a smooth conic source rank stratum of coefficient-to-target rank $r$ has dimension at most $(b/a+b/c)r$. Its projective incidence with coefficients killing that source consequently has dimension strictly below $a$. Finite rank stratification and projectivity of the source make the bad-coefficient set proper closed. This proves the generic injection assertion.

## Remaining square block

Both slots of $F_{2,h}$ have dimension $V$. Under the top pairing $U_{p-1}^*\simeq U_{2p}$, its transpose is literal multiplication:

$$
M_h:P_p(U)\longrightarrow U_{2p},\qquad k\longmapsto hk,
\qquad
\dim P_p(U)=\dim U_{2p}=V.
\tag{8}
$$

Define the quadratic map

$$
q:P_p(U)\longrightarrow U_{2p},\qquad h\longmapsto h^2.
\tag{9}
$$

Its derivative is $(dq)_h=2M_h$. Over characteristic zero, equal source and target dimensions give the equivalences

$$
\boxed{
q\text{ is dominant}
\quad\Longleftrightarrow\quad
\exists h:\ M_h\text{ is invertible}
\quad\Longleftrightarrow\quad
\text{generic }h\in P_p(U)\text{ makes the paired map (1) injective}.
}
\tag{10}
$$

The last implication uses (5) and the nonempty injection open for $F_{1,h}$, which intersects the determinant open for $M_h$ whenever the latter is nonempty. Conversely, injection of (1) implies invertibility of its square block.

On the generic open where $F_{1,h}$ is injective, one has the exact kernel-dimension identity

$$
\dim\ker C_h=\dim\ker M_h.
\tag{11}
$$

Every class in the left kernel has a representative independent of $z$: its $y$ coordinate is scalar modulo (3), so subtracting the corresponding multiple of $L^{p-1}$ removes that coordinate.

## Conditional consequence

A proof of dominance in (9) would provide a witness for paired injection in the full primitive coefficient space $P_p(T)$. The resulting nonempty rank open in that full space could then be intersected with the established [primitive nonzero-singleton injection open](20261027-primitive-paired-constant-witness.md#harmonic-extension), yielding full reduced exterior $C_h$ injection. No singleton condition needs to hold inside the smaller deleted-variable family itself.

Dominance in (9) remains the unresolved step. Nonzero squares, spanning of their linear hull, or injection on individual harmonic source pieces do not establish it. The direct sum formula and the proof for $F_{1,h}$ remove the prior cancellation between source pieces only for this restricted coefficient family; they do not close the remaining square block.
