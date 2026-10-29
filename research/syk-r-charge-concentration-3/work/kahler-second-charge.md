# The next interior charge of the Kähler body

Date: 2026-10-28. Status: the full scalar Tor strand, its exact Schur intersection, its dimension identity, and its constrained cycle recurrence below are proved. Surjectivity of the actual middle map is not proved. The scalar calculation is not substituted for a compound-factor calculation.

The unit [entry](../ENTRY.md) was reread in full. The actual ternary cycle and Pfaffian vector are those of [spin-cycle-net.md](spin-cycle-net.md). The full common-complex-structure body action and physical grading are retained from [kahler-body-parabolic.md](kahler-body-parabolic.md). Work is on the accepted genuine positive-cycle open where the first-charge matrix F is invertible; the earlier witness is not rederived. No finite parameter enumeration or numerical rank computation is used.

## The full scalar strand

Put

$$
q=2h+1,\qquad L=2h+2,\qquad h\ge2,
\qquad Z=V\oplus Y,\quad\dim V=\dim Y=L.
$$

The three actual $(1,1)$ body forms act through
$S=\mathbb C[x_1,x_2,x_3]$, with S generators of physical degree two. Let $A=S/(P)$ be the scalar Pfaffian algebra of the genuine cycle net. Its actual Buchsbaum--Eisenbud resolution has physical shifts

$$
0\longrightarrow S(-4h-2)
\xrightarrow{P}S(-2h-2)\otimes U
\xrightarrow{\Omega}S(-2h)\otimes U^*
\xrightarrow{P^{\mathsf T}}S\longrightarrow A\longrightarrow0.
\tag{1}
$$

Fix charge $\delta=L-4$ and total physical degree $D=4h+4=2L$. The entire strand after actual body substitution is

$$
\boxed{
0\longrightarrow\mathcal I_h
\xrightarrow{\ d_3=P(B)\ }
U\otimes\Lambda^{L-2}V\otimes\Lambda^2Y
\xrightarrow{\ d_2=\Omega(B)\ }
U^*\otimes\Lambda^{L-1}V\otimes\Lambda^3Y
\longrightarrow0,}
\tag{2}
$$

where

$$
\mathcal I_h=\Lambda^hV\otimes\Lambda^{2-h}Y.
\tag{3}
$$

An exterior power of negative degree is zero. Formula (3) retains the incoming body-degree-two term, rather than discarding it at the smallest allowed h. The final degree-zero resolution term vanishes in this charge: it would require holomorphic degree $3h+1>L$.

Consequently the actual graded Tor groups in this strand are

$$
\operatorname{Tor}_3=\ker d_3,\qquad
\operatorname{Tor}_2=\ker d_2/\operatorname{im}d_3,
\qquad\operatorname{Tor}_1=\operatorname{coker}d_2.
\tag{4}
$$

All Tor symbols in this note mean this fixed scalar, charge, and physical-degree component.

## The minuscule fourth exterior power

Choose a volume on V and set $X=V^*$. Complementing the V occupation identifies the entire charge $L-4$ sector, up to its fixed determinant line, with

$$
\Lambda^4(X\oplus Y).
$$

Its five actual bidegree layers are

$$
\Lambda^4X,\quad\Lambda^3X\otimes Y,\quad
\Lambda^2X\otimes\Lambda^2Y,\quad
X\otimes\Lambda^3Y,\quad\Lambda^4Y.
\tag{5}
$$

If the number of X factors is u, the original physical body degree is $L+4-2u$. Thus the two middle terms of (2) correspond to u equal to 2 and 1, respectively. This is the literal minuscule $\Lambda^4$ model, with its actual three-plane of nilradical operators; its exterior degree four is not the original body degree.

Write the body matrices as $B_j:X\to Y$ and the scalar alternating matrices as $A_j:U\to U^*$, so that $\Omega(x)=\sum_jx_jA_j$. Fix the complement signs so that body multiplication is $\sum_{a,b}(B_j)_{ba}y_b\wedge\iota_{x_a}$. The actual middle map is then

