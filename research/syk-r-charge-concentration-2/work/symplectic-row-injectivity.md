# Injectivity of one symplectic row multiplier

Date: 2026-10-23. Author: Lacia research team.

Status: uniform theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite parameter instance, numerical rank computation, or enumeration was used. This note preserves the actual boundary space in the [four-variable cubic extension](four-variable-cubic-extension.md).

For every odd $q\ge5$, a generic coefficient has an injective single row map simultaneously for every symplectic power of the prescribed degree. The argument does not control cancellation between four different multipliers.

## Statement

Let $q\ge5$ be odd, put

\[
s=\frac{q-3}{2},\qquad
m=3q-1=6s+8,\qquad N=\frac m2=3s+4,
\]

and let $W$ be an $m$-dimensional complex vector space. Fix a symplectic two-form $\omega$, and write $D=\omega^s$.

**Theorem.** There is a nonempty Zariski open set of $\beta\in\Lambda^qW$ such that

\[
\boxed{\quad
\beta b\in D\Lambda^qW,\quad b\in\Lambda^{q-3}W
\quad\Longrightarrow\quad b\in\mathbb CD.
\quad}
\tag{1}
\]

For every such nonzero $\beta$,

\[
\boxed{\quad
\beta\Lambda^{q-3}W\cap D\Lambda^qW
=\mathbb C(\beta D).
\quad}
\tag{2}
\]

Consequently the actual multiplication map

\[
D:H_\beta^q\longrightarrow H_\beta^{2q-3}
\tag{3}
\]

is injective. This holds on a nonempty open intersecting the accepted lower-gap open for $\beta$.

For every odd $q\ge5$, one nonempty Zariski open of $\beta$ satisfies (1) and (2) for every symplectic $\omega$ simultaneously.

## Symplectic quotient

Choose a symplectic basis $e_1,f_1,\ldots,e_N,f_N$ with $\omega=\sum_i e_if_i$. Let $P^k$ denote the primitive degree-$k$ representation of the symplectic group, for $k\le N$. The Lefschetz decomposition gives

\[
\dim P^k=\binom mk-\binom m{k-2}.
\tag{4}
\]

Each $P^k$ is irreducible. Work with a compact symplectic subgroup when taking invariant Hermitian inner products.

The relevant two pieces of the quotient algebra $\Lambda W/(D)$ are

\[
\begin{aligned}
\mathcal B
&=(\Lambda W/(D))^{q-3}
=\Lambda^{2s}W/\mathbb C\omega^s
\cong\bigoplus_{j=1}^s\omega^{s-j}P^{2j},\\
\mathcal T
&=(\Lambda W/(D))^{2q-3}
\cong\omega^{s-1}P^{q+2}.
\end{aligned}
\tag{5}
\]

Indeed, multiplication by $D$ is injective from $\Lambda^qW$ to $\Lambda^{2q-3}W$. In the target Lefschetz decomposition it accounts for every summand except $\omega^{s-1}P^{q+2}$. Notice that $q+2\le N$ throughout $q\ge5$.

Restrict the coefficient slot to the irreducible representation

\[
\mathcal A=P^q.
\]

Exterior multiplication followed by the quotient projection defines the actual equivariant bilinear map

\[
\mathcal A\otimes\mathcal B\longrightarrow\mathcal T,
\qquad (\beta,b)\longmapsto[\beta b].
\tag{6}
\]

No boundary space is varied independently of $D$. Write its slot dimensions as

\[
a=\binom mq-\binom m{q-2},\qquad
b=\binom m{q-3}-1,\qquad
c=\binom m{q+2}-\binom mq.
\tag{7}
\]

## Nonzero block and minimum rank

Every irreducible $\omega^{s-j}P^{2j}$ in (5) has nonzero coupling in (6). A uniform rank bound makes this explicit.

For $1\le j\le s$, take its highest-weight coefficient

\[
b_j=\omega^{s-j}e_1\cdots e_{2j}.
\tag{8}
\]

