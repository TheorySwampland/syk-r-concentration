# Root and zero weight in the high odd first variation

Date: 2026-10-27. Author: Lacia research team.

Status: a complete root-sector rank calculation and a linear bound for the zero-sector radical, awaiting independent review. For every odd $q=2m+1\ge5$, one generic actual circulation direction makes all root and four-distinct weight sectors nondegenerate. Its first-variation radical consists of the extreme-weight space, of dimension $3\binom q3$, and a zero-weight space of dimension at most $q+1$. Combining this with the established triple deformation gives the actual whole-block bound
\[
\operatorname{corank}M_{q-2}\le \binom q3+q+1
\]
on a nonempty open. Removing the remaining cubic term requires coupling the residual extreme-weight lines.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, numerical rank calculation, or additional review of an unchanged result is used. This note uses the complete initial radical and first derivative from the [first deformation note](20261027-critical-high-odd-first-deformation.md), and the exact invariant contractions from the [Cartan triangle note](20261027-high-odd-cartan-triangle.md).

## Setup and statement

Write $B=X\oplus Y$, where $X$ and $Y$ are two copies of the $q$-dimensional carrier space $A$, and retain the actual point
\[
\beta^0_{ij}=x_iy_j-x_jy_i.
\]
Let $\mathcal D=\Lambda^2A^*\otimes\Lambda^2B$, let $P$ be the signed maximal-Pfaffian vector, and put $J_\beta=dP_\beta$. The alternating form for the entire high odd block, up to its fixed common sign, is
\[
\mathcal B_\beta(\delta,\varepsilon)
=\operatorname{top}_B\bigl((J_\beta\delta)^{\mathsf T}\beta J_\beta\varepsilon\bigr).
\]
At $\beta^0$, its complete radical and dimension are
\[
K=\mathbb C\beta^0\oplus W_e\oplus W_s,
\qquad
k_0=\dim K=q^2\left(\binom q2-2\right)+2.
\tag{1}
\]
Both large summands here have body-torus weight zero. Reflection $x_i\leftrightarrow y_i$ acts positively on $W_e$ and negatively on $W_s$.

For an actual direction $\eta$, define the full first derivative
\[
F_\eta(\delta,\varepsilon)
=\left.\frac d{dt}\right|_{t=0}
\mathcal B_{\beta^0+t\eta}(\delta,\varepsilon).
\tag{2}
\]
We use the circulation direction
\[
\eta_{ij}=c_{ij}(x_iy_j+x_jy_i),
\qquad
c^{\mathsf T}=-c,\qquad c\mathbf1=0.
\tag{3}
\]
It belongs to $W_s$ and has weight zero for the full diagonal $\operatorname{GL}(A)$ torus.

Put $H=\mathbf1^\perp\subset\mathbb C^q$ for the standard nondegenerate symmetric bilinear form. Then the circulation space in (3) is naturally $\mathfrak{so}(H)$, extended by zero on $\mathbb C\mathbf1$.

**Theorem.** There is a nonempty open of the actual circulation space on which
\[
\operatorname{rad}(F_\eta|_K)
=W\oplus Z_\eta,
\qquad
\dim W=3\binom q3,
\qquad
\dim Z_\eta\le q+1.
\tag{4}
\]
Here $W$ is the sum of the extreme weight lines $2e_a-e_b-e_i$, with $a,b,i$ distinct, and $Z_\eta$ has weight zero.

In particular, using the already established triple direction and two Schur arguments,
\[
\boxed{\qquad
\operatorname{corank}M_{q-2}(\beta)
\le \binom q3+q+1
\qquad}
\tag{5}
\]
on a nonempty open of unrestricted actual $\mathcal D$.

## Exact contraction and weight decomposition

