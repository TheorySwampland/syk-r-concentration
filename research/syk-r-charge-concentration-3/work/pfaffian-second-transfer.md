# The actual second Pfaffian transfer

Date: 2026-10-28. Status: the split secondary operation and the low-primitive formulas below have complete algebraic derivations. The anchored free-flag model used in the resolution formulation is supplied by the [unit-volume calculation](pfaffian-third-transfer.md). No injectivity of the complete outgoing second differential is claimed.

The unit [entry](../ENTRY.md) was reread in full for continuation from `28623f0`. This note retains the full actual Pfaffian family, every pure-module factor, the actual $\eta$ differential, and all polynomial dependence on the two-form coefficients. It does not perform finite parameter ranks or an independent audit.

## Two secondary operations

Use the exact graph complex of [Pfaffian exterior transfer](pfaffian-exterior-transfer.md). Thus $R=\mathbb C[b_e]$, $\deg b_e=2$, $\dim U=q=2h+1$, $\dim W=2q+3$, and

$$
C=\eta+\Psi(\beta),\qquad
K_b=\sum_e b_e\iota_{s_e},\qquad
K_\beta=\sum_e\beta_e\iota_{s_e}.
$$

Choose homogeneous vector-space contractions of the actual scalar complex and of the actual $\eta$ complex, denoted $(i_\Psi,\pi_\Psi,h_\Psi)$ and $(i_\eta,\pi_\eta,h_\eta)$. All tensor extensions use the graded convention. Define

$$
\mathcal A_r=(-1)^{r-1}
\pi_\Psi K_b(h_\Psi K_b)^{r-1}i_\Psi,
\qquad
\mathcal B_r=
\pi_\eta K_\beta(h_\eta K_\beta)^{r-1}i_\eta.
\tag{1}
$$

There is an exact transferred differential on
$H_\Psi\otimes H_\eta\otimes\Lambda s$:

$$
\boxed{\mathcal D=\sum_{r\ge1}\mathcal A_r-\sum_{r\ge1}\mathcal B_r.}
\tag{2}
$$

Both sums terminate because every term lowers s degree. Formula (2) is stronger than retaining only the ordinary actions on the two homology modules.

To prove it, first transfer the scalar complex, as in the accepted graph calculation. The remaining differential is $d_\eta+\sum_r\mathcal A_r-K_\beta$. Transfer $d_\eta$ next. Every term of perturbation length at least two that contains some $\mathcal A_r$ vanishes: at an end it contains $h_\eta i_\eta$ or $\pi_\eta h_\eta$, and in the interior it contains $h_\eta^2$. The scalar operation acts on the other tensor factor and may be moved past $h_\eta$ with the prescribed sign. Thus the only higher terms use $-K_\beta$ exclusively. Their perturbation sign is $(-1)^{r-1}(-1)^r=-1$, proving (2).

The first term is the graph differential

$$
\mathcal D_1=\sum_e(b_e|_{H_\Psi}-\beta_e|_{H_\eta})\iota_{s_e}.
$$

Consequently, on its Tor homology, the actual second differential is

$$
\boxed{d_2=[\mathcal A_2-\mathcal B_2].}
\tag{3}
$$

There is no mixed scalar/$\eta$ term at this operator length. Both summands in (3) are essential. Mixed effects reappear when a second-differential boundary is lifted for the next page; the absence of a mixed term in (3) does not make the third differential scalar-only.

For an ordered pair $a<b$, and the contraction convention $\iota_{s_b}\iota_{s_a}(s_as_b)=1$, the two coefficient operators in (3) are

$$
\begin{aligned}
\mathsf S_{ab}
&=\pi_\Psi(b_bh_\Psi b_a-b_ah_\Psi b_b)i_\Psi,\\
\mathsf E_{ab}
&=\pi_\eta(\beta_bh_\eta\beta_a-\beta_ah_\eta\beta_b)i_\eta.
\end{aligned}
\tag{4}
$$

Thus $\mathcal D_2$ is the sum of these operators, with the graded tensor sign on the $\eta$ factor. The signs in (4) follow by moving the odd homotopy past the s contraction. Individual operators depend on the chosen contractions, but their induced map (3) on the Tor page does not.

## Full resolution notation

Let $F_0,\ldots,F_3$ be the ordinary minimal graded free resolution of $H_\Psi$. The accepted pure-factor filtration bounds its generator weights by

$$
\begin{array}{c|cccc}
&F_{0,i}&F_{1,i}&F_{2,i}&F_{3,i}\\
\hline
\text{internal weight}&q+i&2q-1-i&2q+1+i&3q-i\\
\text{folded physical offset}&q+i&q-1-i&1+i&-i
\end{array}
\tag{5}
$$

