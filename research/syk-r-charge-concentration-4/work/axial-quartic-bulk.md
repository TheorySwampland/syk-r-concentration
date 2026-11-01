# The bulk quartic coefficient collapses on the leading kernel

Date: 2026-11-01. Status: the exact bulk coefficient and its complete cubic repair below have complete derivations; independent review is pending. This records the actual fourth obstruction on the complete preceding kernel at $|m|>3$, retaining the quotient by both preceding images. Its body rank and the exceptional auxiliary boundary remain unresolved.

The [entry](../ENTRY.md) was read in full. Retain the actual family and notation from [the quadratic Schur note](axial-star-schur.md), and the cubic coefficient from [the cubic normal note](axial-cubic-normal.md). The [symbolic path script](axial_quartic_bulk.py) keeps both $h$ and the bulk auxiliary index $m$ symbolic. No finite physical-parameter enumeration or numerical rank computation is used.

## The exact fourth coefficient

For $\mathscr K(t)=D+tT+t^2V$, let $P,Q$ denote the complete auxiliary central and complementary projections, and let $G=(D|_{\mathcal Q})^{-1}$, with every occurrence including the $Q$ projection. The exact order-four Schur coefficient is

$$
\boxed{
\mathscr S_4
=-PVGVP+PVGTGTP+PTGVGTP+PTGTGVP-PTGTGTGTP.}
\tag{1}
$$

Let $k=h(h+1)$ and define

$$
\begin{aligned}
a_m&=\frac{k\bigl(k-m(m-1)\bigr)}{4(m-1)},&
b_m&=\frac{k\bigl(k-m(m+1)\bigr)}{4(m+1)},\\
d_m&=\frac{k(k-2)m}{8},&
a_m^-&=\frac{k(h+m)(h+m-1)}{4(m-1)},\\
&&a_m^+&=\frac{k(h-m)(h-m-1)}{4(m+1)}.
\end{aligned}
\tag{2}
$$

Use the actual noncommuting body defects

$$
D_{xx}=X-A^2,\qquad D_{xz}=C-AB,\qquad
D_{zx}=C-BA,\qquad D_{zz}=Z_0-B^2.
\tag{3}
$$

For every bulk source $p_m=e_0\wedge e_m$ with $|m|>3$, substitution of the auxiliary ladder into (1) gives

$$
\boxed{
\begin{aligned}
\mathscr S_4p_m
={}&p_m\Bigl[
a_m(D_{zz}D_{xx}-D_{xz}^2)
+b_m(D_{zx}^2-D_{xx}D_{zz})
+d_m(B^2A^2-A^2B^2)\Bigr]\\
&+a_m^-p_{m-2}(D_{xx}D_{xz}-D_{zx}D_{xx})\\
&+a_m^+p_{m+2}(D_{xz}D_{zz}-D_{zz}D_{zx}).
\end{aligned}}
\tag{4}
$$

There are no other output indices. The auxiliary endpoint factors in $a_m^\pm$ retain the physical boundary $m=\pm h$ and the neighboring endpoint. Equation (4) makes no assertion about the exceptional central-star source indices $|m|\le3$.

For an explicit check of the noncommuting factorization, the coefficient of $p_{m-2}/a_m^-$ before introducing the defects is

$$
A^3B-A^2C-BA^3+BAX+CA^2-CX-XAB+XC.
\tag{5}
$$

Grouping (5) gives $(X-A^2)(C-AB)-(C-BA)(X-A^2)$, exactly the third term of (4). The coefficient of $p_{m+2}/a_m^+$ is

$$
AB^3-ABZ_0-B^3A+B^2C-CB^2+CZ_0+Z_0BA-Z_0C,
\tag{6}
$$

which is $(C-AB)(Z_0-B^2)-(Z_0-B^2)(C-BA)$. For the diagonal coefficient, the respective groups multiplying $a_m,b_m,d_m$ are

$$
\begin{aligned}
&-ABAB+ABC-B^2X+CAB-C^2-Z_0A^2+Z_0X+B^2A^2,\\
&A^2Z_0+BABA-BAC-CBA+C^2+XB^2-XZ_0-A^2B^2,\\
&B^2A^2-A^2B^2.
\end{aligned}
\tag{7}
$$

The first two lines of (7) are respectively $D_{zz}D_{xx}-D_{xz}^2$ and $D_{zx}^2-D_{xx}D_{zz}$. Thus no commuting substitution is hidden in (4).

## Restriction to the complete leading kernel

The exact primitive factorization is $D_{ij}=R_iL_j$. Consequently every $D_{ij}$ kills $\ker L$, where $L=(\Pi_0x,\Pi_0z)$. In positive even body label, $\ker L$ is precisely the quadratic kernel on each nonexceptional auxiliary index. In particular, it includes both the residual spin-one subspace and every $J\ge2$ component.

