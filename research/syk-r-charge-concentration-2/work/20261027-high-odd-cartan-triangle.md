# Cartan contraction for the high odd variation

Date: 2026-10-27. Author: Lacia research team. Status: exact invariant identification with coefficient calibration, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank certificate is used.

Retain the actual point $\beta^0_{ij}=x_i y_j-x_j y_i$ and the complete initial radical $K=\mathbb C\beta^0\oplus W_e\oplus W_s$ from the [first-deformation theorem](20261027-critical-high-odd-first-deformation.md). The formulas below identify its actual first variation, including the moving-Jacobian contribution on $W_e$. They do not determine the generic radical dimension of the resulting invariant cubic.

## Tensor operator

Put $q=2m+1\ge5$ and
\[
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1}.
\]
Use the coefficient convention
\[
\delta_{bd}=\sum_{a,c}\delta^{ac}_{bd}x_a y_c.
\]
For $W_s$, the upper indices are symmetric and the lower indices antisymmetric; for $W_e$, both pairs are antisymmetric. In either space all upper-lower contractions vanish. Define an operator on $\operatorname{End}(A)$ by
\[
(T_\delta X)^a_b=\sum_{c,d}\delta^{ac}_{bd}X^d_c.
\tag{1}
\]
Tracefreeness implies $T_\delta(I)=0$ and $\operatorname{tr}(T_\delta X)=0$. Thus (1) restricts faithfully to $\mathfrak{sl}(A)$. For the nondegenerate form $(X,Y)=\operatorname{tr}(XY)$, exchanging the two arguments interchanges both upper indices and both lower indices. Consequently
\[
T_s^*=-T_s\quad(s\in W_s),\qquad
T_e^*=T_e\quad(e\in W_e).
\tag{2}
\]
In particular, $W_s$ embeds in $\mathfrak{so}(\mathfrak{sl}(A),\operatorname{tr})$.

Every trace below may be taken on $\mathfrak{sl}(A)$ or on $\operatorname{End}(A)$: the additional scalar direction is killed. Explicitly,
\[
\operatorname{Tr}(T_\delta T_\eta T_\varepsilon)
=\sum_{a,b,c,d,e,f}
\delta^{ac}_{bd}\eta^{de}_{cf}\varepsilon^{fb}_{ea}.
\tag{3}
\]

## Unique triangle invariant

The spaces of invariant trilinear forms on $W_s^3$ and on $W_s\otimes W_e\otimes W_e$ each have dimension at most one. Indeed, invariant tensor contractions pair the six upper indices with the six lower indices. A contraction within one factor vanishes by tracefreeness. A contraction with both upper indices of a $W_s$ factor landing in the same other factor vanishes by symmetric-upper versus antisymmetric-lower symmetry.

After removing loops, the directed contraction graph has three vertices, each with indegree and outdegree two. Its only possibilities are the two doubled directed triangles and the bidirected triangle. Each doubled triangle has both upper indices of the $W_s$ factor landing at the same other factor, so vanishes. The bidirected triangle gives (3); all choices of index ordering differ by fixed symmetry signs. Complete reducibility allows invariant forms on the tracefree summands to be extended to the ambient tensor spaces, so this contraction argument applies to the stated summands themselves. The nonzero evaluations below show that both invariant spaces are exactly one-dimensional.

## Actual coefficient and sign

Let
\[
F_\eta(\delta,\varepsilon)
=\left.\frac{d}{dt}\right|_{0}\mathcal B_{\beta^0+t\eta}(\delta,\varepsilon)
\]
be the actual first variation. For every $\eta\in W_s$,
\[
\boxed{
\begin{aligned}
F_\eta(\delta_s,\varepsilon_s)
&=-\kappa_m\operatorname{Tr}(T_\eta T_{\delta_s}T_{\varepsilon_s}),\\
F_\eta(\delta_e,\varepsilon_e)
&=-\kappa_m\frac q{q-4}
\operatorname{Tr}(T_\eta T_{\delta_e}T_{\varepsilon_e}).
\end{aligned}}
\tag{4}
\]
Reflection gives $F_\eta(W_s,W_e)=0$, and the canonical line $\mathbb C\beta^0$ is radical. Thus (4) describes the entire first variation on $K$ for every actual $W_s$ direction.