for $0\le i\le h-1$. The index i labels generator weights, with every actual representation and multiplicity retained. It is not an assertion that $H_\Psi$ or its resolution is a direct sum of the pure modules $M_i$.

Write $T_1$ for the ordinary resolution differential and $T_2,T_3$ for the higher anchored blocks of the scalar free-flag model. After actual substitution $b_e=\beta_e$, its differential is

$$
D=D_\eta+T_1(\beta)+T_2(\beta)+T_3(\beta).
\tag{6}
$$

Here $T_r$ lowers the resolution column by r; $D_\eta$ is the graded extension of multiplication by $\eta$. The [unit-volume companion](pfaffian-third-transfer.md) supplies the homotopy comparison with the original free-flag multiplication complex, so (6) is used as an actual model rather than inferred from the existence of a length-three resolution alone.

All formulas below allow off-diagonal blocks between the weight indices in (5). For example, $T_1:F_{2,i}\to F_{1,j}$ has coefficient weight $2+i+j$, while $T_1:F_{1,j}\to F_{0,k}$ has coefficient weight $q-1-j-k$. Impossible or odd coefficient weights give zero blocks, since every $\beta_e$ has weight two.

## Every first-wall Tor-two class has a unique low primitive

At physical degree $q+1$, a representative in $F_2\otimes H_\eta$ is a tuple

$$
x_i\in F_{2,i}^{\mathrm{gen}}\otimes H_\eta^{q-i}(W).
\tag{7}
$$

There is no incoming ordinary-resolution image: it would come from $F_3$ at physical degree one, requiring $H_\eta^{i+1}=0$. Thus the entire first-wall Tor-two group is exactly the kernel of the actual induced $T_1$ map on (7), with no quotient by such an incoming image.

Choose actual cycle representatives $\widetilde x_i$. A Tor relation says $T_1\widetilde x$ is an $\eta$ boundary. Its component in $F_{1,j}$ has W degree $q+2+j$. Therefore there is a primitive tuple y satisfying

$$
\boxed{
D_\eta y=-T_1\widetilde x,
\qquad
y_j\in F_{1,j}^{\mathrm{gen}}\otimes\Lambda^{j+2}W.}
\tag{8}
$$

This primitive is unique. Indeed, $j+2\le h+1$ is strictly below the bottom allowed $\eta$ degree $h+2$, so multiplication by $\eta$ is injective there on the inherited generic open. No incoming cohomology exists in those low degrees.

The resulting second differential is the actual expression

$$
\boxed{
d_2^{2\to0}[x]
=\bigl[T_2(\beta)\widetilde x+T_1(\beta)y\bigr].}
\tag{9}
$$

Its component in $F_{0,k}$ has W degree $q+1-k$. There is no ordinary-resolution quotient in this target Tor-zero group, since its possible source $F_{1,j}$ would require $H_\eta^{j+2}=0$. Thus (9) lands directly in

$$
\bigoplus_k F_{0,k}^{\mathrm{gen}}\otimes H_\eta^{q+1-k}(W).
\tag{10}
$$

Equivalently, (9) vanishes precisely when the literal expression in its brackets is $D_\eta z$, where the only possible primitive terms are

$$
\boxed{
z\in
F_{0,0}^{\mathrm{gen}}\otimes W
\ \oplus\
F_{0,1}^{\mathrm{gen}}\otimes\mathbb C.}
\tag{11}
$$

Every component with $k\ge2$ must vanish literally. This is a full-factor condition; it does not discard the final copy of a source representation after an adjacent constant block has been canceled.

The formula is independent of the representative choice. Only $i=0$ in (7) can change by an incoming $\eta$ boundary, since its W degree is q. Such a change is $D_\eta u$ with u in the scalar W degree of $F_{2,0}$. Then y changes by $T_1u$ and the bracket in (9) changes by the $\eta$ boundary $-D_\eta T_2u$, using $T_1^2=0$. This lies in precisely the allowed ambiguity (11).

The low primitive in (8) is a concrete advantage over an arbitrary contracting homotopy: once the Tor relation is given, it is the unique actual exterior solution. Any nonzero polynomial family of classes can be examined after localization in the parameter coefficients; retaining (8)--(11) then keeps the exact rational or polynomial dependence. Uniqueness is not a proof that the resulting operator is injective.

## Relation to the pure middle map

On an individual pure factor $M_i$, the middle ordinary-resolution matrix has degree $i+1$ in the entries $\beta_e$, and the outer matrix has degree $h-i$. Its contribution to the $\eta$ term in (9) is therefore computed by