$$
\boxed{
d_2\bigl(u\otimes(\xi\wedge\eta)\otimes\omega\bigr)
=\sum_{j=1}^3 A_ju\otimes
\left(\xi\otimes(B_j\eta\wedge\omega)
-\eta\otimes(B_j\xi\wedge\omega)\right),}
\tag{6}
$$

for $\xi,\eta\in X$ and $\omega\in\Lambda^2Y$. No action on one distinguished tensor factor replaces (6).

## An exact Schur intersection using the accepted first-charge isomorphism

Let

$$
F=\sum_{j=1}^3A_j\otimes B_j:
U\otimes X\xrightarrow{\sim}U^*\otimes Y
\tag{7}
$$

be the accepted invertible first-charge matrix on the stated open. Define

$$
\mathsf A_F(u\otimes\xi\wedge\eta)
=\sum_jA_ju\otimes
(\xi\otimes B_j\eta-\eta\otimes B_j\xi),
$$

$$
E_F=\operatorname{im}\mathsf A_F
\subseteq U^*\otimes X\otimes Y.
\tag{8}
$$

The map $\mathsf A_F$ is injective: it is the alternating inclusion in the two X factors followed, after reordering, by $\mathrm{id}_X\otimes F$. Equation (6) factors exactly as

$$
d_2=(\mathrm{id}_{U^*\otimes X}\otimes\wedge_Y)
\circ(\mathsf A_F\otimes\mathrm{id}_{\Lambda^2Y}).
\tag{9}
$$

Let

$$
\mathsf S_{21}Y=\ker\left(Y\otimes\Lambda^2Y
\xrightarrow{\wedge}\Lambda^3Y\right)
$$

be the actual Schur-kernel subspace. Inside
$U^*\otimes X\otimes Y\otimes\Lambda^2Y$, equations (8)--(9) give

$$
\boxed{
\ker d_2\simeq
(E_F\otimes\Lambda^2Y)
\cap(U^*\otimes X\otimes\mathsf S_{21}Y).}
\tag{10}
$$

The incoming subspace must still be divided out. Under this identification it is exactly
$(\mathsf A_F\otimes1)(\operatorname{im}P(B))$, and is contained in the intersection by the literal identity $\Omega P=0$.

Likewise,

$$
\boxed{
\operatorname{Tor}_1\simeq
\frac{U^*\otimes X\otimes Y\otimes\Lambda^2Y}
{E_F\otimes\Lambda^2Y+
U^*\otimes X\otimes\mathsf S_{21}Y}.}
\tag{11}
$$

Thus surjectivity of $d_2$ is an actual sum-of-subspaces condition. The subspace $E_F$ is fixed by the same correlated $A_j,B_j$ as the original net. It is not a generic subspace, and invertibility of F does not by itself establish (11) is zero.

There is an equivalent dual obstruction. Apply the standard coalternation
$\Lambda^3Y^*\to Y^*\otimes\Lambda^2Y^*$, then $F^*$ on the U and first $Y^*$ factors, to
$T\in U\otimes X^*\otimes\Lambda^3Y^*$. The result lies in
$U^*\otimes X^*\otimes X^*\otimes\Lambda^2Y^*$. Such a T is in $\ker d_2^*$ exactly when that result is symmetric in its two $X^*$ factors. This gives a precise tensor obstruction with the repeated coefficients and the exterior constraints retained.

## The incoming Pfaffian map on the positive cycle open

Assume, as on the accepted genuine positive-cycle open, that every edge form $\ell_i(B)$ is Kähler. Every nonzero cycle Pfaffian $P_i(B)$ is then, up to its fixed volume sign, a product of h such forms.

The incoming map in (2) is injective. In fact, each $P_i(B)$ acts injectively on the entire body degree two. Its successive factors act in exterior degrees $2,4,\ldots,2h$, all strictly below $L=2h+2$. Wedge multiplication by each actual edge form is injective in those degrees by ordinary linear symplectic Lefschetz theory, since that edge form is nondegenerate. Their composition is therefore injective from $\Lambda^2Z$ to $\Lambda^LZ$. Restricting this actual injection to the charge in (3) proves the assertion; no mixed-product positivity theorem or scalar replacement of the middle map is used. If (3) is zero, injectivity is vacuous.