Represent an element of $W_s$ or $W_e$ by
\[
\delta_{bd}=\sum_{a,c}\delta^{ac}_{bd}x_ay_c.
\]
The lower indices are antisymmetric. The upper indices are symmetric for $W_s$ and antisymmetric for $W_e$, and every contraction of one upper and one lower index vanishes. Define the ordinary linear map
\[
(T_\delta U)^a_b
=\sum_{c,d}\delta^{ac}_{bd}U^d_c.
\tag{6}
\]
It annihilates the identity and preserves $\mathfrak{sl}(A)$. Relative to the trace pairing, $T_\delta$ is skew-adjoint for $\delta\in W_s$ and self-adjoint for $\delta\in W_e$.

Put
\[
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1}.
\]
With the conventions in (2) and (6), the exact formulas established in the Cartan triangle note are
\[
\begin{aligned}
F_\eta(\delta,\varepsilon)
&=\kappa_m\operatorname{Tr}(T_\delta T_\eta T_\varepsilon),
&&\delta,\varepsilon\in W_s,\\
F_\eta(\delta,\varepsilon)
&=\kappa_m\frac q{q-4}
\operatorname{Tr}(T_\delta T_\eta T_\varepsilon),
&&\delta,\varepsilon\in W_e.
\end{aligned}
\tag{7}
\]
These are formulas for the full derivative. In particular, the second line includes both moving-Jacobian terms from differentiating $\mathcal B_\beta$; they have not been discarded.

For the direction (3), the operator $T_\eta$ has the particularly simple action
\[
T_\eta(E_{ab})=-c_{ab}E_{ab}\quad(a\ne b),
\qquad
T_\eta(\operatorname{diag}h)=\operatorname{diag}(ch).
\tag{8}
\]
The row-sum condition makes the identity a zero vector for this action.

For reference, the complete weight decomposition of $K$ is as follows. Write $n=\binom q2$.

| Weight type | Number of weights | Multiplicity in $W_e$ | Multiplicity in $W_s$ |
|---|---:|---:|---:|
| $e_a+e_b-e_c-e_d$, four distinct labels | $6\binom q4$ | $1$ | $1$ |
| $e_a-e_b$, $a\ne b$ | $q(q-1)$ | $q-3$ | $q-2$ |
| $2e_a-e_b-e_i$, three distinct labels | $3\binom q3$ | $0$ | $1$ |
| $0$ | $1$ | $n-q$ | $n-q+1$ |

The canonical line adds one more zero-weight dimension. These cases exhaust the possible two-upper, two-lower weights: the lower exterior square cannot repeat an index. The total zero-weight dimension is therefore
\[
1+(n-q)+(n-q+1)=(q-1)(q-2).
\tag{9}
\]
The four-distinct sector is already nondegenerate for one generic circulation by the first deformation note. We now handle the root and zero sectors.

## Root pairing in the symmetric-upper summand

Fix the root $e_1-e_2$ and set $R=[q]\setminus\{1,2\}$ and $r=|R|=q-2$. For $k\in R$, let $v_k$ have sole independent entry
\[
(v_k)_{2k}=x_1y_k+x_ky_1,
\]
and let $v_1$ have sole independent entry $(v_1)_{21}=x_1y_1$. A vector of this root in $W_s$ has the form
\[
\delta=p_1v_1+\sum_{k\in R}p_kv_k,
\qquad
p_1=-\sum_{k\in R}p_k.
\tag{10}
\]
The displayed constraint is precisely the vanishing contraction in this weight. Thus $p=(p_k)_{k\in R}$ gives $r$ independent coordinates.

For the opposite root, use the analogous vector $\varepsilon$ with lower pairs $(1,k)$, upper pairs $(2,k)$, and coefficient $z_2=-\sum_R z_k$ on the entry $(\varepsilon)_{12}=z_2x_2y_2$. Define the full $q$-vectors
\[
P=(p_1,0,(p_k)_{k\in R}),
\qquad
Q=(0,z_2,(z_k)_{k\in R}).
\]
Directly from (6), the nonzero transitions of $T_\delta$ are
\[
\begin{aligned}
\operatorname{diag}h&\longmapsto (P^{\mathsf T}h)E_{12},&
E_{21}&\longmapsto-\operatorname{diag}P,\\
E_{2k}&\longmapsto-p_kE_{1k},&
E_{k1}&\longmapsto p_kE_{k2}.
\end{aligned}
\tag{11}
\]
The analogous four transitions for $T_\varepsilon$ exchange $1,2$ and $p,z$.

