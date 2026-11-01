# The all-label primitive commutator rank and its exact kernel

Date: 2026-11-01. Status: the universal positive-label rank, kernel, and multiplicity obstruction below have complete derivations, pending independent review. On every full $M_{s,2c}$ with $c\ge1$, the normalized body commutator has rank $2(s+1)$ and is supported on Lefschetz spin one. The exceptional two-by-two axial Schur block has rank $s+1$. These statements expose a substantial kernel of the leading Schur term; they do not establish leading-Schur injection or generic RC.

The unit [entry](../ENTRY.md) was reread in full. The proof uses the accepted complete body character and actual Koszul resolution, together with the exact multiplication defect in [axial-star-schur.md](axial-star-schur.md). No finite physical-parameter computation, matrix campaign, or independent review is used.

## Full module and middle primitive space

Fix $s\ge0$, $c\ge1$, and the complete module

$$
M=M_{s,2c},\qquad m=s+c.
$$

Its relative polynomial degrees run from zero to $2m$. The critical source, middle space, and target are

$$
\mathcal B=M_{m-1},\qquad \mathcal B_0=M_m,\qquad
\mathcal B_+=M_{m+1}.
$$

Let $e$ be multiplication by the actual nondegenerate body form $y$, with the Lefschetz Cartan normalized to have weights $-2,0,2$ on these three spaces. Hard Lefschetz gives

$$
e^2:\mathcal B\xrightarrow{\sim}\mathcal B_+,
\qquad
\mathcal B_0=e\mathcal B\oplus\mathcal P,
\qquad
\mathcal P=\ker(e:\mathcal B_0\to\mathcal B_+).
\tag{1}
$$

Write $\Pi$ for the projection to $\mathcal P$ in (1). It is the Lefschetz-spin-zero middle primitive projector. Let $\mathcal W=\mathcal B_{J=1}$ be the spin-one part of the critical source. The complement of $\mathcal W$ is $eM_{m-2}$, comprising all $J\ge2$ strings.

For the actual multipliers $x,z$, put

$$
A=(y^2)^{-1}xy,\qquad B=(y^2)^{-1}yz,
\qquad L_x=\Pi x,\qquad L_z=\Pi z.
\tag{2}
$$

The accepted primitive factorization is

$$
\boxed{y^2[A,B]=z\Pi x-x\Pi z.}
\tag{3}
$$

For completeness, $eA=(1-\Pi)x$ and $eB=(1-\Pi)z$ follow directly from (1). Commuting the literal multipliers then gives (3). No scalar commutativity is imposed on $A,B$ themselves.

## The exact positive-label Koszul gap

**Lemma 1.** The map

$$
\iota:\mathcal P\oplus\mathcal P\longrightarrow\mathcal B_+,
\qquad (u,v)\longmapsto xu+zv
\tag{4}
$$

is injective for every $s\ge0,c\ge1$.

**Proof.** Suppose $u,v\in\mathcal P$, so $yu=yv=0$, and suppose $xu+zv=0$. In the actual Koszul complex for $x,y,z$, let $\epsilon_x,\epsilon_y,\epsilon_z$ have ordinary polynomial degree one. The element

$$
\zeta=-u\,\epsilon_x\wedge\epsilon_y
+v\,\epsilon_y\wedge\epsilon_z
\tag{5}
$$

is a two-cycle: its differential has coefficients $yu$, $-(xu+zv)$, and $yv$.

Its internal degree is $m+2=s+c+2$. The accepted [complete body resolution](../../syk-r-charge-concentration-3/work/spin-body-tor.md), equations (7)–(9), places $\operatorname{Tor}_2^S(M,\mathbb C)$ only in relative internal degree

$$
s+2c+2.
$$

This degree is strictly larger than $s+c+2$ because $c\ge1$. Thus (5) is a boundary. There exists $w\in M_{m-1}$ such that

$$
\zeta=\partial(w\,\epsilon_x\wedge\epsilon_y\wedge\epsilon_z).
$$

Comparing its three coefficients gives

$$
u=-zw,\qquad v=xw,\qquad yw=0.
$$

Multiplication by $y$ is injective at Lefschetz weight $-2$, so $w=0$ and hence $u=v=0$. This proves (4). $\square$

