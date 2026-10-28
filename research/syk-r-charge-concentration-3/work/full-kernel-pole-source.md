# The simple-pole width rows and their Boolean source

Date: 2026-10-28. Status: the exact partial-fraction reduction, occupation-correct source operators, primitive sandwich, and square-current criterion below are proved; independent review pending. No rational preimage under the actual multiplier is constructed for the general pole operator, and no full-kernel width conclusion is claimed.

The complete width test reduces to simple poles at occupied sites. Their source is projected multiplication by explicit quadratic Boolean forms. After taking the actual transpose, the desired implication on a full kernel is exactly the vanishing of a rational lowering current squared. This reduction does not assume Gaudin invariance of that kernel.

## Fixed actual maps

Put $p\ge2$, $n=p-1$, and $N=3p-1$. Work over
$L=\mathbb C(a_1,\ldots,a_N)$ on the distinct-site locus. In
$T_N=L[z_1,\ldots,z_N]/(z_1^2,\ldots,z_N^2)$, write

$$
f=\sum_i f_i,\qquad L_0=\sum_i z_i,\qquad
P_r=\ker(f|_{(T_N)_r}),\qquad
N_i=z_if_i.
$$

The notation $L_0$ distinguishes Boolean raising from the rational coefficient field. Let $\pi_r$ be the orthogonal primitive projector for the subset coefficient pairing. All adjoints below are algebraic transposes over $L$.

The actual maps are

$$
h(a)=\pi_p\left(\sum_i a_i z_i\right)^p,\qquad
M_a k=h(a)k,\qquad
A_a\beta=\pi_p\star(h(a)\beta).
\tag{1}
$$

The inherited [width-response note](full-kernel-width-response.md) identifies the width rows with

$$
v_{J,s}
=\sum_{i\notin J}\frac{a_i^s}{F_J(a_i)}z_{J\cup\{i\}},
\qquad
F_J(t)=\prod_{j\in J}(t-a_j),
\qquad |J|=n,\quad 0\le s\le n.
\tag{2}
$$

For primitive $k$, the width test is $\langle\pi_pv_{J,s},k\rangle=0$ for every $J,s$.

## Exact partial fractions

Polynomial division and residues give