Tracing the composite in (7), using (8) and (11), gives
\[
\operatorname{Tr}(T_\delta T_\eta T_\varepsilon)
=-P^{\mathsf T}cQ
+\sum_{k\in R}p_kz_k(c_{1k}-c_{2k}-c_{12}).
\tag{12}
\]
For example, the diagonal subspace contributes $-c_{12}\sum p_kz_k$, the line $E_{12}$ contributes $-P^{\mathsf T}cQ$, and the lines $E_{1k}$ and $E_{k2}$ contribute $p_kz_k(c_{1k}-c_{2k})$.

After substituting (10), the matrix of this pairing is $-\kappa_m M(c)$, where
\[
M(c)_{k\ell}
=c_{12}-c_{1\ell}+c_{2k}+c_{k\ell}
-\mathbf1_{k=\ell}(c_{1k}-c_{2k}-c_{12}).
\tag{13}
\]
Use the actual circulation
\[
c_{12}=r,\qquad
c_{2k}=1,\qquad
c_{1k}=-1\quad(k\in R),\qquad
c_{k\ell}=0\quad(k,\ell\in R).
\tag{14}
\]
Every row sum is zero. Equation (13) becomes
\[
M(c)=q(I_r+\mathbf1_r\mathbf1_r^{\mathsf T}).
\tag{15}
\]
Its eigenvalues are $q$ on $\mathbf1_r^\perp$ and $q(r+1)$ on $\mathbb C\mathbf1_r$, so it is invertible. This proves that the entire $W_s$ root pairing is nondegenerate on a nonempty open.

## Root pairing in the antisymmetric-upper summand

For $k\in R$, now let $v_k$ have sole independent entry
\[
(v_k)_{2k}=x_1y_k-x_ky_1.
\]
A vector of root $e_1-e_2$ in $W_e$ is
\[
\delta=\sum_{k\in R}p_kv_k,
\qquad
\sum_{k\in R}p_k=0.
\tag{16}
\]
Use the analogous opposite-root vector with coefficients $z_k$, also summing to zero. Both spaces have dimension $r-1=q-3$.

The changes from (11) are
\[
E_{21}\longmapsto\operatorname{diag}P,
\qquad
E_{k1}\longmapsto-p_kE_{k2},
\]
where $P$ has entries $p_k$ on $R$ and zero entries on $\{1,2\}$. The other two transitions are unchanged. The full trace is therefore
\[
\operatorname{Tr}(T_\delta T_\eta T_\varepsilon)
=p^{\mathsf T}c_Rz
+\sum_{k\in R}p_kz_k(c_{12}+c_{1k}-c_{2k}).
\tag{17}
\]
Here $c_R$ denotes the restriction of $c$ to $R$.

At the same circulation (14), this gives
\[
F_\eta(\delta,\varepsilon)
=\kappa_m\frac q{q-4}(r-2)\sum_{k\in R}p_kz_k
=\kappa_m q\sum_{k\in R}p_kz_k.
\tag{18}
\]
The standard bilinear form on $\mathbb C^r$ restricts nondegenerately to $\sum_Rp_k=0$, since the complementary all-ones vector has nonzero norm $r$. Thus the whole $W_e$ root pairing is nondegenerate as well.

Permuting the labels proves that every root-pair determinant is a nonzero polynomial on the circulation space. The common nonvanishing locus of these determinants and the four-distinct determinants is nonempty. Consequently one generic actual circulation makes all of these sectors nondegenerate simultaneously, accounting for
\[
12\binom q4+q(q-1)(2q-5)
\tag{19}
\]
dimensions of $K$.

