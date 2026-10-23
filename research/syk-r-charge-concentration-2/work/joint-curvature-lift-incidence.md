# Joint transverse curvature and a large common radical

Date: 2026-10-23. Author: Lacia research team. Status: an actual joint-rank incidence bound and a necessary large-radical condition, awaiting review. The low-joint-rank branch and the larger commutator range remain open. The unit entry was reread in full. No finite instance, enumeration, or numerical rank calculation was used.

The three actual first transverse directions impose joint conditions even when every individual curvature map has low rank. The Jacobian of their three quadratic compatibility equations is an exterior shadow of the joint map. This yields a dimension saving which is not determined by the largest individual rank. Together with the third lift, it forces a large common curvature radical in the remaining moderate commutator range.

## Actual joint map

Use the balanced triple $b=(b_0,b_1,b_2)$ on $R$, the cross maps $D_s$, and the curvature maps $Q_s$ from the [coupled curvature note](coupled-transverse-curvature-incidence.md). Thus $\dim R=3q-2$, $r=q-2$, and
$$
T_s=\ker D_s,\qquad
Q_s(c,z)=\left[(c_i z_j-c_j z_i)_{i<j}\right]
\in B_s:=\operatorname{coker}D_{s-1}.
$$
Put
$$
K=T_{q-1},\quad t=\dim K,\quad
v=\dim T_r,\quad w=\dim T_{r-1},\quad
\alpha=\frac{q-1}{2q},\quad
\gamma=\frac{q-2}{2q+1},\quad
\delta=\alpha t-v\ge0.
$$
Let $c^{(1)},c^{(2)},c^{(3)}\in K$ be the three first columns of one actual lift. Second-order solvability requires
$$
Q_{q-1}(c^{(i)},c^{(j)})=0\qquad(i<j).
\tag{1}
$$
Define the stacked maps and their ranks by
$$
\mathcal A_s:T_s\longrightarrow B_s^3,\qquad
z\longmapsto\bigl(Q_s(c^{(1)},z),Q_s(c^{(2)},z),Q_s(c^{(3)},z)\bigr),
\qquad j_s=\operatorname{rank}\mathcal A_s,
\qquad J=j_{q-1}.
\tag{2}
$$
In particular,
$$
J=t-\dim\bigcap_{i=1}^3\ker Q_{q-1}(c^{(i)},-).
\tag{3}
$$
The number $J$ is unchanged by a basis change in the three transverse directions. It is also unchanged by a splitting change: the resulting contraction columns satisfy $Q_s(\iota_\xi b,z)=0$, as proved in the coupled note. Thus (2) retains the actual three-direction span modulo its Cartan radical; no independently chosen maps enter.

## Joint quadratic saving

For fixed $b$, let $\mathcal I_b\subset K^3$ be the quadratic compatibility variety defined by (1). At the displayed point its derivative sends $(z_1,z_2,z_3)$ to
$$
\bigl(
-A_2z_1+A_1z_2,
-A_3z_1+A_1z_3,
-A_3z_2+A_2z_3
\bigr),
\qquad A_i=Q_{q-1}(c^{(i)},-).
\tag{4}
$$
Let $V_3$ be a three-dimensional space with basis $e_1,e_2,e_3$, and identify the image of $\mathcal A_{q-1}$ with a subspace
$$
U\subset B_{q-1}\otimes V_3,
\qquad \dim U=J.
$$
Up to signs on the three coordinates, the image of (4) is exactly
$$
V_3\wedge U\subset B_{q-1}\otimes\Lambda^2V_3.
$$
The elementary degree-one exterior shadow inequality on three variables gives
$$
\boxed{\qquad
\operatorname{rank}d\mathcal I_b\ge J.
\qquad}
\tag{5}
$$
For a direct proof, apply the three creation operators on $V_3$ to $U$. The sum of their $L_i^*L_i$ is $2I$ in degree one, and the sum of their $L_iL_i^*$ is $2I$ in degree two. Tracing against the projections onto $U$ and $V_3\wedge U$ gives $2\dim U\le2\dim(V_3\wedge U)$.

Consequently, a first-column stratum with joint rank $J$ has dimension at most $3t-J$. This is an upper bound by its actual Zariski tangent space. The repeated maps in (4) are essential to the exterior-shadow identification.

For comparison, if $\rho$ is the largest individual rank in the actual span, the same derivative has rank at least $2\rho$: choose that direction as the first column, and vary the other two columns in (4). Thus the joint estimate can strengthen the individual one whenever $J>2\rho$. No lower bound on $J$ is inferred merely from low individual ranks.

## Joint third-stage saving

