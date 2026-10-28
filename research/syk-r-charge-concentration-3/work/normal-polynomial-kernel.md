# Polynomial kernel on the normal slice

Date: 2026-10-28. Status: the polynomial incoming gauge, tensor amplification criterion, parity obstruction, and column-support obstruction below are proved by the displayed arguments; independent review is pending. Full normalized-slice exactness remains open.

The unit [entry](../ENTRY.md) was reread in full. This task starts from the exact transferred complex in [universal-normal-slice.md](universal-normal-slice.md), with $\dim U=q$, $\dim W=2q+3$, and $q\ge5$ odd. The pure-$W$ coefficient $\eta$ is independent of every mixed normal coefficient. All mixed degrees and the exact quadratic return are retained.

There are two concrete gains. First, the full normalized polynomial cohomology has an exact affine-linear kernel model after a fixed, polynomial incoming gauge; this avoids replacing the true complex by its first induced map. Second, the complete three-form tensor on the first source layer admits an explicit matrix amplification criterion. Its natural restriction to three-forms $\beta\wedge v$ cannot satisfy that criterion for any odd $q\ge15$, even when the fixed two-form $\beta$ is injective on the indicated cohomology. The obstruction is an actual exterior-support kernel, not a matrix with freely assigned entries.

No finite parameter calculation, independent audit, RESULT edit, or commit is part of this task.

## Actual linear and quadratic data

Write

$$
C=\omega+\eta+\sum_{j=2}^{q-1}Z_j,
\qquad
Z_j\in\Lambda^{q-j}U\otimes\Lambda^jW,
\tag{1}
$$

where $\omega$ is the fixed volume of U. Let $F$ be the fraction field of the $\eta$ coefficient ring, and use the inherited generic $\eta$ open when a statement about its cohomology is invoked. Put $H^b=H_\eta^b(W)$ over F.

The exact volume-pivot transfer is

$$
D=\eta\wedge-+L+Q,
\qquad
L=\pi\Delta'i,
\quad
Q=-\pi\Delta'h\Delta'i,
\quad
\Delta'=\sum_{j=2}^{q-1}Z_j\wedge-.
\tag{2}
$$

Both L and Q anticommute with $\eta\wedge-$ and induce maps on its cohomology. In physical source degree $q+1$ and dual target degree $q+2$, their source and dual target are

$$
\mathsf A=\bigoplus_{u=1}^{q-1}\Lambda^uU\otimes H^{q+1-u},
\qquad
\mathsf B=\bigoplus_{v=0}^{q-2}\Lambda^{v+1}U\otimes H^{q+1-v}.
\tag{3}
$$

The paired block $(u,v)$ uses precisely $Z_{u+v+1}$ in L and $-Z_{v+1}hZ_u$ in Q. An index outside $2,\ldots,q-1$ gives zero. These are the [actual block identities](universal-normal-slice.md), not independently chosen coefficient matrices.

One can retain the quadratic return by an exact augmentation. Define

$$
R(Z):\mathsf A\longrightarrow H^{q+1},
\qquad
R(Z)x=\sum_{u=2}^{q-1}h(Z_ux_u),
$$

and

$$
U(Z):H^{q+1}\longrightarrow\mathsf B^*,
\qquad
U(Z)a=\pi\sum_{j=2}^{q-1}Z_ja.
$$

Then the induced L and Q obey $Q=-UR$, and

$$
\boxed{
\ker(L-UR)
\cong
\ker\begin{pmatrix}L&U\\ R&I\end{pmatrix},
\qquad x\longmapsto(x,-Rx).}
\tag{4}
$$

The augmented matrix is affine-linear in every mixed normal coordinate. This identity is exact for the induced map. It does not make passage to $\eta$ cohomology a chain equivalence: further $\eta$-lifting corrections can remain. The next construction instead gives a polynomial kernel model for the full normalized complex itself.

## A polynomial incoming gauge

Choose an F-linear functional $\ell:\Lambda^qW\to F$ with $\ell(\eta)=1$, and put $T_q=\ker\ell$. Let

