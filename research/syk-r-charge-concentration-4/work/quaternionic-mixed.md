# The mixed response of a nondegenerate four-support plane

Date: 2026-11-01. Status: the uniform linear-algebra classification below has a complete derivation, pending independent review. It identifies the remaining eight-dimensional response-support mechanism. It does not prove generic exclusion of that mechanism or any RC statement.

The [entry](../ENTRY.md) was read in full. The calculation concerns a fixed four-dimensional auxiliary support but is uniform in the ambient dimension; it does not enumerate physical parameter pairs or compute numerical exterior ranks.

## Tensor model and response

Let $A,B$ be two-dimensional complex spaces, put $D=A\otimes B$, and fix a nonzero $\varepsilon_B\in\Lambda^2B$. A nondegenerate three-space in $\Lambda^2D$ can be put in the form

$$
K=\operatorname{Sym}^2A\otimes\Lambda^2B.
\tag{1}
$$

Here nondegeneracy means nondegeneracy of the quadratic form $\xi\mapsto\xi\wedge\xi$ restricted to $K$. Its decomposable locus is the smooth conic of rank-one symmetric matrices. The support planes of those decomposable bivectors are exactly $a\otimes B$, $[a]\in\mathbb P(A)$. The orthogonal complementary three-space is $\Lambda^2A\otimes\operatorname{Sym}^2B$, whose decomposable supports are $A\otimes b$.

Let $P,Q:D\to N$ be linear maps with $\operatorname{im}P+\operatorname{im}Q=N$. Regard a bivector $\xi$ as its skew map $D^*\to D$, and set

$$
\begin{aligned}
\mathcal M&=\{\xi P^{\mathsf T}+\eta Q^{\mathsf T}:\xi,\eta\in K\}\subset D\otimes N,\\
\mathcal W&=\Lambda^2P(K)+(P\wedge Q)(K)+\Lambda^2Q(K)\subset\Lambda^2N.
\end{aligned}
\tag{2}
$$

The polarization in (2) is the coefficient of $st$ in $\Lambda^2(sP+tQ)$. Write $m=\dim\mathcal M$ and $w=\dim\mathcal W$.

These are precisely the first and second quotient contributions when one actual coefficient restriction $F_0:D\to H$ is injective and $P,Q$ are the other restrictions modulo $F_0(D)$. If $c(K)$ is the complete actual quadratic response, its natural filtration gives

$$
c(K)\ge3+m+w.
\tag{3}
$$

The inequality retains the full additional contributions of the two internal restrictions; it does not set them to zero.

## At least five quotient directions force response at least eleven

**Theorem.** If $\dim N\ge5$, then

$$
\boxed{m\ge5,\qquad w\ge3,\qquad c(K)\ge11.}
\tag{4}
$$

Let

$$
\mathcal R=\{(\xi,\eta)\in K\oplus K:
\xi P^{\mathsf T}+\eta Q^{\mathsf T}=0\}.
$$

If either nonzero coefficient in a relation is invertible, transposition expresses one of $P,Q$ as the other composed with an endomorphism of $D$. Their combined image then has dimension at most four. Thus, when $\dim N\ge5$, every element of each projection of $\mathcal R$ to $K$ is singular.

The singular cone in $K$ is a nondegenerate three-variable quadratic cone and contains no two-dimensional vector subspace. Each projected relation space therefore has dimension at most one. If $\dim\mathcal R\ge2$, it must be the direct sum of those two lines. In particular there are separate relations $\xi P^{\mathsf T}=0$ and $\eta Q^{\mathsf T}=0$ with nonzero singular $\xi,\eta$. Both bivectors have rank two, so $\operatorname{rank}P,\operatorname{rank}Q\le2$, contradicting $\dim N\ge5$. Hence $\dim\mathcal R\le1$ and $m=6-\dim\mathcal R\ge5$.

To prove $w\ge3$, a rank-four pencil member already maps $K$ injectively and suffices. Otherwise a generic member has rank three: if every member had rank at most two, the combined images of $P,Q$ would have dimension at most four. For a rank-three map $T:D\to N$, the kernel of $\Lambda^2T|_K$ has dimension at most one. Indeed, every nonzero vector in it is decomposable and divisible by the kernel line of $T$; such vectors form a linear subspace of the null cone in $K$. Thus its image has dimension at least two.

