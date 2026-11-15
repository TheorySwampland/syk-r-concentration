# Third degree contribution to the sixth transfer moment

Status: the third falling-factorial Clifford-degree contribution has the uniform exact-eigenspace limit $-46080$. Its leading term is the sum of the fifteen fermionic pair matchings, while every other contraction word contains a commutator current and is smaller by $L^{-1/2}$. The argument preserves the actual physical factor order. It does not assert a coherent multi-energy extension. The new derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. The proof uses the [native derivative-current bounds](derivative-current-flattening.md), the established quartic-square estimate, and the anticommutator block identity used in the fourth-transfer calculation.

## Statement

Let $G$ be variance-one quartic SYK on $L$ Majoranas, let $\mathcal N$ denote Clifford degree, and put

$$
d_i=\partial_iG,\qquad
S=\sum_i d_i^2=-4qI-2R_4,\qquad
q=\tau G^2,\qquad R_4=\mathsf P_4(G^2).
$$

For an eigenvalue $E$, let $P_E$ denote its whole eigenspace and set $A=G-E$. For every fixed $R<\infty$,

$$
\boxed{\quad
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\left\|
P_E\mathcal N(\mathcal N-1)(\mathcal N-2)(A^6)P_E
+46080P_E
\right\|
=O_{L^2}(L^{-1/2}).
\quad}
\tag{1}
$$

An empty supremum is zero. The scalar parameter $E$ is fixed before the degree operator acts.

## Native tensor bound

Write $\delta=\operatorname{ad}_G$. For every fixed commutator order $m$, every exterior derivative order $1\le r\le4$, and every split of the $r$ auxiliary indices into incoming and outgoing sets, [derivative-current-flattening.md](derivative-current-flattening.md) proves

$$
\|\delta^m\partial^rG\|_{\rm native,\;L^p(\mathrm{op})}
\le C_{m,p}L^{-m/2}
\tag{2}
$$

for fixed finite $p$. The bound is deliberately loose for balanced splits. In particular, the full Hessian satisfies
$\|\delta^mH\|=O_{L^p}(L^{-(m+1)/2})$.
The latter estimate comes from a normalized partial trace of the supplied Liouville Jacobian, not from a scalar mean or a restriction to its top Clifford grade.

We use the following deterministic composition observation. Let a loop-free contraction graph have one operator tensor at each vertex and one summed auxiliary index per edge. Fix any physical word order of its vertex factors. Process that word from right to left. At each step, the vertex consumes indices whose other endpoint has already been processed, and emits indices whose other endpoint remains to the left. The native flattening of that vertex is exactly the corresponding operator between the active auxiliary registers, tensored with identities on the other registers. Permutations of auxiliary registers are unitary.

The composition is the original contracted physical word, with its factor order unchanged. Consequently its operator norm is at most the product of the relevant native flattening norms. This includes disconnected graphs and repeated numerical labels; an alternating tensor vanishes whenever two incident indices coincide. There is no auxiliary trace factor hidden in this procedure.

Applied to (2), a contracted word with a total of $m$ commutators distributed among its differentiated quartic factors has operator $L^2$ norm $O(L^{-m/2})$, by Hölder. Only finitely many fixed moments are needed below.

## Degree-product expansion

For parity-homogeneous factors $X_1,\ldots,X_n$, with parities $p_j$,

$$
\begin{aligned}
\mathcal N(X_1\cdots X_n)
={}&\sum_jX_1\cdots(\mathcal NX_j)\cdots X_n\\
&+2\sum_i\sum_{j<k}(-1)^{p_j+\cdots+p_{k-1}}
X_1\cdots(\partial_iX_j)\cdots(\partial_iX_k)\cdots X_n.
\end{aligned}
\tag{3}
$$

An individual-degree action on $A$ is $4A+4EI$, and on $\partial^rG$ it is multiplication by $4-r$. A cross derivative joins two different factor slots by one contraction edge.

Apply (3) $k$ times to $A^6$, for $k\le3$. If a resulting term has $e$ cross-contraction edges and $v$ factor slots touched by those edges, the other $k-e$ individual-degree actions can replace at most $k-e$ undifferentiated $A$ factors by scalar multiples of $E$. Hence at least

$$
a\ge6-v-(k-e)
\tag{4}
$$

undifferentiated copies of $A$ remain. Its nonconstant differentiated factors are tensors $\partial^rG$, with $r$ equal to the vertex degree. Terms that differentiate an already scalar factor vanish.

After compression by $P_E$, move every remaining $A$ toward an eigenspace boundary. The identities
$ZA=AZ-\delta Z$ and $P_EA=AP_E=0$
show that every surviving term replaces each of these $a$ copies by one commutator on a differentiated tensor. Thus the resulting word has a total of exactly $a$ additional commutators and the same auxiliary contraction graph. The composition observation and (2) bound it by $O_{L^2}(L^{-a/2})$. Scalar powers of $E$ are harmless uniformly for $|E|\le R$.