$$
\mathsf F_0=
\Lambda^{q+1}W
\oplus(U\otimes T_q)
\oplus\bigoplus_{a=2}^{q-1}
\Lambda^aU\otimes\Lambda^{q+1-a}W.
\tag{5}
$$

Thus $\mathsf F_0$ is a fixed complement to the two pivot spaces $U\otimes F\eta$ and $\Lambda^qU\otimes W$. Let $P$ be the polynomial ring over F in all coordinates of $Z_2,\ldots,Z_{q-1}$.

**Theorem.** Over P, without any further localization in the mixed normal coefficients,

$$
\boxed{
P\otimes\Lambda^{q+1}V
=C\wedge(P\otimes V)\oplus(P\otimes\mathsf F_0).}
\tag{6}
$$

Consequently the actual normalized cohomology is

$$
\boxed{
H_C^{q+1}(P\otimes\Lambda V)
\cong\ker\left[
M(Z):P\otimes\mathsf F_0\longrightarrow
P\otimes\Lambda^{2q+1}V
\right],
\quad M(Z)x=C\wedge x.}
\tag{7}
$$

In particular M is an actual affine-linear exterior-multiplication matrix. Arbitrary polynomial dependence of the source on all normal coefficients is allowed.

**Proof.** Decompose $v=v_U+v_W$. The $\Lambda^qU\otimes W$ component of $Cv$ is exactly $\omega v_W$. No $Z_jv_U$ can contribute there, because that would require the absent $Z_1$. After this pivot is canceled, the $U\otimes F\eta$ component of $Cv$ is exactly $\eta v_U$. Contributions of $Z_{q-1}v_W$ to this second pivot are already known after the first cancellation. Thus the incoming pivot matrix is block triangular with identity diagonal. Its inverse is polynomial in Z.

Given any degree-$(q+1)$ form, first subtract $Cv_W$ to remove its $\Lambda^qU\otimes W$ component, then subtract $Cv_U$ to remove its $U\otimes F\eta$ component. The second subtraction cannot restore the first pivot. This gives a unique representative in (5) and proves (6). Since $C^2=0$, the outgoing map kills the whole incoming summand, giving (7). $\square$

Thus one may study the full moving-kernel question through M, or cancel further exact pairs and recover the quadratic and higher Schur terms. Dropping Q in (2), or retaining only (4), is not equivalent to (7).

## A criterion for coefficient-dependent fields

The common-kernel theorem for the full linear normal family says

$$
\bigcap_Z\ker\overline L(Z)=0
\tag{8}
$$

on the source (3). Its proof uses the actual exterior action and low-degree socle control. It tests vectors independent of Z. The polynomial condition is instead

$$
\ker_{P}\bigl(\overline L(Z):P\otimes\mathsf A
\to P\otimes\mathsf B^*\bigr)=0.
\tag{9}
$$

If (9) holds, then it excludes coefficient-dependent leading terms of a full formal D-cycle. Indeed, after scaling every mixed normal coefficient by an auxiliary parameter t, the first effective map on $\eta$ cohomology is $t\overline L$. An injective first map has a nonzero maximal minor, so the complete Schur map, including Q and all subsequent $\eta$-source corrections, also has a nonzero maximal minor over $F(Z)((t))$. Therefore the full matrix in (7) has no generic kernel. This is a sufficient criterion, not a necessary assertion about the first induced map.

Here is an explicit exterior incidence condition sufficient for (9). For $0\ne x\in\mathsf A$, let

$$
\rho(x)=\operatorname{rank}\left[
\bigoplus_{j=2}^{q-1}\Lambda^{q-j}U\otimes\Lambda^jW
\longrightarrow\mathsf B^*,\quad Z\longmapsto\overline L(Z)x
\right],
$$

and let $\Sigma_r\subset\mathbb P(\mathsf A)$ be its rank-r stratum. Then

$$
\boxed{\dim\Sigma_r<r\text{ for every nonempty stratum}
\quad\Longrightarrow\quad\text{(9)}.}
\tag{10}
$$

For a fixed projective source, the coefficient fiber of its zero incidence has codimension $\rho(x)$. The inequality makes the total incidence smaller than the actual normal coefficient space, proving generic injectivity. The rank in (10) is computable from the actual exterior-product map

