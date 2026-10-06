# Nonic Schur augmentation criterion

Date: 2026-10-06. Lacia's bounded symbolic analysis. The accepted nonic certificate is used as a premise and is not replayed, modified, or extended here. This note proves an exact criterion and a local cancellation rule; it does not prove nonvanishing of the remaining Pfaffian scalar.

## Premise

Use the actual exterior pencil and the nonzero principal Pfaffian from [the nonic boundary proof](q9-first-boundary.md), together with the canonical scalar and monomial argument in [the critical Pfaffian analysis](critical-pfaffian.md). Put

$$
M=4,686,825=2d+3,\qquad d=2,343,411,
$$

and order the index set as $T$ followed by

$$
R=(r_1,r_2,r_3)=(15,204,758,\ 34,180,124,\ 79,767,577).
$$

All variables $c_I$ remain the original form coefficients. Write

$$
A(c)=\begin{pmatrix}D&E\\-E^{\mathsf T}&F\end{pmatrix},
\qquad D=A_T,\qquad p=\operatorname{Pf}D\not\equiv0.
$$

Changing from the original index order to this order can change one global Pfaffian sign. All formulas below use this displayed order consistently.

## Exact scalar criterion

Work over the coefficient fraction field, or on the open set $p\ne0$. The determinant-one congruence

$$
\begin{pmatrix}I&0\\E^{\mathsf T}D^{-1}&I\end{pmatrix}
A
\begin{pmatrix}I&-D^{-1}E\\0&I\end{pmatrix}
=\begin{pmatrix}D&0\\0&S\end{pmatrix}
$$

gives the alternating Schur complement

$$
S=F+E^{\mathsf T}D^{-1}E.
\tag{1}
$$

The identity $A(c)c=0$ implies

$$
c_T=-D^{-1}Ec_R,\qquad Sc_R=0.
\tag{2}
$$

At every point with $p\ne0$, the vector $c_R$ is nonzero: otherwise (2) gives $c=0$, where $p=0$.

Fix the scalar $\Psi$ by the canonical cofactor identity

$$
(-1)^{i+1}\operatorname{Pf}(A_{\widehat i})=\Psi(c)c_i.
$$

This is the previously established odd-dimensional identity, not an assumption that the entries of $A$ are independent. Applying the Pfaffian Schur formula to the three possible two-index extensions of $T$ gives

$$
p(S_{23},-S_{13},S_{12})=\Psi(c)(c_{r_1},c_{r_2},c_{r_3}).
$$

Consequently the exact remaining matrix is

$$
\boxed{
S=\frac{\Psi(c)}{p(c)}
\begin{pmatrix}
0&c_{r_3}&-c_{r_2}\\
-c_{r_3}&0&c_{r_1}\\
c_{r_2}&-c_{r_1}&0
\end{pmatrix}.}
\tag{3}
$$

Here $\deg p=\deg\Psi=d$, so the scalar multiplier is a homogeneous rational function of degree zero. In particular,

$$
\begin{aligned}
\operatorname{Pf}(A_{T\cup\{r_1,r_2\}})&=\Psi c_{r_3},\\
\operatorname{Pf}(A_{T\cup\{r_1,r_3\}})&=-\Psi c_{r_2},\\
\operatorname{Pf}(A_{T\cup\{r_2,r_3\}})&=\Psi c_{r_1}.
\end{aligned}
\tag{4}
$$

Thus any one extension is a nonzero polynomial if and only if $\Psi\not\equiv0$; if one is nonzero, all three are nonzero polynomials. At an individual specialization, the extension omitting $r_k$ is invertible precisely when $\Psi(c)c_{r_k}\ne0$. A zero residual coordinate can therefore prevent that particular extension even when the full matrix has corank one.

On $p\ne0$, the only possibilities are $S=0$ and corank three, or $\operatorname{rank}S=2$ and corank one. Finding a nonzero entry at an earlier elimination stage does not distinguish these final possibilities.

## First variation criterion

Suppose an actual coefficient specialization $c_0$ satisfies $p(c_0)\ne0$ and $\Psi(c_0)=0$. Its kernel has dimension three. Put

$$
Z=\binom{-D_0^{-1}E_0}{I_3},\qquad K=\operatorname{im}Z=\ker A(c_0).
$$

For an actual form direction $b$, let $c(t)=c_0+tb$ and $B=A(b)$. Differentiating (1) gives the exact first-order formula

$$
S'(0)=Z^{\mathsf T}BZ.
\tag{5}
$$

Equivalently, this is the restriction of the original trilinear tensor $\tau(b,-,-)$ to $K$. The canonical identity forces $c_0$ into its radical. If $K=\langle c_0,u,v\rangle$, then

$$
S'(0)\ne0
\quad\Longleftrightarrow\quad
\tau(b,u,v)=[b\wedge u\wedge v]_{\mathrm{top}}\ne0.
\tag{6}
$$

There exists a direction satisfying (6) exactly when $u\wedge v\ne0$, by perfect exterior pairing. Any such direction proves $\Psi\not\equiv0$ and raises the rank by two for generic nonzero $t$ on that line. If $u\wedge v=0$, every first variation vanishes; this does not rule out a higher-order rank increase. The criterion requires a specialization with the full accepted minor invertible. The specialization having only the first certificate color nonzero does not meet that requirement.

## Exact first color elimination

There is a smaller calculation that requires no inversion of the full accepted minor. For any color $z$, set

$$
U_z=\{I:|I|=9,\ I\cap z=\varnothing\},\qquad W_z=\mathcal X\setminus U_z.
$$

