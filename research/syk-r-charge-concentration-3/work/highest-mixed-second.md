# Two independent corrected second normals on each interior source pair

Date: 2026-10-28. Status: proved by the general symbolic derivation below; independent review pending.

The middle and one-step highest kernel sources have independent corrected C-splitting second normals whenever both sources exist and their C primitive degree is at least two. In explicit coordinates of the old cokernel, their two-copy symbol is a nonzero scalar times the same invertible two-by-two matrix for every C string capacity. This strengthens the mixed rank gain in [mixed collision](mixed-collision.md), including its odd-parity boundary.

No finite $(q,N)$ matrix, instance enumeration, or numerical rank certificate is used. The auxiliary q below is the collision parameter, not the odd interaction order in RC. The full collision square and RC remain unresolved.

## Actual family and source

Use the actual reciprocal C family from [mixed collision](mixed-collision.md). Let $T=T_{3q}$, split its sites into C and D of sizes q and $2q$, and write $X=L_C$, $Y=L_D$, $L=X+Y$. After the proved common scalar normalization, the actual family is

$$
G=G_0=\pi_q(X^q),\qquad H(\epsilon)=G_0(L-\epsilon Z_v),
\qquad Z_v=\sum_{a\in C}v_az_a,\quad\sum_{a\in C}v_a=0.
\tag{1}
$$

It comes from reciprocal actual C weights, with the D weights fixed. In particular it is genuinely linear in $\epsilon$; independent coefficient variation is not being substituted.

The augmented map is

$$
\mathfrak A_H(\phi,\beta)
=\left(H\phi,-\tfrac12(Hf\phi+(fH)\phi),
\tfrac14(Hf^2\phi+(fH)f\phi+(f^2H)\phi)-G\beta,H\beta\right),
\tag{2}
$$

with $\phi\in P_{q+1}\oplus LP_q\oplus L^2P_{q-1}$ and $\beta\in P_q$. All f operations are Boolean deletion, not ordinary derivations of multiplication.

Fix

$$
i+j=q,\qquad A=q-2i\ge1,\qquad B=2q-2j=2i=q-A,
\qquad i\ge2.
\tag{3}
$$

For $\xi\in P_i(T_C)$ and $\eta\in P_j(T_D)$, put $v=\xi\eta$. The two old kernel sources are

$$
\text{middle: }(Lv,c_vv),\qquad c_v=q^2/4,
$$

$$
\text{highest: }(K_1(A,B)v,0),\qquad
K_1(A,B)=Y-(B/A)X.
\tag{4}
$$

For all needed relative degrees define the normalized primitive lift

$$
K_t(a,b)=\sum_{r=0}^t(-1)^r\binom tr
\frac{(b-t+1)_r}{a^{\underline r}}X^rY^{t-r}.
\tag{5}
$$

At the one-C-lowering pair the capacities are $(A+2,B)$, and the four source columns are $K_2$, $LK_1$, $L^2$, and the odd $K_1$. At the two-C-lowering pair they are $(A+4,B)$, with columns $K_3$, $LK_2$, $L^2K_1$, and the odd $K_2$.

Write

$$
g_0=\frac{(-1)^qq!}{(q+2)_q},\qquad
G_0=g_0\sum_r(-1)^r\binom{q+r}{r}X^rY^{q-r},
$$

$$
J_*=\sum_r(-1)^r\binom{q+r+2}{r}X^rY^{q-2-r}.
\tag{6}
$$

The exact derivatives in (1) are

$$
H_1=-Z_vG_0,\qquad
(fH)_1=-2(q+1)g_0Z_vLJ_*,\qquad
(f^2H)_1=-2(q+1)(q+2)g_0Z_vJ_*.
\tag{7}
$$

Only valid Boolean coefficient prefixes are used below. The condition $i\ge2$ ensures every coefficient of $G_0$ needed is at most C degree q and every coefficient of $J_*$ is at most C degree $q-2$.

## Highest first source correction

Set $D_2=(A+1)(A+2)$ and

$$
G_A=[X^AY^{q-A}]G_0
=g_0(-1)^A\binom{q+A}{A}\ne0.
\tag{8}
$$

Multiplication by $Z_v$ in its lowest C primitive component gives

$$
Z_v\xi\equiv-\frac{X^2f_v\xi}{(A+2)(A+1)}.
\tag{9}
$$

This is the general lowering identity proved in [the preceding collision note](collision-family.md). On the highest source in (4), the first derivative has no a0 coordinate. Its coordinates $(a_1,b_{A+1},b_{A+2},a_-)$, divided by $G_A$ and with the factor $f_v\xi\eta$ removed, are

$$
\boxed{
\left(-\frac{2q+1}{D_2},
\frac{q-2A(q+1)}{2D_2},
\frac{(q+1)(q+A+1)}{D_2},0\right).}
\tag{10}
$$

For example, the required consecutive coefficient ratios of $LJ_*$ to $G_A/g_0$ are $(q+A+1)/(q+1)$ and $-A/(q+1)$. Substituting these and (7) into (2) gives (10).