$$
y\longmapsto
\left(\sum_{u+v+1=j}x_u\wedge y_v\right)_{j=2}^{q-1}
\in\bigoplus_{j=2}^{q-1}
\Lambda^jU\otimes\Lambda^{2q+3-j}W.
\tag{11}
$$

Products in (11) are literal well-defined exterior forms when x and y are $\eta$-cohomology classes. A change by an $\eta$ boundary has zero product with the other cycle. Formula (10) therefore keeps the actual coefficient geometry. Equation (8) only gives $\rho(x)>0$ and does not prove the stratum inequality.

For the complete affine matrix M in (7), there is also a necessary moving-image condition that retains all higher returns. Work over the fraction field $F(Z)$, put $K=\ker M$, and $J=(\operatorname{im}M)^\perp$ in the top-wedge dual target. At generic rank, differentiation of a rational kernel field gives

$$
\boxed{(\partial_\xi M)K\subseteq\operatorname{im}M
\quad\text{for every independent normal direction }\xi.}
\tag{12}
$$

Thus all normal-direction products of K with J vanish after top pairing. Here $J$ is exactly $\ker(C:\Lambda^{q+2}V\to\Lambda^{2q+2}V)$: (6) and $C^2=0$ show that annihilating $M\mathsf F_0$ is equivalent to annihilating the full outgoing image.

Allowing the independent $\eta$ directions and restoring the volume and shear directions of the full coefficient chart completes the mixed exterior components. The result is the literal condition $KJ=0$. This is also a consequence of the inherited differentiated universal-cycle identity; it is not a new generic product-vanishing theorem. The useful distinction in (12) is that the source and its permitted image may both move with all coefficients. An exclusion proof must rule out those moving subspaces, rather than only a vector in a fixed common annihilator.

## An actual polynomial kernel with zero common kernel

The three-form family on the first source layer demonstrates the distinction in the actual exterior module. Let

$$
H=H_\eta^q(W),\qquad
B_\gamma(x,y)=\operatorname{top}_W(\gamma xy),
\quad\gamma\in\Lambda^3W.
\tag{13}
$$

Every $B_\gamma:H\to H^*$ is alternating. On the inherited generic $\eta$ open, $H_\eta^3=0$ for $q\ge5$. Top duality makes the outgoing map from degree q surjective, so

$$
h:=\dim H=\binom{2q+3}{q}-\binom{2q+3}{3}-1.
\tag{14}
$$

**Parity theorem.** For odd $q\ge5$,

$$
\boxed{h\text{ is odd}\quad\Longleftrightarrow\quad
q\ne2^a-3\text{ for every integer }a\ge3.}
\tag{15}
$$

The second binomial coefficient in (14) is even because $2q+3\equiv1\pmod4$. In characteristic two, the factorization of $(1+x)^{2q+3}$ into powers $(1+x^{2^i})$ shows that $\binom{2q+3}{q}$ is odd precisely when the binary expansions of q and $q+3$ have no common one-bit. If $q\equiv3\pmod4$, they already share the second bit. Otherwise write $q=4r-3$; the condition becomes $(r-1)\mathbin{\&}r=0$, equivalent to r being a power of two. This proves (15).

For every odd $q\ge7$ outside the displayed exceptional family, the universal alternating matrix $B_\gamma$ has odd size and therefore determinant zero. It has a nonzero rational kernel over the field of its independent three-form coefficients. Clearing denominators gives a nonzero polynomial kernel section. On the same generic $\eta$ open, the [actual socle argument](universal-normal-slice.md) proves

$$
\bigcap_\gamma\ker B_\gamma=0.
$$

Thus this is a uniform family of actual exterior multipliers with zero common kernel and nonzero coefficient-dependent polynomial kernel. The other U components of $Z_3$, the other mixed degrees, and the higher lifting equations can still remove such a section; no full-slice class is asserted.

## Exact three-form tensor amplification

Write $q=2s+1$ and split

$$
U=A\oplus\mathbb Cb\oplus C_0,
\qquad \dim A=\dim C_0=s.
$$

For actual three-forms $\gamma_{ij}\in\Lambda^3W$, choose the normal tensor, under the volume identification on U,

