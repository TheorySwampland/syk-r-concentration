# Exact body transfer in the repaired cross-coefficient chain

Date: 2026-11-01. Status: the even-compound elimination, graded resolvent identities, and finite node correlations below have complete derivations; independent review is pending. The resulting star Schur operator is not proved injective.

The [entry](../ENTRY.md) was reread in full. The actual [constant-rank chain](diagonal-cross-pfaffian.md), [positive-label body module](../../syk-r-charge-concentration-3/work/spin-body-decomposition.md), and [primitive multiplier identity](axial-star-schur.md) are accepted inputs. The construction retains the same node parameter on every occurrence of its actual matrix edge. No physical parameter instance or numerical rank is used.

## The actual body products are invertible at every nonzero node

Let $M=M_{s,2c}$ with $c\ge1$, let $d=s+c-1$, and put

$$
\mathcal B=M_d,\qquad \mathcal B_+=M_{d+2},\qquad b=\dim\mathcal B.
$$

Keep root coordinates $x,y,z$, where $x,z$ are the two null forms and $y$ is nonnull. Multiplication by $y^2$ is an isomorphism between the two displayed graded pieces. For a scalar node $\alpha$, set $f_\alpha=x+\alpha y$ and write

$$
K_{\alpha\beta}=m_{f_\alpha f_\beta}:\mathcal B\longrightarrow\mathcal B_+.
\tag{1}
$$

The two normalized operators

$$
T=(y^2)^{-1}xy,\qquad X_2=(y^2)^{-1}x^2
$$

raise the actual flavor weight by two and four, respectively. Consequently

$$
(y^2)^{-1}K_{\alpha\beta}
=\alpha\beta I+(\alpha+\beta)T+X_2
\tag{2}
$$

is triangular by flavor weight, with diagonal $\alpha\beta I$. Thus

$$
\boxed{K_{\alpha\beta}\text{ is invertible whenever }\alpha\beta\ne0.}
\tag{3}
$$

This is an exact full-body statement, not a generic determinant assumption. An explicit inverse is the terminating geometric series for

$$
\alpha\beta\left[I+
\frac{\alpha+\beta}{\alpha\beta}T+
\frac1{\alpha\beta}X_2\right].
$$

The operators $T$ and $X_2$ need not commute; every term of the displayed nilpotent sum strictly raises flavor weight, which suffices for termination.

## Eliminate the complete even auxiliary compound

Use the chain from the accepted constant-rank theorem with pairwise distinct, nonzero nodes $t_0,\ldots,t_{h-1}$ and nonzero top-star weights $a_i$. Separate the auxiliary root $e_h$. Its complementary even auxiliary space is

$$
V=X_0\oplus Y,
\qquad X_0=\operatorname{span}(e_0,\ldots,e_{h-1}).
$$

With the root placed last, the actual alternating matrix has the bordered form

$$
\Omega=\begin{pmatrix}\mathsf A&b_0\\-b_0^{\mathsf T}&0\end{pmatrix},
\qquad
\mathsf A=\begin{pmatrix}0&D\\-D^{\mathsf T}&0\end{pmatrix},
\tag{4}
$$

where $D$ is lower bidiagonal with diagonal $f_i=x+t_i y$ and subdiagonal $z$. The actual border is

$$
b_0=(y a_0,\ldots,y a_{h-1};\,0,\ldots,0,-z)^{\mathsf T}.
\tag{5}
$$

**Even-block theorem.** The entire actual map

$$
\Lambda^2\mathsf A:
\Lambda^2V\otimes\mathcal B
\longrightarrow\Lambda^2V^*\otimes\mathcal B_+
$$

is an isomorphism for all nonzero nodes.

For the proof, split into $\Lambda^2X_0$, $X_0\otimes Y$, and $\Lambda^2Y$. The two exterior-square blocks exchange the first and last summands through $\Lambda^2D$ and $\Lambda^2D^{\mathsf T}$. They are triangular, with diagonal body maps $f_if_j$, $i<j$. The cross block, after exchanging the two target auxiliary positions, is $D^{\mathsf T}\otimes D$. Its first auxiliary index can only decrease and its second can only increase, so it is triangular in the corresponding product order. Its diagonal maps are $f_if_j$, now allowing $i=j$. Every diagonal body map is invertible by (3), proving the theorem. This argument uses the actual quadratic entries and does not factor a normalized body inverse into commuting linear inverses.

