# Global second-stage gluing of a radical direction

Date: 2026-10-23. Author: Lacia research team. Status: a conditional simultaneous-lift theorem, awaiting review. The final top obstruction is retained and is not proved to vanish. The unit entry was reread in full. No finite instance or numerical rank calculation was used.

The [integrable radical theorem](integrable-radical-direction.md) gives many actual cross-relations on every two-direction quotient. This note glues a positive-dimensional space of their leading directions through the second stage on the full three-direction space, provided the common radical has dimension at most $E/8$. The proof uses the common image of the actual curvature maps and an additional consequence of the [joint incidence bound](joint-curvature-lift-incidence.md).

## Setup

Let $q\ge51$ be odd. Use the existing setup: $V$ has dimension $3q+3$, $T=V/U$ for a two-plane $U$, and $R=T/A$ is a balanced quotient by a three-plane. Write an actual independent zero-product triple, with distinguished coefficient $w_0=C\bmod U$, as
$$
w_i=b_i+\sum_{j=1}^3x_jc_i^{(j)}
+\sum_{j<k}x_jx_ke_i^{(jk)}+x_1x_2x_3f_i,
\qquad i=0,1,2.
\tag{1}
$$
The restricted triple $b$ is independent, and multiplication by $b_0$ is invertible from degree $q-1$ to degree $2q-1$. All subsequent maps use these same actual coefficients. Put
$$
D_s(z)=(b_i z_j-b_j z_i)_{i<j},\qquad T_s=\ker D_s,
\qquad F(u,z)=(u_i z_j-u_j z_i)_{i<j}.
$$
Here $D_s:(\Lambda^sR)^3\to(\Lambda^{q+s}R)^3$. For $c\in T_{q-1}$ set
$$
Q_s(c,z)=[F(c,z)]\in B_s:=\operatorname{coker}D_{s-1}.
$$
Define
$$
\begin{gathered}
r=q-2,\quad K=T_{q-1},\quad t=\dim K,\quad
v=\dim T_r,\quad w=\dim T_{r-1},\\
H=\bigcap_{j=1}^3\ker Q_{q-1}(c^{(j)},-),\quad h=\dim H,\quad J=t-h,\\
I=\sum_{j=1}^3\operatorname{im}Q_r(c^{(j)},-)\subset B_r,
\qquad R_3=\dim I,\\
E=\binom{3q-2}{q-1},\qquad M=\binom{3q+1}{q}.
\end{gathered}
\tag{2}
$$
Thus $R_3$ is exactly the rank of the actual third-stage map on the three second-column affine fibers in the joint incidence theorem.

For each line $A_1\subset A$, let
$$
L_{A_1}=H\cap\operatorname{im}\left[
T_{q-1}(T/A_1,W_{T/A_1})\longrightarrow K\right].
\tag{3}
$$
On the nonempty full coefficient open from the integrable radical theorem, $t\le E/2$ implies
$$
\dim L_{A_1}>E/10\qquad\text{for every }A_1\subset A.
\tag{4}
$$

## Rank budget

After shrinking this full coefficient open, every indicated actual triple with $t\le E/2$ also satisfies
$$
\boxed{\qquad R_3<h-E/9.\qquad}
\tag{5}
$$
In particular, $h>E/9$.

To prove this, retain the exact third-stage rank $R_3$ in the joint incidence estimate. With
$$
m=\binom{3q-2}{q},\qquad e_r=\binom{3q-2}{q-2},
$$
the base-triple dimension is at most $3m-3e_r+v$. The first-column variety has tangent dimension at most $3t-J$, the second-column fiber has dimension at most $3v-R_3$, and the final column has affine fiber dimension $w$. Therefore, on each rank stratum for fixed $T,A$,
$$
\begin{aligned}
\dim\mathcal Z_{T,A}
&\le3m-3e_r+3t+4v+w-J-R_3\\
&=3m-3e_r+2t+4v+w+h-R_3.
\end{aligned}
\tag{6}
$$
Use the actual cross-module shadow bounds
$$
v\le\alpha t,\qquad w\le\gamma v,
\qquad \alpha=\frac{q-1}{2q},\qquad\gamma=\frac{q-2}{2q+1},
$$
and put $C_q=3+4\alpha+\gamma\alpha$. Equation (6) is at most
$$
3m-3e_r+(C_q-1)t+h-R_3.
\tag{7}
$$
The following identity is exact:
$$
M-\left(3m-3e_r+\frac{C_q-1}{2}E\right)
=\lambda_qE,
\qquad
\lambda_q=\frac{(q-1)(q-2)}{4q(2q+1)}.
\tag{8}
$$
Indeed, $m/E=(2q-1)/q$, $e_r/E=\alpha$, and
$M/E=3(9q^2-1)/[2q(2q+1)]$.