Thus, on this open,

$$
\boxed{\operatorname{Tor}_3=0,\qquad
\operatorname{rank}d_3=
r_h:=\binom Lh\binom L{2-h}.}
\tag{12}
$$

The binomial convention retains the whole incoming term without a finite-length rank test. Outside the positive-edge condition, the actual incoming map in (2) is still present; its rank is not replaced by (12) without that hypothesis.

## Uniform dimension identity

The two middle dimensions in (2) are

$$
q\binom L2^2,\qquad qL\binom L3.
$$

Their difference is

$$
q\left(\binom L2^2-L\binom L3\right)
=q\frac{L^2(L^2-1)}{12}.
$$

Consequently the actual strand, with its incoming image, satisfies

$$
\boxed{
\dim\operatorname{Tor}_2
=q\frac{L^2(L^2-1)}{12}
\dim\operatorname{Tor}_1-\operatorname{rank}d_3.}
\tag{13}
$$

On the positive cycle open, substitute $r_h$ from (12). In particular,

$$
\boxed{\dim\operatorname{Tor}_2
\ge q\frac{L^2(L^2-1)}{12}-r_h.}
\tag{14}
$$

The familiar dimension $L^2(L^2-1)/12$ is that of the $(2,2)$ Schur module, but (13) does not identify the actual kernel with a tensor product of that module. Such an identification would require additional information about F and (10).

## A constrained recurrence for the remaining cokernel

The remaining $\operatorname{Tor}_1$ can also be expressed using the actual cycle edges, without replacing rectangular maps by inverses. Exterior Frobenius duality identifies its dual with the kernel of the same cycle matrix acting on

$$
\mathcal V=V\otimes\Lambda^{L-3}Y,
\qquad
\mathcal W=\Lambda^2V\otimes\Lambda^{L-2}Y.
\tag{15}
$$

The i-th edge action is
$L_i=\ell_i(B)\wedge-:\mathcal V\to\mathcal W$.
It is injective on the positive-edge open: it is the restriction of the ordinary symplectic Lefschetz injection from exterior degree $L-2$ to degree L for that nonsingular two-form. Only this actual injection is used.

Choose any actual left inverse $Q_i$ of $L_i$, for example
$Q_i=(L_i^*L_i)^{-1}L_i^*$ with a fixed Hermitian inner product. Put

$$
R_i=Q_{i+1}L_i,\qquad
E_i=(1-L_{i+1}Q_{i+1})L_i.
\tag{16}
$$

The cycle row at vertex $i+1$ is precisely

$$
L_{i+1}v_{i+2}=L_iv_i.
$$

It is equivalent to both

$$
v_{i+2}=R_iv_i,\qquad E_iv_i=0.
\tag{17}
$$

Since q is odd, stepping by two visits every vertex. Let $i_a=2a\bmod q$, define $A_0=1$ and
$A_{a+1}=R_{i_a}A_a$ for $0\le a<q$, and put $M=A_q$. Then

$$
\boxed{
\operatorname{Tor}_1^*simeq
\left\{v\in\mathcal V:
(M-1)v=0,\quad E_{i_a}A_av=0\ (0\le a<q)\right\}.}
\tag{18}
$$

Every product is ordered. Every image condition is present. The resulting subspace is independent of the chosen left inverses because (17) is equivalent to the original row equations. Replacing (18) by the fixed space of M alone, or commuting the $R_i$, would discard genuine constraints.

## Remaining rank question

Equations (10)--(11) and (18) are exact descriptions of the still-uncomputed rank defect. Together with (12)--(14), they retain the complete scalar Tor quotient at the next interior charge, including the exceptional incoming support. They do not establish surjectivity of $d_2$ or a numerical value for its defect.

The ordinary compound $T=\Lambda^2\Omega$, the corrected factor map $K=T-\Omega c/h$, and the cofactor map $R_2=T-\Omega c/(h-1)$ are different polynomial maps. No rank or Tor conclusion for those maps is inferred from the scalar strand (2), from the first-charge invertibility of F, or from the Kähler positivity used to justify the explicit injections above.
