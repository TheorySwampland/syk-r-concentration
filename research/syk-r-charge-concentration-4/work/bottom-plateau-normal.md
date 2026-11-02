# The bottom normal and its deep-plateau Pfaffian lift

Date: 2026-11-01. Status: the restricted normal vanishing and finite-order actual lifts below have complete derivations, pending independent review. The first bottom normal vanishes on the full old-kernel classes constructed from imbalance at least four. More generally, a specified deeper source space lifts through any stated finite order within its available plateau. This is not an all-order persistence theorem and does not prove failure of generic unrestricted injection or RC.

The [entry](../ENTRY.md) was reread in full for the continuing exploration. The actual [four-neighbor body action](ci-mixed-body.md), [unequal-string cross kernel](ci-cross-lattice.md), [top-family obstruction](cycle-mixed-interface.md), and [full third-coefficient normal](full-third-coefficient.md) are inputs. Every inverse below is an isomorphism between specified actual graded CI levels. No physical parameter sample, numerical rank, or independent compound coefficient is used.

## The actual bottom deformation

Keep $M=M_{s,2c}$ with $c\ge1$, and its critical body space $\mathcal B=M_{s+c-1}$. Write the auxiliary spaces as

$$
X=\operatorname{Sym}^h\mathbb C^2,\qquad
Y=\operatorname{Sym}^{h-1}\mathbb C^2,
\qquad L=xL_0+zL_1.
$$

The deformation is the actual alternating net

$$
\boxed{
\Omega_\epsilon=
\begin{pmatrix}
y\Xi&L\\
-L^{\mathsf T}&\epsilon y\Psi
\end{pmatrix},
\qquad\Xi^{\mathsf T}=-\Xi,
\qquad\Psi^{\mathsf T}=-\Psi.}
\tag{1}
$$

Both skew parameters are arbitrary constant auxiliary matrices. The same actual third body form $y$ occurs in both blocks.

The full CI decomposition has components $(m,j)$, with $c\le m\le s+c$ and $-c\le j\le c$. Their exponents are $A=m+j$, $B=m-j$, and their critical CI degree is $m-1$. Define the positive and negative critical bands

$$
\mathcal B_d^+=\bigoplus_{j\ge d}\mathcal B_{m,j},
\qquad
\mathcal B_d^-=\bigoplus_{j\le-d}\mathcal B_{m,j}
\qquad(d\ge1),
\tag{2}
$$

with every allowed $m$ included. The notation specifies an actual subspace of the complete body module.

On a positive component $j\ge1$, multiplication by $x$ is an isomorphism between the critical, middle, and quadratic target levels. It remains injective from the quadratic target to the next level when $j\ge2$. These statements follow directly from the rectangle $0\le i\le m+j$, $0\le k\le m-j$ at CI degrees $m-1,m,m+1,m+2$. The negative statement exchanges $x,z$.

## Two commuting normalized operators on each available band

On the positive critical band define

$$
N=x^{-1}z,
$$

using the critical-to-middle isomorphism on each CI. It preserves $(m,j)$ and is its actual nilpotent shift. On $\mathcal B_d^+$ for $d\ge2$, define

$$
C=x^{-1}y:\mathcal B_d^+\longrightarrow\mathcal B_{d-1}^+.
\tag{3}
$$

The complete four-neighbor action makes (3) well defined: one $y$ step changes $j$ by at most one, so every target is still a positive plateau, where its critical-to-middle $x$ map is invertible. No CI component of $y$ is deleted.

The defining identities are literal body identities

$$
xN=z,\qquad xC=y.
$$

Commutativity of the original body multipliers gives

$$
x^2NC=zy=x^2CN.
$$

The target of both normalized operators lies in the positive band, where $x^2$ is an isomorphism. Hence

$$
\boxed{NC=CN\quad\text{on }\mathcal B_d^+,\ d\ge2.}
\tag{4}
$$

The actual quadratic multipliers consequently obey

$$
\boxed{
\begin{aligned}
x^2N&=xz,&x^2N^2&=z^2,\\
x^2C&=xy,&x^2NC&=yz,\\
x^2C^2&=y^2.
\end{aligned}}
\tag{5}
$$

The first row is valid on $\mathcal B_1^+$, the second on $\mathcal B_2^+$, and the last on $\mathcal B_3^+$. Products with at most $d-1$ appearances of $C$ are defined on $\mathcal B_d^+$ and retain every intermediate CI quotient. They may be reordered with $N$ using (4) at each step. This is a finite plateau statement, not localization of the entire body algebra at $x$.

The negative band has the identical construction with $N=x/z$ and $C=y/z$.

## The bottom form on unequal sources only sees imbalance one

Let $\mathcal U$ be the whole unequal-string cross kernel, and let

