# The exact rank of the first Pfaffian source exit

Date: 2026-11-01. Status: the canonical-lift exit formula and its generic auxiliary rank below have complete derivations, pending independent review. They identify the first balanced boundary of the actual bottom-deformation Pfaffian lift. This is not yet the rank of the full corrected normal: other allowable source repairs have not been removed from that quotient.

The [entry](../ENTRY.md) was reread in full during this exploration. The actual [bottom plateau lift](bottom-plateau-normal.md), [shortest body exit](shortest-body-exit.md), and [four-neighbor CI action](ci-mixed-body.md) are inputs. The same original alternating matrices occur throughout. No physical parameter enumeration, sample matrix rank, or numerical computation is used.

## The first missing body division

Fix a complete body channel $M_{s,2c}$ and a positive CI component $(m,3)$, so

$$
c\ge3,\qquad c\le m\le s+c,\qquad
A=m+3,\quad B=m-3.
$$

Assume $h\ge m$. Its critical body basis is

$$
u_\ell=x^{m-1-\ell}z^\ell,
\qquad0\le\ell\le b:=m-3,
$$

in the actual monomial CI normalization. Put $N=z/x$ on this positive plateau. Then $Nu_\ell=u_{\ell+1}$, with $Nu_b=0$.

Two normalized $C=y/x$ steps are defined on this component. The next $y$ step can reach a balanced target, where division by $x$ is not always possible. Let $\pi_x$ be the actual balanced-middle quotient by the image of its critical-to-middle $x$ map. The shortest-exit theorem gives

$$
\boxed{
\pi_x yC^2u_\ell
=\gamma_{m,3}\,\delta_{\ell,b}[z^m],
\qquad
\gamma_{m,3}=-\frac{(c+1)(c+2)(c+3)}{8(m+1)(m+2)(m+3)}\ne0.}
\tag{1}
$$

Only the path $3\to2\to1\to0$ can contribute at this order, so the CI middle label $m$ remains fixed. All other paths still lie in a positive plateau and have an available graded division. Formula (1) is an actual boundary class, before any attempt to choose the missing third normalized $C$.

## The correlated auxiliary coefficient

Let $X=\operatorname{Sym}^h\mathbb C^2$, $Y=\operatorname{Sym}^{h-1}\mathbb C^2$, and retain the actual skew matrices $\Xi$ on $X$ and $\Psi$ on $Y$. The commutative polynomial matrix used to express the actual lift is

$$
\widehat\Omega_\epsilon(\xi,\eta)=
\begin{pmatrix}
\eta\Xi&L_0+\xi L_1\\
-(L_0+\xi L_1)^{\mathsf T}&\epsilon\eta\Psi
\end{pmatrix}.
$$

Its signed Pfaffian column has $Y$ part

$$
(P_\epsilon)_Y
=\eta q_0(\xi)+\epsilon\eta^3q_1(\xi)+O(\epsilon^2).
$$

The first new coefficient satisfies

$$
\boxed{q_1(\xi)=\sum_{k=0}^{h-3}q_{1,k}\xi^k\in Y\otimes\mathbb C[\xi].}
\tag{2}
$$

The degree bound follows from the actual matching count: this term uses two top $\Xi$ edges and one bottom $\Psi$ edge, leaving $h-3$ cross edges. Each coefficient is therefore a correlated polynomial of degree two in $\Xi$ and degree one in $\Psi$. None is an independently specified compound parameter.

Take an arbitrary leading cross coefficient

$$
\beta=\sum_{\ell=0}^b\beta_\ell\otimes u_\ell,
\qquad\beta_\ell\in Y.
$$

The attempted first Pfaffian repair has a $\Lambda^2Y$ component involving $C^3q_1(N)\wedge\beta$. Its exact obstruction to the final $x$ division is defined without writing that undefined operator: apply $\pi_x yC^2$ instead. Equation (1) gives

$$
\boxed{
\mathfrak E_{m,3}(\beta)
=\gamma_{m,3}[z^m]\otimes
\sum_{k=0}^b q_{1,k}\wedge\beta_{b-k}
\in\bigl(M_{\mathrm{balanced},m}/xM_{\mathrm{balanced},m-1}\bigr)
\otimes\Lambda^2Y.}
\tag{3}
$$

This formula retains the whole nilpotent polynomial $q_1(N)$ and every source coefficient. The boundary functional kills terms with the wrong exponent; no source coefficient is assumed constant along an unrelated parameter direction.

