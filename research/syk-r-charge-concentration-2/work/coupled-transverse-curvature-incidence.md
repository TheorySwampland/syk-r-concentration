# Coupled transverse curvature and lift incidence

Date: 2026-10-23. Author: Lacia research team. Status: a coupled rank-stratum inequality and a further uniform incidence exclusion, awaiting review. The remaining low-curvature and larger-commutator branches are not excluded. The unit entry was reread in full. No finite instance or numerical rank calculation was used.

The [commutator incidence theorem](commutator-lift-incidence.md) bounds the second and third transverse fibers by their homogeneous cross kernels. The inhomogeneous equations give an additional saving. A rank imposed by the second obstruction also forces a rank at the third stage, because the two obstruction kernels belong to one exterior module. For odd $q\ge51$, the resulting full incidence excludes a balanced triple with commutator-kernel dimension at most one half of $\binom{3q-2}{q-1}$ whenever some actual first transverse direction has curvature rank at least two fifths of that kernel dimension.

## Curvature module

Keep the balanced ordered zero-product triple $b=(b_0,b_1,b_2)$ on $R$, with $\dim R=3q-2$. Set $r=q-2$ and define
$$
D_s:(\Lambda^sR)^3\longrightarrow(\Lambda^{q+s}R)^3,
\qquad
D_s(z)=(b_i z_j-b_j z_i)_{i<j},
\qquad T_s=\ker D_s.
$$
Write
$$
t=\dim T_{q-1},\qquad v=\dim T_r,\qquad w=\dim T_{r-1},
\qquad
\alpha=\frac{q-1}{2q},\qquad \delta=\alpha t-v\ge0.
\tag{1}
$$
Fix an actual first transverse column $c=(c_0,c_1,c_2)\in T_{q-1}$. Its entries have even degree. For $z\in T_s$, put
$$
Q_s(c,z)=
\left[(c_i z_j-c_j z_i)_{i<j}\right]
\in\operatorname{coker}D_{s-1}.
\tag{2}
$$
The exterior degrees match: both the numerator and the image of $D_{s-1}$ have degree $q+s-1$.

Let $U_s(c)=\ker Q_s(c,-)$. These spaces form an exterior submodule. Indeed, $T_s$ is an exterior submodule, multiplication by a vector takes $\operatorname{im}D_{s-1}$ into $\operatorname{im}D_s$, and the even entries of $c$ give
$$
Q_{s+1}(c,\ell z)=\ell Q_s(c,z).
$$
More explicitly, $D_s(\ell y)=-\ell D_{s-1}(y)$; this sign preserves its image submodule and causes no change to the kernel assertion.
The exterior shadow inequality applies to this kernel module as well. To see it directly, let $V=R U_s(c)\subset U_{s+1}(c)$ and use creation operators $L_j$ for an orthonormal basis of $R$. Their identities are $\sum_jL_j^*L_j=(\dim R-s)1$ on degree $s$ and $\sum_jL_jL_j^*=(s+1)1$ on degree $s+1$. Taking traces against the projections onto $U_s(c)$ and $V$, with $L_jU_s(c)\subset V$, gives $(\dim R-s)\dim U_s(c)\le(s+1)\dim V$. At $s=r$, this yields $\dim U_r(c)\le\alpha\dim U_{q-1}(c)$. If
$$
\rho(c)=\operatorname{rank}Q_{q-1}(c,-),\qquad
\sigma(c)=\operatorname{rank}Q_r(c,-),
$$
then
$$
v-\sigma(c)
\le\alpha\bigl(t-\rho(c)\bigr).
$$
Consequently
$$
\boxed{\qquad
\sigma(c)\ge\max\{0,\alpha\rho(c)-\delta\}.
\qquad}
\tag{3}
$$
This compares ranks of the same coefficient column in adjacent degrees. No block is independently varied.

