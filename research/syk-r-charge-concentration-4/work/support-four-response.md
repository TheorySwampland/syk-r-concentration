# The eight-dimensional tensor mechanism for four-dimensional support

Date: 2026-11-01. Status: the compression alternative, tensor classification, and actual constant-corank construction below have complete derivations, pending independent review. They show that constant corank one does not reduce this branch to seven response directions. They do not establish that the branch occurs for a generic full net, produces a raw source, or violates RC.

The [entry](../ENTRY.md), exact problem, and [rank-three shadow closure](rank-three-shadow-closure.md) were read in full. The latter leaves actual auxiliary three-spaces with response at most ten. This note treats three-spaces supported on a four-dimensional space whose wedge quadratic is nondegenerate. The separate common-factor and three-dimensional-support branches are not substituted for this one. All constructions are symbolic and uniform in the ambient dimension.

## Actual four-dimensional support

Let $q=\dim U\ge9$ be odd, and let $\Omega=x\Omega_0+y\Omega_1+z\Omega_2$ be an actual alternating net of constant corank one. Let $D\subset U$ have dimension four, and let $K\subset\Lambda^2D$ have dimension three. Assume the quadratic form $a\mapsto a\wedge a$ is nondegenerate on $K$.

There are two-dimensional spaces $A,B$ and an identification

$$
D=A\otimes B,\qquad K=\operatorname{Sym}^2A\otimes\Lambda^2B.
\tag{1}
$$

Fix a nonzero alternating matrix $\varepsilon_B$ on $B$. In matrix notation the bivectors in $K$ are exactly $S\otimes\varepsilon_B$ with $S$ symmetric of size two. Their singular locus is a nonsingular conic; in particular no two-dimensional vector subspace of $K$ consists entirely of singular bivectors.

Set

$$
F_i=\Omega_i|_D:D\longrightarrow U^*,\qquad
H=\sum_{i=0}^2F_i(D),
$$

and let $c(K)$ be the dimension of the full quadratic response of $\Lambda^2\Omega$ on $K$. This is the response of the same three alternating matrices, not six independent maps.

Some coefficient restriction is injective on $D$. Otherwise the Pfaffian kernel image would lie in $\mathbb P(D)$. The constant-corank Pfaffian image spans $U$: one may use the standard minimal height-three Pfaffian resolution, or the elementary argument below. Thus, after a coefficient change, take $F_0$ injective.

For completeness, suppose a constant linear Pfaffian relation existed, and choose coordinates so that the final maximal Pfaffian vanished identically. The top-left even block then has constant corank two; a larger corank would lower the rank of the full matrix. Its kernel bundle $\mathcal E\subset\mathcal O^{q-1}$ maps onto $\mathcal O(1)$ by the final column. The kernel is the full Pfaffian line $\mathcal O(-h)$, where $q=2h+1$, because the maximal Pfaffians have degree $h$ and no common projective zero. Hence

$$
0\longrightarrow\mathcal O(-h)\longrightarrow\mathcal E
\longrightarrow\mathcal O(1)\longrightarrow0.
$$

This extension splits since $H^1(\mathbb P^2,\mathcal O(-h-1))=0$. That would embed $\mathcal O(1)$ into a trivial bundle, impossible. This proves the needed spanning assertion.

## The complete compression alternative

**Theorem.** If $c(K)\le10$, then $\dim H\le8$. If $\dim H=8$, then there is a four-dimensional space $C$ and a tensor identification

$$
\boxed{H=C\otimes B,\qquad F_i=L_i\otimes I_B,
\quad L_i:A\longrightarrow C.}
\tag{2}
$$

Moreover $L(x,y,z)=xL_0+yL_1+zL_2$ is injective at every nonzero coefficient point, its images span $C$, and $c(K)=10$.

The [mixed-response theorem](quaternionic-mixed.md) proves the eight-dimensional bound. Briefly, quotient by $F_0(D)$ and write the two remaining quotient maps as $P,Q:D\to N$. The filtered response contains a three-dimensional first layer, a mixed layer $\mathcal M$, and a quadratic quotient layer $\mathcal W$. If $\dim N\ge5$, it proves $\dim\mathcal M\ge5$ and $\dim\mathcal W\ge3$, giving response at least eleven.

When $\dim N=4$, the same note treats every singular quotient pencil, including its full internal maps, and proves that its low-response alternatives violate constant corank one. Thus the quotient pencil has an invertible member. After target and coefficient normalization, write

$$
F_0=\begin{bmatrix}I\!\\0\end{bmatrix},\quad
F_1=\begin{bmatrix}0\\I\end{bmatrix},\quad
F_2=\begin{bmatrix}M\\T\end{bmatrix},
\qquad H=D\oplus D.
\tag{3}
$$

