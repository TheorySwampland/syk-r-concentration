# Simultaneous exterior action in the central cohomology band

Date: 2026-11-15. Status: the simultaneous module identification, all-carrier central quotient rigidity, exact multiplier ranks, Cartan contraction, and quadratic-corner witness below have complete derivations, pending independent review. They are positive structural statements about actual cohomology actions. They do not establish complete interior injection or RC.

The [entry](../ENTRY.md) was reread in full. The predecessor already gives the complete one-vector module and Jordan description in [exterior-bgg-support.md](../../syk-r-charge-concentration-3/work/exterior-bgg-support.md); that theorem is not re-proved here. The new point is a simultaneous action of a whole vector space in a specified central band, with an explicit contraction of its actual Cartan relations. The construction uses the same finite body transfer as [the volume relation model](odd-volume-interior-relation.md), keeping every mixed coefficient and incoming boundary.

## Simultaneous transfer over an exterior subalgebra

Let $W=K\oplus U$, with $\dim K=k$, and write an arbitrary odd $q$-form as

$$
c=c_0+\sum_{i\ge1}c_i,
\qquad c_i\in\Lambda^iK\otimes\Lambda^{q-i}U.
$$

Set $T=H_{c_0}(\Lambda U)$ and suppose $T$ is supported in degrees $[\ell,u]$. Choose a graded contraction of the $c_0$ complex and extend it over $\Lambda K$, with the ordinary exterior signs. Both its homotopy and the odd perturbation are graded $\Lambda K$-linear. Their composite is even and $\Lambda K$-linear. The finite homological perturbation formula therefore gives a $\Lambda K$-linear homotopy equivalence

$$
(\Lambda W,c\wedge-)
\simeq
(\Lambda K\otimes T,D),
\tag{1}
$$

where $D$ has physical degree $q$ and every nonzero term increases $K$-degree by at least one. The series is finite because $K$-degree is bounded. The transferred inclusion and projection also commute with the actual $K$-action, so (1) retains that entire action simultaneously.

This does not set $D$ to zero everywhere. Its higher terms still contain the original mixed coefficients and body primitives.

## The complete central band

Define the integer degree band

$$
\mathcal J=\{j\in\mathbb Z:u+k-q<j<\ell+q\}.
\tag{2}
$$

For total degree $j\in\mathcal J$, an outgoing transferred vector has body degree at least $j+q-k>u$, so it vanishes. Every potential incoming vector has total degree $j-q<\ell$, below the smallest degree of $\Lambda K\otimes T$. Thus both the outgoing differential and the entire incoming source vanish.

Consequently (1) supplies simultaneous identifications

$$
\boxed{H_c^j\cong
\bigoplus_{r=0}^k\Lambda^rK\otimes T^{j-r}
\qquad(j\in\mathcal J).}
\tag{3}
$$

Whenever the source and target degrees belong to $\mathcal J$, multiplication by any form in $\Lambda K$ is exactly its ordinary multiplication on the first factor in (3). One common identification works for every such form and every such degree. The statement is about this finite band, not a global free-module decomposition of $H_c$.

No concentration of $c$ itself is needed for (3); only the displayed support of its actual quotient coefficient is used. In a first-failure argument, a generic quotient has the needed concentration by the smaller-dimension hypothesis. A fixed generic $c$ admits a nonempty open of suitable $K$: restriction to each fixed quotient is surjective in coefficient space, and the resulting concentration condition is open in the pair $(c,K)$.

## Odd-body specialization

For the body used in the volume construction, let

$$
\dim W=2p+1,\qquad q=2h+1,
\qquad s=\lfloor k/2\rfloor.
$$

If the quotient coefficient on $W/K$ is concentrated, then

$$
\ell=p-h-s,\qquad
u=p+h+1-\lceil k/2\rceil.
$$

Thus (2) becomes the explicit band

$$
\boxed{p-h+s+1\le j\le p+h-s.}
\tag{4}
$$

Every quotient group occurring in (3) has a dimension fixed by its nonzero Euler index. For even quotient dimension this follows directly from concentration. For odd quotient dimension, the smallest occurring degree is strictly above $\ell$ and the largest is strictly below $u$, so neither undetermined endpoint group is used.

For $k=1$, (4) recovers the interior part of the known one-vector formula. The two outside edge positions still retain the actual even multiplier from the hyperplane cone. Nothing in (3) removes those edge corrections, and the band becomes empty when too many directions are imposed. In particular it does not produce a simultaneous free model on $q$ independent directions.

## A uniform band for every carrier

There is a stronger version requiring no genericity of $K$. Suppose the fixed coefficient $c$ on $W$ has no cohomology below $a=p-h$. The accepted one-vector quotient-gap argument gives no cohomology below $a-1$ after quotienting by any vector: the cone cokernel makes every lower quotient group equal to the image of a strictly lower group under the positive-degree even connecting multiplier, and iteration reaches negative degree. Repeating along any flag in $K$ gives