$$
Z_3\ \longleftrightarrow\
b^*\wedge\sum_{i,j=1}^s a_i^*\wedge c_j^*\otimes\gamma_{ij}
\in\Lambda^3U^*\otimes\Lambda^3W.
\tag{16}
$$

Let $\mathsf M=(B_{\gamma_{ij}})$ be the actual $s\times s$ block matrix $H^s\to(H^*)^s$.

**Amplification criterion.** The $Z_3$ map

$$
U\otimes H\longrightarrow\Lambda^2U^*\otimes H^*
$$

defined by (16) is injective if and only if $\mathsf M$ is invertible.

To prove this, decompose a source into its A, b, and $C_0$ components. The outputs in $b^*\wedge C_0^*$ and $b^*\wedge A^*$ are $\mathsf M$ and its transpose, up to signs. They are invertible simultaneously because each entry is alternating. The remaining b component is sent to the list $(B_{\gamma_{ij}}x)_{i,j}$ in $A^*\otimes C_0^*\otimes H^*$. If $\mathsf M$ is invertible, its entries have zero common kernel, so this last map is injective too. Conversely, injectivity on the A component forces the square matrix $\mathsf M$ to be invertible.

This converts the scalar odd-parity obstruction into a genuine tensor amplification problem. Every entry remains an actual three-form multiplier; arbitrary endomorphisms of H are not available.

A necessary obstruction to any such amplification is also literal. For $X\subset H$, let

$$
\mathcal S X=\operatorname{span}\{B_\gamma x:\gamma\in\Lambda^3W,\ x\in X\}.
$$

If $\dim\mathcal S X<\dim X$, every matrix with entries in $\mathcal S$ is singular on a direct sum of copies of X. By the perfect exterior pairing,

$$
(\mathcal S X)^\perp=\{y\in H:xy=0\text{ for every }x\in X\}.
\tag{17}
$$

Thus a cross-annihilating pair $X,Y\subset H$ with $\dim X+\dim Y>h$ obstructs every matrix size. Absence of the full common radical only excludes the extreme case $X=H$; it does not establish the absence of these pairs or invertibility at the particular size s.

## A column-support obstruction to the restricted amplification

The restriction $\gamma_{ij}=\beta\wedge v_{ij}$ is substantially weaker than allowing arbitrary three-forms. It fails uniformly in a range even if $\beta$ has all the injection properties of [central-even-injection.md](central-even-injection.md).

The underlying exterior statement is useful independently. Let $\eta\in\Lambda^qW$, $\dim W=n$, and $b<q$. Let $L\subset W$ have dimension r, and write $\omega_L$ for its volume. Then

$$
\omega_L\wedge\Lambda^{b-r}(W/L)
\subseteq\bigcap_{v\in L}\ker(v\wedge-:\Lambda^bW\to\Lambda^{b+1}W).
$$

The dimension of its actual $\eta$-cycle subspace is at least

$$
\boxed{
\binom{n-r}{b-r}-\binom{n-r}{n-b-q}.}
\tag{18}
$$

Indeed, after the $L$ volume is factored out, multiplication uses only the image of $\eta$ in $\Lambda^q(W/L)$. Its target has degree $b+q-r$, hence dimension $\binom{n-r}{n-b-q}$. Since $b<q$, every nonzero such cycle is a nonzero $H_\eta^b$ class: there is no incoming boundary.

Now put $q=2s+1$, $n=4s+5$, and $b=q-2=2s-1$. Let $\mathsf V=(v_{ij}\wedge-)$ be any $s\times s$ matrix of actual vector multipliers

$$
\mathsf V:(H_\eta^{q-2})^s\longrightarrow(H_\eta^{q-1})^s.
\tag{19}
$$

For one column j, let L be the span of its s vector entries, of rank $r\le s$. Formula (18) gives a subspace killed by every entry of that column of dimension at least

$$
\binom{4s+5-r}{2s-1-r}-\binom{4s+5-r}{5}.
\tag{20}
$$

For $s\ge7$, the first lower index is at least six and strictly below half the upper index. Binomial monotonicity therefore makes (20) positive. Placing one such class in column j and zero in the other source components gives a nonzero kernel of (19).