Orient the star source as $e_h\wedge V$. The ordinary compound of (4) is

$$
\boxed{
\Lambda^2\Omega=
\begin{pmatrix}
\Lambda^2\mathsf A&\mathsf H\\
\mathsf H^*&\mathsf C
\end{pmatrix},
\qquad
\mathsf H(u)=b_0\wedge\mathsf A u,
\quad
\mathsf C(u)=b_0(b_0^{\mathsf T}u).}
\tag{6}
$$

The source-target transposes use the actual body Frobenius pairing. The two terms in $\Omega e_h\wedge\Omega u=b_0\wedge\mathsf A u+e_h\wedge b_0(b_0^{\mathsf T}u)$ fix the displayed signs.

The entire raw compound kernel is therefore the kernel of the exact star operator

$$
\boxed{
\mathsf S=\mathsf C-\mathsf H^*(\Lambda^2\mathsf A)^{-1}\mathsf H
\quad\text{on }V\otimes\mathcal B.}
\tag{7}
$$

Its size is $2hb$. The source lift is explicitly

$$
u\longmapsto\bigl(- (\Lambda^2\mathsf A)^{-1}\mathsf H u,\ u\bigr).
\tag{8}
$$

This exact lift works for parameter-dependent or ramified source motion as well. The inverse in (7) can be computed by finite triangular substitution using the actual inverses (3); every order of composition is retained.

Over a scalar function field, replacing all graded maps by ordinary commuting fractions would make the formal star expression vanish, because it would simply recover the polynomial kernel line of the odd auxiliary matrix. That replacement is invalid here: the inverse of a quadratic body map is between specified graded pieces and does not split into two globally invertible linear multipliers. The actual defects are specified next.

## A graded resolvent identity

Write

$$
A_\alpha=m_{f_\alpha^2},\qquad
B_\alpha=m_{yf_\alpha},\qquad
C=m_{y^2},\qquad
G_\alpha=A_\alpha^{-1}.
\tag{9}
$$

The first three maps go from $\mathcal B$ to $\mathcal B_+$; $G_\alpha$ goes in the reverse direction. For distinct nonzero nodes,

$$
\boxed{
\frac{G_\alpha-G_\beta}{\alpha-\beta}
=-G_\alpha(B_\alpha+B_\beta)G_\beta.}
\tag{10}
$$

This is the ordinary resolvent identity between the actual graded maps, because

$$
A_\alpha-A_\beta=(\alpha-\beta)(B_\alpha+B_\beta).
$$

No normalized matrices are commuted in (10).

There is also an exact mixed-product identity. Define

$$
D_\beta=C-B_\beta G_\beta B_\beta.
\tag{11}
$$

Then for any nonzero $\alpha,\beta,\gamma$,

$$
\boxed{
K_{\alpha\beta}G_\beta K_{\beta\gamma}
=K_{\alpha\gamma}
-(\alpha-\beta)(\gamma-\beta)D_\beta.}
\tag{12}
$$

To prove it, expand

$$
K_{\alpha\beta}=A_\beta+(\alpha-\beta)B_\beta,
\qquad
K_{\beta\gamma}=A_\beta+(\gamma-\beta)B_\beta.
$$

Their product through $G_\beta$ has the quadratic term $B_\beta G_\beta B_\beta$, whereas $K_{\alpha\gamma}$ has the same lower terms and quadratic coefficient $C$. This gives (12) with its exact composition order.

For normalized transports $\mathsf T_{\alpha\beta}=G_\alpha K_{\alpha\beta}$, the consequence is

$$
\boxed{
\mathsf T_{\alpha\beta}\mathsf T_{\beta\gamma}
-\mathsf T_{\alpha\gamma}
=-(\alpha-\beta)(\gamma-\beta)G_\alpha D_\beta.}
\tag{13}
$$

