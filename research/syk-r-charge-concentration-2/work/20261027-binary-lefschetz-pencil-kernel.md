# Critical kernel for a binary Lefschetz pencil

Date: 2026-10-27. Author: Lacia research team.

Status: every critical coefficient that is a binary form in the retained Lefschetz form and one additional two-form has reduced primitive kernel dimension at least $s$. This includes squarefree binary forms with $s+1$ distinct factors and sums of powers whose linear span contains the retained Lefschetz form. The argument is complete below and awaits independent review. Two powers genuinely independent modulo the retained Lefschetz form remain outside this obstruction.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. This result is distinct from the [repeated-factor obstruction](20261027-diagonal-repeated-factor-kernel.md): no bound on the number of distinct factors is imposed.

## Statement

Let

$$
s\ge1,\qquad n=3s+3,\qquad
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad
L=\sum_i z_i.
\tag{1}
$$

Take any linear form $A\in(T_n)_1$ and any homogeneous binary polynomial $F(X,Y)$ of degree $s+1$. Set $\alpha=F(L,A)$. Then

$$
\boxed{
\dim\ker\left[
\alpha:(T_n)_s/\mathbb CL^s
\longrightarrow (T_n)_{2s+1}/L^s(T_n)_{s+1}
\right]\ge s.
}
\tag{2}
$$

The same bound holds for the full exterior primitive map. If $W$ is symplectic of dimension $6s+6$, $L\in\Lambda^2W$ is its symplectic form, $A\in\Lambda^2W$ is arbitrary, and $\alpha=F(L,A)$, then

$$
\boxed{
\dim\ker\left[
\alpha:\Lambda^{2s}W/\mathbb CL^s
\longrightarrow
\Lambda^{4s+2}W/(L^s\Lambda^{2s+2}W)
\right]\ge s.
}
\tag{3}
$$

In particular, a generic binary form in $L,A$ cannot witness critical primitive injection, even when every one of its $s+1$ factors is distinct. A coefficient $A^{s+1}+B^{s+1}$ is covered whenever $B\in\langle L,A\rangle$.

## Lowering identity

First work in the Boolean algebra. Write

$$
A=\sum_i\lambda_i z_i,\qquad
Z=\sum_i\lambda_i^2z_i,\qquad
a=\sum_i\lambda_i,\qquad
\Lambda=\sum_i\partial_i,
\tag{4}
$$

where $\partial_i$ is Boolean lowering. For $0\le j\le s-1$, put

$$
r_j=2s+2-j,\qquad P_j=L^jA^{r_j}\in(T_n)_{2s+2}.
$$

The exact commutator formula is

$$
\boxed{
\Lambda P_j
=j(j-s)L^{j-1}A^{r_j}
+r_j a L^jA^{r_j-1}
-r_j(r_j-1)ZL^jA^{r_j-2}.
}
\tag{5}
$$

When $j=0$, the first term is omitted. To verify (5), first use

$$
\Lambda A^r=raA^{r-1}-r(r-1)ZA^{r-2}.
$$

Commuting lowering through $L^j$ adds

$$
j(n-2r-j+1)L^{j-1}A^r.
$$

For $r=r_j$ and $n=3s+3$, its coefficient is $j(j-s)$, as claimed.

Every expression (5) belongs to $L^s(T_n)_{s+1}$. Indeed, Boolean Lefschetz gives an isomorphism

$$
L^{s+1}:(T_n)_{s+1}\xrightarrow{\sim}(T_n)_{2s+2},
$$

and on this source degree

$$
\Lambda L^{s+1}v
=L^s\bigl(L\Lambda+(s+1)\operatorname{id}\bigr)v.
\tag{6}
$$

Thus lowering any degree-$2s+2$ form produces an element of the required retained image.

## Truncated binary division

Write

$$
F(X,Y)=\sum_{k=0}^{s+1}f_kX^kY^{s+1-k},
\qquad f_0\ne0,
$$

and choose $g_0,\ldots,g_{s-1}$ by

$$
\left(\sum_{k=0}^{s+1}f_kt^k\right)
\left(\sum_{k=0}^{s-1}g_kt^k\right)
\equiv1\pmod{t^s}.
\tag{7}
$$

In particular, $g_0=f_0^{-1}$. For a binary homogeneous polynomial $Q(X,Y)$ of degree $d\ge2s$, define

$$
\mathcal D_FQ
=\left[
Y^{-(s+1)}Q(X,Y)
\sum_{k=0}^{s-1}g_kX^kY^{-k}
\right]_{\deg_X<s}.
\tag{8}
$$

Although (8) is written using Laurent notation, its value is an ordinary homogeneous polynomial of degree $d-s-1$. Every retained monomial has $X$ exponent at most $s-1$, and hence $Y$ exponent at least $d-2s\ge0$. Equation (7) gives the polynomial congruence