This proof uses the full actual Cartan relation module and its complete Tor shift. It does not replace $M$ by a polynomial module. For the scalar label $c=0$, the two degrees coincide; the proof does not apply and no scalar-label rank conclusion is included here.

## Primitive dimension and flavor character

Let $H$ denote the flavor Cartan, with weights $2,0,-2$ on $x,y,z$. Write

$$
\chi_a(t)=t^a+t^{a-2}+\cdots+t^{-a},
\qquad
D_j(t)=t^{2j}+t^{2j-4}+\cdots+t^{-2j},
\quad D_{-1}=0.
$$

The complete graded character in [spin-body-decomposition.md](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md), equation (10), has only its generator and first-relation terms in the degrees at issue. Because $y$ has flavor weight zero, $\operatorname{ch}S_j-\operatorname{ch}S_{j-1}=D_j$. Subtracting the adjacent degree characters therefore gives

$$
\begin{aligned}
\operatorname{ch}_H\mathcal P
&=\chi_{2c}D_{s+c}-\chi_{2s+2c+2}D_{c-1}
=D_s,\\
\operatorname{ch}_H\mathcal W
&=\chi_{2c}D_{s+c-1}-\chi_{2s+2c+2}D_{c-2}
=\chi_2D_s.
\end{aligned}
\tag{6}
$$

The second identity uses $D_{-1}=0$ when $c=1$. Both identities follow immediately by substituting the geometric-series expressions for $\chi_a$ and $D_j$; they retain the entire first-relation subtraction. In particular,

$$
\boxed{\dim\mathcal P=s+1,\qquad
\dim\mathcal W=3(s+1).}
\tag{7}
$$

The dimensions and flavor characters are independent of the positive label $c$. All higher Lefschetz-spin multiplicities remain in the complementary source.

## Duality and the exact commutator factorization

Use the nondegenerate graded pairing induced from exterior top wedge, restricting to one complete symplectic isotypic summand and factoring its nondegenerate invariant pairing. On the critical source put

$$
G(a,b)=\langle a,y^2b\rangle.
$$

This form is nondegenerate. At the middle degree, $\mathcal P$ is orthogonal to $e\mathcal B$, since $yp=0$ for $p\in\mathcal P$, so its restricted pairing is nondegenerate as well. Literal multiplication by each even body form is self-adjoint for the graded pairing.

It follows that the adjoints of the two maps in (2) are exactly

$$
\boxed{L_x^*=(y^2)^{-1}x|_{\mathcal P},
\qquad L_z^*=(y^2)^{-1}z|_{\mathcal P}.}
\tag{8}
$$

Indeed $G(a,L_x^*p)=\langle a,xp\rangle=\langle\Pi xa,p\rangle$, and similarly for $z$.

Put $L=(L_x,L_z)^{\mathsf T}:\mathcal B\to\mathcal P\oplus\mathcal P$. Lemma 1 and (8) say that $L^*$ is injective, hence $L$ is surjective. In particular each $L_x,L_z$ is surjective and each $L_x^*,L_z^*$ is injective. With

$$
\mathsf J=\begin{pmatrix}0&-1\\1&0\end{pmatrix}
$$

acting on the two primitive copies, equation (3) is the exact identity

$$
\boxed{[A,B]=L^*\mathsf J L.}
\tag{9}
$$

Since the outer map is injective, the inner map is surjective, and $\mathsf J$ is invertible, (9) proves

$$
\boxed{
\begin{aligned}
\operatorname{rank}[A,B]&=2(s+1),\\
\ker[A,B]&=\ker L
=\{a:\Pi xa=\Pi za=0\},\\
\operatorname{im}[A,B]&=\operatorname{im}L^*
=(y^2)^{-1}(x\mathcal P\oplus z\mathcal P).
\end{aligned}}
\tag{10}
$$

The direct sum in the last line is the actual disjoint sum proved in Lemma 1.

Every $L_i$ kills $eM_{m-2}$, since $\Pi i(ew)=\Pi e(iw)=0$. Conversely $i\mathcal P$ is killed by $e$ at weight two, so $(e^2)^{-1}i\mathcal P$ belongs to $\mathcal W$. Thus (9) is supported exactly as in the universal Schur note: it vanishes on every $J\ge2$ component and has image in $J=1$.