Here is a coefficient calibration for the first formula. Let $u,v,w$ have respective sole ordered entries
\[
u_{23}=x_1y_1,\qquad v_{31}=x_2y_2,\qquad w_{12}=x_3y_3.
\]
Their only Jacobian components are respectively
\[
(J_0u)_1=h x_1y_1v_{m-1}(R),\quad
(J_0v)_2=h x_2y_2v_{m-1}(R),\quad
(J_0w)_3=h x_3y_3v_{m-1}(R),
\]
where $h=(m-1)!$ and $R=[q]\setminus\{1,2,3\}$. The body-volume coefficient gives $F_u(v,w)=\kappa_m$. On the matrix-unit space, $T_uT_vT_w$ has trace $-1$: its sole nonzero diagonal contribution is $E_{13}\mapsto-E_{13}$. The invariant uniqueness proves the first formula in (4).

For the second formula, take $\delta_{12}=x_3y_4-x_4y_3$, $\varepsilon_{34}=x_1y_2-x_2y_1$, and a tracefree circulation direction $\eta_{ij}=c_{ij}(x_i y_j+x_j y_i)$. The operator $T_\delta T_\varepsilon$ is the identity on $\langle E_{31},E_{32},E_{41},E_{42}\rangle$ and is zero elsewhere. Hence
\[
\operatorname{Tr}(T_\eta T_\delta T_\varepsilon)
=c_{13}+c_{14}+c_{23}+c_{24}.
\]
The full coefficient calculation (37) in the first-deformation note gives the second formula in (4), since its constant $a_m$ equals $\kappa_m$. This calibration includes the Jacobian-motion terms; they have not been discarded.

For either sector, moving $T_\eta$ from the first to the middle position changes the sign. Equivalently,
\[
F_\eta(\delta_s,\varepsilon_s)
=\kappa_m\operatorname{Tr}(T_{\delta_s}T_\eta T_{\varepsilon_s}),
\tag{5}
\]
and the $W_e$ formula has the additional factor $q/(q-4)$.

## Restricted Cartan form

Define $C(\delta,\eta,\varepsilon)=F_\delta(\eta,\varepsilon)$ on $W_s^3$. Equation (2) implies
\[
\boxed{\qquad
C(\delta,\eta,\varepsilon)
=-\frac{\kappa_m}{2}
\operatorname{Tr}\bigl(T_\delta[T_\eta,T_\varepsilon]\bigr).
\qquad}
\tag{6}
\]
Thus the actual cubic is a nonzero scalar multiple of the restricted Cartan three-form of the stated orthogonal Lie algebra.

This identification does not turn its radical into an ordinary centralizer. The tensor decomposition gives
\[
\mathfrak{so}(\mathfrak{sl}(A))
=\operatorname{ad}\mathfrak{sl}(A)\oplus T(W_s)\oplus T(W_s^*).
\]
The trace pairing pairs the last two summands nondegenerately and vanishes on either one with itself. Also $[T(W_s),T(W_s)]$ has zero adjoint component: pair the bracket with an adjoint operator and use trace invariance and the isotropy of $T(W_s)$. Therefore the exact radical condition is
\[
\boxed{\quad
\operatorname{rad}(\iota_\eta C)
=\{\delta\in W_s:[T_\eta,T_\delta]\in T(W_s)\}.
\quad}
\tag{7}
\]
Commuting elements give only a subspace of this radical. A regular centralizer calculation in the ambient orthogonal Lie algebra therefore does not by itself bound (7).

For the exchange used in the extreme-weight construction, take distinct $a,d,i,j$, with $u_{di}=x_ay_a$, $v_{aj}=x_dy_d$, and $\eta_{ad}=x_i y_j+x_j y_i$. Then (3) gives $\operatorname{Tr}(T_\eta T_uT_v)=1$, so $F_\eta(u,v)=-\kappa_m$. Replacing the two source vectors by $u'_{ai}=x_dy_d$, $v'_{dj}=x_ay_a$ changes the trace to $-1$ and the coefficient to $+\kappa_m$. These are ordered-pair conventions; sorting a lower pair introduces its usual exterior sign.

No generic radical dimension for (7) is asserted here. The retained result is the exact shared-coefficient triangle formula on both large radical summands, its Cartan interpretation, and the distinction between the restricted radical and an ambient centralizer.