## Its rank is determined by one actual coefficient span

Put

$$
V_b=\operatorname{span}\{q_{1,0},\ldots,q_{1,b}\}\subseteq Y,
\qquad\rho_b=\dim V_b.
$$

The image of (3) is exactly $[z^m]\otimes(V_b\wedge Y)$, because the $\beta_\ell$ vary independently and the nonzero scalar in (1) is fixed. Hence

$$
\boxed{\operatorname{rank}\mathfrak E_{m,3}
=\rho_bh-\frac{\rho_b(\rho_b+1)}2.}
\tag{4}
$$

This is an exact rank for every actual $\Xi,\Psi$, including rank-deficient coefficient spans. It is not inferred from a generic replacement of the vectors $q_{1,k}$.

## One uniform actual witness gives the maximal coefficient span

Use the monomial bases $e_0,\ldots,e_h$ of $X$ and $f_0,\ldots,f_{h-1}$ of $Y$, with

$$
(L_0)_{ij}=\delta_{ij},\qquad
(L_1)_{ij}=\delta_{i,j+1}.
$$

For every $h\ge3$, choose the same structural pattern:

$$
\boxed{
\Xi_{0,1}=\Xi_{h-1,h}=1,
\qquad
\Psi_{0,h-1}=1,}
\tag{5}
$$

with their alternating transposes and all other entries zero. These are actual skew matrices of the required dimensions, specified uniformly in $h$.

To obtain the $\epsilon\eta^3$ Pfaffian coefficient, the two top edges and the one bottom edge in (5) must all be used. Thus the remaining cross rows are $2,\ldots,h-2$, and the remaining cross columns, before deleting the Pfaffian column, are $1,\ldots,h-2$. Their rectangular matrix has entries $\xi$ immediately to the left of the diagonal and $1$ on the diagonal. Its signed maximal-minor column is the standard polynomial kernel

$$
\boxed{
q_1(\xi)=\pm\sum_{j=1}^{h-2}(-\xi)^{j-1}f_j.}
\tag{6}
$$

The common sign is immaterial. Its first coefficient is nonzero: deleting column $1$ leaves a unit triangular cross minor and the three fixed internal edges. At $h=3$, that remaining cross minor is the empty determinant one, so the same argument retains the endpoint rather than evaluating a separate physical instance.

Consequently all $h-2$ coefficient vectors in (6) are independent. Since $b=m-3\le h-3$, this same actual witness makes every prefix through degree $b$ independent. Maximal coefficient rank is open in the original $\Xi,\Psi$ space, so

$$
\boxed{\rho_b=b+1=m-2\quad\text{for generic actual }(\Xi,\Psi),}
\tag{7}
$$

simultaneously for every $3\le m\le h$. This is a symbolic family construction and an open-set transfer, with no finite parameter enumeration.

## The first exit has a closed generic rank and kernel

Combining (4) and (7) proves

$$
\boxed{
\operatorname{rank}\mathfrak E_{m,3}
=(m-2)h-\frac{(m-2)(m-1)}2,
\qquad
\dim\ker\mathfrak E_{m,3}
=\frac{(m-2)(m-1)}2.}
\tag{8}
$$

When the coefficient prefix is independent, identify its coefficient-index space with $V_b$ by $e_k\mapsto q_{1,k}$. After reversing the body-index order in (3), the kernel is precisely the symmetric-tensor kernel of $V_b\otimes Y\to V_b\wedge Y$. It is therefore an explicit copy of $\operatorname{Sym}^2V_b$, with no arbitrary residual subspace left in this particular exit map.

The negative imbalance-three exit has the corresponding formula after exchanging the two body variables and the auxiliary binary basis; its nonzero body scalar is the one retained in the shortest-exit theorem. No assertion that the two exit maps can be chosen independently is made: both arise from the same actual $\Xi,\Psi$.

## The remaining corrected quotient

Equation (8) concerns the first failure of the specified Pfaffian source lift to divide through the balanced middle degree. It proves that this canonical boundary coefficient is genuinely nonzero and gives its exact generic rank. It does not yet prove that the same rank survives after quotienting by every other allowable first-order source correction in the full compound.

In particular, other old kernel components and balanced first-order sources may alter the repaired representative. A full first-normal conclusion requires their actual image to be compared with (3), or an exact quotient identification showing that the displayed exit embeds in the full cokernel. The available body rank and auxiliary coefficient rank do not supply that identification automatically. The positive-label compound theorem and RC remain unresolved.