$$
H_{c\bmod K}^i=0\qquad(i<a-k)
\quad\text{for every }K\in\operatorname{Gr}(k,W).
$$

Top duality in quotient dimension $2p+1-k$ then gives the uniform support enclosure

$$
\operatorname{supp}T(K)\subseteq[p-h-k,p+h+1].
$$

Substituting this enclosure into (2) proves, for every carrier $K$, the narrower common band

$$
\boxed{\mathcal J_{\rm all}=
\{j:p-h+k<j<p+h+1-k\}
=[p-h+k+1,p+h-k]\cap\mathbb Z.}
\tag{4a}
$$

On this band (3) is an actual simultaneous $K$-action model for every $K$. The mixed coefficient and the even multiplier in each successive cone are retained; only their cohomological degree bounds are used.

This yields a central quotient rigidity theorem. If $1\le k\le h-1$, then

$$
\boxed{\dim H_{c\bmod K}^t
\text{ is independent of }K\in\operatorname{Gr}(k,W)
\quad\text{for }p-h+1\le t\le p+h-k.}
\tag{4b}
$$

To prove it, let $g_t$ be the minimum of the quotient cohomology dimension in degree $t$. All these finitely many minima occur on one nonempty open of the irreducible Grassmannian, by upper semicontinuity. For any $j\in\mathcal J_{\rm all}$, the dimension equality from (3) holds for every $K$ and therefore gives

$$
\sum_{r=0}^k\binom kr
\left(\dim T(K)^{j-r}-g_{j-r}\right)=0.
$$

Every summand is nonnegative. Every coefficient is positive, so all the differences vanish. As $j$ runs through the nonempty band (4a), the degrees $j-r$ fill exactly the interval in (4b). This proves the claim. It requires only the original lower gap, not genericity of $c$.

If a generic $K$ additionally has a concentrated quotient, as supplied by the smaller-dimension hypothesis for full generic $c$, then every constant dimension in (4b) is its specified nonzero Euler-index dimension. Indeed that interval is strictly inside the generic quotient window. Thus special carriers cannot acquire extra central cohomology in this interval. The statement does not identify the edge groups or assert that every quotient is fully concentrated.

The isomorphism (3) can depend on $K$ and on the chosen contraction. Equation (4b) asserts constant dimensions and the accompanying pointwise action models; it does not assert a trivialization of the quotient-cohomology bundle over the Grassmannian.

## Exact multiplier rank

Let $\omega_K$ be a nonzero volume of $K$. If $j,j+k\in\mathcal J$, equivalently

$$
u+k-q<j<\ell+q-k,
$$

then multiplication by $\omega_K$ kills all positive $K$-degree source components and maps $T^j$ isomorphically onto $\Lambda^kK\otimes T^j$. Hence

$$
\boxed{\operatorname{rank}(\omega_K:H_c^j\to H_c^{j+k})
=\dim T^j.}
\tag{5}
$$

More generally, for $\beta\in\Lambda^aK$ and $j,j+a\in\mathcal J$,

$$
\boxed{\operatorname{rank}(\beta:H_c^j\to H_c^{j+a})
=\sum_{r=0}^k
\operatorname{rank}(\beta:\Lambda^rK\to\Lambda^{r+a}K)
\dim T^{j-r}.}
\tag{6}
$$

This formula holds for the actual cohomology operator with the same $c$ and $K$, without any matrix-position hypothesis.

For $k=2$ and $q\ge7$, the two degrees $p-1,p+1$ lie in (4). Therefore a generic decomposable quadratic $\beta=v_1v_2$, supported on a suitable two-plane $K$, satisfies

$$
\boxed{\operatorname{rank}(\beta:H_c^{p-1}\to H_c^{p+1})
=\dim H_{c\bmod K}^{p-1}.}
\tag{7}
$$

The quotient has dimension $2p-1$. Its displayed central dimension is explicitly

$$
\dim H_{c\bmod K}^{p-1}
=\sum_{m\in\mathbb Z}(-1)^m
\binom{2p-1}{p-1+mq}
=b_0(p-1)>0,
\tag{8}
$$

