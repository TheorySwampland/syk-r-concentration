# Eight-edge contraction bound for the sixth current

Status: the triple-contraction square of the degree-seven current has sixth-Gaussian-chaos, Clifford-degree-eight operator norm $O(L^{-3})$. A finite graph certificate supplies the tensor contraction ordering. Together with the mixed degree-three/degree-seven estimate, this closes the Clifford-degree-eight part of the sixth Gaussian chaos at $O(L^{-5/2})$. It does not estimate the remaining fourth Gaussian chaos or claim full sixth-current concentration. The derivation awaits independent review.

The completed combination of these component estimates is the [uniform sixth-current concentration theorem](sixth-current-concentration.md). That record is authoritative for the final broad-central limit; statements below about separate components describe this note’s proof scope.

The [entry](../ENTRY.md) was read in full. Notation follows [sixth-current-middle-grade.md](sixth-current-middle-grade.md).

## Statement

Let $y_{7,i}=\mathsf P_7[G,[G,\partial_iG]]$. Then

$$
\boxed{\quad
\left\|\Pi_6\mathsf P_8
\sum_{i,a,b,c}
(\partial_c\partial_b\partial_a y_{7,i})^2
\right\|_{L^2(\mathrm{op})}
=O(L^{-3}).
\quad}
\tag{1}
$$

The exact contraction identity and mixed-column estimate in [sixth-current-middle-grade.md](sixth-current-middle-grade.md) consequently give

$$
\boxed{\qquad
\|\Pi_6\mathsf P_8Q_3\|_{L^2(\mathrm{op})}=O(L^{-5/2}).
\qquad}
\tag{2}
$$

These are full-spin-space estimates.

## Quartic derivative tensor bound

For one Gaussian quartic field, let $A^{(r)}$ be its tensor of $r$ ordered exterior derivatives, $1\le r\le4$. Each entry has Clifford degree $4-r$. Regard $p$ derivative indices as input and the other $r-p$ as output. For every fixed finite moment order $q$,

$$
\boxed{\quad
\|A^{(r)}\|_{p\mid r-p,L^q(\mathrm{op})}
\le C_q L^{-\min(p,r-p)/2},
\quad 0\le p\le r,\quad 1\le r\le4.
\quad}
\tag{3}
$$

Antisymmetry permits every index placement with the same norm, up to auxiliary permutations and adjoints.

The cases with all indices on one side have norm $O(1)$. For $r=1,2$, use the exact derivative-square identities for $d$ and $H$; for $r=3,4$, the full squared tensor column is $24q_GI$, where $q_G=\tau G^2$. The $1\mid1$ Hessian estimate is the supplied first Jacobian bound. The $1\mid2$ third-derivative estimate follows from the centered third-derivative Gram estimate in [fourth-chaos-operator.md](fourth-chaos-operator.md), with its $O(L^{-1})$ mean Gram norm.

The scalar fourth-derivative tensor has the remaining $1\mid3$ and $2\mid2$ estimates. In each flattening its entries are signed $g_I/\sqrt{\binom L4}$, with each coefficient appearing at most $24$ times. The covariance norm of its vectorization is therefore at most $24/\binom L4=O(L^{-4})$. Every fixed unit-vector bilinear form has this variance bound. Nets on the two scalar unit spheres have logarithmic cardinality $O(L^p+L^{4-p})$. The Gaussian tail and net interpolation give norm
$O(L^{-2}\sqrt{L^p+L^{4-p}})$,
which is $O(L^{-1/2})$ for $p=1,3$ and $O(L^{-1})$ for $p=2$. Integration gives every fixed moment. Independence of matrix entries is not assumed.

## The contraction graph

At top Clifford degree,

$$
y_7=\mathsf P_7[(4H^2-2C)d],
\qquad H=\partial^2G,\quad C=[G,H].
\tag{4}
$$

The identity $C=-2\mathsf P_4(d\,\partial^3G)$ expresses every term of (4) as three quartic derivative tensors joined in a path. The root index is attached either to an endpoint, for $H^2d$, or to the middle vertex, for the third-derivative term.

Applying three further exterior derivatives and forming the square gives six quartic vertices. Each half retains two path edges. The summed roots add one edge between the halves; the three extra derivative labels add three more cross edges. Thus there are eight edges. A vertex of degree greater than four contributes zero.

Every term belongs to the following finite family:

* The paths are $0$–$1$–$2$ and $3$–$4$–$5$.
* The root edge joins $r_1\in\{0,1\}$ to $r_2\in\{3,4\}$. Reflection of each path identifies its other endpoint with the listed endpoint.
* Three additional edges, with repetition allowed, are selected from the nine cross pairs.
* Cases with a vertex degree exceeding four are discarded.

The graded product rule adds only signs and bounded multiplicities. Repeated derivative labels may be included in the sums; alternating derivative tensors vanish when a label repeats at a vertex. This family covers every term before cancellations are used.

The eight edges supply total derivative order $16$. Hence the six operator factors have total Clifford degree $24-16=8$. The final $\mathsf P_8$ retains exactly their exterior product. Inside this projection, physical factors may be reordered with their fixed graded signs. No such reordering is asserted for their lower Clifford components.

## Finite ordering certificate

Remove a vertex $v$ of degree $r\ge3$, leaving its incident indices as boundary outputs. Choose an order $\sigma$ of the other five vertices. Let $i_j$ be the number of edges from vertices earlier than $j$ in this order, with multiplicity, and let $d_j$ be its original graph degree. Put