## Zero pairing as an ordinary matrix form

The zero-weight part of $W_s$ consists of the same circulation tensors as (3), with $c$ replaced by a skew matrix $d$ satisfying $d\mathbf1=0$. Thus it is $\mathfrak{so}(H)$.

The zero-weight part of $W_e$ consists of
\[
\delta_{ij}=d_{ij}(x_iy_j-x_jy_i),
\qquad
d^{\mathsf T}=d,\qquad
d_{ii}=0,\qquad
d\mathbf1=0.
\]
Write
\[
V=\{d\in\operatorname{Sym}(H):\operatorname{diag}d=0\}.
\tag{20}
\]
Here matrices on $H$ are extended by zero on $\mathbb C\mathbf1$.

For either type, $T_\delta$ acts on diagonal matrices by the ordinary matrix $d$. On $E_{ab}$ it acts by $-d_{ab}$. In the trace of $T_\delta T_\eta T_\varepsilon$, the off-diagonal terms cancel in the pair $(a,b),(b,a)$: $c$ is skew, while the product $d_{ab}e_{ab}$ is symmetric under this exchange in both cases. Thus the exact zero-weight pairings from (7) are
\[
\begin{aligned}
F_\eta(d,e)&=\kappa_m\operatorname{tr}_H(dce),
&&d,e\in\mathfrak{so}(H),\\
F_\eta(d,e)&=\kappa_m\frac q{q-4}\operatorname{tr}_H(dce),
&&d,e\in V.
\end{aligned}
\tag{21}
\]
Both are alternating. They are scalar multiples of the ordinary commutator form, since
\[
2\operatorname{tr}(dce)=\operatorname{tr}([d,c]e).
\tag{22}
\]

Choose $c$ regular semisimple in $\mathfrak{so}(H)$, with distinct nonzero squared rotation frequencies. Since $\dim H=2m$, its centralizer in $\mathfrak{so}(H)$ has dimension $m$. The trace pairing is nondegenerate on this Lie algebra, so (22) proves
\[
\operatorname{corank}(F_\eta|_{(W_s)_0})=m.
\tag{23}
\]

On the full space $\operatorname{Sym}(H)$, the radical of the same alternating form is the symmetric centralizer of $c$, again of dimension $m$. In an orthogonal decomposition into the $m$ rotation planes, it is spanned by the orthogonal plane projectors. We next ensure that its intersection with $V$ is zero.

## Explicit transversality for the symmetric zero-diagonal space

The diagonal map
\[
\operatorname{Sym}(H)\longrightarrow\mathbb C^q
\]
is surjective. Indeed, a linear relation among its coordinate functionals would give a diagonal matrix $\operatorname{diag}\lambda$ whose quadratic form vanishes on $H$. Evaluating on $e_i-e_j$ gives $\lambda_i+\lambda_j=0$ for every distinct pair, which forces $\lambda=0$ when $q\ge3$. Hence
\[
\operatorname{codim}_{\operatorname{Sym}(H)}V=q.
\tag{24}
\]

An explicit regular $c$ makes the symmetric centralizer transverse to $V$. Use the real orthonormal Helmert basis of $H$:
\[
f_k=\frac{e_1+\cdots+e_k-k e_{k+1}}{\sqrt{k(k+1)}},
\qquad k=1,\ldots,2m.
\]
Group it into planes
\[
H_j=\operatorname{span}(f_{2j-1},f_{2j}),
\qquad j=1,\ldots,m,
\]
and let $c$ act by a rotation of nonzero frequency $\lambda_j$ on $H_j$, with the $\lambda_j^2$ pairwise distinct. This is a real skew matrix with $c\mathbf1=0$, hence an actual circulation direction.