We have proved the uniform obstruction

$$
\boxed{
q\ge15\text{ odd}\quad\Longrightarrow\quad
\text{every matrix (19) has nonzero kernel}.}
\tag{21}
$$

It holds for every $\eta$, not only generic $\eta$. Over the fraction field of independent vector and $\eta$ coefficients, the same dimension argument gives a rational kernel, and denominator clearing gives a polynomial kernel field.

There is a simultaneous lower bound from all s columns:

$$
\boxed{
\dim\ker\mathsf V\ge
s\left[\binom{3s+5}{s-1}-\binom{3s+5}{5}\right]>0
\qquad(s\ge7).}
\tag{21a}
$$

The column-supported kernel spaces are independent in the source direct sum. The expression in (20) decreases when r increases: its successive difference is
$\binom{4s+4-r}{2s-1-r}-\binom{4s+4-r}{4}>0$
in this range. Thus every column contributes at least its value at $r=s$, proving (21a).

Suppose now that $\beta:H_\eta^{q-2}\to H_\eta^q$ is injective, as proved on the inherited generic open. For a kernel vector $(h_j)$ of (19), set $x_j=\beta h_j$. Then it is nonzero and

$$
\sum_j(\beta v_{ij})x_j
=\beta^2\sum_jv_{ij}h_j=0.
$$

Consequently

$$
\boxed{
q\ge15\quad\Longrightarrow\quad
(B_{\beta v_{ij}}):H^s\to(H^*)^s
\text{ is never invertible}.}
\tag{22}
$$

No assumption about $\beta^2$ is needed for this obstruction. In particular, proving injectivity of $\beta^2:H_\eta^{q-1}\to H_\eta^{q+3}$ cannot repair the restricted construction: its vector-matrix kernel already vanishes before the $\beta^2$ step is applied.

There is a parallel warning for another natural restricted construction. If every $\gamma_{ij}$ in one column is decomposable, choose one linear factor from each nonzero entry and let L be their span. Then $r\le s$, every entry kills $\omega_L\Lambda^{q-r}(W/L)$, and its $\eta$-cycle subspace has dimension at least

$$
\binom{2q+3-r}{q-r}-\binom{2q+3-r}{3}.
$$

Subtracting at most the one-dimensional incoming line still leaves a nonzero $H_\eta^q$ class for $q=2s+1\ge7$: here $q-r\ge s+1\ge4$ lies below the middle, so the first binomial exceeds the second by more than one. Thus a block matrix all of whose entries are decomposable three-forms is also singular in this range. Unrestricted three-form entries are essential to the remaining amplification target.

## Comparison with generation and exterior-matrix input

The [bottom-two generation law](cohomological-column.md) applies after its actual common-variable repair has succeeded. It is not a generation theorem for the present unknown normalized-slice cohomology. The separate [generation-width bound](generation-width-bound.md) already proves that a generic first-wall defect forces a new minimal exterior-module generator in degree at least $q+3$. This follows from the inherited annihilation $E^{\ge q}H=0$ and top duality. Consequently a proof of bottom-two generation for the actual full module would exclude every polynomial kernel in (7), but that hypothesis remains to be established here.

The standard [exterior Fitting theorem of Eisenbud–Weyman](https://arxiv.org/abs/math/0202227) concerns annihilators of cokernels of matrices over graded-commutative algebras. It does not by itself identify the kernel after restriction to $H_\eta^{q-2}$, or remove the explicit exterior-support kernel in (21). A proposed generic exterior-matrix or BGG argument must retain that intersection with $\ker\eta$; in (19) both source and target lie below degree q, so no $\eta$-boundary quotient can erase the exhibited vectors.

The surviving concrete targets are the unrestricted actual matrix amplification in (16), the full source-stratum inequality (10), or a stronger moving-image exclusion for the exact affine matrix (7). The quadratic return in (4), all higher $\eta$ lifting conditions, and the higher U source layers in [odd-normal-base.md](odd-normal-base.md) remain present. Neither zero common annihilator nor a single fixed two-form injection supplies any of those conclusions.