The common kernels $\ker\mathcal A_s$ form an exterior submodule, since each individual curvature kernel does. Its shadow inequality gives
$$
v-j_r\le\alpha(t-J),
\qquad
j_r\ge\alpha J-\delta.
\tag{6}
$$
For fixed first columns satisfying (1), the three second columns range over affine translates of $T_r$. Their third-order compatibility has linear part
$$
\mathcal B:T_r^3\longrightarrow B_r,
\qquad
(z_{23},z_{13},z_{12})
\longmapsto
Q_r(c^{(1)},z_{23})-Q_r(c^{(2)},z_{13})+Q_r(c^{(3)},z_{12}).
$$
Let $R_3=\operatorname{rank}\mathcal B$. The joint image of $\mathcal A_r$ is contained in $(\operatorname{im}\mathcal B)^3$. Hence $j_r\le3R_3$, and
$$
\boxed{\qquad
R_3\ge\frac13\max\{0,\alpha J-\delta\}.
\qquad}
\tag{7}
$$
This is the rank of a necessary part of the original third equation, on the same affine second-column solution space. The surviving second data have dimension at most $3v-R_3$, and the final column has fiber dimension at most $w$.

## Total incidence

Write
$$
m=\binom{3q-2}{q},\qquad
e_r=\binom{3q-2}{q-2},\qquad
E=\binom{3q-2}{q-1},\qquad
M=\binom{3q+1}{q}.
$$
The base-triple tangent bound is $3m-3e_r+v$. Combining it with (5) and (7), and stratifying all displayed ranks, gives
$$
\dim\mathcal Z_{T,J}
\le3m-3e_r+3t+4v+w
-J-\frac13\max\{0,\alpha J-\delta\}.
\tag{8}
$$
Use $v=\alpha t-\delta$ and $w\le\gamma v$. Since
$$
(4+\gamma)\delta+\frac13\max\{0,\alpha J-\delta\}
\ge\frac\alpha3J,
$$
equation (8) implies
$$
\boxed{\quad
\dim\mathcal Z_{T,J}
\le3m-3e_r+C_qt-\left(1+\frac\alpha3\right)J,
\qquad C_q=\frac{21q^2-q-2}{2q(2q+1)}.
\quad}
\tag{9}
$$
In particular, this bound uses joint curvature information not present in a condition on a single $\rho(c)$.

## Exclusion and common radical

Suppose
$$
t\le\frac E2,\qquad J\ge\frac34t.
\tag{10}
$$
The coefficient $C_q-\tfrac34(1+\alpha/3)$ is positive. Substitution into (9) and exact binomial simplification give
$$
\boxed{\qquad
\dim\mathcal Z_{T,J}\le M-\eta_q,
\qquad
\eta_q=\frac{2q^2-15q+7}{24(9q^2-1)}M
=\frac{(2q-1)(q-7)}{24(9q^2-1)}M.
\qquad}
\tag{11}
$$
One may check this using $E/M=2q(2q+1)/[3(9q^2-1)]$ and the binomial identity for $3m-3e_r+C_qt$ recorded in the coupled note. The limiting deficit is $M/108$.

For every odd $q\ge51$, the numerator in (11) exceeds $\tfrac32q^2$, so
$$
\eta_q>\frac M{144}
\ge\frac{q^4}{96}>15q-4.
$$
Here $M\ge\binom{3q+1}{4}\ge\tfrac32q^4$. The balanced three-plane and the outer two-plane together cost $15q-4$ dimensions. No frame parameter is needed, since $J$ is invariant under a basis change in the actual direction span. Thus (11) gives positive full-coefficient codimension.

The joint condition can address the low-individual-rank residual. Write $\rho_{\max}$ for the largest rank in the actual direction span. The elementary bound $J\le3\rho_{\max}$ means that $J\ge3t/4$ demands only $\rho_{\max}\ge t/4$. At $t=E/2$ and $v=\alpha t$, the intermediate exclusion leaves the numerical window $\rho_{\max}<(3q-1)t/(10q)$, asymptotically $0.3t$. Thus the joint threshold is compatible with every individual direction remaining below that earlier threshold. This comparison does not assert existence of an actual triple attaining these rank conditions; the incidence theorem excludes any that do.

Removing the incidence closure supplies one nonempty full coefficient open on which no relevant actual triple has a balanced quotient satisfying (10). Combine this with the [small-commutator exclusion](commutator-lift-incidence.md). A remaining triple with
$$
\frac25E<t\le\frac12E
$$
must have the common curvature radical
$$
\mathcal R_C
=\bigcap_{i=1}^3\ker Q_{q-1}(c^{(i)},-)
$$
satisfying
$$
\boxed{\qquad
\dim\mathcal R_C>\frac t4>\frac E{10}.
\qquad}
\tag{12}
$$
This radical contains the actual transverse span by (1), and also contains the Cartan space
$$
\mathcal C_b=\{(\iota_\xi b_0,\iota_\xi b_1,\iota_\xi b_2):\xi\in R^*\}.
$$
The balanced coefficient $b_0$ is concise: otherwise its degree-$(q-1)$ map on a supporting hyperplane of dimension $3q-3$ would have larger source than target. Therefore $\dim\mathcal C_b=3q-2$, and (12) gives the additional constraint
$$
\dim(\mathcal R_C/\mathcal C_b)
>\frac E{10}-(3q-2).
\tag{13}
$$
Thus this residual branch has an exponentially large common radical beyond the Cartan directions, in addition to the individual low-curvature restriction from the [intermediate quotient](intermediate-cross-module-incidence.md). No classification or contradiction for that large radical is proved here. The range $t>E/2$ and the remaining low-joint-rank strata are also not excluded.