The low-response mixed classification gives $T=L\otimes I_B$ for some endomorphism $L$ of $A$. It remains essential to constrain $M$; it cannot be discarded as a choice of complement.

Suppose first that $L$ is nonscalar. The mixed response from $F_0,F_1$ and $F_0,F_2$ projects onto

$$
\mathcal V=K+KT^{\mathsf T}
=\operatorname{Mat}_2\otimes\mathbb C\varepsilon_B,
\qquad\dim\mathcal V=4.
\tag{4}
$$

Indeed the intersection corresponds to the one nonzero linear equation $SL^{\mathsf T}=LS$ on symmetric $S$, so its dimension is two. The pure first and last response layers already have dimensions three each. Thus $c(K)\le10$ leaves no further mixed direction. The mixed part of the $F_1,F_2$ response, after subtracting its pure last-layer component, is $MK$. Consequently $MK\subseteq\mathcal V$. Applying this to the invertible element $I_A\otimes\varepsilon_B$ gives

$$
M=J\otimes I_B
\tag{5}
$$

for some $J\in\operatorname{End}(A)$.

If $L$ is scalar, subtract its multiple of $F_1$ from $F_2$, so $T=0$. The same filtration gives $\dim(K+MK)\le4$. The preimage of $K$ under $M:K\to\operatorname{End}(D)$ therefore has dimension at least two, and contains an invertible $S_0\otimes\varepsilon_B$. Its image lies in $K$, so inversion again gives (5). In this case a coefficient combination on the line with no $F_1$ component kills an eigenspace of $J$ tensored with $B$, of dimension at least two. Constant corank one excludes it.

In the nonscalar case, (3) is exactly

$$
\boxed{
F(x,y,z)=
\begin{bmatrix}xI_A+zJ\\yI_A+zL\end{bmatrix}\otimes I_B.}
\tag{6}
$$

The two matrices $J,L$ have no common eigenvector: such a vector would again give a two-dimensional kernel at a suitable coefficient point. Conversely, absence of a common eigenvector makes (6) injective at every point. Its pure response layers have dimensions three each and its mixed layer (4) has dimension four. Thus $c(K)=10$ exactly. This proves (2) and the theorem.

## A canonical coefficient conic and constant plane response

In (2), the map $A\otimes E\to C$, with $E$ the three-dimensional coefficient space, is onto and has a two-dimensional kernel. The constant injectivity of $L(t)$ means this kernel contains no nonzero decomposable tensor. Viewed as a two-by-three matrix pencil, it has constant rank two. Its Kronecker form is the single size-two singular block: any regular block would have a homogeneous determinant root, and a smaller singular block would leave such a regular block. Therefore, after changes in $A,C,E$, the map is binary multiplication

$$
A=V_1,\qquad E=V_2,\qquad C=V_3,
\qquad V_1\otimes V_2\longrightarrow V_3.
\tag{7}
$$

This change in $E$ is an actual relative coefficient change; it must not be assumed to preserve the fixed body quadratic.

Let $a,b$ be a basis of $A$, let $x,y,z$ correspond to $a^2,ab,b^2$ in $E$, and let $u,v,w,t$ correspond to $a^3,a^2b,ab^2,b^3$ in $C$. Under (7), the response is the natural shuffle map

$$
\operatorname{Sym}^2A\otimes\operatorname{Sym}^2E
\longrightarrow\operatorname{Sym}^2C,
\tag{8}
$$

with the fixed one-dimensional factor $\Lambda^2B$ suppressed. Its image has dimension ten. For example, the $a^2$ response spans $\operatorname{Sym}^2\langle u,v,w\rangle$, the $b^2$ response spans $\operatorname{Sym}^2\langle v,w,t\rangle$, and the $ab$ response adds $ut$.

Every two-plane in $K$ has response exactly nine. The two $\operatorname{GL}(A)$ orbits are a secant and a tangent to its decomposable conic. Representatives are $\langle a^2,b^2\rangle$ and $\langle a^2,ab\rangle$. The first response misses only $ut$ in $\operatorname{Sym}^2C$; the second misses only $t^2$. Both have dimension nine.

Consequently the eight-dimensional response kernel projects with rank five in every nonzero complementary coefficient direction. Its one-dimensional annihilator can be recorded explicitly. Write that complementary functional as $\lambda=(\alpha,\beta,\gamma)$ in the basis dual to $a^2,ab,b^2$. With literal quadratic coefficients, the annihilator is