The complete old block on this pair is invertible. Solving its four equations gives the following first-order correcting source, with the sign convention $\mathfrak A_0x_1=-\mathfrak A_1x_0$:

$$
\boxed{
x_{1,h}=
\left(U_hK_2(A+2,B)+V_hLK_1(A+2,B)+T_hL^2,\ 0\right)
f_v\xi\eta,}
\tag{11}
$$

$$
U_h=\frac{2(3q+2)}{q^2(q+1)},\qquad
V_h=-\frac{2(5q+4)}{q^2(q+2)},\qquad
T_h=\frac{2(2q+1)}{q(q+1)(q+2)}.
\tag{12}
$$

These coefficients are independent of A and satisfy $U_h+V_h+T_h=0$.

The zero odd coordinate in (11) is also immediate structurally. The first odd derivative is zero because the original highest source has $\beta=0$. The old odd map on the one-lowering pair is nonzero, so the corresponding odd source correction must be zero. Any other first-lift pair type cannot reach the maximal two-C-lowering target after only one additional derivative.

For reference, the middle correction from [mixed collision](mixed-collision.md) in the same four columns is

$$
U_m=\frac{11q^2+14q+4}{q^2(q+1)(2q+1)},\quad
V_m=-\frac{17q^2+26q+8}{q^2(q+2)(2q+1)},
$$

$$
T_m=\frac{3q+2}{q(q+1)(q+2)},\qquad
\beta_m=-\frac{q}{4(2q+1)}.
\tag{13}
$$

## An independent bottom-row quotient

Put

$$
D_4=(A+1)(A+2)(A+3)(A+4).
$$

The second coefficient is the actual Schur correction $\mathfrak A_1x_1$, since the family (1) has no direct second coefficient. Its maximal two-C-lowering target has primitive factor $f_v^2\xi\eta$ and capacities $(A+4,B)$.

For the highest source, write the bottom-row coordinates at C exponents $A+2,A+3,A+4$. After dividing by $G_A$ and removing $f_v^2\xi\eta$, direct substitution of (11) gives

$$
\boxed{
r_{h,b}=\frac{2}{qD_4}
\begin{pmatrix}
q-2A(q+1)\\
(q+1)(q+A+1)\\
0
\end{pmatrix}.}
\tag{14}
$$

A short coefficient derivation of (14) can be retained without expanding a large matrix. Set $x=X/Y$. The even polynomial in (11), with its overall primitive factor removed, is

$$
\phi_1(x)=\frac{2x[-(A+1)+(3q+1-A)x]}{q(A+1)(A+2)}.
$$

Its actual lowering coefficients are

$$
f\phi_1=-\frac2q+\frac{2(5q+2-A)}{q(A+2)}x,
\qquad f^2\phi_1=\frac{4(2q+1)}q.
$$

The bottom coefficient is obtained from

$$
\frac{x^2J_*(x)}{4(A+3)(A+4)}
\left((1+x)^2f^2\phi_1
+2(q+1)(1+x)f\phi_1+2(q+1)(q+2)\phi_1\right).
\tag{15}
$$

Taking its three indicated coefficients and using (6) gives (14). The f symbols in (15) stand for the displayed lowering coefficients, not derivatives with respect to x.

The entire old bottom image on this pair is the span of the two vectors obtained from

$$
G_0K_2(A+4,B),\qquad G_0LK_1(A+4,B).
\tag{16}
$$

The highest even old column has bottom value zero, while the middle and odd old columns use the first vector in (16). The lowest even old column uses the second. Thus a functional annihilating (16) kills the bottom component of the **full** old image.

The unique line in this span whose final coordinate vanishes is proportional to

$$
\begin{pmatrix}
-[2A(q+1)+5q+3]\\
(q+1)(q+A+1)\\
0
\end{pmatrix}.
\tag{17}
$$

Equations (14) and (17) differ in their first coordinate by $3(2q+1)$ after their common scaling is removed. In particular the highest corrected second normal is nonzero in the old cokernel.

An explicit functional $\Theta_A$ on these three bottom coordinates is

$$
\Theta_A=
\left((q+1)(q+A+1),\ 2A(q+1)+5q+3,
\frac{F(q,A)}{(2q+3)(q+A+2)}\right),
$$

$$
F(q,A)=2A^2q^2+5A^2q+3A^2
+12Aq^2+26Aq+12A+17q^2+31q+12.
\tag{18}
$$

Substitution in (16) proves that $\Theta_A$ annihilates both columns. Its value on (14) is

$$
\boxed{
\Theta_A r_{h,b}
=\frac{6(q+1)(2q+1)(q+A+1)}{qD_4}.}
\tag{19}
$$

Equivalently, the three-by-three determinant consisting of the two normalized old columns (16) and (14) is

$$
\frac{12(q+1)(q+2)(2q+1)(2q+3)(q+A+1)^2(q+A+2)}{D_4^3}>0.
\tag{20}
$$