The failure of a commuting scalar transfer is therefore an actual primitive defect, not an uncontrolled remainder.

## The transfer defect passes through the actual middle primitive space

Let $\Pi_0^{(\beta)}$ be the middle Lefschetz-spin-zero projector for the nonnull form $f_\beta$. The universal multiplier identity gives

$$
\boxed{D_\beta=y\Pi_0^{(\beta)}y.}
\tag{14}
$$

Indeed, if $T_\beta=G_\beta B_\beta$, then

$$
f_\beta T_\beta=(1-\Pi_0^{(\beta)})y
$$

at the middle body level. Multiplying by $y$ gives
$B_\beta G_\beta B_\beta=y(1-\Pi_0^{(\beta)})y$, proving (14). In $M_{s,2c}$ this middle primitive space has dimension $s+1$. Thus every defect in (12)--(13) factors through a fully specified space of dimension $s+1$, with all physical symplectic multiplicities still to be restored.

This low-rank factorization is a useful transfer interface. It does not imply that defects at distinct nodes are independent or that their iterated images exhaust the star source in (7).

## Genuine nodes still satisfy finite operator correlations

There is a degree-zero flavor raising operator $N$ with

$$
[N,y]=x,\qquad[N,x]=0.
$$

Consequently $f_\alpha=\alpha\exp(N/\alpha)y\exp(-N/\alpha)$ as an actual raising operator. On the two relevant graded pieces this gives

$$
\boxed{
G_\alpha
=\alpha^{-2}\exp(N_{\mathcal B}/\alpha)
G_y\exp(-N_{\mathcal B_+}/\alpha),
\qquad G_y=(y^2)^{-1}.}
\tag{15}
$$

The exponentials terminate. More precisely, the full critical flavor weights in a positive-label $M_{s,2c}$ lie between $-2(s+c)$ and $2(s+c)$; the target has the same bound by Frobenius duality. This follows also from the actual two-flavor branching: in a CI summand indexed by $m,j$, the critical total Cartan weight is $-2$, and the extreme flavor weight is at most $2m\le2(s+c)$.

The map $G_y$ has flavor weight zero. Its $k$th commutator with $N$ has flavor weight $2k$, so it vanishes for $k>2(s+c)$. Thus

$$
\boxed{
\alpha^2G_\alpha
=\sum_{k=0}^{2(s+c)}
\frac{\alpha^{-k}}{k!}
(\operatorname{ad}_N)^kG_y.}
\tag{16}
$$

For example, if more than $2(s+c)+1$ distinct nodes are used, their values in (16) necessarily satisfy nontrivial scalar interpolation relations. For any set of $n\ge2(s+c)+2$ nodes, put $a_i=1/t_i$ and

$$
\omega_i=\prod_{j\ne i}(a_i-a_j)^{-1}.
$$

The elementary polynomial interpolation identity gives the exact operator relation

$$
\sum_i\omega_i t_i^2G_{t_i}=0.
\tag{17}
$$

The [parameter-gauge theorem](star-parameter-gauge.md) proves that for $h\ge2$ and nonzero star weights, the ordered nodes cannot be individually removed by a fixed-coordinate auxiliary congruence. Equations (10), (13), and (16)--(17) show the complementary fact: genuine auxiliary parameters still produce correlated body operators. Their genuineness is not a license to separate arbitrary words or source corrections as independent coefficients.

## Remaining compound mechanism

The constant-rank geometry of the repaired chain now has a complete actual compound reduction: the even block is invertible throughout the nonzero-node subfamily, the raw kernel is exactly (7), and each triangular inverse can be expressed through the graded resolvents above. Their composition defects pass through the actual middle primitive space.

What is still missing is a rank theorem for the full star operator (7), or an exact reduction of its moving-kernel equations to the established body word detectors. Neither the distinctness of the nodes nor the rank-$s+1$ defect alone proves such a theorem. The Hermite-interpolation structure of the same-net Pfaffian algebra is retained separately in [the interpolation model](compound-bundle-interpolation.md) and may constrain the residual pairing, but no independent-block replacement is made here.

No body-compound injection, full eta budget, or all-dimension RC conclusion follows yet.