$$
F\mathcal D_FQ\equiv Q\pmod{X^s}.
\tag{9}
$$

This is formal binary-polynomial division; it does not invert $A$ inside the Boolean algebra.

For $0\le j\le s-1$, define the degree-$s$ polynomial in three independent variables $X,Y,Z$ by

$$
\begin{aligned}
U_{F,j}(X,Y,Z)
={}&\mathcal D_F\left(
j(j-s)X^{j-1}Y^{r_j}
+r_jaX^jY^{r_j-1}
\right)\\
&-r_j(r_j-1)Z\mathcal D_F\left(X^jY^{r_j-2}\right).
\end{aligned}
\tag{10}
$$

Again the first term involving $j$ is omitted at $j=0$. The argument of the first division has degree $2s+1$, and the argument of the second has degree $2s$, so both divisions are valid. Put $u_{F,j}=U_{F,j}(L,A,Z)\in(T_n)_s$. Equations (5) and (9) imply

$$
F(L,A)u_{F,j}-\Lambda P_j\in L^s(T_n)_{s+1}.
\tag{11}
$$

Together with (6), this proves that every $u_{F,j}$ belongs to the actual paired kernel for the same coefficient $F(L,A)$.

## Independence

The coefficient of $Z$ in (10) is

$$
-r_j(r_j-1)
\sum_{k=0}^{s-1-j}g_kX^{j+k}Y^{s-1-j-k}.
\tag{12}
$$

As $j$ ranges from $0$ to $s-1$, these are a triangular basis of the binary forms of degree $s-1$: the coefficient of $X^jY^{s-1-j}$ is the nonzero number $-r_j(r_j-1)g_0$. Consequently

$$
U_{F,0},\ldots,U_{F,s-1},X^s
\quad\text{are linearly independent in }\mathbb C[X,Y,Z]_s.
\tag{13}
$$

We now retain this independence after evaluation. If the weights $\lambda_i$ are pairwise distinct, then

$$
\boxed{
\mathbb C[X,Y,Z]_s\longrightarrow(T_n)_s,
\qquad Q\longmapsto Q(L,A,Z),
\quad\text{is injective}.
}
\tag{14}
$$

To prove this, choose $s$ disjoint triples of variables, using $3s\le n$ indices. On each triple the three coefficient vectors of $L,A,Z$ form a Vandermonde matrix with rows $(1,\lambda_i,\lambda_i^2)$, and hence span $\mathbb C^3$. The coefficient of a squarefree monomial selecting one variable from each triple in $Q(L,A,Z)$ is $s!$ times the symmetric polarization of $Q$ evaluated on the corresponding coefficient vectors. If the evaluated Boolean form is zero, all these polarization values vanish. Multilinearity and the spanning property in every triple make the polarization zero on $(\mathbb C^3)^s$. Therefore $Q=0$, proving (14).

Equations (13)--(14) show that $u_{F,0},\ldots,u_{F,s-1}$ are independent modulo $\mathbb CL^s$. Thus (2) holds explicitly for every pairwise-distinct weight tuple and every $F$ with $f_0\ne0$.

The multiplication matrix defining (2) has polynomial entries in the weights and the coefficients of $F$. The condition that its kernel dimension be at least $s$ is closed. It contains the preceding dense open in this irreducible parameter space, and therefore contains every parameter tuple. This proves (2) without either restriction.

## Power specialization

The construction is consistent with the known full power kernel. If $F(X,Y)=Y^{s+1}$, all terms of (5) are already divisible by $A^{s+1}$ as formal polynomials. The [explicit power-kernel operator](20261025-two-power-kernel-operator.md) satisfies

$$
A^{s+1}R_sw=-\frac{\Lambda A^{s+3}w}{(s+2)(s+3)}.
$$

Hence the vectors (10) specialize to

$$
u_{F,j}=-(s+2)(s+3)R_s\left(L^jA^{s-1-j}\right).
\tag{15}
$$

For a general binary $F$, (10) transports these $s$ directions by actual truncated division while keeping the same retained equation. It does not identify the entire kernel with this subspace.

## Exterior extension

For arbitrary $A\in\Lambda^2W$, let $\Lambda$ be symplectic contraction and define

$$
a=\Lambda A,\qquad
Z=-\frac12[[\Lambda,A],A](1)\in\Lambda^2W.
\tag{16}
$$

Multiplication operators are understood in the commutator. Contraction is second-order on the exterior algebra, so its double commutator with two even multiplication operators is multiplication. Thus $[[\Lambda,A],A]$ is multiplication by $-2Z$, and the formula for $\Lambda A^r$ preceding (6) remains valid. The symplectic Lefschetz relation gives (5)--(6) with Boolean degree replaced by half the exterior degree. Therefore the same polynomials (10) always give actual exterior kernel vectors wherever $f_0\ne0$.