If $e=0$, only $A$ and scalars occur, so every term vanishes under compression: fewer than six degree actions cannot remove all six copies of $A$.

For $k=3$, $e=1$ leaves at least two copies of $A$; $e=2$ leaves at least one. When $e=3$, zero copies can remain only if $v=6$, meaning three disjoint edges, a perfect matching of the six factor slots. Every nonmatching term has $a\ge1$ and is therefore $O_{L^2}(L^{-1/2})$. Summing the finite product-rule expansion gives

$$
P_E\mathcal N^3(A^6)P_E
=P_E\mathcal M_6(d)P_E+O_{L^2}(L^{-1/2}),
\tag{5}
$$

uniformly in the stated eigenspaces, where $\mathcal M_6(d)$ is the perfect-matching contribution.

## Fermionic matching contribution

For each of the fifteen pair matchings of six ordered slots, the three edges may be applied in $3!$ orders. Each application supplies a factor two. The sign in (3) is $(-1)^{c(\pi)}$, where $c(\pi)$ is the number of crossing pairs in the matching: each newly inserted edge counts exactly the previously differentiated endpoints lying between its endpoints, modulo two.

Thus the contribution of a matching is $3!2^3$ times its signed six-gradient word. To compare these words, use

$$
d_id_j=-d_jd_i+B_{ij},
\qquad B_{ij}=\{d_i,d_j\}.
$$

The established block identity

$$
B=-\frac23\mathsf P_0(H^2)-2\mathsf P_4(H^2)
$$

and $\|H\|_{L^p}=O(L^{-1/2})$ give

$$
\|B\|_{L^p(\mathrm{op\ block})}=O(L^{-1}).
\tag{6}
$$

Its full entry row and column norms are at most $\sqrt L\|B\|$, so every native flattening of this two-index tensor is $O(L^{-1/2})$.

Reorder any six-gradient matching word until its equal dummy indices are adjacent. The branch using only the minus signs has sign $(-1)^{c(\pi)}$ and sums exactly to $S^3$. Every error term has one $B_{ij}$ factor and four gradient factors, with all indices paired. Stop reordering that error term and apply the actual-order tensor composition observation. Its norm is $O_{L^2}(L^{-1/2})$ by (6) and the bounded gradient row and column norms. This also handles numerical coincidences of different dummy indices.

The matching sign therefore cancels its reordering sign, and all fifteen matchings contribute the same leading $S^3$:

$$
\boxed{\qquad
\mathcal M_6(d)=15\cdot3!\cdot2^3S^3
+O_{L^2}(L^{-1/2})
=720S^3+O_{L^2}(L^{-1/2}).
\qquad}
\tag{7}
$$

Since $q=1+O_{L^p}(L^{-2})$ and $\|R_4\|_{L^p}=O(L^{-1/2})$,

$$
S^3=-64I+O_{L^2}(L^{-1/2}).
\tag{8}
$$

Equations (5), (7), and (8) give
$P_E\mathcal N^3(A^6)P_E=-46080P_E+O_{L^2}(L^{-1/2})$.

## Falling-factorial subtraction

The same counting argument with $k=2$ leaves at least two copies of $A$ in every nonzero contracted term: one edge touches at most two slots, and two edges at most four. Therefore

$$
\left\|
\sup_{E\in\operatorname{spec}(G)\cap[-R,R]}
\|P_E\mathcal N^2(A^6)P_E\|_{\rm op}
\right\|_{L^2}
=O_R(L^{-1}).
\tag{9}
$$

For $k=1$, at least four copies remain, giving $O_R(L^{-2})$, consistent with the exact identity
$P_E\mathcal N(A^6)P_E=-2P_EQ_3P_E$.
Hence subtracting $3\mathcal N^2-2\mathcal N$ changes (5) only by $O_R(L^{-1})$. This proves (1).

No independent estimate of the second falling-factorial limit is used in this argument.

## Cubic-channel contribution

The cubic channel polynomial contains

$$
-\frac8{L(L-1)(L-2)}
\mathcal N(\mathcal N-1)(\mathcal N-2).
$$

Thus the third contribution to the rescaled sixth transfer moment is now

$$
\boxed{\quad
-\frac{8L^2}{(L-1)(L-2)}
P_E\mathcal N(\mathcal N-1)(\mathcal N-2)((G-E)^6)P_E
=368640P_E+O_{L^2}(L^{-1/2}).
\quad}
$$

The remaining contribution from the second falling-factorial operator is separate. The result concerns exact eigenspaces; moving the undifferentiated factors to a boundary is not justified for a coherent window containing different eigenvalues.
