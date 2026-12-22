# Hodge locality and the primitive square map

Date: 2026-10-28. Status: the displayed statements have complete derivations; independent review remains pending. The critical projected-power multiplier and RC remain unresolved.

The mixed Hodge route gives a sharp boundary for a natural class of coercive tests. Fewer than $p$ distinguished sites always give a trace-free form. At $p$ sites there is an exact positive rank-one form, but it detects only the component along the multiplier itself. The same Hodge identity makes the real primitive square map proper and describes any hypothetical rank defect as a compact-fiber problem. Neither fact supplies the missing primitive transversality.

## Actual map

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
\qquad N=3p-1,\quad p\ge2,
$$

where $f_i$ deletes the site $i$. Let $P_p=\ker(f:(T_N)_p\to(T_N)_{p-1})$, with the positive coefficient inner product. Its dimension is

$$
d=\binom{3p-1}{p-1}=\dim(T_N)_{2p}.
$$

For real weights $a$, put $W=\sum_i a_i z_i$ and $h(a)=\pi_p(W^p)$, where $\pi_p$ is the orthogonal primitive projection. The target is the actual square map

$$
M_h:P_p\longrightarrow(T_N)_{2p},\qquad x\longmapsto hx.
\tag{1}
$$

All statements below retain (1). The inherited [balanced Frobenius theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-balanced-frobenius.md) already excludes positivity of nonzero first-power primitive forms. The new [commutator and locality theorem](hodge-commutator.md) treats the different forms obtained by lowering one of the two source factors.

## Exact Hodge norm component

Let $\star z_I=z_{I^c}$ and let $\operatorname{top}$ extract $z_1\cdots z_N$. The Boolean Lefschetz identity on primitives is

$$
\star x=\frac{(-1)^p}{(p-1)!}L^{p-1}x
\qquad(x\in P_p).
\tag{2}
$$

Thus for real primitive $h,x$,

$$
\boxed{\operatorname{top}(L^{p-1}hx)
=(-1)^p(p-1)!\langle h,x\rangle.}
\tag{3}
$$

In particular, any vector in $\ker M_h$ lies in $h^\perp$. If $h\ne0$, then $h^2\ne0$ over the reals, since its pairing with $L^{p-1}$ is a nonzero signed norm. These statements hold for every real primitive coefficient, not only projected powers.

## Sharp boundary for a positive test

For a linear map $J:P_p\to(T_N)_{p-1}$ define

$$
B_{h,J}(x,y)=\frac12\operatorname{top}\bigl(h(xJy+yJx)\bigr).
\tag{4}
$$

The locality theorem proves that (4) has trace zero whenever $J$ is a sum of operators, each invariant under permutations outside a set of fewer than $p$ sites. Hence a nonzero real form in that class is indefinite. In particular this covers

$$
J=L^{k-1}D_{w_1}\cdots D_{w_k},\qquad
D_w=\sum_iw_if_i,\qquad 1\le k<p.
\tag{5}
$$

The trace theorem is pointwise, so correlating the weights in (5) with $h(a)$ does not remove it. Changing the positive inner product also cannot change the inertia of a fixed real symmetric form. The obstruction concerns the form itself.

The threshold $p$ is sharp for the existence of a nonzero positive semidefinite test. Write $h=\sum_{|I|=p}h_Iz_I$, and set

$$
D_h=\sum_{|I|=p}h_I\prod_{i\in I}f_i,
\qquad
J_h=L^{p-1}D_h|_{P_p}.
$$

Then $D_hx=\langle h,x\rangle$, and (3) gives

$$
\boxed{B_{h,J_h}(x,y)
=(-1)^p(p-1)!\langle h,x\rangle\langle h,y\rangle.}
\tag{6}
$$

After the displayed sign normalization, this is positive semidefinite of rank one when $h\ne0$. Its radical is exactly $h^\perp$, which already contains the possible kernel of (1). Thus the first available positive test does not constrain that remaining kernel.

For the actual projected power, the same test is supplied by the single correlated weighted operator

$$
\boxed{J_h=L^{p-1}D_a^p|_{P_p}.}
\tag{7}
$$

Indeed $D_a^px=\langle W^p,x\rangle=\langle h(a),x\rangle$, because $x$ is primitive and $\pi_p$ is orthogonal. Equations (6)--(7) include all factorials through the expansion $D_a^p=p!\sum_{|I|=p}a_I f_I$.

This is not a claim that every combination involving a $p$-site term must be indefinite or rank one. It identifies the exact limit of the same-weight pure-power test. A different nonlocal combination could still be useful, but its positivity and its behavior on $h^\perp$ would need a proof.

## Proper real square map

Consider the quadratic map on the full real primitive space

$$
\mathcal S:P_p(\mathbb R)\longrightarrow(T_N)_{2p}(\mathbb R),
\qquad \mathcal S(h)=\frac12h^2.
\tag{8}
$$

Its differential at $h$ is exactly $M_h$. Define the real target functional

$$
\ell(y)=\frac{(-1)^p}{(p-1)!}\operatorname{top}(L^{p-1}y).
$$

Then (3) gives

$$
\boxed{\ell(\mathcal S(h))=\frac12\|h\|^2.}
\tag{9}
$$

Consequently $\mathcal S$ is proper as a real map: the inverse image of a compact set is closed, and (9) bounds its norm. Every real fiber is compact, and a fiber through $h_0$ lies on the sphere $\|h\|=\|h_0\|$. Its tangent kernel at a smooth point is $\ker M_h\subset h^\perp$.

If the complex generic rank of $\mathcal S$ were $r<d$, real maximal-rank points would still exist, because a nonzero real polynomial minor is nonzero somewhere over $\mathbb R$. The real constant-rank theorem would then give local fiber dimension $d-r>0$ at each such point. Thus failure of dominance would produce compact real algebraic fibers with positive local dimension, while preserving the definite norm component (9). Properness alone does not exclude such fibers; no injectivity follows from it.

The actual projected-power problem is stronger than dominance of (8): it asks that the special locus $h=h(a)$ meet the nonsingular-Jacobian locus. Even a proof that $\mathcal S$ is dominant would still need this additional intersection statement.

## Remaining mechanism

The [exact primitive commutator](hodge-commutator.md) retains the occupation correction that prevents weighted deletion from acting as a derivation. If $hx=0$, then

$$
hD_wx=-[D_w,M_h]x.
\tag{10}
$$

A proof that these commutators vanish on a hypothetical generic primitive kernel would suffice for injectivity: the inherited ambient multiplication theorem makes $h:(T_N)_{p-1}\to(T_N)_{2p-1}$ injective generically, so all $D_wx$ would vanish and therefore $x=0$. The norm identity and the trace theorem do not prove this preservation property.

The actual projected-power vector also has an exact permutation-connection identity; this is developed in the separate [Gaudin route](gaudin-mechanism.md). Its product defect is the additional term that must be controlled before a connection can preserve the multiplier kernel. The Hodge route supplies no cancellation of that term.

The completed contribution is the locality obstruction, its sharp rank-one positive boundary, and the proper real square-map reformulation. Full primitive transversality, the actual determinant scalar, and universal RC remain open. No finite parameter enumeration or numerical rank certificate was used.