$$
\boxed{
Q_\lambda=\alpha^2x^2+2\alpha\beta xy
+2(2\beta^2-\alpha\gamma)xz+\alpha\gamma y^2
+2\beta\gamma yz+\gamma^2z^2.}
\tag{9}
$$

The mixed factors of two in (9) are necessary when passing from the normalized symmetric shuffle basis to the dual monomial basis. Its symmetric matrix has determinant identically zero; its rank is two when $\beta^2\ne\alpha\gamma$ and one when $\beta^2=\alpha\gamma$. The formula follows by imposing that a functional on $\operatorname{Sym}^2C$ restrict on the three copies of $\operatorname{Sym}^2E$ in (8) as $\alpha Q,\beta Q,\gamma Q$. In normalized value coordinates this gives $(\alpha^2,\alpha\beta,2\beta^2-\alpha\gamma,\alpha\gamma,\beta\gamma,\gamma^2)$; dualizing the mixed symmetric monomials gives (9).

Thus an actual raw source with this auxiliary space and shadow eight would need an exact body multiplier family of constant rank five whose annihilator quadrics have the rank pattern (9). Equality of representation dimensions alone does not identify that family with a body module.

## Actual alternating realizations in every odd dimension at least nine

The eight-dimensional mechanism is compatible with actual alternating matrices, not merely unrestricted maps $D\to H$.

Fix the canonical constant-injective $L_i$ from (7). Choose a rank-two map $T_0:C\to A^*$ such that every $T_0L_i$ is symmetric. In the displayed binary bases one can take

$$
T_0=\begin{pmatrix}1&0&0&0\\0&0&0&1\end{pmatrix}.
$$

Define $\pi=T_0\otimes\varepsilon_B:C\otimes B\to D^*$. It has rank four. For $q\ge9$, extend it to an injective map

$$
\Phi:C\otimes B\hookrightarrow U^*
$$

whose restriction to $D$ is $\pi$: its four-dimensional kernel can be embedded in the $(q-4)$-dimensional annihilator of $D$. The maps $F_i=\Phi(L_i\otimes I_B)$ have skew restrictions to $D\times D$, so each extends to an alternating form $\Omega_i$ on $U$. The choices of extensions form an affine space modeled on $\Lambda^2(U/D)^*$ for each of the three coefficients.

Generic simultaneous extensions have constant corank one. For a fixed coefficient point, let the prescribed skew restriction to $D$ have even rank $r\in\{0,2,4\}$. Its nondegenerate part and the cross-pairing of its radical can be canceled, because the full prescribed map $F(t)$ is injective on $D$. The remaining skew form has odd dimension $q-8+r$, and its entries are freely supplied by the remaining extension parameters. Corank at least three is either impossible, if this dimension is one, or has codimension three in that skew space. Hence the bad incidence over the coefficient projective plane has dimension at most the extension parameter dimension minus one. Its proper image cannot fill the extension space. This supplies a nonempty open of actual constant-corank-one completions.

For every such completion, $\dim H=8$ and $c(K)=10$ are unchanged, because they depend only on the restrictions to $D$. Thus the implication $c(K)\le10\Rightarrow\dim H\le7$ is false even for actual constant-corank-one nets, uniformly for all odd $q\ge9$.

One can also retain an embedded Pfaffian map in an explicit subfamily for $q\ge13$. Take $U=D\oplus H^*\oplus W$, $\dim W=q-12$, so $H$ annihilates $D$, and take the actual cross blocks $F_i=L_i\otimes I_B$. The six minors of the canonical $L(t)$ span all ternary quadratics, so $\mathbb P^2\to\operatorname{Gr}(2,C)$ is the Veronese embedding. Distinct coefficient points therefore give combined image rank at least six for the $F_i$ restrictions. For a prospective common kernel vector at two coefficient points, its component outside $D$ lies in a space of codimension at least six; the two free skew extensions impose $2(q-5)$ independent conditions. Including the kernel line and the four-dimensional pair of coefficient points leaves codimension at least $q-7>0$. The analogous tangent incidence has codimension at least $q-6>0$. Generic completions therefore separate kernel lines and have injective differential everywhere, in addition to constant corank one. Their projective Pfaffian map is an embedding.

These are structured actual families. Their existence is not a generic low-response theorem for the full space of nets.

## Generic elimination of the smaller compression

The alternative $\dim H\le7$ can be excluded uniformly at sufficiently large odd $q$, without classifying the marked three-space $K$.

**Theorem.** For every odd $q\ge23$, a generic actual alternating net has no pair of spaces $D\subset U$, $\dim D=4$, and $H\subset U^*$, $\dim H=7$, with $\Omega_iD\subseteq H$ for all three coefficients.