$$
\mathcal N_\Xi=\mathcal U\cap\ker H_0(\Xi).
$$

Every $e\in\mathcal N_\Xi$ has the actual old raw lift $g_e=(0,e,-T_\Xi e)$. The full normal theorem proves, after retaining that lift and using the literal first-directional equation,

$$
\mathcal N^{(1)}_\Psi(g_e,g_{e'})
=\langle e,y^2(\Xi\otimes\Psi)e'\rangle.
\tag{6}
$$

In particular this simplification is valid on the stated unequal no-go space; it is not asserted on arbitrary old kernel vectors.

Consider the body component of $V=y^2$ from any unequal source to a positive target with $j\ge2$. If the source is also positive, its literal identity $xN=z$ gives

$$
xVN=zV.
$$

The target's $x$ is injective from its quadratic target to the next degree. Therefore the normalized quadratic response intertwines the source and target nilpotent shifts. If the source has the opposite orientation, the same equation instead has the form $V=N'VN$ with nilpotent shifts; iteration makes $V=0$.

For a same-orientation transport source, skewness of $\Xi$ makes its coherent auxiliary polynomial divisible by the pencil factor, exactly as in the mixed-interface theorem. The just-proved intertwining transports that divisibility through the actual $y^2$ response. Thus its projection to this deep target lies in the image of the adjoint first-directional map $\mathsf T_L^*$. Pairing against $\ker\mathsf T_L$ gives zero. The negative target is identical with $x,z$ exchanged.

The CI components can be separated in this pairing. In the actual exterior realization, both wedge multiplication by a symplectic two-form and its contraction are self-adjoint for the top-wedge pairing. Their Cartan commutator is skew-adjoint, so each long-root quadratic Casimir is self-adjoint. Distinct CI pairs $(A,B)$ have distinct joint Casimir eigenvalues $A(A+2),B(B+2)$ and are therefore orthogonal. This justifies the componentwise argument without assuming positivity.

Let $\mathcal U_{\ge2}$ denote the fixed unequal cross-source space supported on $|j|\ge2$. The four-neighbor theorem already gives $\mathcal U_{\ge2}\subseteq\mathcal N_\Xi$ for every $\Xi$. We have proved

$$
\boxed{
\mathcal N^{(1)}_\Psi(g_e,g_{e'})=0
\quad(e\in\mathcal U_{\ge2},\ e'\in\mathcal N_\Xi),
\quad\text{for every }\Psi.}
\tag{7}
$$

Thus the restriction of the bottom normal to the unequal no-go space has this whole deep space in its radical. It can only act through the imbalance-one part of that restricted space. Equation (7) alone does not exclude pairing against other old kernel components, such as balanced cross classes or classes with a nonzero $\Lambda^2X$ source. The next argument proves a full-cokernel statement on a deeper band.

## A commutative Pfaffian identity supplies the actual lift

Introduce independent commuting indeterminates $\xi,\eta$, and the auxiliary alternating matrix

$$
\widehat\Omega_\epsilon(\xi,\eta)=
\begin{pmatrix}
\eta\Xi&L_0+\xi L_1\\
-(L_0+\xi L_1)^{\mathsf T}&\epsilon\eta\Psi
\end{pmatrix}.
\tag{8}
$$

This is used only as a polynomial identity in the original auxiliary matrices; it does not introduce independent compound entries. Let its signed maximal-Pfaffian column be $P_\epsilon$. Normalize the common sign so that its $X$ part at $\epsilon=0$ is the primitive polynomial column $p_0(\xi)$ in the kernel of $(L_0+\xi L_1)^{\mathsf T}$. One entry of $p_0$ is the constant one.

Matching counts in the Pfaffians give the exact shape

$$
\boxed{
(P_\epsilon)_X=\sum_{k\ge0}\epsilon^k\eta^{2k}p_k(\xi),
\qquad
(P_\epsilon)_Y=\sum_{k\ge0}\epsilon^k\eta^{2k+1}q_k(\xi).}
\tag{9}
$$

Both sums are finite. To see the exponents, deleting an $X$ vertex leaves equally many $X,Y$ vertices, so every matching has equally many top and bottom internal edges. Deleting a $Y$ vertex leaves two more $X$ vertices, so it has one more top than bottom internal edge. Each bottom edge contributes $\epsilon\eta$ and each top edge contributes $\eta$. The remaining edges use only $L_0+\xi L_1$.

The actual Pfaffian identity is

$$
\widehat\Omega_\epsilon P_\epsilon=0.
\tag{10}
$$

In particular, writing $L(\xi)=L_0+\xi L_1$, the first two orders satisfy

$$
\begin{aligned}
L(\xi)^{\mathsf T}p_0&=0,&L(\xi)q_0&=-\Xi p_0,\\
L(\xi)^{\mathsf T}p_1&=\Psi q_0,&L(\xi)q_1&=-\Xi p_1.
\end{aligned}
\tag{11}
$$

These are genuine polynomial equations. The pencil has a unit maximal minor, so its rectangular splitting is polynomial in $\xi$. The compatibility of the second equation at first order is also visible directly:

$$
p_0^{\mathsf T}\Xi p_1
=q_0^{\mathsf T}L(\xi)^{\mathsf T}p_1
=q_0^{\mathsf T}\Psi q_0=0.
$$

Thus the first-order repair uses the same $\Xi,\Psi$, with no independent source or target coefficient inserted.

## Finite-order lift on the available body band

Fix $R\ge0$ and start with an arbitrary coefficient vector

$$
\beta\in Y\otimes\mathcal B_{2R+2}^+.
$$

Evaluate the coefficients of (9) at the actual commuting normalized operators $\xi=N$, $\eta=C$, but keep only orders $k\le R$. The $Y$ coefficient of the largest term uses $C^{2R+1}$ and therefore still lies in the positive band. Wedge the resulting auxiliary column with the $Y$ coefficient vector $\beta$; body operators act on its body coefficients. This defines an actual source

$$
\boxed{
a^{[R]}(\epsilon)=
\sum_{k=0}^R\epsilon^k
\left(
\begin{pmatrix}C^{2k}p_k(N)\\C^{2k+1}q_k(N)\end{pmatrix}
\wedge\beta\right)
\in\Lambda^2(X\oplus Y)\otimes\mathcal B[\epsilon].}
\tag{12}
$$

There is no $\Lambda^2X$ component in this source. The leading cross component is $p_0(N)\otimes\beta$, and its constant unit entry makes the map from $\beta$ injective. The leading $\Lambda^2Y$ component is precisely the actual top-family repair, as follows from the first line of (11) and the uniqueness of the $\Lambda^2L$ primitive.

The crucial finite-order count retains every body correction. Through order $\epsilon^r$, $r\le R$, the complete compound block formula uses at most $2r+1$ occurrences of $C$ on the original coefficients:

* The top row uses $H_\Xi$ on the cross coefficient $C^{2r}p_r$ and $D^*$ on $C^{2r+1}q_r$.
* The cross row uses the old $B$, the direct $\Xi\otimes\Psi$ term, and the $J_\Psi$ repair, all with at most $2r$ occurrences.
* The last row is zero at order zero; for $r\ge1$ it uses $J_\Psi^*$ and $Q_\Psi$, with at most $2r-1$ occurrences.

The quadratic top block has zero source. Every intermediate body component therefore stays on an actual positive plateau, and (4)--(5) justify every ordered product. The commutative polynomial identity (10), wedged with the same $Y$ vector, now evaluates to the actual quotient identity

$$
\boxed{
(\Lambda^2\Omega_\epsilon)a^{[R]}(\epsilon)
=O(\epsilon^{R+1}).}
\tag{13}
$$

No inverse is taken at a balanced boundary, no source is held fixed beyond its prescribed leading coefficient, and no formal parameter is assigned independently to a compound entry. The negative band gives the same lift with $x,z$ exchanged.

For $R=1$, (13) proves that the full first normal vanishes on the old kernel constructed from $|j|\ge4$, including its pairing with every other old kernel component. This is stronger than the restricted form statement (7).

## The size and precise limit of the delayed source

For a threshold $d\ge2$, the complete unequal critical-body band has dimension

$$
2\sum_{m=c}^{s+c}\sum_{j=d}^c(m-j+1)
=(c-d+1)(s+1)(s+c+2-d)
$$

when $c\ge d$, and is zero otherwise. Its cross transport tensor has an additional factor $\dim Y=h$. Thus (13) supplies an injective space of leading raw classes of dimension

$$
\boxed{
h(c-2R-1)(s+1)(s+c-2R),
\qquad c\ge2R+2,}
\tag{14}
$$

that lift through order $R$ for every actual bottom direction $\Psi$. In particular the full first-normal annihilator contains a subspace of dimension

$$
\boxed{h(c-3)(s+1)(s+c-2)\qquad(c\ge4).}
\tag{15}
$$

The full physical symplectic multiplicity tensors with every construction and multiplies these dimensions. All CI endpoints have already been retained by the actual $C$ action; an absent neighbor contributes zero rather than a continuation beyond its rectangle.

For fixed body label, the available threshold in (14) is finite. Once a normalized $y$ step reaches the balanced region, the inverse used to define $C$ need not exist and the construction stops. Therefore the theorem does not give an all-order formal kernel for one fixed body channel. It also does not settle the imbalance-one normal, the balanced old kernel, or the eventual repaired map after the plateau is exhausted. Those remain actual rank questions for the unrestricted construction and the RC objective.
