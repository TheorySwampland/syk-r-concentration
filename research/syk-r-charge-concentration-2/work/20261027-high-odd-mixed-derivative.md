# Mixed derivative on the high odd radical

Date: 2026-10-27. Author: Lacia research team.

Status: an exact nonzero mixed first-variation formula, awaiting independent review. A direction in $W_e$ pairs the $W_s$ and $W_e$ parts of the old radical through the same triangle invariant, with coefficient $-\kappa_m(q-2)/(q-4)$. On the surviving zero-weight radical, the original circulation vector is an exact null vector for every such mixed first variation. No generic maximal-rank claim for the remaining mixed pairing is made.

This continues the [root and zero-sector calculation](20261027-high-odd-root-zero-sector.md), using the [Cartan triangle invariant](20261027-high-odd-cartan-triangle.md). The unit entry was reread for the current batch. No finite exterior instance, numerical rank calculation, or repeated review of an unchanged result is used.

## Exact derivative identity

Let $q=2m+1\ge5$, retain
\[
\beta^0_{ij}=x_iy_j-x_jy_i,
\qquad
J=dP_{\beta^0},
\qquad
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1},
\]
and let $F_\eta$ be the full derivative of
\[
\mathcal B_\beta(\delta,\varepsilon)
=\operatorname{top}_B\bigl((J_\beta\delta)^{\mathsf T}\beta J_\beta\varepsilon\bigr).
\]
Write $H(\eta,\delta)=dJ_{\beta^0}[\eta]\delta$ for the symmetric Hessian of the maximal-Pfaffian vector.

For $S\in W_s$, the established ambient-radical statement is
\[
\beta^0JS=0.
\]
Differentiating $\beta J_\beta S=-SP(\beta)$ gives
\[
\beta^0H(\eta,S)=-\eta JS-SJ\eta.
\]
Consequently, for every $\eta$ and $\varepsilon$,
\[
\begin{aligned}
F_\eta(S,\varepsilon)
={}&\operatorname{top}_B\bigl(
H(\eta,S)^{\mathsf T}\beta^0J\varepsilon
+(JS)^{\mathsf T}\eta J\varepsilon
+(JS)^{\mathsf T}\beta^0H(\eta,\varepsilon)
\bigr)\\
={}&-\operatorname{top}_B\bigl((J\eta)^{\mathsf T}S J\varepsilon\bigr).
\end{aligned}
\tag{1}
\]
The last Hessian term vanishes because $\beta^0JS=0$; the first Hessian term cancels the displayed direct derivative term and leaves the right side. Thus (1) retains the complete moving-Jacobian contribution.

