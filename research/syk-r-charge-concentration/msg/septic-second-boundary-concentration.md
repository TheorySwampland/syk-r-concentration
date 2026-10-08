# Septic concentration through dimension 27

Date: 2026-10-06. This is the complete assembly of the new alternating middle-matrix certificate with the accepted rank-seven cone theorem. Independent certificate replay has passed; its full report and the separate complete assembly review are required before canonical acceptance. The Markdown style skill is applied.

## Statement

A generic seven-form on $\mathbb C^{25}$ has

$$
h_C^9=h_C^{16}=1.
$$

Together with the already accepted GCW statements in dimensions $24$ and $25$, this gives generic GCW and the exact fixed RC statement at both $(N,q)=(26,7)$ and $(27,7)$. The accepted septic range consequently extends from every $7\leq N\leq25$ to every $7\leq N\leq27$ once this assembly passes review. Both dimensions $26$ and $27$ are new.

The required support is

$$
\begin{aligned}
N=26 &: \quad 10\leq p\leq16,\\
N=27 &: \quad 10\leq p\leq17.
\end{aligned}
$$

No concentration claim at $N=28$ or in all dimensions is made. The positive endpoint pair at dimension $25$ lies in the zero-index residue and is permitted by the fixed conjecture.

## Evidence

The [search and coefficient proof](higher-critical.md) explains the ordinary Pfaffian construction, the incoming rank, and the bounded experiment. Its [frozen certificate](higher-critical-q7-certificate.json) has SHA-256

```text
265ef24a241f6010770fa8305f56c0c43d4de87e1bac7810640300f4f2583478
```

The [frozen generator](higher-critical.cpp) has SHA-256

```text
5d8384afcc536799d8be740b6464633785a4cee836ff0c4a08cbf55df986cc01
```

The separate [independent replay](higher-critical-q7-review.md), [verifier](higher-critical-q7-review.cpp), and [machine result](higher-critical-q7-review.json) certify the data-dependent hypotheses. They exhaust every complement partition for each prefix color and check the whole residual graph, not just the selected tail edges.

The [second-boundary criterion](septic-second-boundary-criterion.md), with its [fresh complete review](septic-second-boundary-criterion-review.md), supplies the explicit specialization of the accepted rank-seven cone theorem. Its source SHA-256 is

```text
9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b
```

The underlying theorem is the accepted [top-domain rank-$q$ source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md), SHA-256 `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5`, with its [source-bound review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md). Its dimension, quotient-line, and boundary-resolution hypotheses are verified below rather than omitted.

The preceding GCW24 and GCW25 inputs are both supplied by the already accepted [strong-23 assembly](septic-strong23-concentration.md), bound by the complete [septic symmetric review](septic-symmetric-review.md). The new argument therefore need not rely separately on the earlier imported construction of GCW25. Neither preceding input asserts the new exact endpoint multiplicity in dimension $25$.

## Actual Pfaffian

Set $V=\mathbb C^{25}$ and

$$
M=\dim\Lambda^9V=\binom{25}{9}=2042975.
$$

For $C\in\Lambda^7V$, define the actual middle pairing

$$
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}},
\qquad x,y\in\Lambda^9V.
$$

This matrix is alternating and its rank is the rank of $C\wedge-:\Lambda^9V\to\Lambda^{16}V$. A disjoint pair of nine-element support sets has entry $\pm c_S$ for the complementary seven-set $S$; intersecting pairs have zero entry. Repeated occurrences of the same physical coefficient remain the same variable.

The frozen certificate exhausts $4809$ ordered colors, removing $1020369$ disjoint pairs. Afterward the residual graph has $2237$ vertices, $11538$ edges, and pairwise distinct edge colors. It supplies $968$ ordinary disjoint tail pairs. Thus the retained principal vertex set has

$$
2(1020369+968)=2042674=M-301
$$

vertices.

For each prefix color with count $m_i$, prescribe exponent $m_i$ in a Pfaffian monomial. Because all currently available edges of that color are exhausted, this exponent forces every one of those edges. Every removed endpoint is retained in the final principal set. Induction therefore forces the full prefix even after restricting to that set. At the tail, distinctness of every residual edge color forces the listed matching from its prescribed color variables. Exactly one Pfaffian term remains, with coefficient $\pm1$ after the exterior signs are included. Hence the corresponding principal Pfaffian is a nonzero polynomial over $\mathbb Z$ and over $\mathbb C$.

Independent replay establishes every exhaustion count, the distinct-color tail condition, support legality, pairwise tail disjointness, and the exact $301$-element omission set. It does not assume that an abstract matching with independent edge variables proves a minor for the repeated-coefficient matrix. Tail matching optimality is unnecessary: the displayed pairs and their colors are the certificate.

Consequently there is a nonempty open $U_{\mathrm{minor}}$ in the full affine coefficient space $\Lambda^7V$ on which

$$
r_9(C)\geq2042674.
\tag{1}
$$

## Incoming boundary and exact endpoint

The incoming map in degree nine is $C\wedge-:\Lambda^2V\to\Lambda^9V$, with generic rank

$$
r_2(C)=\binom{25}{2}=300.
\tag{2}
$$

This follows from the accepted uniform lower-degree injectivity theorem, whose dimension condition is $25\geq7+2\cdot2+1$. There is also a direct witness: take $C$ to be the sum of volume forms on three disjoint seven-sets. Every two-set misses at least one block, and the resulting nonzero supports distinguish all two-set inputs. Thus (2) holds on a nonempty coefficient open without requiring that this sparse form realize (1).