If $t\le E/2$ and $R_3\ge h-E/9$, equations (7)--(8) give
$$
\boxed{\qquad
\dim\mathcal Z_{T,A}\le M-\varepsilon_q,
\qquad
\varepsilon_q=(\lambda_q-1/9)E
=\frac{q^2-31q+18}{54(9q^2-1)}M.
\qquad}
\tag{9}
$$
For $q\ge51$, $q^2-31q+18>q^2/3$, and hence
$$
\varepsilon_q>\frac M{1458}
\ge\frac{q^4}{972}>15q-2.
\tag{10}
$$
The middle inequality uses $M\ge\binom{3q+1}{4}\ge\tfrac32q^4$. The moving three-plane quotient costs $9q-6$ dimensions, and the outer two-plane costs $6q+2$, for a total of $15q-4$.

The quantities $h$ and $R_3$ are invariant under a basis change of the three directions. They are also invariant under a splitting change: the added first columns are contractions of $b$, whose curvature maps vanish on every $T_s$, as proved in the [coupled curvature note](coupled-transverse-curvature-incidence.md). Thus no frame or splitting cost is added. Stratifying the finitely many ranks and projecting to the distinguished coefficient cannot increase dimension; coefficient restriction is surjective. Equation (10) therefore supplies positive full-coefficient codimension after all moving costs. Removing this incidence closure proves (5), uniformly in the indicated quotients. Intersecting with the open for (4) retains both conclusions.

## Simultaneous second correction

Because $d\in H$, choose linear first primitives $a_j(d)\in(\Lambda^{q-2}R)^3$ for all three directions:
$$
D_r a_j(d)=F(c^{(j)},d).
\tag{11}
$$
A linear choice exists by a fixed right inverse on $\operatorname{im}D_r$. For the tentative cross-relation
$$
z_i=d_i+\sum_jx_j a_{j,i}+\sum_{j<k}x_jx_k g_{jk,i},
\tag{12}
$$
the remaining coefficient of $x_jx_k$ in
$(w_i z_l-w_l z_i)_{i<l}$ is
$$
D_{q-3}g_{jk}
+F(c^{(j)},a_k)-F(c^{(k)},a_j)+F(e^{(jk)},d).
\tag{13}
$$
Consequently define the linear map
$$
\begin{aligned}
\Omega:H&\longrightarrow\Lambda^2A\otimes B_r,\\
\Omega_{jk}(d)&=
\left[F(c^{(j)},a_k(d))-F(c^{(k)},a_j(d))+F(e^{(jk)},d)\right].
\end{aligned}
\tag{14}
$$
Changing the first primitives by $k_j\in T_r$ changes $\Omega$ by the actual map
$$
\begin{aligned}
\mathcal K:A\otimes T_r&\longrightarrow\Lambda^2A\otimes B_r,\\
(k_1,k_2,k_3)&\longmapsto
\bigl(Q_r(c^{(j)},k_k)-Q_r(c^{(k)},k_j)\bigr)_{j<k}.
\end{aligned}
\tag{15}
$$
Write $\tau_r=\operatorname{rank}\mathcal K$. Its image lies in $\Lambda^2A\otimes I$.

Let
$$
\mathscr F=\{d\in H:\Omega(d)\in\operatorname{im}\mathcal K\}.
\tag{16}
$$
This is independent of the chosen first primitives. It consists exactly of the leading directions for which one choice of all three first primitives and all three second primitives solves the cross-relation on $T$ in exterior $A$-degrees zero, one, and two. In particular, the primitive choices must work simultaneously. Intrinsically, these are the $d\in H$ for which some lift $z\in(\Lambda^{q-1}T)^3$ has its cross-product with $W$ in the subspace divisible by $\Lambda^3A$.

The three coordinate quotient tests yield the quantitative bound
$$
\boxed{\qquad
\dim\mathscr F>3L_0-2h-3R_3+\tau_r
\quad\text{if }\dim L_{\mathbb Cx_j}>L_0\text{ for }j=1,2,3.
\qquad}
\tag{17}
$$
To see this, let $N_j$ be the kernel of the component of $\Omega$ opposite $x_j$, reduced modulo $I$. If $d\in L_{\mathbb Cx_j}$, its actual cross-relation on $T/\mathbb Cx_j$ supplies first primitives differing from (11) by elements of $T_r$. Its second equation therefore makes that component of $\Omega(d)$ lie in $I$. Hence
$$
L_{\mathbb Cx_j}\subset N_j,
\qquad
\dim N>3L_0-2h,
\qquad N:=N_1\cap N_2\cap N_3.
\tag{18}
$$
The second assertion follows from $\dim N\ge\sum_j\dim N_j-2h$.