Let $P_j$ be the orthogonal projector onto $H_j$. The symmetric centralizer is
\[
R_c=\operatorname{span}(P_1,\ldots,P_m).
\]
The projector $P_j$ is supported in coordinates at most $2j+1$, and its diagonal entry at $2j+1$ is nonzero. Therefore the diagonal vectors $\operatorname{diag}P_j$ are linearly independent: evaluating successively at $2m+1,2m-1,\ldots,3$ gives a triangular system. It follows that
\[
V\cap R_c=0.
\tag{25}
\]
Regularity and (25) are open conditions, so they hold on a nonempty open of the circulation space.

We use the following elementary restriction bound. If an alternating form on a vector space $E$ has radical $R$ of dimension $r$, and a subspace $V\subset E$ of codimension $a$ satisfies $V\cap R=0$, then
\[
\operatorname{corank}(B|_V)\le a-r.
\tag{26}
\]
Indeed, $V$ embeds into the symplectic quotient $E/R$ with codimension $a-r$. Its restricted radical has dimension at most that codimension.

Apply (26) with $E=\operatorname{Sym}(H)$, $a=q$, and $r=m$. Equations (21), (24), and (25) yield
\[
\operatorname{corank}(F_\eta|_{(W_e)_0})\le q-m.
\tag{27}
\]
Including the $m$-dimensional radical in (23) and the canonical scalar line, the entire zero-weight radical has dimension at most
\[
1+m+(q-m)=q+1.
\tag{28}
\]

## Global first variation and the remaining perturbation

All the required conditions are nonempty opens in the same irreducible circulation space: the root and four-distinct determinant conditions, regularity, and transversality (25). They therefore hold for one common actual direction $\eta^0$.

Because $\eta^0$ has full diagonal weight zero, its first variation pairs only opposite weights. Its reflection sign prevents mixing $W_e$ with $W_s$. The extreme weights $2e_a-e_b-e_i$ have no opposites anywhere in $\mathcal D$, so their entire space $W$ lies in the radical. The canonical line also lies in the radical by differentiation of $\mathcal B_\beta(\beta,-)=0$. The complete weight table, (19), and (28) now prove (4).

For completeness, the previous triple direction $\eta^1$ satisfies
\[
\operatorname{rank}(F_{\eta^1}|_W)=2\binom q3.
\]
Choose a nondegenerate complement $E$ to $\operatorname{rad}(F_{\eta^0}|_K)$. On the fixed subspace $E\oplus W$, the form
\[
F_{\eta^0+s\eta^1}
\]
has an invertible $E$ block at $s=0$, zero off-diagonal block at $s=0$, and $W$ block $sF_{\eta^1}|_W$. Its Schur correction begins at order $s^2$, so the existing leading minor gives
\[
\operatorname{rank}(F_{\eta^0+s\eta^1}|_K)
\ge k_0-3\binom q3-(q+1)+2\binom q3
=k_0-\binom q3-q-1
\tag{29}
\]
for generic actual $s$.

Fix such an $s$ and put $\eta=\eta^0+s\eta^1$. The Schur complement of the nondegenerate part of $\mathcal B_{\beta^0+t\eta}$ is
\[
tF_\eta|_K+O(t^2).
\]
A second leading-minor argument therefore gives (5) for generic actual $t$, and hence on a nonempty open of unrestricted $\mathcal D$. The same coefficient $\beta^0+t\eta$ is used throughout. This argument is compatible with intersecting the resulting rank open with the previously established Jacobian-injection and highest-even-block opens.

After the triple deformation, the unresolved extreme contribution has one line for each unordered triple, while the zero-sector contribution is already bounded by $q+1$. The next needed perturbation must pair those residual extreme lines and retain the quadratic Schur correction from the already nondegenerate sectors. Such a coupling is not proved here. The present result resolves every root-weight sector and replaces the quadratic zero-sector allowance by a linear one; it does not claim a complete critical coefficient or a new RC case.