$$
s(\sigma,v)=\sum_{j\ne v}\min(i_j,d_j-i_j).
\tag{5}
$$

The finite graph lemma is

$$
\boxed{\qquad
\text{Every graph admits }v,\sigma\text{ such that }
r+s(\sigma,v)\ge7.
\qquad}
\tag{6}
$$

The complete exhaustive certificate is [sixth_middle_graph.py](sixth_middle_graph.py), with every witness retained in [sixth-middle-graph.json](sixth-middle-graph.json). It generates all four root placements and all multisets of three cross edges, discards only degree-greater-than-four cases, and maximizes (5) over the eligible removed vertices and $5!$ orders. There is no random sample or asymptotic numerical fit. The exhaustive family has $425$ labelled cases:

| Sorted degree partition | Case count | Minimum certified $r+s$ |
| --- | ---: | ---: |
| $(1,1,3,3,4,4)$ | 52 | 7 |
| $(1,2,2,3,4,4)$ | 80 | 8 |
| $(1,2,3,3,3,4)$ | 108 | 7 |
| $(2,2,2,2,4,4)$ | 33 | 8 |
| $(2,2,2,3,3,4)$ | 90 | 8 |
| $(2,2,3,3,3,3)$ | 62 | 7 |

Reproduce the finite certificate with

    uv run --no-project python research/syk-strong-subsystem-eth/work/sixth_middle_graph.py

## Ordered tensor contraction

Let $B_{\boldsymbol a}$ be the contraction of the remaining five derivative tensors, indexed by the $r$ boundary labels. Reorder the physical factors into reverse vertex order; their total exterior product is unchanged up to the fixed graded sign inside the final projection.

Process the vertices in order $\sigma$. A vertex consumes its $i_j$ active incoming auxiliary edges and emits the remaining $d_j-i_j$ edges, including boundary outputs. Its tensor acts on the shared spin factor and these auxiliary factors, with identities on the other active factors. Auxiliary permutations are unitary. Their composition is exactly the column $(B_{\boldsymbol a})_{\boldsymbol a}$.

Equation (3), composition of operator norms, and Hölder give

$$
\left\|(B_{\boldsymbol a})_{\boldsymbol a}\right\|_{L^q(\mathrm{op\ column})}
\le C_q L^{-s(\sigma,v)/2}.
\tag{7}
$$

Disconnected remaining components cause no problem: a vertex with no incoming edges creates its outgoing factors by a column map. No auxiliary trace or hidden dimension factor is introduced. Only this column estimate is used; no partial-transpose or differently ordered row bound is asserted.

## Decoupling and one sparse variance

For a six-linear polynomial in independent Gaussian fields $g^{(1)},\ldots,g^{(6)}$, put $z=(g^{(1)}+\cdots+g^{(6)})/\sqrt6$. Conditional Gaussian contraction gives

$$
\mathbb E[\mathcal T(g^{(1)},\ldots,g^{(6)})\mid z]
=6^{-3}\Pi_6\mathcal T(z,\ldots,z).
$$

The conditional means are $z/\sqrt6$ and distinct fields have conditional covariance $-I/6$, giving precisely Gaussian normal ordering. Conditional Jensen bounds the original sixth-chaos $L^2$ operator norm by $6^3$ times the decoupled norm.

In the decoupled graph, condition on all fields except the selected vertex. Its remaining Gaussian series has coefficients

$$
Z=\sum_{|I|=4}g_I\,\mathsf P_8 A_I,\qquad
A_I=M^{-1/2}\sum_{\text{ordered assignments of }I}
\pm\Gamma_{\rm free} B_{\boldsymbol a},
\qquad M=\binom L4.
\tag{8}
$$

There are at most $24$ assignments. The selected vertex has $r$ incident labels and $4-r$ free Clifford labels; its free Clifford factor is put on the left using top-degree reordering. Finite-term Cauchy–Schwarz and extension of positive sums to all indices give

$$
\left\|\sum_I A_I^\dagger A_I\right\|
\le\frac{CL^{4-r}}M
\left\|\sum_{\boldsymbol a}B_{\boldsymbol a}^\dagger B_{\boldsymbol a}\right\|.
\tag{9}
$$

The free Clifford factors cancel in the column square, and summing their labels costs at most $L^{4-r}$.

Each coefficient $\mathsf P_8A_I$ is Hermitian: all its coefficients are real and real degree-eight Clifford monomials are Hermitian. Complete boundedness of fixed-degree Clifford projection gives

$$
\left\|\sum_I(\mathsf P_8 A_I)^2\right\|
\le C\left\|\sum_I A_I^\dagger A_I\right\|.
\tag{10}
$$

This Hermitian observation removes the need for a separate row estimate. The conditional Gaussian matrix-series bound now yields

$$
\begin{aligned}
\mathbb E\|Z\|^2
&\le C\log(2\,2^{L/2})\,\frac{L^{4-r}}M
\,\mathbb E\left\|\sum_{\boldsymbol a}B_{\boldsymbol a}^\dagger B_{\boldsymbol a}\right\|\\
&\le C L^{1-r-s(\sigma,v)}
\le CL^{-6},
\end{aligned}
\tag{11}
$$

by (6)–(7). There are only finitely many product-rule terms, independent of $L$. Summing them and applying the decoupling factor proves (1), and the mixed-column estimate gives (2). All reordering in this proof occurs under the highest Clifford-degree projection.
