# Sixth-chaos mixed current bound

Status: the sixth Gaussian chaos of the top Clifford-degree trace $\operatorname{Tr}_{\rm aux}(EB)$ has operator norm $O_{L^2}(L^{-5/2})$ whenever $B$ is a cubic block current with the established $O_{L^p}(L^{-3/2})$ block norm. In particular this closes the top-degree $E^2$, $EH^3$, and $E[H,C]$ terms in the sixth-current Hessian decomposition. The proof uses independent Gaussian polarization and a sparse quartet frame, retaining all spin-operator norms. It does not by itself control the lower Clifford degree-eight part of the sixth chaos or the fourth Gaussian chaos. The derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. The [top-degree Hessian identity](sixth-chaos-hessian.md) provides the algebraic setting and the bound on $P_6E$ from the supplied third Jacobian.

## Input and notation

Write $M=\binom L4$, $G=M^{-1/2}\sum_Ig_I\Gamma_I$, and

$$
d_i=\partial_iG,\qquad x_i=[G,d_i],\qquad
H_{ij}=\partial_jd_i,\qquad
C_{ij}=[G,H_{ij}],\qquad E_{ij}=[G,C_{ij}].
$$

Define the third and fourth exterior derivatives

$$
T_{ij,k}=\partial_kH_{ij},\qquad
F_{ij,kl}=\partial_lT_{ij,k}.
$$

Each $T_{ij,k}$ is a real linear Clifford polynomial and each $F_{ij,kl}$ is a real scalar. If $i,j,k,l$ are distinct, then

$$
F_{ij,kl}
=\frac{\epsilon_{ijkl}}{\sqrt M}g_{\{i,j,k,l\}},
\qquad
T_{ij,k}
=\frac1{\sqrt M}\sum_l\epsilon_{ijkl}g_{\{i,j,k,l\}}\gamma_l,
\tag{1}
$$

with fixed signs; repeated indices give zero.

The exact current identity is

$$
\boxed{\quad
P_6E_{ij}
=-2P_6\sum_k x_kT_{ij,k}
+4P_6\sum_{k,l}F_{ij,kl}d_kd_l.
\quad}
\tag{2}
$$

Indeed $C_{ij}=-2P_4\sum_kd_kT_{ij,k}$. Its omitted grade-two product can contribute only degree four after commutation with $G$, so it does not affect $P_6E$. Differentiate the retained product by $\operatorname{ad}_G$, and use $[G,T_{ij,k}]=-2\sum_lF_{ij,kl}d_l$.

The existing estimates supply, for every fixed positive moment order,

$$
\|d_{\rm col}\|=\|d_{\rm row}\|=O_{L^p}(1),
\qquad
\|x_{\rm col}\|=\|x_{\rm row}\|=O_{L^p}(L^{-1/2}),
\tag{3}
$$

and

$$
\|H\|=O_{L^p}(L^{-1/2}),\quad
\|C\|=O_{L^p}(L^{-1}),\quad
\|P_6E\|=O_{L^p}(L^{-3/2}).
\tag{4}
$$

The last estimate is obtained directly from the third Jacobian and
$P_6(\partial_jy_i)=P_6(E+4H^3-4CH-2HC)_{ij}$ in the Hessian note. It does not use the concentration result proved below.

Clifford projections on polynomials of bounded degree, including operator columns and block matrices, have dimension-independent completely bounded norms as established in [fourth-chaos-operator.md](fourth-chaos-operator.md).

## A general cubic block

Let $B(g)$ be a homogeneous cubic Gaussian polynomial taking values in $L\times L$ spin-operator blocks. Assume it has Clifford degree at most six and

$$
\|B\|_{L^p(\Pr;\mathrm{op})}\le C_pL^{-3/2}
\tag{5}
$$

for every fixed $p$ needed below. Then

$$
\boxed{\quad
\left\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(EB)\right\|_{L^2(\Pr;\mathrm{op})}
\le CL^{-5/2}.
\quad}
\tag{6}
$$

Here $\Pi_6$ projects Gaussian chaos and $P_{12}$ projects Clifford degree. Only $P_6E$ and $P_6B$ contribute at degree twelve. There is no assumption of independence between $E$ and $B$ in the diagonal expression.

The applications are $B=P_6E$, $P_6H^3$, and $P_6[H,C]$. Their bound (5) follows from (4), fixed-degree projection, and Hölder. This includes the square $\operatorname{Tr}_{\rm aux}E^2$.

## Elementary Gaussian decoupling

Let $\mathcal A(g_1,\ldots,g_6)$ be any separately linear operator-valued expression and let $A(g)=\mathcal A(g,\ldots,g)$. For six independent standard Gaussian coefficient vectors and $z=(g_1+\cdots+g_6)/\sqrt6$, conditional Gaussian Wick contraction gives

$$
\mathbb E[\mathcal A(g_1,\ldots,g_6)\mid z]
=6^{-3}\Pi_6A(z).
$$

The conditional off-diagonal covariances are $-\tfrac16I$; their contractions produce exactly the sixth Hermite tensor. Thus Jensen yields