using the index notation of [the exact recurrence](central-component-obstruction.md#uniform-index-recurrence). For fixed $q$, that recurrence gives growth proportional to $(2+2\cos(\pi/q))^{p-1}$. Thus (7) is an exact, exponentially growing rank of one actual multiplication operator; it is distinct from a coefficient-evaluation rank bound at one fixed source class.

For $q\ge9$, this exact quadratic rank holds for **every** two-plane $K$ and every nonzero decomposable quadratic on it, provided the fixed $c$ has the lower gap and its generic two-plane quotient is concentrated. Indeed $k=2\le h-2$ places both $p-1,p+1$ in (4a), while (4b) fixes $\dim T(K)^{p-1}=b_0(p-1)$ for all $K$. Thus

$$
\boxed{q\ge9:\quad
\operatorname{rank}(\beta:H_c^{p-1}\to H_c^{p+1})
=b_0(p-1)
\quad\text{for every nonzero decomposable }\beta.}
\tag{8a}
$$

For an even-dimensional carrier $k=2s\le q-5$ and a nondegenerate $\beta\in\Lambda^2K$, both $p-1,p+1$ again lie in (4). Ordinary exterior Lefschetz theory evaluates every factor in (6), giving

$$
\boxed{\operatorname{rank}(\beta:H_c^{p-1}\to H_c^{p+1})
=\sum_{r=0}^{2s}
\min\!\left\{\binom{2s}{r},\binom{2s}{r+2}\right\}
\dim T^{p-1-r}.}
\tag{9}
$$

All quotient dimensions on the right are nonzero-index dimensions. The upper exterior-degree primitive kernels remain present: (9) is an exact rank formula and is not a claim that the entire quadratic action is injective.

There is an all-carrier version of (9): if $2s\le h-2$, then (4a) contains both required degrees for every $K$. Every quotient dimension in (9) lies in the rigid interval (4b). Consequently every quadratic multiplier of exterior rank exactly $2s$ has the same explicit rank (9), with the quotient dimensions equal to their smaller-body indices under the generic quotient concentration hypothesis. This controls an entire multiplier-rank stratum, rather than one specially chosen carrier.

## Complete middle Cartan relation

There is also a simultaneous description of the relations between the chosen vector actions. Let $v_1,\ldots,v_k$ be a basis of $K$, with commuting polynomial coordinates $t_1,\ldots,t_k$. Consider the actual Cartan differential

$$
\partial=\sum_i\frac{\partial}{\partial t_i}\otimes(v_i\wedge-):
\operatorname{Sym}^aK\otimes H_c^j
\longrightarrow\operatorname{Sym}^{a-1}K\otimes H_c^{j+1}.
\tag{10}
$$

It squares to zero because the polynomial derivatives commute and the exterior vector actions anticommute. Assume $j-1,j,j+1\in\mathcal J$. Transport (10) through (3). On a component with symmetric degree $a$ and $K$-exterior degree $r$, define

$$
H_{\rm Car}=\sum_i t_i\,\iota_{v_i^*}.
$$

The elementary polynomial/exterior identity is

$$
\partial H_{\rm Car}+H_{\rm Car}\partial=(a+r)I.
\tag{11}
$$

The quotient-cohomology factor is unchanged. Thus every cycle with $a>0$ has the explicit primitive $H_{\rm Car}/(a+r)$ in the preceding Cartan term. Its physical degree is $j-1$, which is why that neighboring degree is included in the hypothesis. This proves exactness at every positive Cartan degree in the stated middle band, with the actual exterior action retained.

In particular,

$$
\boxed{\ker[K\otimes H_c^j\longrightarrow H_c^{j+1}]
=\operatorname{im}[\operatorname{Sym}^2K\otimes H_c^{j-1}
\longrightarrow K\otimes H_c^j].}
\tag{12}
$$

The displayed relations are the actual symmetric Cartan relations, generated by $v_i\otimes(v_jb)+v_j\otimes(v_ib)$, including the diagonal case. For $k=2,j=p-1$, condition (12) holds uniformly for $q\ge9$. It describes the whole relation space, rather than separate detection by each vector.

Using (4a), this Cartan contraction holds for every carrier $K$ at $j=p-1$ whenever $k\le h-3$. In particular the complete two-vector row relation theorem holds for every independent pair once $q\ge11$. No concentration assumption for those individual special quotients is needed.

The contraction in (11) is simultaneous for the chosen carrier, but it is only asserted inside the band transported by (3). Extending it across the edge groups would discard the mixed transfer and is not justified.

## A concrete alternating-corner witness

For $q\ge7$, choose the decomposable quadratic in (7). In the actual $q\times q$ alternating coefficient matrix for $C_{q-2}$, take $(q-1)/2$ diagonal blocks

$$
\begin{pmatrix}0&\beta\\-\beta&0\end{pmatrix}
$$

and one zero row and column. This is an admissible coefficient in the original space $\Lambda^{q-2}L\otimes\Lambda^2W$. Its corner map

$$
L\otimes H_c^{p-1}\longrightarrow L^*\otimes H_c^{p+1}
$$

is a direct sum of $q-1$ signed copies of the operator in (7), and hence has exact rank

$$
\boxed{(q-1)b_0(p-1).}
\tag{13}
$$

Equation (13) supplies a positive witness baseline for the actual corner. It does not compute the rank after quotienting by the other interior images or after allowing their source repairs. Those interactions remain exactly the ones retained in [the alternating-corner incidence](alternating-corner-incidence.md). No complete rank or injection claim for the full interior map follows by adding (13) to a separately computed rank.