$$
\boxed{
\frac{x^s}{F_J(x)}
=\mathbf1_{s=n}
+\sum_{j\in J}\frac{a_j^s}{F_J'(a_j)(x-a_j)}
\qquad(0\le s\le n).}
\tag{3}
$$

Define the occupied-site simple-pole row

$$
u_{J,j}
=\sum_{i\notin J}\frac{z_{J\cup\{i\}}}{a_i-a_j},
\qquad j\in J.
\tag{4}
$$

Then, before projection,

$$
v_{J,s}
=\mathbf1_{s=n}L_0z_J
+\sum_{j\in J}\frac{a_j^s}{F_J'(a_j)}u_{J,j}.
$$

The polynomial part disappears exactly because $\pi_pL_0z_J=0$. Therefore

$$
\boxed{
\pi_pv_{J,s}
=\sum_{j\in J}\frac{a_j^s}{F_J'(a_j)}\pi_pu_{J,j}.}
\tag{5}
$$

The coefficient matrix for $s=0,\ldots,n-1$ is a Vandermonde times an invertible diagonal matrix. An explicit inverse is

$$
\boxed{
u_{J,j}
=\sum_{s=0}^{n-1}
[x^s]\frac{F_J(x)}{x-a_j}\;v_{J,s}.}
\tag{6}
$$

Indeed evaluation of $F_J(x)/(x-a_j)$ at $a_\ell$ is
$\delta_{j\ell}F_J'(a_j)$. Thus the full projected width family is exactly the simple-pole family (4), with the essential restriction $j\in J$.

## The Boolean quadratic source

For each site $j$, put

$$
E_j=\sum_{i\ne j}\frac{z_i}{a_i-a_j},
\qquad
Q_j=z_jE_j
=z_j\sum_{i\ne j}\frac{z_i}{a_i-a_j}.
\tag{7}
$$

For $j\in J$,

$$
\boxed{u_{J,j}=Q_jz_{J\setminus\{j\}}.}
\tag{8}
$$

The correct degree-one source operator on all of $(T_N)_{p-1}$ is

$$
\boxed{\mathcal P_j=\pi_pE_jN_j
=\pi_pM_{Q_j}f_j.}
\tag{9}
$$

It produces $\pi_pu_{J,j}$ on an occupied input $z_J$ and zero on an input with $j\notin J$. The right occupation factor in (9) cannot be omitted.

The span of the simple-pole rows for a fixed $j$ equals the image of
$\pi_pM_{Q_j}:(T_N)_{p-2}\to P_p$: multiplication by $Q_j$ kills inputs containing $j$, and every other source monomial is $f_jz_J$ for an occupied $J$.

Moreover multiplication is commutative, so

$$
\pi_pQ_j(L_0\eta)=\pi_pL_0(Q_j\eta)=0.
$$

The Boolean primitive splitting therefore proves the exact source reduction

$$
\boxed{
\pi_pM_{Q_j}
=\pi_pM_{Q_j}\pi_{p-2},\qquad
\operatorname{im}\mathcal P_j
=\operatorname{im}\left(\pi_pM_{Q_j}|_{P_{p-2}}\right).}
\tag{10}
$$

For $p=2$, the source is $P_0=(T_N)_0$ and no negative-degree summand is used.

## Gaudin sandwich with every occupation term retained

Use the fixed-weight permutation operator

$$
G_j^{(r)}
=\sum_{i\ne j}\frac{\sigma_{ij}|_{(T_N)_r}}{a_j-a_i}.
\tag{11}
$$

Each $G_j$ commutes with $f,L_0$, and the primitive projectors. No parameter derivative or kernel-preserving connection occurs in this definition.

The elementary Boolean exchange identity gives, on the full algebra,

$$
\boxed{
z_j\sigma_{ij}=z_iN_j+z_j(1-N_i).}
\tag{12}
$$

Consequently

$$
z_jG_j
=\sum_{i\ne j}
\frac{z_iN_j+z_j(1-N_i)}{a_j-a_i},
$$

and (9) can be written in either of the exact forms

$$
\boxed{
\mathcal P_j
=-\pi_pz_jG_jN_j
=-\pi_pz_jG_j
+\pi_pz_j\sum_{i\ne j}\frac{1-N_i}{a_j-a_i}.}
\tag{13}
$$

The second term is the unoccupied-source correction. For $j\notin J$, the omitted expression $-\pi_pz_jG_jz_J$ would generally be a nonzero multiple of $\pi_pz_{J\cup\{j\}}$; it is not the pole row defined in (4).

A symmetric version of the same identity is

$$
\boxed{M_{Q_j}=-z_jG_jz_j.}
\tag{14}
$$

It follows directly from $z_j\sigma_{ij}z_j=z_jz_i$. This equality holds before restricting to primitive spaces.

Define primitive creation maps

$$
Z_{j,r}=\pi_{r+1}z_j|_{P_r}:P_r\longrightarrow P_{r+1}.
$$

An intermediate nonprimitive component lies in $L_0(T_N)_r$; $G_j$ preserves that subspace, and the outer multiplication commutes with $L_0$, so the final primitive projector kills it. Equations (10) and (14) therefore yield the actual primitive source operator

$$
\boxed{
\mathcal Q_j:=\pi_pM_{Q_j}|_{P_{p-2}}
=-Z_{j,p-1}G_j^{(p-1)}Z_{j,p-2}.}
\tag{15}
$$

This is a Gaudin sandwich, not a conclusion that $G_j$ preserves $\ker M_a$.

## Exact transpose and the rational square current

Coordinate deletion preserves every primitive space. Since $Z_{j,r}^t=f_j$ on its primitive target and $G_j^t=G_j$, the transpose of (15) is

$$
\boxed{
\mathcal Q_j^t k
=\sum_{i\ne j}\frac{f_if_jk}{a_i-a_j}
=-f_jG_j^{(p-1)}f_jk
\qquad(k\in P_p).}
\tag{16}
$$

Equivalently the transpose of (9) is
$N_j\sum_{i\ne j}f_i/(a_i-a_j)$.
It equals $z_j\mathcal Q_j^t$; multiplication by $z_j$ is injective on the image of $\mathcal Q_j^t$, since that image contains no occupied $j$.

Introduce the rational lowering current

$$
\mathsf f(t)=\sum_{i=1}^{N}\frac{f_i}{t-a_i}.
$$

Because $f_i^2=0$, its square has only simple poles. Its residue at $t=a_j$ is

$$
\operatorname{Res}_{t=a_j}\mathsf f(t)^2
=2f_j\sum_{i\ne j}\frac{f_i}{a_j-a_i}
=-2\mathcal Q_j^t.
\tag{17}
$$

The square tends to zero at infinity. Vanishing of all its residues is therefore equivalent to its identically vanishing. Combining this with (5)--(10) proves

$$
\boxed{
\begin{aligned}
&\langle\pi_pv_{J,s},k\rangle=0
\text{ for every }J,s\\
&\qquad\Longleftrightarrow\
\mathcal Q_j^t k=0\text{ for every }j\\
&\qquad\Longleftrightarrow\
\mathsf f(t)^2k\equiv0,
\qquad k\in P_p.
\end{aligned}}
\tag{18}
$$

Thus (18) is the exact width condition on the actual full primitive source, including a full-kernel section if one exists. It is not deduced from $M_ak=0$.

## Moment relations and the first lower-power obligation

For $m\ge0$, let $W_m=\sum_i a_i^m z_i$ and $f_m=\sum_i a_i^m f_i$. Pairwise cancellation gives

$$
\sum_j Q_j=0,\qquad
\boxed{
\sum_j a_j^mQ_j
=-\frac12\sum_{r=0}^{m-1}W_rW_{m-1-r}
\quad(m\ge1).}
\tag{19}
$$

Since $W_0=L_0$, primitive projection kills the sums with $m=1,2$. Together with $m=0$, these are three exact correlated relations among the projected pole operators. The first remaining weighted sum is

$$
\boxed{
\sum_j a_j^3\mathcal Q_j
=-\frac12\pi_pM_{W_1^2}|_{P_{p-2}}.}
\tag{20}
$$

Transposing (20) shows that the full width condition necessarily implies

$$
f_1^2k=f_a^2k=0.
\tag{21}
$$

The inherited full-row calculation in [full-kernel-width-response.md, equation (16)](full-kernel-width-response.md) proves only $f_a^pk=0$ directly from a full kernel. Lowering this power to $2$ is therefore already a concrete intermediate image problem; it is not supplied by the partial-fraction identity.

These relations can also be read from the expansion at infinity of (18): on a primitive vector, the terms containing $f_0=f$ vanish, and the first potentially nonzero coefficient is $t^{-4}f_a^2k$.

## The remaining actual preimage problem

By algebraic transpose and the perfect coefficient pairing, the desired full-row implication is now equivalent to

$$
\boxed{
\operatorname{im}\mathcal Q_j\subseteq\operatorname{im}A_a
\quad\text{for every }j,}
\tag{22}
$$

or, equivalently, to rational linear operators
$X_j:P_{p-2}\to(T_N)_{p-1}$ satisfying

$$
\boxed{
A_aX_j
=\mathcal Q_j
=-Z_{j,p-1}G_j^{(p-1)}Z_{j,p-2}.}
\tag{23}
$$

Such an operator would give explicit preimages of every original row by (5), (6), and (8). When chosen homogeneous, its parameter degree must be $-p-1$, because $A_a$ has degree $p$ and $\mathcal Q_j$ has degree $-1$.

No construction of the general $X_j$ in (23) is established here. The exact condition on the full kernel is

$$
\boxed{M_ak=0\quad\Longrightarrow\quad
\mathsf f(t)^2k=0,}
\tag{24}
$$

which remains unproved. The fixed-weight Gaudin sandwich in (15) does not imply (23), and it is not the parameter connection considered in [gaudin-vandermonde-gauge.md](gaudin-vandermonde-gauge.md) or a Gaudin-invariance premise from [gaudin-normal-closure.md](gaudin-normal-closure.md).

The completed result is the exact reduction from the interpolation rows to the primitive quadratic source operators and then to (18). The actual pole preimages, general full-kernel width, and RC remain open. No finite parameter instance, numerical rank, result-record edit, or repository commit is used.