$$
\|\Pi_6A\|_{L^2(\mathrm{op})}
\le6^3\|\mathcal A(g_1,\ldots,g_6)\|_{L^2(\mathrm{op})}.
\tag{7}
$$

This identity requires no comparison of independent-entry matrix laws. It is a finite-order Gaussian polarization identity.

Use the symmetric bilinear polarization of $x$ and symmetric trilinear polarization of $B$ for independent slots. Their moment bounds in (3), (5) persist up to absolute constants. For example, the trilinear polarization is a fixed signed sum of $B(\pm g_4\pm g_5\pm g_6)$ divided by $2^3 3!$; each argument is a Gaussian vector of variance three. Similarly,
$x^{(1,2)}=\tfrac14[x(g_1+g_2)-x(g_1-g_2)]$.
Homogeneity and the fixed-moment bounds therefore control these polarizations.

## Sparse fourth-derivative slot

Consider the second term in (2) multiplied by the independently polarized $B^{(4,5,6)}$. After decoupling, condition on all fields except the one appearing in $F^{(1)}$. The expression before its final Clifford projection is a Gaussian series whose coefficient at quartet $I$ is

$$
A_I=\frac1{\sqrt M}
\sum_{\{i,j,k,l\}=I}\epsilon_{ijkl}
d_k^{(2)}d_l^{(3)}B_{ji}^{(4,5,6)}.
\tag{8}
$$

There are at most $24$ terms. Put $D_s=\|d^{(s)}_{\rm col}\|=\|d^{(s)}_{\rm row}\|$ and $b=\|B^{(4,5,6)}\|$. Finite-term Cauchy–Schwarz, followed by positive extension of the index sums, gives both Gaussian variance bounds

$$
\begin{aligned}
\left\|\sum_IA_I^\dagger A_I\right\|,
\quad
\left\|\sum_IA_IA_I^\dagger\right\|
&\le\frac{CL}{M}D_2^2D_3^2b^2.
\end{aligned}
\tag{9}
$$

For the column orientation, sum $k,l$ using the two current columns and then use
$\sum_{ij}B_{ji}^\dagger B_{ji}\le Lb^2I$.
For the row orientation, sum the $B_{ji}B_{ji}^\dagger$ first and then the two current rows. This treats both orientations without cycling an operator-valued auxiliary trace.

By (3), (5), and Hölder, the expectation of the right side is $O(L^{-6})$. Conditional Gaussian matrix-series concentration costs only $\log(2d)=O(L)$ for spin dimension $d=2^{L/2}$, so

$$
\mathbb E\left\|\sum_Ig_I^{(1)}A_I\right\|^2=O(L^{-5}).
\tag{10}
$$

The bounded Clifford projection and (7) preserve this scale.

## Sparse third-derivative slot

For the first term in (2), condition instead on the Gaussian field in $T^{(3)}$. The coefficient at a quartet is

$$
A_I=\frac1{\sqrt M}
\sum_{\{i,j,k,a\}=I}\epsilon_{ijka}
x_k^{(1,2)}\gamma_aB_{ji}^{(4,5,6)}.
\tag{11}
$$

Again there are at most $24$ terms. Let
$X=\|x^{(1,2)}_{\rm col}\|=\|x^{(1,2)}_{\rm row}\|$.
The two variance orientations obey

$$
\left\|\sum_IA_I^\dagger A_I\right\|,
\quad
\left\|\sum_IA_IA_I^\dagger\right\|
\le\frac{CL^2}{M}X^2b^2.
\tag{12}
$$

In the column orientation, sum $k$ through the current square, then sum the free Majorana label $a$ at cost $L$, and use the $L$-factor bound for all entries of $B$. In the row orientation, sum the entries of $B$ first, then $a$, then the current row. The Majoranas are unitaries throughout.

Here $X^2=O_{L^p}(L^{-1})$ and $b^2=O_{L^p}(L^{-3})$. The expectation of (12) is again $O(L^{-6})$, so the same Gaussian series bound gives (10). Combining the two terms proves (6).

No factor of $L$ is hidden in the number of quartet placements: their number is fixed. The auxiliary $L$ factors in (9), (12) are explicit and are exactly offset by the Jacobian/current scales.

## Consequence and remaining term

In particular,

$$
\boxed{\quad
\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}E^2\|_{L^2(\mathrm{op})},
\quad
\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(EH^3)\|_{L^2(\mathrm{op})},
\quad
\|\Pi_6P_{12}\operatorname{Tr}_{\rm aux}(E[H,C])\|_{L^2(\mathrm{op})}
=O(L^{-5/2}).
\quad}
$$

The argument does not replace a scalar disorder mean by operator concentration. It estimates the actual highest chaos by exposing one independent sparse Gaussian slot after an exact finite-order decoupling.

These estimates close the $E$-containing top-degree terms in [sixth-chaos-hessian.md](sixth-chaos-hessian.md). The lower Clifford-degree components and lower Gaussian chaoses are handled separately in the [completed uniform concentration theorem](sixth-current-concentration.md).
