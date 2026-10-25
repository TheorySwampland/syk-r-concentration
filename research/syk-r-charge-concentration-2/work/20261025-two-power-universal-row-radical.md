# Vanishing of the universal two-power row radical

Date: 2026-10-25. Author: Lacia research team.

Status: the intersection of the kernels of all actual linear row tests is zero, uniformly for distinct nonzero weights. This does not prove injectivity of any single row test. The proof uses the existing rational-normal-curve dimension theorem with a new effectiveness argument for a linear multiplier.

The [unit entry](../ENTRY.md) governs this bounded follow-up. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Use the notation of the [explicit operator note](20261025-two-power-kernel-operator.md): $n=3s+3$, $\dim W=2n$, $L=\sum_i z_i$, $A=\sum_i\lambda_i z_i$, $D=L^s$, and $\alpha=A^{s+1}$, with $s\ge1$ and distinct nonzero $\lambda_i$. Put

$$
M=(D:E^{2s+3}\longrightarrow E^{4s+3})^{-1},
\qquad J(v)=M(\alpha v).
$$

For $[u]\in\mathcal K_0$, let $b$ be the unique companion with $\alpha u=Db$. The actual row test is

$$
\mathsf L_\beta([u])=\alpha M(\beta u)-\beta b.
$$

Then

$$
\boxed{
\bigcap_{\beta\in E^{2s+3}}\ker\mathsf L_\beta=0,
\qquad
\bigcap_{\beta\in E^{2s+3}}\ker\Phi_\beta=0.
}
\tag{1}
$$

The second identity follows from the first by the isomorphism $\overline R_s:E^{2s-2}\to\mathcal K_0$. By the retained tensor pairing, the first is equivalent to the following assertion:

$$
uJ(v)=bv\text{ for every }v\in E^{2s+1}
\quad\Longrightarrow\quad u\in\mathbb CL^s.
\tag{2}
$$

Indeed, $uJ(v)-bv$ has degree $4s+3$, complementary to the freely varying coefficient $\beta$ of degree $2s+3$.

## Linear quotient lemma

Let

$$
T_m=\mathbb C[z_1,\ldots,z_m]/(z_i^2),\qquad
L_0=\sum_i z_i,\qquad L_\mu=\sum_i\mu_i z_i,
\qquad B=T_m/(L_0),
$$

where the $\mu_i$ are distinct. If $r\ge0$ and $m\ge3r+3$, then

$$
\boxed{L_\mu:B_r\longrightarrow B_{r+1}\text{ is injective}.}
\tag{3}
$$

The [Gaudin quotient-power note](gaudin-quotient-power-rank.md) proves rank uniformity for every positive power, but states its dimension criterion only for powers at least two. Thus its criterion cannot be applied directly here. The following argument supplies the needed linear case.

For $r=0$, (3) is immediate because distinct weights make $L_\mu$ nonzero modulo $L_0$. Hence assume $r\ge1$ and set $k=r+1$ and $N=m-2$. The same curve realization and apolarity as in that note identify the quotient by $L_\mu$ in degree $k$ with degree-$k$ forms on $\mathbb P^N$ having multiplicities

$$
(r^m,r+1)
\tag{4}
$$

at $m+1=N+3$ distinct points on a rational normal curve. In the theorem's notation the untruncated curve parameter is

$$
k_C=3r+3-m\le0,
\qquad k_C^+=\max(k_C,0)=0.
$$

Non-redundancy requires each assigned multiplicity to be at least the untruncated $k_C$, which holds. The exceeding number is exactly zero: there are $N+3$ points, so the denominator in the definition of $k_C$ is one and the allowed exceeding-number set is $\{0\}$. The dimension formula uses $k_C$, while $k_C^+$ describes the actual base multiplicity; these must not be interchanged.

To prove effectiveness, project the curve from the last point to $\mathbb P^{m-3}$. Since $m-3\ge2r$, a nonzero Hankel determinant of size $r+1$ exists in standard coordinates on the projected curve. It has degree $r+1$ and multiplicity at least $r$ along that curve. Its cone from the last point has multiplicity $r+1$ at the vertex and at least $r$ at the other marked points. This proves effectiveness.