These ranks also ignore a change of splitting. For a contraction $\iota_\xi$, let $c^\xi_i=\iota_\xi b_i$. Then $c^\xi\in T_{q-1}$, and contraction of $D_s(z)=0$ gives
$$
(c^\xi_i z_j-c^\xi_j z_i)_{i<j}
=D_{s-1}(\iota_\xi z).
$$
Hence $Q_s(c^\xi,z)=0$. Adding such a contraction column to $c$ does not change $\rho(c)$ or $\sigma(c)$. A splitting change changes each first transverse column by precisely such a column, as in the [surface note](fixed-syzygy-schubert-surface.md#intrinsic-surface-map).

## Inhomogeneous fiber saving

Expand the full triple using three exterior directions:
$$
w_i=b_i+\sum_{j=1}^3x_jc_{ij}
+\sum_{j<k}x_jx_ke_{i,jk}+x_1x_2x_3f_i.
$$
Denote the three first columns by $c^{(1)},c^{(2)},c^{(3)}$. Let $Y_\rho\subset T_{q-1}$ be the locally closed locus where $\rho(c)=\rho$, and write $d_\rho=\dim Y_\rho$. Empty strata are omitted.

Restrict first to lifts with $c^{(1)}\in Y_\rho$. The second equations involving directions $(1,2)$ and $(1,3)$ require
$$
c^{(2)},c^{(3)}\in U_{q-1}(c^{(1)}).
$$
Thus the first-column data have dimension at most $d_\rho+2(t-\rho)$. The remaining condition $Q_{q-1}(c^{(2)},c^{(3)})=0$ can only decrease that dimension.

For fixed first columns, each second column belongs to an affine translate of $T_r$ when its equation is solvable. The third equation, modulo $\operatorname{im}D_{r-1}$, is an affine condition whose linear part on the $e_{23}$ column is exactly
$$
z\longmapsto Q_r(c^{(1)},z),\qquad z\in T_r.
$$
With all exterior directions placed on the left, the actual equations are
$$
D_r(e_{jk})=-\bigl(c_i^{(j)}c_l^{(k)}-c_l^{(j)}c_i^{(k)}\bigr)_{i<l},
$$
and
$$
D_{r-1}(f)
=F(c^{(1)},e_{23})-F(c^{(2)},e_{13})+F(c^{(3)},e_{12}),
\qquad F(c,z)=(c_i z_l-c_l z_i)_{i<l}.
$$
The third equation therefore cuts the affine second-column solution space by at least $\sigma(c^{(1)})$ conditions. Its surviving dimension is at most $3v-\sigma(c^{(1)})$. For each survivor, the final $f$ column is an affine translate of $T_{r-1}$ or its fiber is empty.

Combining these statements with (3) gives the uniform bound on the full transverse fiber over the fixed base triple:
$$
\boxed{\quad
\dim\mathcal L_\rho(b)
\le d_\rho+2(t-\rho)+3v
-\max\{0,\alpha\rho-\delta\}+w.
\quad}
\tag{4}
$$
Relative to the old bound $3t+3v+w$, the saving is at least
$$
\boxed{\qquad
\mathcal S_\rho
=t-d_\rho+2\rho+\max\{0,\alpha\rho-\delta\}.
\qquad}
\tag{5}
$$
The last summand is specifically a third-order saving forced by the second-order rank. It is additional to the two first-column compatibility conditions. Formula (4) remains valid if the other second or third equations make the fiber empty.

## Incidence consequence

Put $m=\binom{3q-2}{q}$, $e_r=\binom{3q-2}{q-2}$, and $M=\binom{3q+1}{q}$. On a base stratum with fixed displayed dimensions, the actual tangent bound is $3m-3e_r+v$. Thus (4) improves the full triple-incidence bound to
$$
\dim\mathcal Z_{T,\rho}
\le3m-3e_r+3t+4v+w-\mathcal S_\rho.
\tag{6}
$$
As in the commutator incidence theorem, projecting to the distinguished coefficient and allowing the balanced three-plane and the outer two-plane to move costs at most $15q-4$ dimensions. Hence a sufficient stratumwise exclusion condition is
$$
\boxed{\qquad
M-3m+3e_r-3t-4v-w+\mathcal S_\rho>15q-4.
\qquad}
\tag{7}
$$
All first-column rank strata and base strata of the family must satisfy the corresponding inequality before a generic exclusion is inferred.

## Normalized bound

Put $\gamma=(q-2)/(2q+1)$. The cross-module shadow bounds give $v=\alpha t-\delta$ and $w\le\gamma v$. Substituting into (6) yields
$$
\begin{aligned}
\dim\mathcal Z_{T,\rho}
\le{}&3m-3e_r+(3+4\alpha+\gamma\alpha)t
-(t-d_\rho)-2\rho\\
&-(4+\gamma)\delta-\max\{0,\alpha\rho-\delta\}.
\end{aligned}
$$
For every $\delta\ge0$,
$$
(4+\gamma)\delta+\max\{0,\alpha\rho-\delta\}
\ge\alpha\rho.
$$
This is immediate separately when $\delta\le\alpha\rho$ and when $\delta\ge\alpha\rho$. Therefore
$$
\boxed{\quad
\dim\mathcal Z_{T,\rho}
\le3m-3e_r+C_qt-(t-d_\rho)-(2+\alpha)\rho,
\qquad
C_q=\frac{21q^2-q-2}{2q(2q+1)}.
\quad}
\tag{8}
$$
The extra rank term persists whether or not the cross-module shadow inequality is close to equality: its defect $\delta$ already decreases the homogeneous fiber bound when it weakens (3).

## Excluded curvature branch

Write $E=\binom{3q-2}{q-1}$. Suppose a stratum satisfies
$$
t\le\frac E2,\qquad \rho\ge\frac25t.
\tag{9}
$$
Since $d_\rho\le t$, equation (8) gives
$$
\dim\mathcal Z_{T,\rho}
\le3m-3e_r+
\frac12\left(C_q-\frac25(2+\alpha)\right)E.
$$
The coefficient of $E$ is positive throughout $q\ge5$, so substituting $t\le E/2$ is in the required direction. Exact binomial simplification gives
$$
\boxed{\qquad
\dim\mathcal Z_{T,\rho}
\le M-\varepsilon_q,
\qquad
\varepsilon_q=
\frac{5q^2-19q+8}{30(9q^2-1)}M.
\qquad}
\tag{10}
$$
For clarity, the identities needed for this calculation are
$$
\frac EM=\frac{2q(2q+1)}{3(9q^2-1)},
\qquad
M-(3m-3e_r+C_q\theta E)
=\frac{3q(3q-1)-\theta(21q^2-q-2)}{3(9q^2-1)}M.
$$
The limiting deficit in (10) is $M/54$.

For odd $q\ge51$, this deficit absorbs all moving parameters. Indeed, $q^2-38q+17>0$ implies $\varepsilon_q>M/60$. Also
$$
M\ge\binom{3q+1}{4}\ge\frac32q^4,
\qquad
\varepsilon_q>\frac{q^4}{40}>15q+5.
$$
The three-plane and outer two-plane cost $15q-4$. Allowing an additional change of frame in $A$ costs at most $\dim\operatorname{GL}(A)=9$. Thus even their combined cost $15q+5$ is strictly smaller than the deficit.

After finite rank stratification and removal of the incidence closure, one nonempty full coefficient open has the following property: no moving two-plane quotient has an actual independent zero-product triple with a balanced three-plane quotient for which $t\le E/2$ and some linear combination of its three actual first transverse columns satisfies $\rho(c)\ge(2/5)t$. The allowed frame change places that direction in the first column. Contraction invariance above ensures that no splitting parameter is needed for the rank condition.

Combining this with the earlier small-commutator exclusion, any remaining triple with a balanced quotient in the range
$$
\frac25E<t\le\frac12E
$$
must have $\rho(c)<(2/5)t$ for every actual transverse direction $c$. Triples with $t>E/2$ also remain outside this explicit exclusion. No lower bound on these remaining curvature ranks is proved here, and no new RC vanishing follows from excluding this additional incidence branch alone.