Intersect the two opens. Since $C^2=0$, the incoming image is contained in the outgoing kernel. The bound $r_9(C)\leq M-300=2042675$ follows. Alternating rank is even, so it sharpens to $r_9(C)\leq2042674$. Together with (1), this gives

$$
r_9(C)=2042674,
\qquad
h_C^9=M-r_2(C)-r_9(C)=1.
\tag{3}
$$

The rank cannot become larger on another generic open: intersecting such an open with the incoming-rank open would contradict the same parity bound. Thus (3) is the exact generic endpoint statement. Top-wedge duality gives $h_C^{16}=1$.

## Cone hypothesis

Use the accepted top-domain theorem with

$$
n=25,\quad q=7,\quad p=9,\quad t=q-1=6,\quad r=p-1=8,\quad m=\lfloor r/q\rfloor=1.
$$

Its numerical assumptions hold: $25\geq9+7+1$ and $7\geq1+3$.

The GCW25 open gives $H_B^8=0$, since its closed support is $[9,16]$. For the required quotient-line exactness, fix a line $v_0\subset V$. The linear map $\Lambda^7V\to\Lambda^7(V/v_0)$ is surjective. The inverse image of the full GCW24 open is therefore a nonempty coefficient open. On it, $H_{B\bmod v_0}^8=0$; the quotient rank conditions are open as the line varies, so there is a nonempty open set of good lines. Exactness for every line in degree eight is not assumed.

The remaining boundary-resolution hypothesis is quotient exactness in degree $r-q=1$ on a line open whose complement has codimension at least four. A uniform generic open supplies it on all of $\mathbb P(V)$. For each two-plane $L\subset V$, the degree-seven part of the ideal $(L)$ has codimension $\binom{23}{7}$. Varying $L$ in the projective Grassmannian gives a closed union whose codimension is at least

$$
\binom{23}{7}-\dim\operatorname{Gr}(2,25)
=245157-46=245111>0.
$$

Choose $B$ outside this union. For every line $v$, the quotient form $\overline B\in\Lambda^7(V/v)$ is nonzero and has no nonzero degree-one annihilator. Indeed, $\overline w\wedge\overline B=0$ would imply $\overline B\in(\overline w)$ by exactness of wedge multiplication by a nonzero vector. Lifting would place $B$ in the ideal of $\langle v,w\rangle$, a contradiction. A zero quotient similarly puts $B$ in a two-plane ideal. Since there is no incoming differential in degree one, quotient $H^1$ vanishes for every line. The required bad-line locus is empty.

All coefficient conditions are nonempty opens in the same irreducible full space $\Lambda^7V$: the middle minor, incoming injectivity, GCW25, the fixed-line pullback of GCW24, and avoidance of the union of two-plane ideals. Their finite intersection is nonempty. Choose $B$ there. This simultaneously verifies every cone-theorem hypothesis and the exact endpoint $\dim H_B^9=1$.

## Dimension 26

For every nonzero class $[\alpha]\in H_B^9$, the accepted rank-seven theorem states that the actual coefficient evaluation

$$
\Lambda^6V\longrightarrow H_B^{15},
\qquad a\longmapsto[a\wedge\alpha]
$$

has rank at least seven. Here $H_B^9$ is one-dimensional. Hence a generic coefficient $a\in\Lambda^6V$ acts nontrivially on its generator, and its action $H_B^9\to H_B^{15}$ is injective.

Take the actual seven-form

$$
F=B+z\wedge a
\quad\text{on }V\oplus\mathbb Cz.
$$

The literal cone sequence in degree nine contains

$$
H_B^8\longrightarrow H_F^9\longrightarrow H_B^9
\xrightarrow{\ a\wedge-\ }H_B^{15}.
$$

The first term is zero and the last map is injective, so $H_F^9=0$. For every $j<9$, the corresponding outer groups $H_B^{j-1}$ and $H_B^j$ already vanish by GCW25; consequently $H_F^j=0$. Duality at dimension $26$ gives vanishing above degree $16$. Therefore

$$
H_F^j=0\quad\text{for }j\notin[10,16].
$$

This is exactly the integer closed window for $(N,q)=(26,7)$, since $[(26-7)/2,(26+7)/2]=[9.5,16.5]$.

For every excluded degree, cohomology vanishing is open in the full coefficient space $\Lambda^7\mathbb C^{26}$: $h_F^j=\binom{26}{j}-r_{j-7}(F)-r_j(F)$ is upper semicontinuous. The actual witness above belongs to their finite intersection. It follows that this intersection is nonempty and dense, proving full-space generic GCW26.

## Dimension 27 and fixed RC

Extend one GCW26 witness by an unused coordinate $e$. The exterior complex splits, giving

$$
H_{F,27}^j\simeq H_{F,26}^j\oplus e\wedge H_{F,26}^{j-1}.
$$

Its support lies in $[10,17]$, the exact closed window for $(N,q)=(27,7)$. Full-space upper semicontinuity again promotes this actual spectator witness to a nonempty dense open of all seven-form coefficients, proving GCW27.

At either dimension, in each residue with nonzero Euler index the closed window contains its unique degree nearest the middle. The index identity and Euler–Poincare therefore give zero cohomology at every other degree of that residue and multiplicity equal to the absolute index at its center. This is precisely `conj:RC` with its stated full-space generic quantifier. No endpoint multiplicity is inferred at the zero-index residue of dimension $27$.

Combining these two new dimensions with the already accepted septic interval $7\leq N\leq25$ proves all fixed septic instances through $N=27$, subject only to the stated independent acceptance audit. The all-dimensional target remains open.
