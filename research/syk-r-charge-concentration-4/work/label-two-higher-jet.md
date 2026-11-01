# Exact Cauchy propagation and joint commutator detection

Date: 2026-11-01. Status: the closed polynomial Cauchy extension and bounded joint-detection theorem below have full derivations; independent review is pending. The actual higher Schur equations have not been identified with this family of observations.

The [entry](../ENTRY.md) was reread in full. The complete [label-two Navier model](primitive-kernel-equation.md) and [boundary commutator](label-two-commutator.md) are inputs. The depth remains symbolic; no physical-instance matrix or numerical rank is used.

## A closed polynomial extension

Keep orthogonal coordinates $(u,v,t)$, write $r=(u,v)$, and put $\delta=\partial_u^2+\partial_v^2$. For a boundary polynomial vector $g=(g_T,g_3)$, the unique solution of

$$
(\Delta I-2\nabla\operatorname{div})p=0,
\qquad p|_{t=0}=0,
\qquad \partial_tp|_{t=0}=g
$$

can be written without an implicit recurrence. Define the formal differential series

$$
C(t)=\sum_{k\ge0}\frac{(-\delta)^kt^{2k}}{(2k)!},
\qquad
S(t)=\sum_{k\ge0}\frac{(-\delta)^kt^{2k+1}}{(2k+1)!},
$$

$$
T(t)=\frac{tC(t)-S(t)}{\delta}
=\sum_{k\ge1}\frac{(-1)^k\,2k\,\delta^{k-1}t^{2k+1}}{(2k+1)!}.
\tag{1}
$$

Each sum terminates when applied to any polynomial. The quotient defining $T$ is the displayed polynomial differential series; no inverse of $\delta$ is used.

Then the complete Cauchy extension is

$$
\boxed{
\begin{aligned}
p_T&=S(t)g_T+tS(t)\nabla_Tg_3
+T(t)\nabla_T\operatorname{div}_Tg_T,\\
p_3&=t\bigl(C(t)g_3-S(t)\operatorname{div}_Tg_T\bigr).
\end{aligned}}
\tag{2}
$$

For a derivation, let $d=\operatorname{div}p$. Taking divergence of the Navier equation gives $\Delta d=0$. Its Cauchy values are

$$
d|_{t=0}=g_3,
\qquad
\partial_td|_{t=0}=-\operatorname{div}_Tg_T,
$$

so $d=C(t)g_3-S(t)\operatorname{div}_Tg_T$. The vector $H=p-xd$, where $x=(u,v,t)$, is harmonic because $\Delta(xd)=2\nabla d$. Its Cauchy data are

$$
H|_{t=0}=(-r g_3,0),
\qquad
\partial_tH|_{t=0}=(g_T+r\operatorname{div}_Tg_T,0).
$$

Thus $H_3=0$. The tangential expression for $p=H+xd$ is simplified using

$$
[r,C(t)]=tS(t)\nabla_T,
\qquad
[S(t),r]=T(t)\nabla_T,
$$

which follow termwise from $[\delta,r_i]=2\partial_i$. This proves (2). The polynomial Cauchy uniqueness from the preceding note ensures it is the actual extension in every homogeneous degree.

For the normalized body operators $A=(t^2)^{-1}tu$ and $B=(t^2)^{-1}tv$ on $B_s=S_s\otimes\mathbb C^3$, insert (2) into

$$
Af=\frac{uf}{t}-\frac{p(uf|_{t=0})}{t^2},
\qquad
Bf=\frac{vf}{t}-\frac{p(vf|_{t=0})}{t^2}.
\tag{3}
$$

The negative powers cancel exactly. Equations (1)--(3) supply all body Taylor coefficients needed by a higher Schur calculation.

## A bounded family detects every source

Let $C=[A,B]$ denote the actual commutator, and let $\pi$ restrict a polynomial source to $t=0$. The preceding note proves that the tangential block of $\pi C$ is invertible and that its normal block is zero. In particular

$$
\pi Cf=0\quad\Longleftrightarrow\quad
(\pi f)_T=0.
\tag{4}
$$

The equivalence concerns the induced boundary operator. In particular $Cf=0$ implies the condition on the right.

**Joint-detection theorem.** For every $s\ge0$,

$$
\boxed{
\left[CA^kf=0\ (0\le k\le s+1),\quad
CBA^kf=0\ (0\le k\le s)\right]
\quad\Longrightarrow\quad f=0.}
\tag{5}
$$

To prove this, suppose $f\ne0$ and write $f=t^kg$ with $0\le k\le s$ and $g_0=g|_{t=0}\ne0$. The exact multiplier identity

$$
A(tw)=uw
$$

gives $A^kf=u^kg$. By $CA^kf=0$ and (4), the nonzero boundary $u^kg_0$ has no tangential component. Hence $g_0=(0,0,\gamma)$ with $\gamma\ne0$.

Set $f'=A^kf$, write $f'=f'_0+tf'_1+O(t^2)$, and put $\gamma'=u^k\gamma$. The first two Cauchy coefficients in the previous note give

$$
(Af')_T|_{t=0}=u(f'_1)_T-\nabla_T(u\gamma'),
\qquad
(Bf')_T|_{t=0}=v(f'_1)_T-\nabla_T(v\gamma').
$$

The hypotheses $CA^{k+1}f=0$ and $CBA^kf=0$, together with (4), make both vectors zero. Multiply the first equality by $v$ and the second by $u$, and subtract. The result is

$$
(v e_u-u e_v)\gamma'=0.
$$

The polynomial ring has no zero divisors, so $\gamma'=0$, a contradiction. This proves (5). The word length is at most $s+1$ throughout.

One immediate consequence is

$$
\boxed{
K\subseteq B_s,\quad AK\subseteq K,\quad BK\subseteq K,
\quad [A,B]K=0
\quad\Longrightarrow\quad K=0.}
\tag{6}
$$

In particular $A$ and $B$ have no common eigenvector over $\mathbb C$. A common eigenline would satisfy all hypotheses in (6).

## The exact limit of the statement

The large kernel of the leading commutator is therefore not preserved by both actual normalized multipliers. Its higher body jets are detected by the explicit finite family in (5). This is stronger than the rank of $[A,B]$ alone and holds uniformly in the body depth.

It is not yet a theorem about the complete axial compound deformation. A moving kernel source can have corrections in previously invertible blocks, and the higher Schur coefficients include those corrections. No proof presently identifies their surviving equations with all the observations in (5). The known persistent primitive relative-harmonic classes also remain part of the original compound problem.

Consequently (5) supplies a concrete possible test for a future higher Schur reduction, not generic channel injection or a full-kernel bound. Any such application must derive the actual higher coefficients and retain the moving-source correction terms.