$$
\eta y_i=-\partial_{2,i}(\beta)\widetilde x_i,
\qquad
\partial_{1,i}(\beta)y_i,
\qquad \deg_W y_i=i+2.
\tag{12}
$$

For $M_0=R/I$, the middle matrix is the actual odd skew matrix $B=(\beta_{ij})$ and the outer matrix is its maximal-Pfaffian vector p. The operation is concretely

$$
\eta y=-B\widetilde x,
\qquad p\cdot y,
\tag{13}
$$

with $\widetilde x$ a tuple of degree-q cycles and y a tuple of two-forms. The scalar $T_2$ term and cross-factor blocks must still be added to (13). The same instruction applies to every $M_i$; passing to one pure factor is a description of an associated piece, not a replacement of the full operation by a direct sum.

The [central even theorem](central-even-injection.md) controls one actual two-form on $H_\eta^b$ through $b=q$. The [square theorem](central-even-square.md) controls one actual square on $H_\eta^{q-1}$ for odd $q\ge7$. They do not make the odd matrix B in (13) injective, nor decide the higher polynomial middle matrices in (12). In particular, replacing every entry by an independently invertible operator would remove the actual shared-coefficient problem.

## Tor-three to Tor-one includes a central primitive

The corresponding first-wall Tor-three representative has

$$
x_{3,i}\in F_{3,i}^{\mathrm{gen}}\otimes H_\eta^{q+1+i}(W).
$$

Its ordinary-resolution relation admits a lift

$$
D_\eta y_2=-T_1\widetilde x_3,
\qquad
y_{2,j}\in F_{2,j}^{\mathrm{gen}}\otimes\Lambda^{q-j}W.
\tag{14}
$$

Unlike (8), these degrees lie in the central window. The primitive is not unique. Its ambiguity is an arbitrary tuple of actual $\eta$ cycles in the same degrees as (7).

The actual second differential is

$$
\boxed{
d_2^{3\to1}[x_3]
=\bigl[T_2\widetilde x_3+T_1y_2\bigr]
\quad\bmod\operatorname{im}(T_1:F_2\otimes H_\eta\to F_1\otimes H_\eta).}
\tag{15}
$$

At its target physical degree $2q+1$, the $F_{1,j}$ coefficient has W degree $q+2+j$. Its outgoing ordinary-resolution target in $F_{0,k}$ would have W degree $2q+1-k\ge3h+4$, above the top allowed degree $3h+3$. Therefore the target Tor-one group is exactly the cokernel displayed in (15), with no additional kernel condition. The ambiguity in (14) changes the representative by precisely that image, proving well-definedness.

If (15) vanishes, one may adjust $y_2$ by such a cycle so that $T_2\widetilde x_3+T_1y_2$ becomes an $\eta$ boundary. Its next primitive then lies in the low degrees $j+2$ and is unique, as in (8). This is the actual $\eta$ contribution required before the unit-volume third operation can be evaluated; it cannot be replaced by the scalar constant $T_3$ block alone.

## Relation to the physical normal matrix

The canonical volume-pivot cancellation offers a second concrete expression of the remaining differential. Put $\psi=\Psi-\omega_U$ and let K consist of U degrees $1,\ldots,q-1$. With $h_\omega$ the inverse of multiplication by $\omega_U$ from U degree q to zero,

$$
\boxed{
D_K=\eta+
\pi_K\psi\wedge-\,i_K
-\pi_K\psi\wedge-\,h_\omega\,\psi\wedge-\,i_K.}
\tag{16}
$$

Every Pfaffian component $P_k$ is retained. The linear term sends U degree u to $u+q-2k$ when that lies in the interior. A quadratic term with right factor $P_b$ can occur only for $u=2b$, and its left factor $P_a$ then sends it to U degree $q-2a$. Thus the full quadratic return is present on every even source U degree; it is not only the first $\beta^2$ block.

The anchored constant-unit cancellation leaves the same physical interior K. Formula (16) gives actual representative operators for that residual, although a comparison with a chosen pure-module resolution need not be canonical. This is where the actual $\beta$ and $\beta^2$ theorems apply to appropriate entries. They do not by themselves prove injection of the entire remaining matrix or of (9).

## Precise remaining obligation

There is now an explicit all-factor zero test for the outgoing Tor-two operation: solve the unique low-degree equation (8), evaluate the actual matrix expression (9), and determine whether (11) forces the original Tor class to vanish. Tor-three requires the central primitive (14) and the actual cokernel in (15) before its third operation can be tested.

No uniform nonzero class satisfying these equations has been constructed. No proof that their only solution is zero has been obtained. The formulas isolate the actual secondary action, but the remaining matrix injectivity and cancellation problem still controls the full-family first-wall question.