Put $T=H^\perp$, so $\dim T=q-7$, and stratify by $r=\dim(D\cap T)$, $0\le r\le4$. The space of such pairs $(D,T)$ has dimension

$$
\begin{aligned}
4(q-4)+r(4-r)+(q-7-r)(3+r)+(q-7-r)(4-r)
&=11q-65-r(r+3).
\end{aligned}
\tag{10}
$$

The condition on one actual skew form is its vanishing on $D\times T$. It imposes exactly

$$
\dim(D\wedge T)=4(q-7)-\frac{r(r+1)}2
\tag{11}
$$

independent linear conditions. The three coefficient forms are independent parameters, so the bad-net incidence in this stratum has codimension in net space at least

$$
\boxed{
q-19+\frac{r(3-r)}2\ge q-21.}
\tag{12}
$$

This is positive for odd $q\ge23$. There are finitely many strata, and the full flag incidence is projective over net space. Its image therefore lies in a proper closed subset. This proves the theorem.

No parameter count for $K$ is needed in this argument: it excludes every four-to-seven compression, whether or not a marked $K$ has small response. Adding the nine-dimensional choice of $K$ here would only weaken an unnecessary overcount.

Combining this theorem with the complete compression alternative gives a precise generic conclusion:

$$
\boxed{
q\ge23\text{ odd},\quad \dim D=4,\quad K\subset\Lambda^2D
\text{ nondegenerate},\quad c(K)\le10
\quad\Longrightarrow\quad\text{the exact tensor mechanism (2).}}
\tag{13}
$$

The conclusion retains all source-dependent $D,K$; it does not assert that the remaining tensor mechanism actually occurs for a generic net.

## The exact parameter count does not prove generic absence

The tensor family has a useful incidence count, but its sign gives no exclusion.

For fixed $D,K$, write $F_i=\Phi(L_i\otimes I_B)$ with $C$ of dimension four. Before skew compatibility, the parameters have dimension $8q+24-16=8q+8$: the last subtraction is the free $\operatorname{GL}(C)$ change of presentation. The images of the $L_i$ span $C$, so these are exactly the presentation fibers.

To impose skew compatibility, decompose the restriction $\pi=\Phi|_D$ as

$$
\pi=T_0\otimes\varepsilon_B+
\sum_{j=1}^3T_j\otimes s_j,
\tag{14}
$$

where the $s_j$ span the symmetric forms on $B$. The conditions are $T_0L_i$ symmetric and $T_jL_i$ alternating for $j>0$.

Every $T_j$ with $j>0$ is zero. If it had rank one, all its alternating products would be zero, forcing it to kill the span of the $L_i$ images. If it had rank two, write $T_jL(t)=\ell(t)\varepsilon_A$. The linear form $\ell$ is nonzero for the same spanning reason. On the line $\ell=0$, the injective maps $L(t)$ would map $A$ isomorphically onto the fixed two-space $\ker T_j$. A homogeneous two-by-two determinant cannot be nonzero at every point of a projective line. This contradiction proves the assertion.

The three symmetry conditions on $T_0$ are independent: a linear dependence would say that $T_0L(t)$ is symmetric for every $T_0$ at some nonzero coefficient vector, forcing $L(t)=0$. Thus the allowable $\pi$ form a five-dimensional linear space inside the full 32-dimensional restriction space. Skew compatibility imposes exactly 27 conditions, not 30 independent conditions.

The parameters for $D,K$ have dimension $4(q-4)+9$, and the unconstrained extension part has dimension $3\binom{q-4}{2}$. The resulting actual tensor incidence has dimension

$$
\boxed{
(4q-7)+(8q+8-27)+3\binom{q-4}{2}
=3\binom q2+4.}
\tag{15}
$$

The constant-corank completion argument gives a nonempty open of this incidence for every odd $q\ge9$. Formula (15) is a dimension of the incidence with its marked $D,K$, not a dominance theorem over net space. Its image may have a larger fiber over a proper subset. In particular, this count neither proves generic existence nor proves generic absence of the tensor mechanism.

## Remaining actual condition

The branch has two alternatives: response support at most seven, which is generically absent for odd $q\ge23$, and the exact eight-dimensional tensor mechanism (2). The latter has response kernel dimension eight, constant two-plane response nine, and the rank-one/rank-two annihilator pattern (9). These are concrete data for comparison with the full body multiplication of a rank-three source.

No body tensor satisfying that comparison is constructed here. The actual coefficient-span incidence, eta boundaries, primitive corrections, and the original all-$q$, all-$N$ RC theorem remain unresolved.