## Exact flavor kernel and the obstruction to scalar reduction

The two summands of the image in (10) have flavor characters $t^2D_s$ and $t^{-2}D_s$. Subtracting them from the full character in (6) gives

$$
\boxed{
\operatorname{ch}_H\ker([A,B]|_{\mathcal W})=D_s,
\qquad
\operatorname{ch}_H\operatorname{im}[A,B]=(t^2+t^{-2})D_s.}
\tag{11}
$$

Their weight sets are disjoint modulo four. Hence on $\mathcal W$, the commutator is zero precisely on the flavor weights congruent to $2s$ modulo four and is invertible on the sum of the flavor weights congruent to $2s+2$ modulo four. Its image and kernel are complementary; there is no zero-eigenvalue Jordan extension between them.

This also gives a universal multiplicity obstruction. For every odd $s\ge1$ and every $c\ge1$, the joint subspace

$$
\mathcal W\cap\ker H
$$

has dimension two, and the commutator is invertible there. The flavor Weyl reflection interchanges $x,z$, changes $y$ by at most a sign, preserves the Lefschetz Casimir, and conjugates $[A,B]$ to its negative. Its restriction to this two-dimensional zero-weight subspace therefore has trace zero. An invertible trace-zero two-by-two operator is nonscalar.

On a fixed $M_{s,2c}$, the two central $\mathfrak{sp}_4$ Casimirs act by scalars; the Lefschetz operator $Q=fe$ has eigenvalue two on $\mathcal W$; and $H$ has eigenvalue zero on the displayed subspace. Thus

$$
\boxed{[A,B]\text{ cannot universally be a scalar function of the }
\mathfrak{sp}_4\text{ central elements, }Q,\text{ and }H.}
\tag{12}
$$

This rules out arbitrary polynomial or rational scalar reduction where defined, not only proportionality to $H$. The missing primitive multiplicity action is real. The companion [label-two boundary calculation](label-two-commutator.md) supplies an explicit matrix for $c=1$ and agrees with the all-label rank and weight statement above.

## Every defect and the exceptional Schur pair

For $i,j\in\{x,z\}$, the actual multiplication defect is

$$
D_{ij}=(y^2)^{-1}i\Pi j=L_i^*L_j.
$$

Lemma 1 therefore also gives

$$
\boxed{\operatorname{rank}D_{ij}=s+1.}
\tag{13}
$$

The exceptional pair in equation (23) of [axial-star-schur.md](axial-star-schur.md), after removing its nonzero auxiliary scalar factor, is

$$
\mathcal E=
\begin{pmatrix}L_z^*\\-L_x^*\end{pmatrix}
\begin{pmatrix}L_x&-L_z\end{pmatrix}.
\tag{14}
$$

The column is injective and the row is surjective. Consequently its complete rank, image, and kernel are

$$
\boxed{
\begin{aligned}
\operatorname{rank}\mathcal E&=s+1,\\
\operatorname{im}\mathcal E
&=\{(L_z^*p,-L_x^*p):p\in\mathcal P\},\\
\ker\mathcal E
&=\{(u,v):\Pi(xu-zv)=0\}.
\end{aligned}}
\tag{15}
$$

Equivalently, its kernel consists of the pairs with $xu-zv\in y\mathcal B$. On $\mathcal W\oplus\mathcal W$, the kernel dimension is $5(s+1)$; every higher-spin component in either source slot is also killed.

For an auxiliary spin-$h$ net, the remaining $2h-2$ central auxiliary weights each carry a nonzero scalar multiple of the commutator. Thus the **entire** leading central Schur operator on this one complete body module has

$$
\boxed{\operatorname{rank}\mathscr S_2=(4h-3)(s+1).}
\tag{16}
$$

Its kernel within the $J=1$ body slice has dimension $(2h+3)(s+1)$, in addition to the whole central auxiliary space tensored with the $J\ge2$ body source. These exact numbers preclude an injection claim for the leading term.

Every formula tensors with the full physical symplectic multiplicity factor of the body channel; the corresponding ranks multiply by that factor's dimension. No incoming boundary, eta cycle, primitive correction, or later Schur term is discarded. The task remaining after (16) is the actual higher-order Schur action on this full kernel, or another permitted uniform mechanism.
