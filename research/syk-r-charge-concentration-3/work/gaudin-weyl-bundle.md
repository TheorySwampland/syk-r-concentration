# A compact geometric model of the actual coinvariant map

Date: 2026-10-28. Status: the bundle realization and orientation obstruction below are proved; independent review is pending. The construction preserves both primitive projections and the actual Boolean Hodge star. It does not prove nondegeneracy of the coinvariant map or resolve RC.

The unit [entry](../ENTRY.md) was reread in full. This note concerns the exact operator in [the covariant-shift note, equation (11)](gaudin-covariant-shift.md#the-actual-constant-block-map). The preceding matching-hook notes remain frozen. No finite parameter enumeration or numerical rank calculation is used.

## The exact operator to realize

Fix $p\ge2$ and $N=3p-1$. Write

$$
\mathcal C=\mathbb C[a_1,\ldots,a_N]/(e_1,\ldots,e_N),
\qquad
T_N=\mathbb C[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2).
\tag{1}
$$

Both $a_i$ and $z_i$ have algebraic degree one in their respective factors. The symmetric group permutes their indices diagonally. Let $L$ be multiplication by $\sum_i z_i$, let $f(z_I)=\sum_{i\in I}z_{I\setminus\{i\}}$, and let $\pi_p$ be the orthogonal projection of $(T_N)_p$ onto $P_p=\ker f$. In the squarefree monomial metric, $f=L^*$.

With $\star z_I=z_{I^c}$ and $u=\sum_i a_i z_i$, put

$$
h=\pi_p(u^p),\qquad
\overline A_h(\beta)=\pi_p\star(h\beta).
\tag{2}
$$

The desired map is

$$
\overline A_h:
(\mathcal C_t\otimes(T_N)_{p-1})^{S_N}
\longrightarrow
(\mathcal C_{t+p}\otimes P_p)^{S_N}.
\tag{3}
$$

The equality of the shifted graded dimensions is an inherited fact. It is not used below to infer the rank.

## A smooth compact manifold with this cohomology

Let $K=U(N)$, let $T\subset K$ be the diagonal maximal torus, and let

$$
\mathcal F=K/T,\qquad
W=N_K(T)/T\simeq S_N,
\qquad X=(\mathbb P^1)^N.
\tag{4}
$$

The flag manifold $\mathcal F$ has a free right $W$-action. Indeed, if $knT=kT$, then $n\in T$. This is the usual right-normalizer action on a compact flag manifold; see [Goldin–Holm–Knutson, Section 8](https://arxiv.org/pdf/math/0502429#page=24). Let $W$ act on $X$ by permuting factors, and form the associated bundle

$$
\boxed{
Y=\mathcal F\times_W X
\longrightarrow K/N_K(T).}
\tag{5}
$$

The diagonal action defining (5) is free because its action on $\mathcal F$ is free. Thus $Y$ is a smooth compact manifold, not merely an orbifold. The covering $\mathcal F\times X\to Y$ is finite, with deck group $W$.

Choose the Chern-root sign convention for the tautological flag lines so that $a_i=c_1(\mathscr L_i)$ and the right Weyl action permutes the $a_i$. Borel's presentation, including this Weyl action, gives

$$
H^*(\mathcal F;\mathbb C)\simeq\mathcal C,
\qquad \deg_{mathrm{top}}a_i=2.
\tag{6}
$$

The graded Weyl-equivariant coinvariant description is recalled in [Carrell–Kaveh, Section 1](https://arxiv.org/pdf/1505.06404#page=1). On $X$, use $z_i=c_1(\mathcal O_i(1))$, so $H^*(X;\mathbb C)\simeq T_N$ and $\deg_{mathrm{top}}z_i=2$.

Transfer for a finite covering over characteristic zero and the Künneth formula now give an isomorphism of rings

$$
\boxed{
H^*(Y;\mathbb C)
\simeq
\bigl(H^*(\mathcal F)\otimes H^*(X)\bigr)^W
\simeq(\mathcal C\otimes T_N)^{S_N}.}
\tag{7}
$$

It respects the separate flag and fiber gradings. No conjectural cohomology identification enters (7).

For comparison, the weight-$r$ piece has the familiar Grassmannian realization

$$
(\mathcal C\otimes(T_N)_r)^{S_N}
\simeq\mathcal C^{S_r\times S_{N-r}}
\simeq H^*(\operatorname{Gr}(r,N);\mathbb C).
\tag{8}
$$

One geometric way to see the last identification is to use the projection

$$
\mathcal F/(S_r\times S_{N-r})
\longrightarrow\operatorname{Gr}(r,N).
\tag{9}
$$

Its fiber is the product $U(r)/N(T_r)\times U(N-r)/N(T_{N-r})$. Each factor has rational cohomology concentrated in degree zero, since its finite flag cover has Weyl-invariant coinvariant algebra equal to $\mathbb C$. The fiber is connected, so (9) induces the stated cohomology isomorphism. The incidence operators between the spaces in (8) are described separately in [the Grassmannian operator note](gaudin-grassmannian-operator.md); their degree-zero realization requires the vertical Euler correction.

## The actual star and primitive projection descend

Give every $\mathbb P^1$ the same Fubini–Study metric normalized to have area one. The squarefree monomials $z_I$ have orthonormal harmonic representatives for the product metric on $X$. On these representatives,

$$
\star_Xz_I=z_{I^c},\qquad
L_X=\sum_i z_i\smile-,\qquad
\Lambda_X=L_X^*=f.
\tag{10}
$$

There is no complement sign in (10), because all factor forms have even real degree. Factor permutations are orientation-preserving isometries of $X$, so $\star_X$, $L_X$, $f$, and $\pi_p$ commute with the bundle monodromy.

Consequently they define global operators on the fiber-cohomology local system of (5), and hence on the bigraded cohomology (7). The class $u=\sum_i a_i z_i$ is Weyl invariant and descends to $Y$. So does $h=\pi_p(u^p)$.

**Theorem.** Under (7), the geometric operator

$$
\boxed{
\Pi_p\circ\star_{mathrm{vert}}\circ
\bigl(\pi_p(u^p)\smile-\bigr)}
\tag{11}
$$

on the fiber-degree-$2(p-1)$ summand is precisely (3).

This follows directly from (10): cup product is the actual squarefree Boolean multiplication, the first projection is the literal projection used to define $h$, the vertical star complements the subset, and the last projection is the literal $\pi_p$ in (2). All of these equalities hold on the finite cover and commute with its deck action, so descend to $Y$.

The operator has flag degree shift $2p$ and fiber degree shift $2$. Its total cohomological degree shift is therefore $2p+2$. The statement does not turn (11) into ordinary cup product by an ample class: vertical Hodge star and both projections remain part of it.

## Orientation and the correct dual space

Put $D=\binom N2$. The top flag cohomology is spanned by the class of the Vandermonde

$$
\Delta(a)=\prod_{i<j}(a_i-a_j),
\tag{12}
$$

which transforms by the sign character. The top class $z_1\cdots z_N$ of $X$ is Weyl invariant. Thus the deck action on the orientation of $\mathcal F\times X$ is exactly $\operatorname{sgn}$.

For $N\ge2$, the manifold $Y$ is therefore nonorientable. In particular,

$$
H^{2(D+N)}(Y;\mathbb C)=0,
\qquad H^0(Y;\mathbb C)=\mathbb C.
\tag{13}
$$

This supplies a geometric reason for the failure of an ordinary invariant cup-product pairing. If $\alpha$ and $\beta$ are Weyl-invariant classes of complementary total degree on the cover, an odd permutation both fixes their product and reverses orientation. Hence

$$
\int_{\mathcal F\times X}\alpha\beta=0.
\tag{14}
$$

The correct Poincaré duality uses the orientation local system $\mathfrak o_Y$. On the finite cover,

$$
\boxed{
H^*(Y;\mathfrak o_Y\otimes\mathbb C)
\simeq
(\mathcal C\otimes T_N\otimes\operatorname{sgn})^{S_N}.}
\tag{15}
$$

Integration gives a perfect pairing between ordinary cohomology and this sign-twisted cohomology in complementary degrees. This can also be proved directly: the usual nondegenerate pairing on the cover transforms by sign, so it restricts to a perfect pairing between invariant and anti-invariant summands.

At the level of the target block in (3), the corresponding dual factor is

$$
\bigl(\mathcal C_{D-t-p}\otimes
\star_XP_p\otimes\operatorname{sgn}\bigr)^{S_N},
\tag{16}
$$

where $\star_XP_p\subset(T_N)_{N-p}$. The fiber pairing between $P_p$ and $\star_XP_p$ is positive definite on real harmonic representatives, but the flag pairing in (16) necessarily changes Weyl character. Replacing it silently by a second invariant block loses the actual duality.

## Scope of the geometric obstruction

The compact manifold (5) realizes the requested operator exactly. Its nonorientability prevents this model itself from being a compact Kähler manifold, and (14) prevents applying an ordinary Poincaré or Hodge–Riemann form on invariant cohomology as if it were nondegenerate. Riemannian Hodge theory still gives positive norms, with its star taking values in the orientation local system; no lower bound for the operator (11) follows from that alone. These are statements about this explicit model; they do not exclude some different polarized realization of the same graded map.

The [tensor Lefschetz note](gaudin-geometric-lefschetz.md) treats the literal primitive projection, the distinction between a scalar Gram complement and the full operator correction, and the obstruction to one fixed positive sign correction for all exact slice forms. Neither that obstruction nor (13) proves that (3) is singular. A parameter-dependent polarization, a correspondence carrying the orientation twist, or a coupled pairing of the actual coinvariant blocks could still establish nondegeneracy.

What remains is an identification of (11), with its two projections and vertical star, with a geometric operator whose injectivity follows from a verified theorem. No such identification is supplied here. The equality of source and target fake degrees, the geometric realization (7), and twisted Poincaré duality (15) do not settle that missing rank assertion.