The [Laface–Postinghel–Santana Sánchez theorem](https://arxiv.org/html/2205.04184#S2.Thmtheorem2.1), in the precise form recorded in the Gaudin note, therefore applies. Its summand here is

$$
(-1)^{a+\epsilon}\binom ma
\binom{N+k-t(m-2r)-2a-\epsilon}{N},
\qquad \epsilon\in\{0,1\}.
\tag{5}
$$

Every term with $t\ge1$ is zero because $k-(m-2r)=3r+1-m<0$. For $t=0$, a nonzero term has $2a+\epsilon\le k$, which implies the theorem's subset bound $a+\epsilon\le N$. Thus summing all $a$ and $\epsilon$ gives

$$
\dim(B/(L_\mu))_{r+1}=b_{r+1}-b_r,
\qquad b_j=\binom mj-\binom m{j-1}.
\tag{6}
$$

The multiplication exact sequence proves (3). The curve realization works at every distinct configuration, so no further genericity or positivity is required.

## Singleton test

The space defined by the left condition of (2) is invariant under the diagonal torus in the product of the pairwise $\operatorname{SL}_2$ groups. It therefore decomposes into singleton sectors. Fix one sector with $2a$ singleton pairs, $0\le a\le s$. After fixing its singleton choices, write its source and companion as the common singleton monomial times Boolean polynomials $u$ and $b$ of paired degrees

$$
j=s-a,\qquad j+1,
$$

on the remaining $n-2a$ indices. This temporarily reuses $u,b$ for their paired polynomials.

Choose $v$ with $2s+1$ singleton pairs: opposite singleton choices on the fixed $2a$ pairs, and arbitrary singleton choices on another $2s+1-2a$ pairs. Let $U$ be the remaining pair indices. Then $|U|=s+2$, and every such subset of the indices outside the fixed singleton pattern is available. Put $\mu_i=\lambda_i^{-1}$ and $\lambda_U=\prod_{i\in U}\lambda_i$. Direct coefficient comparison in $DJ(v)=\alpha v$ gives

$$
J(v)=vB_U,\qquad
B_U=\lambda_U\sum_{i\in U}
\left(\sum_{h\in U}\mu_h-(s+1)\mu_i\right)z_i.
\tag{7}
$$

For verification, on a subset $U\setminus\{h\}$ of size $s+1$, the coefficient of $L^sB_U$ is $s!$ times the sum of its displayed coefficients, which is $(s+1)!\lambda_{U\setminus\{h\}}$, the coefficient of $A^{s+1}$.

Projecting $uJ(v)=bv$ onto the component with full pairs on the original $2a$ singleton indices and the chosen singletons on the other indices yields

$$
b|_U=(u|_U)B_U.
\tag{8}
$$

Fix a subset $S$ of size $j+1$ outside the original singleton pattern and write $U=S\sqcup J$, where $|J|=a+1$. Set

$$
U_S=\sum_{i\in S}u_{S\setminus\{i\}},\qquad
V_S=\sum_{i\in S}\mu_i u_{S\setminus\{i\}},\qquad
C_S=\left(\sum_{i\in S}\mu_i\right)U_S-(s+1)V_S.
$$

The coefficient of $z_S$ in (8) is exactly

$$
\frac{b_S}{\lambda_S}
=\lambda_J\left(C_S+\left(\sum_{i\in J}\mu_i\right)U_S\right).
\tag{9}
$$

If $a\ge1$, fix a subset $H$ of size $a$ and put $J=H\sqcup\{h\}$. Varying $h$ between two available indices and using distinctness of the $\lambda_h$ in (9) gives

$$
C_S+\left(\sum_{i\in H}\mu_i\right)U_S=0.
$$

Varying $H$ by one index then gives $U_S=C_S=0$. There are enough available indices: outside $S$ and the original singleton pattern there are $2s+2-a\ge a+2$. Thus $U_S=0$ for every $S$, which says $L_0u=0$. Boolean Lefschetz is injective in degree $j=s-a$ on $n-2a=3s+3-2a$ variables, so $u=0$. Every nonzero singleton sector has been eliminated.

## Paired descent

For $a=0$, the set $J$ in (9) is a singleton. Varying it gives $C_S=0$. Define the Boolean derivation

$$
N_\mu=\sum_i\mu_i z_i\partial_i,
\qquad L_\mu=\sum_i\mu_i z_i.
$$

The equations $C_S=0$ are precisely

$$
L N_\mu u=sL_\mu u.
\tag{10}
$$

More generally, suppose a degree-$r$ Boolean polynomial $u_r$ satisfies $L N_\mu u_r=rL_\mu u_r$, with $1\le r\le s$. Reducing modulo $L$ and applying (3), since $n=3s+3\ge3r+3$, gives $u_r=L u_{r-1}$. The derivation identity $N_\mu(Lu_{r-1})=L N_\mu u_{r-1}+L_\mu u_{r-1}$ then yields

$$
L\bigl(L N_\mu u_{r-1}-(r-1)L_\mu u_{r-1}\bigr)=0.
$$

Boolean Lefschetz permits cancellation of this outer $L$ in degree $r$. Repeating from $r=s$ down to zero proves $u=cL^s$. Together with the singleton test, this proves (2) and hence (1).

## Scope

Every nonzero class in the special-family kernel is detected by at least one actual coefficient $\beta$. Equivalently, the images of all transposes $Q_\beta$ together span $E^{4s+8}$. These are statements with a coefficient that may depend on the class being tested. They do not imply that one $\Phi_\beta$ is injective, that one $Q_\beta$ is surjective, or that the constrained family meets the required balanced open. Those remain separate obstacles to a constant-kernel or RC conclusion.