For $d\in N$, all three components of $\Omega(d)$ lie in $I$. The map
$$
N\longrightarrow
(\Lambda^2A\otimes I)/\operatorname{im}\mathcal K
$$
has kernel exactly $\mathscr F$: membership in (16) already implies membership in $N$. Its target has dimension $3R_3-\tau_r$. Subtracting this dimension from (18) proves (17).

Apply (17) with $L_0=E/10$, using (4)--(5). One obtains
$$
\dim\mathscr F>
\frac{3E}{10}-2h-3R_3+\tau_r
>\frac{19E}{30}-5h+\tau_r.
\tag{19}
$$
In particular, on the conditional subbranch $h\le E/8$,
$$
\boxed{\qquad
\frac E9<h\le\frac E8
\quad\Longrightarrow\quad
\dim\mathscr F>\frac E{120}+\tau_r\ge\frac E{120}.
\qquad}
\tag{20}
$$
This is a simultaneous second-stage lift on the full three-direction space. It is stronger than merely having many unrelated lifts on its two-direction quotients.

## Remaining top obstruction

The distinction between (20) and a full cross-relation can be expressed without a primitive-choice ambiguity. Let $\mathcal P$ be the vector space of all $(d,a,g)$ with $d\in H$ satisfying (11) and (13), allowing every primitive. Projection gives a surjective linear map
$$
\pi:\mathcal P\longrightarrow\mathscr F.
$$
For these partial lifts, define a linear map to $B_{\mathrm{top}}:=\operatorname{coker}D_{q-4}$ by
$$
\begin{aligned}
\Theta_f(d,a,g)=\bigl[
&F(c^{(1)},g_{23})-F(c^{(2)},g_{13})+F(c^{(3)},g_{12})\\
&-F(e^{(12)},a_3)+F(e^{(13)},a_2)-F(e^{(23)},a_1)
+F(f,d)\bigr].
\end{aligned}
\tag{21}
$$
Indeed, adding $x_1x_2x_3k$ to (12) contributes $-D_{q-4}k$ to its top cross-product coefficient, so vanishing of (21) is exactly solvability of that last equation.

Let $\mathcal N=\ker\pi$. These vertical partial lifts have $d=0$, so $\Theta_f(\mathcal N)$ is independent of $f$. Define the fixed quotient
$$
B_{\mathrm{eff}}=B_{\mathrm{top}}/\Theta_f(\mathcal N).
\tag{22}
$$
Choosing a linear section of $\pi$ and composing with (21) induces a map
$$
\mathcal O_f:\mathscr F\longrightarrow B_{\mathrm{eff}}
\tag{23}
$$
independent of the section. Its kernel is precisely
$$
\ker\mathcal O_f
=H\cap\operatorname{im}\left[T_{q-1}(T,W)\longrightarrow K\right].
\tag{24}
$$
Thus (20) bounds the source of the remaining obstruction; it does not bound its kernel from below.

There is actual freedom in the top coefficient that every line quotient forgets. The zero-product equations (1) determine $f$ by
$$
D_{q-3}f
=F(c^{(1)},e^{(23)})-F(c^{(2)},e^{(13)})+F(c^{(3)},e^{(12)}).
\tag{25}
$$
Hence for every $p\in T_{q-3}$, replacing $f$ by $f+p$ produces another full zero-product triple. Its base triple, first and second columns, and independence remain unchanged. Also $\Lambda^3A$ vanishes in every quotient $T/A_1$, so all the actual spaces $L_{A_1}$ remain unchanged. The spaces $H$, $\mathscr F$, $\mathcal P$, $\mathcal N$, and $B_{\mathrm{eff}}$ depend only on $b,c,e$ and remain fixed throughout this affine family.

On that same fixed source and target, the final obstruction changes by the exact formula
$$
\boxed{\qquad
\mathcal O_{f+p}(d)=\mathcal O_f(d)+[F(p,d)]
\quad\text{in }B_{\mathrm{eff}}.
\qquad}
\tag{26}
$$
No nonzero-action or rank assertion for this pairing is made. A full lift through all three directions, and therefore any proposed extension through a fourth independent exterior direction, still requires control of (23). The argument does not exclude the branch $h>E/8$, prove a large-branch contradiction, or yield a new RC vanishing statement.