If $w\le2$, every generic rank-three member has the same two-dimensional bivector image $\mathcal W$. Two independent bivectors in a three-dimensional vector space have collective support equal to that vector space. Therefore every such member has the same three-dimensional vector image, namely the support of $\mathcal W$. Taking two independent generic pencil members gives $\dim N\le3$, a contradiction. This proves (4).

Consequently $c(K)\le10$ implies

$$
\dim\sum_iF_i(D)\le8.
\tag{5}
$$

The critical equality case is real and requires separate treatment; the right side of (5) cannot simply be reduced to seven.

## Classification with four quotient directions

Assume now $\dim N=4$ and $m+w\le7$.

### A pencil with an invertible member

After changing the coefficient basis and identifying $N$ with $D$, take $Q=I$ and $P=T$. Then $w\ge3$, and the mixed kernel is identified with

$$
V_T=\{\xi\in K:\xi T^{\mathsf T}\in K\}.
$$

The condition $m\le4$ means $\dim V_T\ge2$. This two-space contains an invertible bivector because the singular conic contains no line. In the model (1), write that bivector as $S_0\otimes\varepsilon_B$ and its product by $T^{\mathsf T}$ as $S_1\otimes\varepsilon_B$. Inverting the first gives

$$
\boxed{T=L\otimes I_B\quad\text{for some }L\in\operatorname{End}(A).}
\tag{6}
$$

Conversely, for (6), membership in $V_T$ is the single skew-part equation

$$
S L^{\mathsf T}=L S,
\qquad S\in\operatorname{Sym}^2A.
$$

It is identically zero precisely when $L$ is scalar, and otherwise is one nonzero linear equation. All quadratic images in (2) stay inside $K$, and the identity member already has image $K$. Therefore the exact values are

$$
\boxed{
(m,w)=
\begin{cases}
(3,3),&L\text{ scalar},\\
(4,3),&L\text{ nonscalar}.
\end{cases}}
\tag{7}
$$

Thus (6) is the complete low-response alternative when the quotient pencil has an invertible member. It is a tensor-algebra condition, not an assumption of independent endomorphisms.

### A pencil with no invertible member

If its generic rank were three, the argument for $w\ge3$ above still applies because the combined image has dimension four. Choose two rank-three pencil members as $P,Q$. As before, every projected relation coefficient is singular. A relation space of dimension at least two would contain a separate nonzero relation killing $P$, forcing its rank at most two. Therefore $m\ge5$, giving $m+w\ge8$, contrary to the hypothesis.

The generic pencil rank is consequently two. Choose two rank-two members $P,Q$. Their images must be complementary two-planes in $N$. Since $P+Q$ still has rank at most two, their kernel intersection has dimension two; their kernels are equal to one two-plane $L_0\subset D$. With $E=D/L_0$, the pair can therefore be normalized to

$$
P=(\pi,0),\qquad Q=(0,\pi):D\longrightarrow E\oplus E,
\tag{8}
$$

where $\pi:D\to E$ is the quotient.

The kernel of $K\to D\otimes E$, $\xi\mapsto\xi\pi^{\mathsf T}$, is $K\cap\Lambda^2L_0$. Hence its rank is two if $L_0=a\otimes B$, and three otherwise. The two target copies of $E$ are independent, so this rank doubles to give $m$.

The quadratic quotient $\Lambda^2\pi(K)$ vanishes precisely when $\Lambda^2L_0$ lies in the wedge-orthogonal complement $K^\perp$, namely when $L_0=A\otimes b$. Otherwise it is the one-dimensional space $\Lambda^2E$, and its square and mixed copies in $\Lambda^2(E\oplus E)$ are three independent directions. Thus

$$
\boxed{
(m,w)=
\begin{cases}
(4,3),&L_0=a\otimes B,\\
(6,0),&L_0=A\otimes b,\\
(6,3),&L_0\text{ belongs to neither ruling}.
\end{cases}}
\tag{9}
$$

The first two rows are the only singular-pencil alternatives with $m+w\le7$.

## The singular alternatives violate constant corank after the internal maps are retained

Suppose the pair in (8) comes from three actual restrictions $F_i:D\to H$, with $F_0$ injective. Identify $H=F_0(D)\oplus N=D\oplus N$ and write

$$
F_0=(I,0),\qquad F_1=(M_1,P),\qquad F_2=(M_2,Q).
\tag{10}
$$

Assume $c(K)\le10$. Then either singular alternative in (9) forces a nonzero coefficient combination of the $F_i$ to have kernel dimension at least two. It therefore cannot occur for restrictions of a constant-corank-one actual alternating net.

