# The polar relation kernel of an actual binary restriction

Date: 2026-11-01. Status: the two propositions below have complete uniform derivations; independent review is pending. They give a structural restriction and a conditional response lower bound. They do not exclude every response-five or response-six auxiliary pencil.

The unit [entry](../ENTRY.md) was read in full. The actual-net hypotheses and response notation are inherited from [the auxiliary-pencil note](../../syk-r-charge-concentration-3/work/eta-rank-two-auxiliary-pencil.md) and the pinned research-atlas-cache [five-shadow closure](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261029-pfaffian-borel-closure/work/five-shadow-closure.md). No finite physical-parameter calculation is used.

## Actual restriction

Let $\dim U=2h+1$, and let $X,Y$ span a coefficient line in one actual ternary alternating net. Assume every nonzero $sX+tY$ has corank one. Its skew-pencil canonical form consists of one singular Kronecker block: a regular even block would have a determinant root over $\mathbb C$, and more than one singular block would give corank greater than one. Thus there is a decomposition

$$
U=D\oplus E,
\qquad D=\langle a_0,\ldots,a_h\rangle,
\qquad E=\langle b_0,\ldots,b_{h-1}\rangle,
$$

in which, up to consistent harmless signs,

$$
X(a_i)=b_i^*\ (0\le i<h),\quad X(a_h)=0,
\qquad
Y(a_i)=b_{i-1}^*\ (1\le i\le h),\quad Y(a_0)=0,
$$

and the restrictions on $E$ are the negative transposes. The Pfaffian kernel along this line is

$$
P(s,t)=\sum_{i=0}^h(-s)^it^{h-i}a_i.
$$

