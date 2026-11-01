# The first axial Schur term factors through the middle primitive body

Date: 2026-11-01. Status: the universal auxiliary Schur calculation and the exact body factorization below have complete derivations; independent review is pending. The first nonzero axial Schur term is supported entirely on Lefschetz spin one, in every actual body channel and with every multiplicity retained. This is a structural reduction and a limitation of the leading term, not an all-channel injection theorem or an RC conclusion.

The [entry](../ENTRY.md) was reread in full. The actual exterior action and complete channel decomposition are the accepted inputs from [the full body decomposition](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## The actual axial family

Let $U=\operatorname{Sym}^{2h}\mathbb C^2$, with basis $e_m$ for $-h\le m\le h$, normalized by

$$
He_m=2me_m,\qquad
Ee_m=(h-m)e_{m+1},\qquad
Fe_m=(h+m)e_{m-1}.
\tag{1}
$$

The invariant symmetric form on $U$ identifies its infinitesimal $\mathfrak{sl}_2$ action with actual alternating matrices. Thus

$$
\Omega_\lambda=\lambda yH+xF-zE
\tag{2}
$$

is a family of actual ternary alternating nets. Here $x,y,z$ are the literal exterior two-forms in the accepted body model. Put $r=h+1$, $Z=E_{2r}\otimes\mathbb C^2$, and retain the entire critical body

$$
\mathcal B=\Lambda^{2r-2}Z,\qquad
\mathcal B_+=\Lambda^{2r+2}Z.
\tag{3}
$$

The form $y$ is symplectic. Hard Lefschetz makes multiplication by $y^2$ an isomorphism from $\mathcal B$ to $\mathcal B_+$. For $i,j\in\{x,y,z\}$ define actual endomorphisms

$$
R_{ij}=(y^2)^{-1}ij\in\operatorname{End}(\mathcal B),
\qquad
A=R_{xy},\quad B=R_{yz},\quad C=R_{xz},\quad
X=R_{xx},\quad Z_0=R_{zz}.
\tag{4}
$$

The letter $Z_0$ denotes an operator and is distinct from the vector space $Z$. Although the underlying exterior multiplications commute, the endomorphisms in (4) need not commute: each product includes a new inverse of $y^2$ at the critical degree.

Put $t=\lambda^{-1}$. Identify the compound target with its source by $y^2$ and the invariant form on $U$, and divide by $\lambda^2$. The literal ordinary second compound becomes

$$
\mathscr K(t)=D+tT+t^2V,
\tag{5}
$$

where, on $\Lambda^2U\otimes\mathcal B$,

$$
\begin{aligned}
D&=H_1H_2,\\
T&=(F_1H_2+H_1F_2)A-(E_1H_2+H_1E_2)B,\\
V&=F_1F_2X-(F_1E_2+E_1F_2)C+E_1E_2Z_0.
\end{aligned}
\tag{6}
$$

The subscripts mean the two factors before restriction to the exterior square. The body operators commute with these auxiliary operators, but their order in a composed Schur term is retained.

## The complete central auxiliary kernel

Let

$$
\mathcal P=\ker D
=\operatorname{span}\{p_m=e_0\wedge e_m:0<|m|\le h\},
\tag{7}
$$

and let $\mathcal Q$ be the span of $e_i\wedge e_j$ with $i,j\ne0$. Write $P,Q$ for these auxiliary projections. On $\mathcal Q$, $D$ has nonzero eigenvalues $4ij$, so its inverse is defined. Moreover $PTP=0$. The formal Schur complement of the $\mathcal Q$ block is therefore

$$
\mathscr S(t)
=t^2\mathscr S_2+O(t^3),\qquad
\mathscr S_2=PVP-PTQ(D|_{\mathcal Q})^{-1}QTP.
\tag{8}
$$

This is an identity over formal power series in $t$. It does not assume that $\mathscr S_2$ is invertible.

For every $m\ne0$ the first step is

$$
Tp_m=2mh\bigl((e_{-1}\wedge e_m)A-(e_1\wedge e_m)B\bigr).
\tag{9}
$$

When $|m|>1$, the inverse of $D$ changes this to

$$
D^{-1}Tp_m=-\frac h2\bigl((e_{-1}\wedge e_m)A+(e_1\wedge e_m)B\bigr).
\tag{10}
$$

The central projections of the second step are

$$
PT(e_{-1}\wedge e_m)=-2m(h+1)p_mB,
\qquad
PT(e_1\wedge e_m)=2m(h+1)p_mA.
\tag{11}
$$

Also $PVP$ is zero on these $p_m$. Equations (8)–(11) give the full block, including the order of the body products:

$$
\boxed{\mathscr S_2|_{\mathbb Cp_m\otimes\mathcal B}
=h(h+1)m[A,B]\qquad(|m|>1).}
\tag{12}
$$

There is no coupling between different $m$ in this range, or between this range and the pair $m=\pm1$, at order two.

For the pair $(p_1,p_{-1})$, the wedge coincidences in (9) must be retained. They give

$$
Tp_1=2h(e_{-1}\wedge e_1)A,
\qquad
Tp_{-1}=-2h(e_{-1}\wedge e_1)B,
\tag{13}
$$

and

$$
PT(e_{-1}\wedge e_1)=2(h+1)(p_{-1}A-p_1B).
\tag{14}
$$

The direct quadratic terms are

$$
\begin{aligned}
PVp_1&=h(h+1)(p_1C-p_{-1}X),\\
PVp_{-1}&=h(h+1)(p_{-1}C-p_1Z_0).
\end{aligned}
\tag{15}
$$

Using $D=-4$ on $e_{-1}\wedge e_1$ proves the remaining full block:

$$
\boxed{
\mathscr S_2|_{\langle p_1,p_{-1}\rangle\otimes\mathcal B}
=h(h+1)
\begin{pmatrix}
C-BA&B^2-Z_0\\
A^2-X&C-AB
\end{pmatrix}.}
\tag{16}
$$

Equations (12) and (16) exhaust the entire leading central Schur operator. They use no choice of body label or coefficient-rank restriction.

## Exact primitive factorization of every body entry

Write $e$ for multiplication by $y$, and set

$$
\mathcal B_0=\Lambda^{2r}Z,\qquad
\mathcal P_0=\ker(e:\mathcal B_0\longrightarrow\mathcal B_+).
\tag{17}
$$

The Lefschetz decomposition at the middle degree is

$$
\mathcal B_0=e\mathcal B\oplus\mathcal P_0.
\tag{18}
$$

Let $\Pi_0$ be its projection to $\mathcal P_0$. For $i\in\{x,z\}$ put $T_x=A$ and $T_z=B$. By definition $e^2T_i=ei$. The difference $eT_i-i$ is killed by $e$, and $eT_i$ lies in $e\mathcal B$. Consequently

$$
\boxed{eT_i=(1-\Pi_0)i.}
\tag{19}
$$

All three underlying multiplications commute. Since $e\Pi_0=0$, equation (19) gives

$$
\begin{aligned}
e^2T_iT_j
&=e(1-\Pi_0)iT_j\\
&=ieT_j\\
&=ij-i\Pi_0j.
\end{aligned}
\tag{20}
$$

Hence the complete multiplication defect has the exact factorization

$$
\boxed{
D_{ij}:=R_{ij}-T_iT_j=(y^2)^{-1}i\Pi_0j
\qquad(i,j\in\{x,z\}).}
\tag{21}
$$

In particular,

$$
\boxed{y^2[A,B]=z\Pi_0x-x\Pi_0z,}
\tag{22}
$$

and the exceptional block (16) equals

$$
\boxed{
h(h+1)(y^2)^{-1}
\begin{pmatrix}
z\Pi_0x&-z\Pi_0z\\
-x\Pi_0x&x\Pi_0z
\end{pmatrix}.}
\tag{23}
$$

The inverse in (23) acts separately on each row. This proves that every entry of the leading Schur operator factors through the actual middle primitive space $\mathcal P_0$.

## Exact Lefschetz support

Normalize the Lefschetz Cartan operator to act on exterior degree $k$ by $k-2r$. Thus $\mathcal B$ has weight $-2$, $\mathcal B_0$ has weight zero, and $\mathcal B_+$ has weight two. Let $J$ denote Lefschetz spin, so a string of spin $J$ has weights $-2J,-2J+2,\ldots,2J$. Only integral $J\ge1$ occur in $\mathcal B$.

The image

$$
e\Lambda^{2r-4}Z\subset\mathcal B
\tag{24}
$$

is exactly the direct sum of the $J\ge2$ parts. Every $D_{ij}$ kills (24), since

$$
\Pi_0j(eu)=\Pi_0e(ju)=0.
\tag{25}
$$

Its image also lies entirely in the $J=1$ part. Indeed, by (21), its image after $e^2$ is $i\Pi_0j\mathcal B$. Multiplication by $e$ kills this image because $e$ commutes with $i$ and kills $\mathcal P_0$. At weight two, the kernel of $e$ consists precisely of the highest lines of the spin-one strings. The isomorphism $e^2$ identifies these with the weight-minus-two lines of the same strings.

Thus

$$
\boxed{
D_{ij}=\operatorname{pr}_{J=1}D_{ij}\operatorname{pr}_{J=1},
\qquad
[A,B]=\operatorname{pr}_{J=1}[A,B]\operatorname{pr}_{J=1}.}
\tag{26}
$$

Combining (12), (23), and (26) proves the main conclusion:

$$
\boxed{
\mathscr S_2=(1_{\mathcal P}\otimes\operatorname{pr}_{J=1})
\mathscr S_2
(1_{\mathcal P}\otimes\operatorname{pr}_{J=1}).}
\tag{27}
$$

In particular, all of $\mathcal P\otimes\mathcal B_{J\ge2}$ remains invisible to the first nonzero axial Schur term. This is an exact vanishing statement; it is not an asymptotic smallness assertion.

There is also a direct adjoint interpretation of the commutator part. Fix a volume on $Z$ and set

$$
G(u,v)=[u\wedge y^2v]_{\mathrm{top}}.
\tag{28}
$$

This is a nondegenerate symmetric form on $\mathcal B$. Commutativity of the literal exterior multipliers makes $A$ and $B$ $G$-self-adjoint, so $[A,B]$ is $G$-skew-adjoint. The identity $[A,B](eu)=0$ also follows immediately from $T_i(eu)=iu$ and the invertibility of $e^2$. Its range is therefore orthogonal to (24), which is exactly the $J=1$ part. This supplies the same support assertion for the commutator without a Casimir calculation.

## Exact leading rank in every positive body label

Restrict to one complete body module $M=M_{s,2c}$ with $c\ge1$, and put $m=s+c$. Its critical source is $\mathcal B=M_{m-1}$, its middle is $M_m$, and its target is $M_{m+1}$. The [uniform body commutator theorem](body-commutator-rank.md) proves

$$
\dim\mathcal P_0=s+1,\qquad
\operatorname{rank}[A,B]=2(s+1).
\tag{29}
$$

The same theorem retains the stronger maps used to obtain that rank: the row

$$
(L_x,L_z):\mathcal B\longrightarrow\mathcal P_0\oplus\mathcal P_0,
\qquad L_i=\Pi_0i,
\tag{30}
$$

is surjective, and the column-adjoint map

$$
(u,v)\longmapsto R_xu+R_zv,
\qquad R_i=(y^2)^{-1}i|_{\mathcal P_0},
\tag{31}
$$

is injective. In this paragraph $R_i$ is a one-index map from $\mathcal P_0$ to $\mathcal B$; it is distinct from the two-index endomorphism $R_{ij}$ of (4).

The paired block (23) factors as

$$
h(h+1)
\begin{pmatrix}R_z\\-R_x\end{pmatrix}
\begin{pmatrix}L_x&-L_z\end{pmatrix}.
\tag{32}
$$

Its row is surjective and its column is injective, so its rank is exactly $s+1$. There are $2h-2$ other blocks in (12), each of rank $2(s+1)$. Consequently the entire leading central Schur operator has exact rank

$$
\boxed{\operatorname{rank}\mathscr S_2=(4h-3)(s+1),}
\tag{33}
$$

and its complete kernel has dimension

$$
\boxed{\dim\ker\mathscr S_2
=2h\,\dim M_{s,2c}[s+c-1]-(4h-3)(s+1).}
\tag{34}
$$

These statements hold on the entire channel, before tensoring with its symplectic multiplicity. Both rank and nullity are multiplied by that full multiplicity when the channel is embedded into the physical exterior body. The scalar case $c=0$ is outside the uniform Koszul-gap theorem and is not included in (29)–(34).

## Scope and remaining interface

All operators above commute with the symplectic action on $E_{2r}$. The argument restricts to each complete module $M_{s,2c}$ and tensors with its entire symplectic multiplicity space. It does not select scalar components, discard Cartan relations, or replace the actual module by an unrestricted polynomial ring.

The leading term alone cannot establish full generic injection when the source contains any $J\ge2$ body component. Further progress requires a higher Schur coefficient on its complete moving kernel, or another actual deformation. Even on $J=1$, the individual commutator and the full exceptional block (23) are distinct operators; proving a rank statement for one does not prove that the entire central Schur matrix is invertible.

The all-depth label-two calculation in [the commutator note](label-two-commutator.md) gives a more explicit description of one supported body operator. Neither that restricted rank calculation nor the universal factorization above removes incoming images, eta boundaries, higher corrected compounds, or the all-dimension propagation requirement.