At a diagonal form $A=\sum_i\lambda_ie_if_i$ with distinct weights, (16) is precisely $Z=\sum_i\lambda_i^2e_if_i$, and the proof (12)--(14) gives $s$ independent reduced exterior kernel vectors. Their independence persists on a nonempty open of the full irreducible parameter space $\Lambda^2W\times\mathbb C[X,Y]_{s+1}$. The closed condition that the full multiplication matrix have kernel dimension at least $s$ then extends to every parameter tuple, proving (3). No simultaneous diagonalization assertion is needed for this continuation.

## Independent-power normal map

Here is the exact remaining normal map for two genuinely independent full powers. This reduction does not prove its rank. Put $p=s+1$, so $n=3p$, and work in the Boolean algebra with

$$
A=\sum_i a_i z_i,\qquad B=\sum_i b_i z_i,
\qquad A_2=\sum_i a_i^2z_i,\qquad B_2=\sum_i b_i^2z_i,
\qquad M=\sum_i a_ib_i z_i.
$$

Assume the $a_i$ are pairwise distinct and nonzero, and let $R_s:(T_n)_{p-2}\to(T_n)_{p-1}$ be the explicit power-kernel parametrization used in (15). The first normal map of the shared-source pencil $C_{A^p}+tC_{B^p}$ at $t=0$ is

$$
\boxed{
N_B:(T_n)_{p-2}\longrightarrow\mathcal Q,
\qquad w\longmapsto[B^pR_sw],
\qquad
\mathcal Q=
\frac{(T_n)_{2p-1}}
{L^{p-1}(T_n)_p+A^p(T_n)_{p-1}}.
}
\tag{17}
$$

Boolean top pairing identifies its dual target with the actual intersection

$$
\boxed{
\mathcal H=\mathcal Q^*
=\ker\bigl(\Lambda:(T_n)_{p+1}\to(T_n)_p\bigr)
\cap\ker\bigl(A^p:(T_n)_{p+1}\to(T_n)_{2p+1}\bigr).
}
\tag{18}
$$

Indeed, the annihilator of $L^{p-1}(T_n)_p$ in this complementary degree is the primitive space $\ker\Lambda$, by Lefschetz decomposition. The other summand in the denominator of (17) gives precisely the second annihilator in (18).

Set $H_A=[\Lambda,A]$, $H_B=[\Lambda,B]$, and $c=(p+1)(p+2)$. The transpose of the power-kernel operator is

$$
cR_s^\vee=p(p+1)A_2+pAH_A-A^2\Lambda.
$$

Moving these operators through $B^p$, using $[H_A,B]=-2M$ and $\Lambda v=0$ for $v\in\mathcal H$, gives

$$
\boxed{
N_B^\vee v
=\frac p c B^{p-2}
\left[
(p+1)B^2A_2+(p-1)A^2B_2-2pABM
+AB^2H_A-A^2BH_B
\right]v,
\qquad v\in\mathcal H.
}
\tag{19}
$$

The first-order operators in brackets act on $v$ before multiplication by their preceding factors. For verification, use

$$
H_AB^p=B^pH_A-2pB^{p-1}M,
\qquad
\Lambda B^pv=pB^{p-1}H_Bv-p(p-1)B^{p-2}B_2v.
$$

Substitution into $R_s^\vee B^pv$ yields (19) term by term. Thus injection of (17) is equivalent to the precise surjectivity condition

$$
\boxed{N_B^\vee:\mathcal H\longrightarrow(T_n)_{2p+2}\text{ is surjective}.}
\tag{20}
$$

If (20) holds for one pair $A,B$, splitting the source and target of $C_{A^p}$ into its kernel, image, and complementary spaces shows that $C_{A^p}+tC_{B^p}$ is injective for generic $t$: its induced first-order block on the initial kernel is exactly the injective normal map (17). This is a sufficient condition, not a necessary one; higher-order terms can matter when the first normal map has a kernel.

No surjectivity proof for (20) was obtained, including for the structured independent choice $B=A_2$. The two annihilator conditions in (18) and the repeated occurrence of the same $B$ in (19) are essential. Replacing them by an unconstrained source or independent coefficient entries would change the problem.

## Scope

The obstruction covers arbitrary binary forms in the retained Lefschetz form and one additional two-form. It therefore rules out a sum $A^{s+1}+B^{s+1}$ when $L,A,B$ are linearly dependent, even if the two summands are distinct and their binary sum is squarefree.

For linearly independent $L,A,B$, the proposed sum of two full powers is not a binary form in $L$ and one additional form. Neither the division in (8) nor the present kernel construction applies to that case. Generic critical paired injection for such genuinely independent powers, and the RC statement, remain unresolved.
