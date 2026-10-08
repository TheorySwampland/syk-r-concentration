# Strong septic witness and concentration in dimension 24

Date: 2026-10-06. This is the complete mathematical assembly of the symmetric determinant certificate. Its new certificate is frozen and under independent replay; the accepted lower-degree input is specified below. The claim remains a candidate until that replay and the separate assembly audit pass.

## Statement

A generic seven-form on $\mathbb C^{23}$ has cohomology supported in degrees $9$ through $14$. In particular, it is a strong witness in the usual width-$q-2$ sense, with polynomial

$$
P_{23,7}(t)=571781(t^9+t^{14})+1041348(t^{10}+t^{13})+1309574(t^{11}+t^{12}).
$$

Adding one spectator coordinate yields a closed-window witness in dimension $24$, and adding two yields one in dimension $25$. Therefore generic GCW and the exact fixed RC conjecture hold at both $(24,7)$ and $(25,7)$. Combined with the accepted range through dimension $23$, this fills the first septic gap and gives every $7\leq N\leq25$.

Only dimension $24$ is newly covered: dimension $25$ was already accepted by a different construction. This does not prove concentration at dimension $26$ or in all dimensions.

## Frozen evidence

| Artifact | SHA-256 | Role |
| --- | --- | --- |
| [Symmetric determinant proof](symmetric-critical-proof.md) | `e77d025b6027c7ce3a5ba6322de1314112dd286f2827d3c9c20628eb033b96f8` | Complete exhaustion and odd-cycle coefficient argument |
| [Septic certificate](symmetric-critical-q7-certificate.json) | `71a61e42a1baa0c941116a4aab67d10d7111552ca5066ddfa5a8cebd1195f8fb` | Ordered exhaustive colors and explicit tail cover |
| [Search source](symmetric-critical.cpp) | `d277d0fa3f9b59bb022132e0f013026d3375271b11508f6ec95d3172c552d4ab` | Deterministic certificate construction, not its own independent verifier |
| [Accepted septic lower-window source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure.md) | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` | Generic closed GCW at dimensions $22$ and $23$ |
| [Accepted scaling review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-closure-scaling-fresh-review.md) | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` | Complete independent audit of the imported source |
| [Accepted intersection review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q7-critical-quartic-seven-quotient-jet-intersection-fresh-review.md) | `eb94e68d29f0cc1fe82dba66e8afcc9f4772c1c3f8452afb554cb933530c13d0` | Second complete independent audit of the imported source |

The only substantive imported research theorem is closed GCW at $N=23$, explicitly accepted in item 147 of the [upstream report](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md). This import concerns the closed window $[8,15]$ and therefore does not assume the endpoint vanishing being proved. The existing construction of $N=25$ is separately recorded in item 148 and is not needed for this proof.

The [search record](symmetric-critical.md) gives the algorithm, bounded resource use, unsuccessful trials, and a quintic benchmark. None of the failed searches is used as a lower bound on generic cohomology.

## Actual middle matrix

Write $V=\mathbb C^{23}$, $W=\Lambda^8V$, and $C=\sum_{|S|=7}c_Se_S$. Fix the ordered top volume and set

$$
A_C(x,y)=[C\wedge x\wedge y]_{\mathrm{top}}.
$$

The matrix is symmetric because $8$ is even, and its rank equals the rank of $d_C:\Lambda^8V\to\Lambda^{15}V$. Its size is

$$
M=\binom{23}{8}=490314.
$$

On the support basis, every disjoint pair of eight-sets $a,b$ supplies the entry $\sigma_{ab}c_S$, where $S=[23]\setminus(a\cup b)$ and $\sigma_{ab}=\sigma_{ba}\in\{1,-1\}$. Intersecting pairs and diagonal entries are zero. Every occurrence of a given seven-form coefficient uses the same variable; no artificial independent edge variables are introduced.

For fixed $S$, the partner of $a$ is uniquely determined by complementation outside $S$. Thus each color class is a matching.

## Nonzero determinant

The frozen certificate specifies 2371 positive exhaustion stages, with 244726 total removed edges. Each stage removes all current edges of its selected color and their endpoints. The residual graph has 862 vertices and 5183 edges; its edge colors are all distinct.

The listed tail consists of 389 disjoint doubled edges and one simple cycle with 61 vertices. It covers

$$
2\cdot389+61=839
$$

of the residual vertices. The full principal vertex set $T$ therefore has size

$$
|T|=2\cdot244726+839=490291=M-23.
$$