Consequently $D$ is intrinsic: it is the $(h+1)$-dimensional linear span of this actual Pfaffian curve. This is the same binary restriction underlying the inherited [binary compound gap](https://github.com/TheorySwampland/research-atlas-cache/blob/e2eebb6e4c082f76f1e357648eac7e90867335c5/problem/0039-syk-r-charge-concentration/attempt/20261028-pfaffian-pencil-closure/work/binary-compound-gap.md).

For a bivector $B$, define its polar response

$$
\mathcal P_{X,Y}(B)=XBY+YBX.
$$

The formula uses the original alternating matrices and represents the mixed coefficient of $\Lambda^2(sX+tY)B$. Changing the global sign convention for a skew sandwich does not change its kernel.

## Exact polar kernel

**Proposition 1.** The kernel of $\mathcal P_{X,Y}$ has dimension $h$. Every element lies in $\Lambda^2D$. In the displayed basis, its skew coefficient matrix satisfies

$$
B_{i,j+1}+B_{i+1,j}=0\qquad(0\le i,j<h).
\tag{1}
$$

Equivalently, it is specified by arbitrary $c_0,\ldots,c_{h-1}$ through

$$
B_{ij}=
\begin{cases}
0,&i+j\text{ even},\\
(-1)^{(j-i-1)/2}c_{(i+j-1)/2},&i+j\text{ odd}.
\end{cases}
\tag{2}
$$

**Proof.** The decomposition $\Lambda^2U=\Lambda^2D\oplus(D\otimes E)\oplus\Lambda^2E$ gives three distinct output blocks, so no cancellation between them is possible.

On the first block, the output is in $\Lambda^2E^*$ and is exactly (1). Iterating along an antidiagonal gives zero for even index sum and the alternating formula (2) for odd index sum. The adjacent entries $B_{i,i+1}=c_i$ are free, giving $h$ independent parameters.

Write a mixed bivector as $\sum M_{ij}a_i\wedge b_j$. Its output coefficient at $a_k^*\wedge b_l^*$ is, up to a common sign,

$$
M_{l,k-1}+M_{l+1,k},
$$

where entries outside $0\le i\le h$, $0\le j<h$ are zero. At $k=0$ this gives $M_{i,0}=0$ for $i>0$; at $k=h$ it gives $M_{i,h-1}=0$ for $i<h$. The recurrence propagates every entry to one of these boundary zeros: use backward diagonal propagation when $i>j$ and forward propagation when $i\le j$. Thus the whole mixed block vanishes.

Finally, write the $\Lambda^2E$ block as a skew matrix $N$. Its output lies in $\Lambda^2D^*$ and has coefficient $N_{i,j-1}+N_{i-1,j}$. The output row with first index zero kills the first row of $N$. Induction on the first index kills each following row. Hence this block also vanishes. This proves the assertion. $\square$

The proposition applies to every rank-two quadratic coefficient relation: over $\mathbb C$ such a quadratic is the product of two independent coefficient directions, which can be used as $X,Y$. It therefore identifies the full kernel of that relation, including all nondecomposable bivectors.

After putting the even-indexed $a_i$ before the odd-indexed ones and rescaling rows and columns, (2) has the form

$$
B=\begin{pmatrix}0&H(c)\\-H(c)^{\mathsf T}&0\end{pmatrix},
\qquad H(c)_{rs}=c_{r+s},
\tag{3}
$$

where $H(c)$ has $\lfloor h/2\rfloor+1$ rows and $\lceil h/2\rceil$ columns. In particular

$$
\operatorname{rank}B=2\operatorname{rank}H(c).
\tag{4}
$$

For $h\ge3$, the decomposable points of this polar kernel form the rational normal curve

$$
[c_0:\cdots:c_{h-1}]=[1:\lambda:\cdots:\lambda^{h-1}],
$$

together with its point at infinity. To see this directly, rank one of the Hankel matrix forces a geometric progression if $c_0\ne0$. If $c_0=0$, its adjacent two-by-two minors successively force $c_1,\ldots,c_{h-2}$ to vanish. This is the point at infinity. These decomposable points are special Pfaffian secants, with tangent limits; the remaining points of the $h$-dimensional kernel may have larger bivector rank.

## A transverse nondegeneracy exclusion

Let $Z$ be a transverse third coefficient matrix, and put

$$
P=Z|_{D\times D}:D\longrightarrow D^*.
$$

For a two-plane $K\subset\ker\mathcal P_{X,Y}$ let $c(K)$ denote the dimension of the span of all actual quadratic coefficient responses of $\Lambda^2(xX+yY+zZ)$ on $K$.

**Proposition 2.** Suppose $h\ge3$ and $P$ is nondegenerate. Then

$$
\boxed{c(K)\ge8\quad\text{for every two-plane }K\subset\ker\mathcal P_{X,Y}.}
\tag{5}
$$

The nondegeneracy hypothesis is possible only when $h$ is odd. It is a hypothesis on the same actual third matrix, not an independently chosen compound coefficient.

**Proof.** Filter the output by

$$
F_0=\Lambda^2E^*\subset F_1=E^*\wedge U^*\subset F_2=\Lambda^2U^*.
$$

The binary square responses $XBX$ and $YBY$ lie in $F_0$. Under (2), their coefficient maps are, up to invertible diagonal sign changes and the same target identification, the first and last truncations

$$
\pi_0(c_0,\ldots,c_{h-1})=(c_0,\ldots,c_{h-2}),
\qquad
\pi_1(c_0,\ldots,c_{h-1})=(c_1,\ldots,c_{h-1}).
$$

Their combined image on $K$ has dimension at least two. Otherwise both maps have rank at most one on $K$, so their distinct one-dimensional kernels force $K=\langle e_0,e_{h-1}\rangle$. But its two nonzero truncated images are the independent endpoint vectors $e_0,e_{h-2}$ because $h\ge3$.

Next consider the four mixed responses $XBZ+ZBX$ and $YBZ+ZBY$, for $B$ in a basis of $K$. Modulo $F_0$, a linear relation among them is exactly

$$
(XB_1+YB_2)P=0,
\qquad B_1,B_2\in K,
$$

up to transposition and a fixed sign. Invertibility of $P$ reduces this to $XB_1+YB_2=0$. In row $i$, the first term is row $i$ of $B_1$, and the second is row $i+1$ of $B_2$. Formula (2) gives disjoint column parities for these two rows. Each row must therefore vanish separately. Thus $XB_1=0$ and $YB_2=0$. Their kernels on $D$ are one-dimensional, so a skew bivector killed by either map must be zero: its image would otherwise be a nonzero even-dimensional subspace of a line. Consequently $B_1=B_2=0$, proving that these four mixed responses are independent in $F_1/F_0$.

Finally, the $ZBZ$ response in $F_2/F_1\cong\Lambda^2D^*$ is $PBP$. Invertibility of $P$ makes this map injective on $K$, contributing two further independent dimensions. The three filtered contributions give

$$
c(K)\ge2+4+2=8.
$$

This proves (5). $\square$

## Remaining interface

The inherited raw-source result forces $c(K)\le6$ in coefficient rank two. Proposition 2 therefore excludes every such source whose entire auxiliary pencil has one fixed rank-two coefficient relation and whose corresponding transverse restriction $P$ is nondegenerate.

The following distinctions are essential.

* A response-five pencil generally has a relation that varies with its pencil parameter. Proposition 1 describes each rank-two relation point but does not make these relations constant.
* Even when the relation is constant, the transverse restriction can be singular. For even $h$ it is automatically singular. Its generic behavior at a fixed coefficient line does not give uniform nondegeneracy over all source-dependent lines.
* The response-six regular branch has no relation for its generic member. Its determinant rank-drop points require their own analysis.
* These statements concern the actual auxiliary response before imposing body multiplication. They do not replace the correlated inclusion $D_a\subset\ker C_K$, the eta evaluation rank, or any incoming or primitive correction.

The next concrete task from this calculation is to use the Hankel form (3) at the rank-two relation points of a moving auxiliary pencil, or to control the singular transverse restriction while retaining its actual dependence on the net. Neither task is completed here.