Choose subsets

\[
J\subset\{1,\ldots,2j\},\quad |J|=j-1,
\qquad
T\subset\{2j+1,\ldots,N\},\quad |T|=q-j+1.
\]

The form $\beta_{J,T}=f_Je_T$ is primitive of degree $q$. Let

\[
\gamma_{J,T}=e_{\{1,\ldots,2j\}\setminus J}\,e_T.
\]

It is a primitive form of degree $q+2$. Up to a nonzero scalar and a sign,

\[
b_j\beta_{J,T}=\omega^{s-1}\gamma_{J,T}.
\tag{9}
\]

To check this directly, the factors from $J$ make $j-1$ paired products $e_if_i$. The unpaired $e$-factors are precisely $\gamma_{J,T}$. Their symplectic complement has $s-1$ pair indices, of which $j-1$ are already occupied by $J$; the remaining $s-j$ must all occur in $\omega^{s-j}$. The resulting monomial is a nonzero multiple of $\omega^{s-1}\gamma_{J,T}$.

The construction gives a stronger rank bound when the complementary exterior monomial is allowed to move through its entire primitive representation. For fixed $J$, replace $e_T$ by an arbitrary

\[
\alpha\in P^{q-j+1}(W'),\qquad
W'=\langle e_{2j+1},f_{2j+1},\ldots,e_N,f_N\rangle.
\]

Then $f_J\alpha\in\mathcal A$. The map from this primitive representation to $\mathcal T$ is equivariant for the symplectic group of $W'$, is nonzero by (9), and is therefore injective. Distinct $J$ give distinct weights for the diagonal torus on the first $2j$ symplectic pairs, so their images are independent. Thus

\[
\operatorname{rank}(b_j:\mathcal A\to\mathcal T)
\ge\binom{2j}{j-1}
\dim P^{q-j+1}\!\left(\mathbb C^{2(N-2j)}\right).
\tag{10}
\]

Put $t=s-j\ge0$. The complementary symplectic rank is $N-2j=s+4+2t$, and its primitive degree is $q-j+1=s+4+t$. Embed a symplectic space of rank $s+4$ into this complement and wedge its primitive degree-$(s+4)$ forms with $t$ independent isotropic basis vectors from the remaining $2t$ symplectic pairs. This gives an injective map into the primitive representation in (10). Consequently

\[
\operatorname{rank}(b_j:\mathcal A\to\mathcal T)
\ge\dim P^{s+4}\!\left(\mathbb C^{2s+8}\right)
=\operatorname{Cat}_{s+5},
\tag{11}
\]

where $\operatorname{Cat}_r=\frac1{r+1}\binom{2r}{r}$ is the Catalan number. The equality follows directly from (4).

For any nonzero $b\in\mathcal B$, a projective symplectic orbit degeneration reaches a highest-weight line from one of the summands in (5). Here is a direct way to obtain it. Let $j$ be the largest index with nonzero component in $\omega^{s-j}P^{2j}$. Irreducibility permits a symplectic change of basis after which that component has nonzero coefficient on (8). A strictly dominant diagonal symplectic one-parameter subgroup, with positive weights on all $e_i$, then selects this highest-weight line projectively; its weight is larger than every weight in the smaller-index summands. Rank is constant on the orbit and can only drop in the limit. Equations (10) and (11) give

\[
\boxed{\quad
\operatorname{rank}\bigl(\mathcal A\xrightarrow{\,b\,}\mathcal T\bigr)
\ge\operatorname{Cat}_{s+5}
\qquad(b\ne0).
\quad}
\tag{12}
\]

In particular all the irreducible couplings used in (6) are nonzero.

## Balanced tensor

The tensor (6) admits Hermitian inner products for which all three slot Gram operators are scalar.

Start with invariant inner products on $\mathcal A$, $\mathcal T$, and each summand of $\mathcal B$. Equivariance and irreducibility make the Gram operators on $\mathcal A$ and $\mathcal T$ scalar. The summands of $\mathcal B$ are pairwise inequivalent, so its Gram operator is scalar on each summand and has no off-diagonal blocks. Each of these scalars is positive by (9). Rescale the inner product separately on each summand of $\mathcal B$ so that these scalars agree. The other two Gram operators remain scalar, since the rescaling preserves symplectic invariance and their representations remain irreducible.

For clarity, the dimension consequence is recalled here. If a tensor on slots of dimensions $(a,b,c)$ has scalar Gram operators, and a smooth rank-$r$ stratum $Y\subset\mathcal B$ parametrizes maps $\mathcal A\to\mathcal T$, then

\[
\dim Y\le b\left(\frac1a+\frac1c\right)r.
\tag{13}
\]

Differentiate a local kernel section along $Y$. The tensor vanishes on the tangent space to $Y$, the kernel, and the left kernel, of dimensions $\dim Y,a-r,c-r$. For their three commuting slot projections, the tensor lies in the orthogonal complement of the common range, on which the sum of the three projections is at most $2I$. The scalar Gram identities therefore give

\[
\frac{\dim Y}{b}+\frac{a-r}{a}+\frac{c-r}{c}\le2,
\]

which is (13).

## Uniform coefficient bound

Put

\[
\theta=b\left(\frac1a+\frac1c\right).
\tag{14}
\]

The important point is $\theta<1$ uniformly, including the dependence on degree. Put $A=\binom mq$. The exact ratios in (7) give

\[
\begin{aligned}
\frac aA&=\frac{3(q+1)}{2(2q+1)},\\
\frac bA&<\frac{(q-1)(q-2)}{4(q+1)(2q+1)},\\
\frac cA&=\frac{3q(q-3)}{(q+1)(q+2)}.
\end{aligned}
\]

It follows that

\[
\theta<
\frac{(q-1)(q-2)}{6(q+1)^2}
+\frac{(q-1)(q-2)(q+2)}{12q(q-3)(2q+1)}
<\frac5{24}.
\tag{15}
\]

The second inequality is uniform for $q\ge5$. After subtraction from $5/24$, the displayed upper bound leaves

\[
\frac{37q^4-109q^3-41q^2+q-8}
{24q(q-3)(q+1)^2(2q+1)}>0.
\]

With $z=q-5\ge0$, its numerator is

\[
37z^4+631z^3+3874z^2+9916z+8472.
\]

Let $Y_r\subset\mathbb P\mathcal B$ be a primitive-coefficient rank-$r$ stratum. Its affine cone satisfies (13), hence

\[
\dim Y_r\le\theta r-1.
\tag{16}
\]

For a fixed $[b]\in Y_r$, the condition $[\beta b]=0$ imposes at least $r$ independent linear constraints on the full space $\Lambda^qW$: its restriction to $\mathcal A$ already has rank $r$. Therefore the incidence of bad pairs $(\beta,[b])$ has dimension at most

\[
\dim\Lambda^qW-r+\theta r-1.
\]

Projection over the projective $b$-space shows that the bad coefficient locus has codimension at least

\[
\boxed{\quad
(1-\theta)\operatorname{Cat}_{s+5}+1
>\frac{19}{24}\operatorname{Cat}_{s+5}+1.
\quad}
\tag{17}
\]

This proves generic injectivity of

\[
\beta:\mathcal B\longrightarrow\mathcal T,
\]

which is exactly (1).

## Boundary alignment

Suppose $Dh=\beta b$ for $h\in\Lambda^qW$, with no cycle assumption yet. Equation (1) gives $b=tD$. Hence

\[
D(h-t\beta)=0.
\]

Ambient Hard Lefschetz makes multiplication by $D$ injective on $\Lambda^qW$, so $h=t\beta$. This proves the stronger implication

\[
\boxed{\quad
Dh\in\beta\Lambda^{q-3}W
\quad\Longrightarrow\quad h\in\mathbb C\beta.
\quad}
\tag{18}
\]

For a nonzero $\beta$, injectivity of $D$ also gives $\beta D\ne0$. Thus (2) follows, and applying (18) to cycle representatives proves the cohomology assertion (3). The argument uses the original boundary $\beta\Lambda^{q-3}W$, throughout.

The same coefficient open also gives all intermediate injective maps

\[
\boxed{\qquad
\omega^j:H_\beta^q\longrightarrow H_\beta^{q+2j}
\text{ is injective for every }0\le j\le s.
\qquad}
\tag{18a}
\]

Indeed, if $\omega^j h=\beta b$, multiply by $\omega^{s-j}$ and apply (18). This conclusion holds simultaneously for every symplectic form throughout odd $q\ge5$, by the moving-form argument below.

The good set of $\beta$ is open and nonempty in the full coefficient space. It therefore intersects every other nonempty coefficient open, including the accepted lower-gap open. No claim that the primitive subspace itself meets that open is needed.

## Moving symplectic form

Scaling $\omega$ does not affect (1), so the symplectic parameter space has dimension

\[
d_\omega=\binom m2-1.
\tag{19}
\]

All symplectic forms are equivalent by a linear change of basis. Hence the fixed-form codimension bound (17) is uniform as $\omega$ varies. If its right side exceeds $d_\omega$, the union of all bad coefficient loci has closure of dimension strictly less than $\dim\Lambda^qW$.

This comparison holds uniformly for every $s\ge1$, hence every odd $q\ge5$. Consecutive Catalan numbers satisfy

\[
\frac{\operatorname{Cat}_{s+6}}{\operatorname{Cat}_{s+5}}
=\frac{4s+22}{s+7}\ge\frac{13}{4},
\]

whereas

\[
\frac{\binom{6s+14}{2}}{\binom{6s+8}{2}}
=\frac{(6s+14)(6s+13)}{(6s+8)(6s+7)}
\le\frac{190}{91}<\frac{13}{4}.
\]

Thus $\operatorname{Cat}_{s+5}/\binom{6s+8}{2}$ is increasing throughout $s\ge1$. Its lower-endpoint value gives the uniform comparison

\[
\boxed{\qquad
\frac{19}{24}
\frac{\operatorname{Cat}_{s+5}}{\binom{6s+8}{2}}
\ge\frac{19}{24}\frac{132}{91}
=\frac{209}{182}>1.
\qquad}
\tag{20}
\]

This is a uniform inequality for the symbolic dimension and Catalan expressions, not a finite exterior-instance calculation. Equation (17) therefore exceeds $d_\omega$ for every $s\ge1$, proving the simultaneous assertion for all odd $q\ge5$.

## Four-term limitation

The row map of the four-variable construction is

\[
\Psi_D:(H_\beta^q)^4\longrightarrow H_\beta^{2q-3},
\qquad (h_i)\longmapsto\sum_iD_ih_i.
\]

The theorem proves injectivity on every single coordinate for four fixed symplectic powers and generic $\beta$, and for every symplectic power simultaneously throughout odd $q\ge5$. It does not prove that their images form a direct sum.

Even the weaker target involving pairwise zero-product tuples contains the rank-one tuples $h_i=t_i h$: since $q$ is odd, every such tuple is pairwise zero-product. Excluding them requires every nonzero linear combination $\sum_i t_iD_i$ to act injectively on $H_\beta^q$. A general combination of symplectic powers need not itself be a symplectic power, so the simultaneous theorem does not supply this condition.

There is also a simple limitation on a one-pencil construction. If all four two-forms lie in a two-dimensional pencil, their $s$th powers span a space of dimension at most $s+1$. When $s<3$, four such powers are linearly dependent, yielding a rank-one kernel tuple from any nonzero class in $H_\beta^q$. Thus a uniform four-multiplier argument cannot rely solely on one symplectic pencil over the whole range $q\ge5$.

The theorem removes the individual row-kernel issue while retaining exact boundary alignment. Cancellation among different actual multipliers, and the column constraint in the four-variable construction, remain unresolved. No new RC range follows from this note alone.