For $S\in W_s$ and $E,E'\in W_e$, define
\[
\mathcal M_S(E,E')
=\operatorname{top}_B\bigl((JE)^{\mathsf T}S JE'\bigr).
\]
The invariant-contraction argument from the Cartan triangle note shows that $\mathcal M$ is a scalar multiple of
\[
I(S,E,E')=\operatorname{Tr}(T_ST_ET_{E'}).
\tag{2}
\]
All self-contractions vanish by trace-freeness, and a double-directed contraction cycle vanishes because the $W_s$ upper indices are symmetric while lower indices are antisymmetric. The remaining bidirected triangle gives (2).

## Calibration by an actual circulation

Take the $W_e$ vectors
\[
E_{12}=x_3y_4-x_4y_3,\qquad
E'_{34}=x_1y_2-x_2y_1,
\]
with sole independent entries as displayed. For
\[
S_{ij}=c_{ij}(x_iy_j+x_jy_i),
\qquad c^{\mathsf T}=-c,\qquad c\mathbf1=0,
\]
the triangle invariant is
\[
I(S,E,E')=c_{13}+c_{14}+c_{23}+c_{24}.
\tag{3}
\]

Temporarily allow arbitrary skew $c$ in order to compute two coefficients of the pure middle term. The same permutation symmetries used in the first deformation note give
\[
\mathcal M_S(E,E')
=\alpha S_{\mathrm{cross}}
+b\bigl(S_{\mathrm{lower,out}}-S_{\mathrm{upper,out}}\bigr),
\tag{4}
\]
where
\[
\begin{aligned}
S_{\mathrm{cross}}&=c_{13}+c_{14}+c_{23}+c_{24},\\
S_{\mathrm{lower,out}}&=\sum_{i\in\{1,2\}}\sum_{k=5}^q c_{ik},\\
S_{\mathrm{upper,out}}&=\sum_{j\in\{3,4\}}\sum_{k=5}^q c_{jk}.
\end{aligned}
\]
For the cross coefficient $c_{13}$, the previous explicit exterior calculation gives
\[
\alpha=-\kappa_m.
\tag{5}
\]
At that single coefficient both Hessian contributions to the full derivative vanish, so the accepted calculation is also the coefficient of this pure middle term.

For clarity, the needed outside coefficient can be computed directly without differentiating $J$. Put $h=(m-1)!$, $R=\{6,\ldots,q\}$, and $B_R=v_{m-2}(R)$ in the balanced-word notation of the first deformation note. Then
\[
(JE)_5=2h\,x_3y_3x_4y_4B_R.
\]
The $c_{15}$ contribution uses only this carrier and carrier $1$ of $JE'$, since $(JE)_1=0$. The latter is
\[
(JE')_1
=h\,x_2y_2
\left[
-x_1v_{m-2}(\{5\}\cup R)
+y_1v_{m-1}(\{5\}\cup R)
\right].
\]
Multiplication by
\[
S_{51}=-c_{15}(x_5y_1+x_1y_5)
\]
retains only the balanced part at physical indices $1,5$. Its square contributes $-2x_1y_1x_5y_5$. Therefore
\[
b=-4h^2\binom{2m-4}{m-2}
=-\kappa_m\frac{q-3}{q-4}.
\tag{6}
\]
This calculation also covers $m=2$, where $R$ is empty and $v_0(R)=1$.

Now impose $c\mathbf1=0$. The outside sums in (4) become $-S_{\mathrm{cross}}$ and $S_{\mathrm{cross}}$, respectively. Equations (4)–(6) give
\[
\mathcal M_S(E,E')
=\left[-\kappa_m+2\kappa_m\frac{q-3}{q-4}\right]
S_{\mathrm{cross}}
=\kappa_m\frac{q-2}{q-4}I(S,E,E').
\]
The invariant is nonzero, for example on the circulation supported on the directed triangle $(1,3,5)$. Uniqueness of the invariant therefore proves the formula on the entire indicated modules. Together with (1),
\[
\boxed{\qquad
F_E(S,E')
=-\kappa_m\frac{q-2}{q-4}
\operatorname{Tr}(T_ST_ET_{E'}),
\qquad
S\in W_s,\quad E,E'\in W_e.
\qquad}
\tag{7}
\]

## Consequence on the surviving zero weight

Let $H=\mathbf1^\perp\subset\mathbb C^q$. At a regular circulation $c\in\mathfrak{so}(H)$, the surviving zero-weight spaces from the previous note are
\[
Z_s=\{z\in\mathfrak{so}(H):[z,c]=0\},
\]
and
\[
Z_e=\operatorname{rad}\left(
(d,w)\longmapsto\operatorname{tr}_H(dcw)
\ \text{on}\quad
V=\{d\in\operatorname{Sym}(H):\operatorname{diag}d=0\}
\right).
\]
They satisfy $\dim Z_s=m$ and $\dim Z_e\le q-m=m+1$ on the established open.

For a weight-zero $W_e$ direction $d\in V$, the off-diagonal matrix-unit contributions to the trace in (7) cancel in opposite pairs. Hence the exact mixed pairing reduces to
\[
\boxed{\qquad
F_d(z,w)
=-\kappa_m\frac{q-2}{q-4}\operatorname{tr}_H(zdw),
\qquad z\in Z_s,\quad w\in Z_e.
\qquad}
\tag{8}
\]
This gives an ordinary matrix problem for any attempted further rank gain.

One direction in $Z_s$ is universally null for these mixed variations:
\[
F_d(c,w)=0
\qquad(d\in V,\ w\in Z_e).
\tag{9}
\]
Indeed,
\[
\operatorname{tr}(cdw)=-\operatorname{tr}(dcw)=0,
\]
where the first equality uses skew symmetry of $c$ and symmetry of $d,w$, and the second is exactly the defining radical condition for $w$.

Thus a weight-zero $W_e$ perturbation can couple at most $m-1$ of the $m$ surviving $W_s$ directions. Whether some actual $d\in V$ reaches that rank remains open here. If it does, the previous zero-sector allowance would drop to at most four dimensions, including the canonical line. Equation (9) identifies a remaining direction that would still require a different or higher-order mechanism.
