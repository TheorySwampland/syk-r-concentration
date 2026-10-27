# Collision normal map of the projected power

Date: 2026-10-27. Author: Lacia research team.

Status: the first collision residue is an explicit quotient map, conditional on two specified collision-block rank statements. Its Schur correction starts at cubic order in the collision parameter. Neither rank statement nor invertibility of the quotient map is established here. The calculation therefore does not determine the scalar $c_p$ in the [Vandermonde determinant formula](20261027-projected-power-vandermonde.md).

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank computation is used.

## Collision expansion

Let $p\ge2$, $m=3p-1$, and write

$$
T=U\otimes\mathbb C[z_1,z_2]/(z_1^2,z_2^2),\qquad
U=\mathbb C[z_3,\ldots,z_m]/(z_i^2).
$$

Thus $U$ has $3p-3$ variables. On $U$ let $f$ be Boolean lowering and let $L$ be multiplication by the sum of its variables. Put

$$
w=z_1+z_2,\quad d=z_1-z_2,\quad v=z_1z_2,\quad
B=\sum_{i=3}^m b_i z_i.
$$

Translation invariance allows the collision to be centered at zero. For

$$
h(\varepsilon)=\pi_p^T(B+\varepsilon d)^p,\qquad
M(\varepsilon):P_p(T)\longrightarrow T_{2p},\quad k\longmapsto h(\varepsilon)k,
$$

the exact first-order expansion is

$$
h(\varepsilon)=h_0+\varepsilon p d g+O(\varepsilon^2),\qquad
g=\pi_{p-1}^U(B^{p-1}).
\tag{1}
$$

Indeed, $d$ is a middle primitive on its two-variable block, so primitive projection of $dB^{p-1}$ factors as $d\pi_{p-1}^U(B^{p-1})$. The whole expansion has degree at most two in $\varepsilon$.

The invariant primitive subspace for the transposition $(1\ 2)$ has the exact parametrization

$$
E(X)=X-\frac w2 fX+\frac v2 f^2X,
\qquad X\in\ker(f^3:U_p\to U_{p-3}).
\tag{2}
$$

This follows by applying full lowering to $X+wY+vZ$: it forces $Y=-fX/2$, $Z=f^2X/2$, and $f^3X=0$. In particular $h_0=E(H)$ for a unique $H\in\ker f^3$.

Write the Lefschetz decomposition in $U$ as

$$
B^p=\beta_0+L\beta_1+L^2\beta_2+L^3\beta_3+\cdots,
\qquad \beta_r\in P_{p-r}(U).
$$

Then the actual coefficient is

$$
\boxed{
H=\beta_0+\frac{2}{p+1}L\beta_1
+\frac{2}{(p+1)(p+2)}L^2\beta_2.
}
\tag{3}
$$

To see this, the coefficient inner product gives
$E^*E=I+Lf/2+L^2f^2/4$. Its eigenvalues on the three summands of $\ker f^3$ are respectively $1$, $(p+1)/2$, and $(p+1)(p+2)/2$. Orthogonal projection of $B^p$ onto the image of $E$ gives (3). A primitive summand outside its allowed degree range is interpreted as zero. The three levels in (3) cannot be replaced by $g$ alone.

## Collision block

Write $V^\pm$ and $W^\pm$ for the transposition eigenspaces in $P_p(T)$ and $T_{2p}$. They are

$$
V^+=E(\ker f^3|_{U_p}),\quad V^-=dP_{p-1}(U),\qquad
W^+=U_{2p}\oplus wU_{2p-1}\oplus vU_{2p-2},\quad
W^-=dU_{2p-1}.
$$

At $\varepsilon=0$, multiplication is block diagonal. Its odd block is exactly

$$
D_0:P_{p-1}(U)\longrightarrow U_{2p-1},\qquad k\longmapsto Hk.
\tag{4}
$$

Its even block $A_0:V^+\to W^+$ is literal multiplication by $E(H)$; explicitly,

$$
E(H)E(X)
=HX-\frac w2(HfX+(fH)X)
+\frac v2(Hf^2X+(fH)(fX)+(f^2H)X).
\tag{5}
$$

The dimension excess is

$$
\dim V^- -\dim W^-
=\dim W^+-\dim V^+
=\kappa_p=\frac1{2p-1}\binom{3p-3}{p-1}.
\tag{6}
$$

For the following normal-map statement, both hypotheses are required:

* $A_0$ is injective.
* $D_0$ is surjective.

Under these hypotheses, set

$$
K=\ker D_0,\qquad C=W^+/A_0(V^+).
$$

Both spaces have dimension $\kappa_p$, and the first normal map is

$$
\boxed{
N:K\longrightarrow C,\qquad
k\longmapsto[-2p\,v gk].
}
\tag{7}
$$

This uses $d^2=-2v$ and the actual first variation in (1). The quotient in (7) is essential.

## Schur order and determinant criterion

Choose a complement to $K$ on which $D_0$ is an isomorphism, and a complement to $A_0(V^+)$ in $W^+$. Eliminate the invertible block between $V^+$ plus that odd complement and $A_0(V^+)$ plus $W^-$. The remaining square Schur block is

$$
\boxed{\mathcal S(\varepsilon)=\varepsilon N+O(\varepsilon^3).}
\tag{8}
$$

Here the diagonal transposition blocks are even in $\varepsilon$, and the off-diagonal blocks are odd. The map from $K$ to the retained odd target starts at order two; the map from the even source to the retained quotient $C$ also starts at order two. In the Schur product, every correction to the direct $K\to C$ term therefore has order at least three. This proves (8) without dropping a first-order correction.

Suppose the $b_i$ are nonzero and pairwise distinct. The known determinant identity gives

$$
\det M(\varepsilon)
=c_p\left(2\varepsilon\prod_{i=3}^m(b_i^2-\varepsilon^2)
\prod_{3\le i<j\le m}(b_i-b_j)\right)^{\kappa_p}.
\tag{9}
$$

Consequently $c_p\ne0$ is equivalent to the conjunction of the two collision-block rank hypotheses and invertibility of (7), at such a collision configuration. In one direction, the hypotheses and (8) give a nonzero leading determinant. Conversely, a nonzero $c_p$ gives vanishing order exactly $\kappa_p$. The corank of $M(0)$ is

$$
\kappa_p+\dim\ker A_0+\dim\operatorname{coker}D_0,
$$

so both rank hypotheses are necessary; (8) then forces $N$ to be invertible. Thus $\kappa_p$ is only the forced lower order until these ranks are proved.

## Unresolved lift

A direct lift does not yet identify (7) with a smaller Lefschetz map. For any linear form $C_1$ in $U$, put $H_{C_1}=[f,C_1]$ and $D_{C_1}=\sum_i [z_i]C_1\,\partial_{z_i}$. If $k\in K$, then $X=C_1k$ lies in $\ker f^3$, because

$$
f(C_1k)=H_{C_1}k,\qquad
f^2(C_1k)=-2D_{C_1}k,\qquad f^3(C_1k)=0.
$$

The constant term of $E(H)E(C_1k)$ vanishes, but its $w$ coefficient is

$$
-\frac12\bigl(C_1fH-H_{C_1}H\bigr)k.
\tag{10}
$$

The equation $Hk=0$ does not remove this term by the displayed identities. No cancellation or controlled removal of (10) has been established, including for the reciprocal-weight choice suggested by the collision Dunkl equation. The raw product $gk$ therefore has not been identified with an invertible quotient residue. No recurrence for $c_p$ follows from this calculation alone.