Every product of defects in (4) has a rightmost defect, so it kills an arbitrary $b\in\ker L$. The raw fourth coefficient therefore satisfies the uniform identity

$$
\boxed{
\mathscr S_4(p_m\otimes b)
=d_m p_m\otimes[B^2,A^2]b
\qquad(|m|>3,\ b\in\ker L).}
\tag{8}
$$

All off-diagonal raw quartic outputs vanish on this complete leading kernel. The remaining commutator in (8) cannot by itself be substituted for the induced fourth obstruction. The next section retains its complete cubic repair on these bulk source indices.

## The complete bulk cubic repair

Write $C_b=[A,B]$, to distinguish the commutator from the normalized quadratic multiplier $C$. Put

$$
I=\operatorname{im}(R_x,R_z),\qquad
K=\ker(L_x,L_z)\cap\mathcal B_{J=1},
\qquad
W=AR_z-BR_x,\quad N=L_xB-L_zA.
\tag{9}
$$

The [body commutator theorem](body-commutator-rank.md) gives the direct sum $\mathcal B_{J=1}=I\oplus K$. Its [middle-crossing extension](primitive-cubic-map.md) gives $W:P_0\simeq K$, $N|_K:K\simeq P_0$, and $N|_{I\oplus\mathcal B_{J\ge2}}=0$. In particular $C_b|_I$ is invertible. Its inverse obeys four exact identities:

$$
\boxed{
L_zC_b^{-1}R_x=-1,\quad L_xC_b^{-1}R_z=1,
\quad L_xC_b^{-1}R_x=L_zC_b^{-1}R_z=0.}
\tag{10}
$$

For example, if $C_bv=R_xa$ with $v\in I$, then
$R_zL_xv-R_xL_zv=R_xa$. Joint injectivity of $(R_x,R_z)$ forces $L_xv=0$ and $L_zv=-a$. This proves the first and third identities without evaluating an inverse matrix. The others follow in the same way.

Take $|m|>3$ and $b\in\ker L$. This entire source belongs to the cubic kernel: by the [complete cubic formula](axial-cubic-normal.md),

$$
\mathscr S_3(p_mb)
=\frac{k(h+m)}2p_{m-1}R_xNb
-\frac{k(h-m)}2p_{m+1}R_zNb.
\tag{11}
$$

Both outputs lie in the quadratic image. Since $|m\pm1|>2$, their quadratic blocks are $k(m\pm1)C_b$. Define $G_2$ to be their inverses on $I$, and choose the full first central repair

$$
v_1=-G_2\mathscr S_3(p_mb).
\tag{12}
$$

On a source in $I$ the cubic formula reduces to its $WL_i$ terms, because $N$ kills $I$. Using (10), its second application has no off-diagonal output and gives

$$
\begin{aligned}
\mathscr S_3G_2\mathscr S_3(p_mb)
&=-a_m p_mWL_zC_b^{-1}R_xNb
-b_m p_mWL_xC_b^{-1}R_zNb\\
&=(a_m-b_m)p_mWNb.
\end{aligned}
\tag{13}
$$

The potential outputs at $m-2$ and $m+2$ vanish by the last two identities in (10). The auxiliary coefficient simplifies to

$$
a_m-b_m=\frac{k^2}{2(m^2-1)}.
\tag{14}
$$

Consequently the actual repaired fourth obstruction of this bulk source is represented by

$$
\boxed{
(\mathscr S_4-\mathscr S_3G_2\mathscr S_3)(p_mb)
=p_m\left(
\frac{k(k-2)m}{8}[B^2,A^2]
-\frac{k^2}{2(m^2-1)}WN
\right)b,
\quad |m|>3,\ b\in\ker L.}
\tag{15}
$$

This includes both $K$ and every higher Lefschetz part of the bulk source. The term involving $WN$ is absent on $J\ge2$, but must be retained on $K$.

To obtain the induced fourth normal, take the class of (15) in the cokernel of the preceding normals. At these output indices $|m|>3$, the cubic normal has no image, so this is precisely the body quotient $\mathcal B/I$ at the same $p_m$. A different allowed choice of the first repair changes the fourth output by the cubic normal of a quadratic-kernel vector; that change vanishes in the stated quotient. Thus (15) represents the actual moving-kernel obstruction, not a frozen-source fourth derivative.

No rank conclusion follows here. In particular the projection of $[B^2,A^2]$ from $K$ to $\mathcal B/I$ can include a higher Lefschetz component, and the invertibility of $WN|_K$ does not by itself exclude cancellation with that commutator. The exceptional source indices $|m|\le3$ also remain outside the calculation. A full all-depth induction must retain both this possible mixing and those complete exceptional blocks.
