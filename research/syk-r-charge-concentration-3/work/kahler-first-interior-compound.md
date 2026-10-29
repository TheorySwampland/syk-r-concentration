# The first-interior compound and its complementary block

Date: 2026-10-28. Status: frozen. The actual Cauchy projection, complementary-kernel criterion, full-rank trace factor on a nonempty positive cycle open, and corrected-factor interpretation below are proved. No rank witness for T, K, or the second cofactor, and no critical Tor vanishing, is claimed. Independent review is pending. No finite parameter enumeration or numerical rank computation is used.

The unit [entry](../ENTRY.md) was reread in full. The nonempty invertible open for the actual first block is accepted from [kahler-cycle-extremal-sector.md](kahler-cycle-extremal-sector.md). The charge grading is from [kahler-body-parabolic.md](kahler-body-parabolic.md). The actual factor resolution and its corrected middle map are retained from [spin-compound-factor.md](spin-compound-factor.md), with the height-three net restriction supplied by [pfaffian-net-inverse-system.md](pfaffian-net-inverse-system.md). This note does not replace the derived image by the image on scalar homology.

## The first interior charge

Put $q=2h+1$, $L=2h+2$, and $h\ge2$. Let $\dim U=q$, $\dim V=\dim Y=L$, and write the actual body forms as

$$
B_j=\sum_{a,\mu}(H_j)_{\mu a}\,x_a\wedge y_\mu,
\qquad
\Omega(B)=\sum_{j=1}^3A_jB_j,
\qquad A_j^{\mathsf T}=-A_j.
\tag{1}
$$

All matrices are the same coefficient matrices as in the actual cycle net. In charge $\delta=L-2$, the only body bidegrees are

$$
\Lambda^{L-2}V,
\qquad\Lambda^{L-1}V\otimes Y,
\qquad\det V\otimes\Lambda^2Y,
\tag{2}
$$

of physical degrees $L-2,L,L+2$. The first block is

$$
F=\sum_{j=1}^3A_j\otimes H_j:
U\otimes V^*\longrightarrow U^*\otimes Y.
\tag{3}
$$

We work on its proved nonempty invertible open when an inverse is used. The ordinary second compound in (2) is

$$
T:\Lambda^2U\otimes\Lambda^{L-2}V
\longrightarrow\Lambda^2U^*\otimes\det V\otimes\Lambda^2Y.
\tag{4}
$$

The fixed determinant line will be trivialized below. Invertibility of (3) alone is not a statement about (4).

## Exact volume and Cauchy conventions

Choose $\mathrm{vol}_V=x_1\wedge\cdots\wedge x_L$ and put $W=V^*$. The source identification is

$$
a\wedge b\longmapsto\iota_b\iota_a\mathrm{vol}_V.
\tag{5}
$$

For two linear maps $H_j,H_k:W\to Y$, set

$$
(H_j\wedge_{\mathrm{pol}}H_k)(a\wedge b)
=\frac12\bigl(H_ja\wedge H_kb+H_ka\wedge H_jb\bigr).
\tag{6}
$$

Using V before Y in the exterior algebra, direct wedge expansion gives

$$
\boxed{B_jB_k\big|_{\Lambda^{L-2}V}
=-2\,(H_j\wedge_{\mathrm{pol}}H_k),}
\tag{7}
$$

after (5) and the output volume identification. The sign comes from moving the first Y generator past the second V generator. The factor two includes both orders in the polarization. It is fixed throughout this note.

For any pair E,W, identify $\operatorname{Sym}^2(E\otimes W)$ with the simultaneous-sign eigenspaces of the swaps in $E^{\otimes2}$ and $W^{\otimes2}$:

$$
E_-:=\Lambda^2E\otimes\Lambda^2W,
\qquad E_+:=\operatorname{Sym}^2E\otimes\operatorname{Sym}^2W.
\tag{8}
$$

Use symmetrized tensor products with their factor $1/2$. The minus inclusion and projection are normalized by

$$
\iota_-\bigl((u\wedge v)\otimes(a\wedge b)\bigr)
=\frac12\bigl((u\otimes a)\odot(v\otimes b)
-(u\otimes b)\odot(v\otimes a)\bigr),
$$