For the first ruling, put $L_0=a_0\otimes B$ and choose $a_1$ complementary to $a_0$. The quotient maps send $a_1\otimes B$ to the respective two copies of $B$. The mixed space already has dimension four, and the quadratic quotient already has dimension three. Equation (3) leaves no room for any additional mixed direction.

Let $U_i=M_i|_{a_0\otimes B}:B\to A\otimes B$. The mixed part of $\Lambda^2F_i$ on the middle generator $a_0a_1\otimes\varepsilon_B$ is $U_i\varepsilon_B$. Belonging to the existing mixed space $A\otimes\Lambda^2B$ means that each $A$-component of $U_i\varepsilon_B$ is skew. For two-by-two matrices, this forces each component of $U_i$ to be scalar. Thus

$$
F_i|_{L_0}=a_i'\otimes I_B\quad(i=1,2),
\qquad F_0|_{L_0}=a_0\otimes I_B.
$$

The three vectors $a_0,a_1',a_2'$ in the two-dimensional space $A$ are linearly dependent. The corresponding nonzero coefficient combination kills all of $L_0$.

For the opposite ruling, put $L_0=A\otimes b_0$ and choose $b_1$ complementary to $b_0$. The quotient target is $A\otimes\langle c_1,c_2\rangle$, with $P,Q$ extracting the $b_1$ coefficient into the two copies. The baseline mixed space is

$$
\operatorname{Sym}^2A\otimes b_0\otimes\langle c_1,c_2\rangle,
\tag{11}
$$

of dimension six, while the quadratic quotient vanishes. Since the degree-zero filtered response has dimension at least three, $c(K)\le10$ allows at most one additional mixed direction.

Write

$$
M_i|_{L_0}=U_{i0}\otimes b_0+U_{i1}\otimes b_1,
\qquad U_{ij}\in\operatorname{End}(A).
$$

If $U_{i1}\ne0$, the mixed part of $\Lambda^2F_i$ contains the map $S\mapsto U_{i1}S$, $S\in\operatorname{Sym}^2A$, in the new $b_1\otimes c_i$ component. This map has rank at least two: rank-one $U_{i1}$ has a two-dimensional row image as $S$ varies, and invertible $U_{i1}$ gives rank three. This contradicts the allowance of one new direction. Therefore $U_{i1}=0$.

Modulo (11), multiplication $S\mapsto U_{i0}S$ is measured by its antisymmetric part, a linear functional $\ell_i$ on $\operatorname{Sym}^2A$. This functional is zero exactly when $U_{i0}$ is scalar. If both $\ell_i$ are nonzero, the two square responses already give independent residual directions in $c_1,c_2$. If only one is nonzero, its square response and the mixed $F_1,F_2$ response place it in those same two independent directions. Both contradict the one-dimensional allowance. Hence $U_{i0}=\lambda_iI_A$ for both $i$.

On $L_0$, a coefficient combination is therefore

$$
(xF_0+yF_1+zF_2)|_{L_0}
=(x+\lambda_1y+\lambda_2z)I_A\otimes b_0.
$$

Every point on the displayed nonzero linear equation has a two-dimensional kernel. This proves the assertion for the opposite ruling as well.

## Remaining eight-dimensional mechanism

Combining the preceding results, under the stated hypothesis that some restriction $F_0$ is injective, a nondegenerate four-support plane with response at most ten in a constant-corank-one net has total response support at most eight. For a Pfaffian-spanning net, such an $F_0$ exists because the kernel image is not contained in the four-space $D$. If that support is exactly eight, the quotient pencil must have an invertible member, and after normalization it has the tensor form (6).

The internal maps in that regular case remain essential. They can lead to a full restriction of the form

$$
F(x,y,z)=
\begin{bmatrix}xI_A+zJ\\yI_A+zL\end{bmatrix}\otimes I_B,
\tag{12}
$$

with $J,L\in\operatorname{End}(A)$. If $J,L$ have no common eigenvector, (12) is injective at every nonzero coefficient point. Thus the constant-corank condition alone does not rule out this mechanism. Its compatibility with all actual skew forms and its parameter incidence belong to the parent [four-support exploration](support-four-response.md).

No generic absence claim follows from the mixed bound (4). In particular, the eight-dimensional tensor case must not be discarded by replacing it with a seven-dimensional support bound.