This gives a direct nonvanishing certificate with every old bottom-image column retained.

## The two-copy symbol

In the two odd-row coordinates at C exponents $A+3,A+4$, use the functional

$$
\Lambda_A=\left((q+1)(q+A+1),\ (A+3)q+A+1\right).
\tag{21}
$$

It annihilates the old odd image. The middle second normal has the nonzero $\Lambda_A$ value proved in [mixed collision](mixed-collision.md). The highest second normal has zero value because its first odd source correction in (11) is zero. This is a statement about the specified maximal two-lowering pair; no vanishing in other pair types is presumed.

Substitution of the middle correction (13) into the bottom formula (15) gives

$$
\Theta_A r_{m,b}
=\frac{(q+1)(13q+6)(q+A+1)}{qD_4}.
\tag{22}
$$

Consequently, in the old-cokernel coordinates $(\Lambda_A,\Theta_A)$, the two corrected C-splitting symbols have the uniform factorization

$$
\boxed{
Q_C^{(2)}\big|_{(m,h)}
=G_A\frac{(q+1)(q+A+1)}{qD_4}
\begin{pmatrix}
-\dfrac{3q^3}{4(2q+1)}&0\\[4pt]
13q+6&6(2q+1)
\end{pmatrix}
\otimes(f_v^2\otimes\mathrm{id}).}
\tag{23}
$$

The scalar determinant of the displayed two-copy map, including the prefactor but excluding $G_A^2$, is

$$
\boxed{-\frac{9q(q+1)^2(q+A+1)^2}{2D_4^2}\ne0.}
\tag{24}
$$

Thus neither source copy is redundant after the actual old-image quotient. All A dependence in (23) is a nonzero scalar.

## Mixed direction and the odd boundary

Let $\rho_{q,i}$ be the inherited generic rank of $f_v^2:P_i(T_q)\to P_{i-2}(T_q)$. For an interior pair, both sources in (4) have zero first normal. The C² diagonal in (23) therefore contributes

$$
2\rho_{q,i}\,\mu_{2q}(q-i).
\tag{25}
$$

Under simultaneous C and D splitting, a mixed CD term from a source with C index i can reach a row labeled $i+1$, and a D² term can reach a row labeled $i+2$, when row labels refer to the diagonal C² source index. They cannot reach its own C² diagonal row. Indeed a second coefficient reaching total primitive index $q-2$ must lower the pair index twice; one C derivative can lower the C index by at most one. Old-block inverses preserve the pair type. Thus the middle and highest symbols form a triangular system in increasing i, with (23) as its diagonal. The mixed and D² contributions from the same one-step highest source cannot cancel its C² diagonal.

For odd $q=2s+1$, the parity-boundary pair has $i=s$, $j=s+1$, $A=1$. Its inherited first D normal is

$$
N_D(v,u)=g_0(\mathrm{id}\otimes f_w)(\mu(q)v+\nu(q)u),
\tag{26}
$$

with exactly the source normalization in (4), and

$$
\mu(q)=\frac{2q^6-101q^5-242q^4-117q^3+78q^2+76q+16}{64(q+1)^3},
$$

$$
\nu(q)=\frac{(q-1)(12q^5+12q^4-51q^3-87q^2-46q-8)}{32(q+1)^3}\ne0.
\tag{27}
$$

These are the established formulas in the pinned [three-cluster calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-three-cluster-normal.md). The first-normal kernel decomposes into the unrestricted graph

$$
(v,u)=\left(v,-\frac{\mu(q)}{\nu(q)}v\right)
$$

and the highest-only subspace $(0,u)$ with $u\in P_s(C)\otimes\ker f_w$. On the graph, the $\Lambda_A$ coordinate in (23) detects the middle variable without alteration; on the highest-only subspace, the $\Theta_A$ coordinate supplies the second independent line.

Since $f_w:P_{s+1}(T_{4s+2})\to P_s(T_{4s+2})$ is generically surjective, the resulting boundary second-normal rank is at least

$$
\boxed{
\rho_{q,s}\left(2\mu_{2q}(s+1)-\mu_{2q}(s)\right).}
\tag{28}
$$

This is added after the inherited first-normal rank, so there is no double-counting. The first-normal image has total primitive index $q-1$, whereas these second-normal coordinates have total index $q-2$.

For even q, the highest source is absent at the C-top boundary $A=0$; its contribution remains the restricted middle contribution from [mixed collision](mixed-collision.md). The interior gain (25) still applies. These formulas strengthen a generic rank bound but leave the remaining collision cokernel and the universal RC assertion open.

## Verification scope

The new first-lift identities, the three-by-three determinant (20), the detector (18), and the two entries (19) and (22) were simplified symbolically over $\mathbb Q(q,A)$. No physical exterior matrix or finite parameter instance was computed. The derivation retains the actual reciprocal family, the first source lift, the entire old image, and the first-normal quotient.