On $U_z$, every nonzero edge has color $z$. Therefore

$$
A_{U_z}=c_zJ_z,\qquad J_z^2=-I,
$$

where $J_z$ is the signed complement matching in $z^c$. Its inverse is exactly $-J_z/c_z$. On $c_z\ne0$ the remaining matrix is

$$
S^{(z)}=A_{W_z}-\frac1{c_z}E_z^{\mathsf T}J_zE_z.
\tag{7}
$$

For an ordered pivot edge $(I,J)$ with $\varepsilon_{IJ}=\tau(I,J,z)$, its contribution to $S^{(z)}_{x,y}$ is

$$
\frac{\varepsilon_{IJ}}{c_z}
\bigl(A_{J,x}A_{I,y}-A_{I,x}A_{J,y}\bigr).
\tag{8}
$$

These are actual quadratic expressions in the shared color variables. The following local rule determines when a single length-three path certifies a nonzero quadratic coefficient. Take distinct residual endpoints $x,y\in W_z$.

* A path through a color-$z$ pivot edge can exist only if $x\cap y\subseteq z$. In the full first-color block this condition is also sufficient: partition $z^c$ into $I,J$ with $y\setminus z\subseteq I$ and $x\setminus z\subseteq J$.
* For fixed external colors $s,t$, their assignment to the two endpoints determines the path uniquely. Thus one unordered monomial $c_sc_t$ receives at most two contributions, from the two assignments.
* Every path has $s\cap z=z\setminus x$ and $t\cap z=z\setminus y$, after fixing which color is attached to which endpoint. If $x\cap z\ne y\cap z$, the two colors have different intersections with $z$, so the reversed assignment is impossible. The quadratic numerator coefficient is then exactly $+1$ or $-1$.
* If $x\cap z=y\cap z=K$ and a path exists, both assignments occur. Their coefficients cancel for odd $|K|$ and add to $+2$ or $-2$ for even $|K|$.

For the last assertion, write $k=|K|$, $x=e_K\wedge x_U$, $y=e_K\wedge y_U$, and the two coefficient monomials as $e_{z\setminus K}\wedge s_U$ and $e_{z\setminus K}\wedge t_U$. Here $s_U,t_U$ have degree $k$, and $x_U,y_U$ have degree $9-k$. Up to a common orientation sign, the two terms pair $(s_U\wedge x_U)$ with $(t_U\wedge y_U)$ and $(t_U\wedge x_U)$ with $(s_U\wedge y_U)$. Their relative sign is $(-1)^{k^2}=(-1)^k$. The colors are distinct because $k\ge1$ and the two nonempty $U$-supports are disjoint. This proves the stated coefficient rule inside the actual exterior pencil.

In particular, for the first certificate color $z=r_1$ and either other residual vertex $r$, one may take any nine-set $J$ disjoint from both $z$ and $r$, put $I=z^c\setminus J$, and put $s=[27]\setminus(J\cup r)$. The path

$$
z\;--\;I\;--\;J\;--\;r
$$

contributes a unique monomial $c_Jc_s/c_z$ to $S^{(z)}_{z,r}$. Its two colors are distinguished because $J\cap z=\varnothing$ whereas $s\cap z=z\setminus r\ne\varnothing$. Such a $J$ exists since $|[27]\setminus(z\cup r)|=9+|z\cap r|\ge9$.

This proves nonzero first-color fill. It does not prove that the final three-by-three matrix (3) is nonzero after all other pivot eliminations.

## Full augmentation coefficient

Let $\mathcal M$ be the accepted matching on $T$ with color vector $a$. An alternating path between two residual vertices produces a perfect matching on the enlarged vertex set by flipping that path. Its color vector is

$$
\beta=a+\#(\text{added edge colors})-\#(\text{removed edge colors}).
$$

This proves that one Pfaffian summand with monomial $c^\beta$ exists. The actual coefficient is

$$
[c^\beta]\operatorname{Pf}(A_{T\cup\{r_i,r_j\}})
=\sum_{\substack{\mathcal N\text{ perfect matching}\\
\operatorname{color}(\mathcal N)=\beta}}
\operatorname{sgn}(\mathcal N)
\prod_{e\in\mathcal N}\tau(e).
\tag{9}
$$

Repeated colors identify different summands. Equation (4) gives a mandatory cancellation test: if $r_k$ is the omitted residual vertex and $\beta_{r_k}=0$, the sum (9) is exactly zero. The local odd-$|K|$ rule above gives another explicit cancellation mechanism. Even when neither test applies, a path alone does not evaluate (9).

The original exhaustion argument proves uniqueness only for its original multiplicity vector $a$ on $T$. It does not automatically prove uniqueness for $\beta$. A sufficient replacement is a new exhaustion argument, a unique matching with vector $\beta$, or an explicitly nonzero signed sum in (9).

There is an exact way to retain an unchanged prefix. If $\beta_i=a_i$ for every certificate color in an initial prefix, all those matching edges remain forced: at each stage the original certificate exhausted every edge of that color in the full available vertex set, including the residual vertices. Deleting the forced prefix reduces (9), up to one nonzero sign, to the coefficient of a Pfaffian on the remaining tail plus the two augmented vertices. A late first change can therefore leave a bounded tail calculation. If an early color multiplicity changes, the original prefix proof supplies no such reduction past that point.

The unresolved step is a nonzero final coefficient, a nonzero final Schur entry, or a first-variation witness satisfying (6). Nonzero first-color fill and the existence of an alternating augmenting path establish neither of these by themselves.