If a prefix color has $m_i$ edges, the determinant monomial uses exponent $2m_i$ in that color. Attaining this exponent forces both directed entries of every such edge, so all those transpositions are fixed. Induction removes the prefix. The distinct-color tail then forces the 389 transpositions and either orientation of the 61-cycle. The two cyclic orientations have equal sign because the matrix is symmetric, and both have positive permutation sign because 61 is odd. Consequently the coefficient of the displayed monomial in $\det A_{C,T}$ is exactly $+2$ or $-2$.

The full proof and exact sign formula are in the bound [determinant proof](symmetric-critical-proof.md). Independent replay must establish the stated exhaustion counts, tail edge/color conditions, omissions, and actual exterior signs. Once it does, $\det A_{C,T}$ is a nonzero polynomial over $\mathbb Z$ and hence over $\mathbb C$. Thus

$$
\operatorname{rank}A_C\geq490291
\tag{1}
$$

holds on a nonempty Zariski-open subset $U_{\mathrm{minor}}$ of the full coefficient space $\Lambda^7V$.

## Incoming differential

The incoming map $d_C:\Lambda^1V\to\Lambda^8V$ has generic rank 23. For an elementary witness, choose two disjoint seven-sets $A,B$ and put $C=e_A+e_B$.

For a coordinate $v\in A$, $Ce_v$ is a nonzero signed basis vector supported on $B\cup\{v\}$; for $v\in B$, it is supported on $A\cup\{v\}$. For $v$ outside $A\cup B$, it has the two supports $A\cup\{v\}$ and $B\cup\{v\}$. Supports arising from different coordinates never coincide. Indeed a support containing $A$ cannot equal one containing $B$, since their union has size 14 and these supports have size 8; within either family the extra coordinate determines the support. Hence the 23 images are linearly independent.

This proves a nonempty open $U_{\mathrm{in}}$ with $r_1(C)=23$. Since $C\wedge C=0$, the incoming image lies in $\ker d_C|_{\Lambda^8V}$, so

$$
\operatorname{rank}A_C\leq M-r_1(C)=490291
$$

on $U_{\mathrm{in}}$. The full coefficient space is irreducible, so $U_{\mathrm{minor}}\cap U_{\mathrm{in}}$ is nonempty. Equations (1) and the upper bound give

$$
r_8(C)=490291,\qquad h_C^8=M-r_1(C)-r_8(C)=0.
\tag{2}
$$

Top-wedge duality gives $h_C^{15}=h_C^8=0$ there as well. The proof uses a common open intersection; it does not require the sparse incoming-rank witness itself to satisfy the middle-minor condition.

## Strong window

Item 147 supplies a nonempty coefficient open $U_{\mathrm{old}}$ on which $H_C^j=0$ outside $8\leq j\leq15$. Intersect it with the two opens above. The intersection remains nonempty, and (2) removes both endpoints. Thus

$$
H_C^j=0\quad\text{for }j\notin[9,14].
\tag{3}
$$

The six surviving degrees belong to distinct nonzero-index residues. Euler–Poincaré gives their dimensions from the exact binomial indices, yielding the polynomial in the statement. This calculation introduces no further rank assumption.

## Spectator and RC

Choose any $C$ from the common open proving (3). On $V\oplus\mathbb Ce$, the same form has a direct-sum decomposition of its exterior complex and therefore

$$
H_{C,24}^j\simeq H_{C,23}^j\oplus e\wedge H_{C,23}^{j-1}.
$$

Its support lies in $[9,15]$, exactly the integer points of the closed interval

$$
\left[\frac{24-7}{2},\frac{24+7}{2}\right]=[8.5,15.5].
$$

This is an actual twenty-four-dimensional seven-form witness, even though it lies in a proper spectator subspace. For each degree outside this window, the condition $h_C^j=0$ is open in the full affine coefficient space: cohomology dimension is upper semicontinuous, or equivalently it is expressed by the sum of the adjacent matrix ranks. The finitely many opens contain this witness and hence have a nonempty intersection. Thus generic closed GCW holds at $N=24$.

Adding a second spectator gives

$$
H_{C,25}^j\simeq H_{C,23}^j\oplus H_{C,23}^{j-1}\oplus H_{C,23}^{j-1}\oplus H_{C,23}^{j-2},
$$

whose support lies in $[9,16]$, the exact closed window for $N=25,q=7$. The same full-space openness argument proves generic GCW there.

Finally, in each nonzero-index residue the closed window contains exactly one degree nearest $N/2$. Euler–Poincaré gives multiplicity equal to the absolute Euler index in that degree. Therefore GCW implies precisely `conj:RC` from the fixed baseline, including its full coefficient-space generic quantifier. At odd $N=25$, this does not impose an extra requirement on the zero-index residue. No propagation beyond $N=25$ is asserted.