$$
\pi_-\bigl((u\otimes a)\odot(v\otimes b)\bigr)
=(u\wedge v)\otimes(a\wedge b).
\tag{9}
$$

Then $\pi_-\iota_-=1$. The plus inclusion uses the same formula with the plus sign, and its projection uses the two symmetric products. This fixes the full Cauchy direct sum without hiding a scalar in one branch.

Apply (8)--(9) to the source $U\otimes W$ and target $U^*\otimes Y$. Write

$$
\operatorname{Sym}^2F=
\mathcal S=
\begin{pmatrix}D&E\\ H&G\end{pmatrix}:
E_-\oplus E_+\longrightarrow E'_-\oplus E'_+.
\tag{10}
$$

The two diagonal blocks and both mixed blocks are retained. Expansion of (9) yields

$$
D=\sum_{j,k=1}^3
(A_j\wedge_{\mathrm{pol}}A_k)
\otimes(H_j\wedge_{\mathrm{pol}}H_k).
$$

Combining this with (7) proves the precise actual compound identity

$$
\boxed{T=-2D=-2\,\pi'_-\operatorname{Sym}^2F\,\iota_-.}
\tag{11}
$$

For clarity, the mixed block E need not vanish. Define

$$
a^-_{jk}(u\odot v)
=\frac12(A_ju\wedge A_kv-A_ku\wedge A_jv),
$$

and define $b^-_{jk}:\operatorname{Sym}^2W\to\Lambda^2Y$ in the same way from $H_j,H_k$. Then

$$
E=\sum_{j,k}a^-_{jk}\otimes b^-_{jk}.
\tag{12}
$$

The other mixed block uses the corresponding antisymmetric difference from $\Lambda^2$ to $\operatorname{Sym}^2$. Both are built from the same three pairs $(A_j,H_j)$ as D. They are not independent matrices and are not removed by the scalar positivity assumption.

## An unconditional complementary-kernel criterion

On the invertible-F open, $\mathcal S^{-1}=\operatorname{Sym}^2(F^{-1})$. Write its actual blocks as

$$
\mathcal S^{-1}=
\begin{pmatrix}D^\#&E^\#\\ H^\#&G^\#\end{pmatrix}.
\tag{13}
$$

**Theorem.** There is an actual canonical isomorphism

$$
\boxed{
\ker T\cong\ker G^\#,
\qquad
G^\#=\pi_+\operatorname{Sym}^2(F^{-1})\iota'_+.}
\tag{14}
$$

The forward map sends $x\in\ker D$ to $Hx\in E'_+$. The inverse sends $y\in\ker G^\#$ to $E^\#y\in E_-$. Indeed $\mathcal S(x,0)=(0,Hx)$, and the two block identities from applying $\mathcal S^{-1}$ prove both directions. Injectivity follows from invertibility of $\mathcal S$.

In compatible bases, Jacobi's complementary-minor identity also gives

$$
\det T=(-2)^{\dim E_-}(\det F)^{qL+1}\det G^\#.
\tag{15}
$$

Thus the unknown factor is a specified symmetric-branch compression of the inverse of the actual first block. No invertibility of G or T is assumed in (14). If G happens to be invertible, the ordinary Schur complement $D-EG^{-1}H$ is invertible because $\mathcal S$ is; replacing D by that complement would nevertheless change the map in (11).

## The actual trace factorization

The intermediate body space in (2) is, after its volume identification,

$$
Z_1=W\otimes Y,\qquad\dim Z_1=L^2.
$$

Let $c_\Omega:E_-\to Z_1$ be the actual auxiliary trace contraction and let $O_\Omega:Z_1\to E'_-$ be multiplication by $\Omega$. In the conventions above, their formulas are

$$
c_\Omega\bigl((u\wedge v)\otimes(a\wedge b)\bigr)
=\sum_jA_j(u,v)\bigl(a\otimes H_jb-b\otimes H_ja\bigr),
$$

$$
O_\Omega(a\otimes y)
=\sum_j A_j^{(2)}\otimes(y\wedge H_ja),
\tag{16}
$$

where $A_j^{(2)}$ is the two-form with coefficients $(A_j)_{rs}$ for $r<s$. Thus the trace correction is the literal composition $O_\Omega c_\Omega$, of rank at most $L^2$. Its two factors and their order are retained.

Set

$$
J_+=-\frac12O_\Omega,\qquad J_-=c_\Omega,
\qquad J=J_+J_-.
$$

The three maps in question are exactly

$$
\boxed{
T=-2D,\qquad
K=-2\left(D-\frac1hJ\right),\qquad
\mathscr R_2=-2\left(D-\frac1{h-1}J\right).}
\tag{17}
$$

In particular K is $T-O_\Omega c_\Omega/h$, while the cofactor uses $h-1$. The cofactor-module theorem for the second factor applies in its stated range $h\ge3$; the displayed polynomial expression itself is defined for $h\ge2$.

## The bordered Schur criterion for each correction

For a scalar $\lambda$, put $K_\lambda=-2(D-\lambda J)$. This includes T, K, and $\mathscr R_2$ at $\lambda=0,1/h,1/(h-1)$ respectively. Using only the inverse blocks in (13), form

$$
\boxed{
\mathfrak S_\lambda=
\begin{pmatrix}
G^\#&\lambda H^\#J_+\\
-J_-E^\#&1-\lambda J_-D^\#J_+
\end{pmatrix}:
E'_+\oplus Z_1\longrightarrow E_+\oplus Z_1.}
\tag{18}
$$

Then

$$
\boxed{\ker K_\lambda\cong\ker\mathfrak S_\lambda.}
\tag{19}
$$

The forward map is $x\mapsto(Hx,J_-x)$. Conversely, a pair $(y,z)$ in the right kernel gives

$$
x=E^\#y+\lambda D^\#J_+z.
\tag{20}
$$

The first row of (18) says that $\mathcal S^{-1}(\lambda J_+z,y)$ has zero plus component. The second row says that its minus component x satisfies $J_-x=z$. Applying $\mathcal S$ now gives $Dx=\lambda J_+J_-x$ and $Hx=y$. This proves the exact correspondence, including the zero-kernel case, without assuming that any diagonal block is invertible.

If T is separately proved invertible, (19) simplifies to the smaller actual feedback test

$$
\boxed{
\ker(T-\lambda O_\Omega c_\Omega)
\cong\ker\left(1-\lambda c_\Omega T^{-1}O_\Omega\right)
\quad(\lambda\ne0).}
\tag{21}
$$

The inverse sends $z$ to $\lambda T^{-1}O_\Omega z$. Equation (21) is conditional on T invertible, not merely F invertible. It tests different forbidden eigenvalues h and $h-1$ for K and $\mathscr R_2$; their ranks are not identified.

## Exact corrected-factor meaning in this charge

The actual $M_1$ resolution has shifts $(0,h-1,h+1,2h)$, with middle map K. At unshifted total physical degree $4h+2=2L-2$, its body slots from homological degrees three down to zero are

$$
\begin{array}{c|cccc}
\text{homological degree}&3&2&1&0\\ \hline
\text{body degree}&2&L-2&L+2&2L-2.
\end{array}
\tag{22}
$$

In charge $\delta=L-2$, the outside two slots vanish by (2), since $L\ge6$. Thus the actual body tensor complex in this charge is precisely the single map K, with no incoming image:

$$
\boxed{
\operatorname{Tor}_2^S(M_1,\Lambda Z)_{4h+2,\,\delta=L-2}
=\ker K,
\qquad
\operatorname{Tor}_1^S(M_1,\Lambda Z)_{4h+2,\,\delta=L-2}
=\operatorname{coker}K.}
\tag{23}
$$

This uses the actual corrected resolution. Substituting T or $\mathscr R_2$ for K would change that Tor calculation. It is a statement about the body S-complex before any additional eta differential or spectator correction; those are not discarded from the full Pfaffian problem.

The total here is $D_{M_1}=4h+2=2L-2$. The companion scalar-factor computation uses $D_A=4h+4=2L$. These are different physical totals; the scalar calculation is not substituted for (22)--(23).

## Positivity does not settle the complementary block

For real skew $A_j$ and positive Hermitian body matrices $H_j$, the fixed matrix identification makes $F^\dagger=-F$ and $\operatorname{tr}F=0$. If F is invertible, the Hermitian matrix $iF$ has both positive and negative eigenvalues. Therefore $\operatorname{Sym}^2F$ is Hermitian but indefinite: its eigenvalues include products of the two opposite signs and squares with the opposite overall sign. Consequently positivity of the three body forms does not turn (10) into a positive-definite block matrix.

## The trace factor has full actual rank on a positive open

There is an additional uniform rank statement for the actual two-step trace factor. The independence of $A_1,A_2,A_3$ follows from the genuine ternary cycle hypothesis. It makes $O_\Omega z=0$ equivalent to vanishing of its three separate body outputs. It also permits arbitrary independent values of the three scalar contractions $A_j(u,v)$ after taking linear combinations in $\Lambda^2U$.

Represent a trace input $z=\sum R_{a\mu}a\otimes y_\mu$ by its matrix R, with the W index first. The formula (16) gives

$$
\boxed{\ker O_\Omega
=\{R:H_jR\text{ is symmetric for }j=1,2,3\}.}
\tag{24}
$$

For a dual trace functional $\lambda_Q(a\otimes y)=a^{\mathsf T}Qy$, the first formula in (16) gives

$$
\boxed{(\operatorname{im}c_\Omega)^\perp
=\{Q:QH_j\text{ is symmetric for }j=1,2,3\}.}
\tag{25}
$$

These have different transpose placements. Their equality or duality is not assumed; both conditions are evaluated below.

Take $H_1=I$ and $H_2=\operatorname{diag}(d_1,\ldots,d_L)$ with distinct positive $d_i$. The first condition makes R and Q symmetric, and the second then makes them diagonal. For Hermitian $H_3=(h_{ij})$, the remaining conditions are respectively

$$
h_{ij}r_j=\overline{h_{ij}}r_i,
\qquad
q_i h_{ij}=q_j\overline{h_{ij}}.
\tag{26}
$$

Suppose the nonzero off-diagonal graph of $H_3$ is connected and some oriented triangle has a nonreal product $h_{ij}h_{jk}h_{ki}$. Multiplying the first three relations around that triangle forces

$$
\left(1-
\frac{\overline{h_{ij}h_{jk}h_{ki}}}{h_{ij}h_{jk}h_{ki}}
\right)r_i=0.
$$

The coefficient is nonzero. Thus all three triangle entries vanish, and connectivity propagates that zero to every $r_i$. The second system has the reciprocal phase and yields the same conclusion for every $q_i$. Equations (24)--(25) therefore prove that $O_\Omega$ is injective and $c_\Omega$ is surjective.

Such a positive triple exists uniformly for every $L\ge3$. Let A be Hermitian with zero diagonal, oriented entries

$$
A_{12}=A_{23}=1,\qquad A_{31}=i,
\qquad A_{k,k+1}=1\quad(3\le k<L),
$$

their conjugate reverse entries, and all remaining entries zero. Its off-diagonal graph is the stated triangle with a path attached, its maximum absolute row sum is three, and its triangle product is i. Hence

$$
H_3=I+\varepsilon A\quad(0<\varepsilon<1/3)
$$

is positive definite and satisfies the phase condition. Together with $H_1$ and $H_2$, this is a genuine positive Hermitian triple of coefficient span three. It is a symbolic construction for arbitrary L, not a finite-dimensional rank computation.

It follows that on a nonempty positive parameter open,

$$
\boxed{
\operatorname{rank}(O_\Omega c_\Omega)=L^2,
\qquad c_\Omega\text{ is onto},\qquad O_\Omega\text{ is injective}.}
\tag{27}
$$

The rank conditions are open in the full body and edge parameter space. A positive neighborhood of the witness intersects the settled nonzero determinant locus of F and the genuine every-three-independent cycle locus: a nonzero complex polynomial cannot vanish on an open subset of the Hermitian real form. This intersection is taken in the full parameter space, not in a fixed-diagonal or fixed-graph slice.

The trace factor in (17)--(18) therefore has exactly the stated $L^2$ rank on a common genuine positive-cycle open. This does not evaluate the spectrum of the feedback in (21), or the complementary block in (14).

The completed result is an exact rank criterion in the actual shared coefficients: T is governed by (14), and its two distinct trace corrections by (18), with the trace rank determined by (27) on the indicated open. No nonzero determinant for those complementary or bordered blocks has been established here. The settled first-block open does not erase the symmetric branch, the trace feedback, or the corrected-factor distinction.
