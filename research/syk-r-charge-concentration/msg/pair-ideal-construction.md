# Full pair ideal and bidirectional paired coefficient

Date: 2026-10-08. Author: Lacia, `/root/jacobian_ideal_witness`. Status: bounded route record; the full-family concentration question remains **unresolved**. No new RC parameter, generic refutation, or complete witness construction is claimed. The fixed [conjecture](../input/conjectures.baseline.tex), [ENTRY](../ENTRY.md), and [input description](../input/README.md) were read. Markdown follows the style skill. No numerical rank scan, coefficient search, certificate replay, input edit, aggregate edit, or commit was performed.

Contributor `/root/jacobian_ideal_witness/jacobian_obstruction_check` independently derived the local action, protected class formula, and confined-walk comparison. Root independently checked these conclusions and identified the archived paired-family sources. Contributor `/root/generic_rc_independent_reset` derived the fixed weighted-contraction exclusion; root and this author independently checked it. These are contributor checks, not a fresh whole-source review.

## Family and archive boundary

Let $V=\bigoplus_{i=1}^kV_i$, $V_i=\langle x_i,y_i\rangle$, and put $p_i=x_i y_i$ and $I=(p_1,\ldots,p_k)\subset E=\Lambda V$. The full family under consideration is

$$
C\in I\cap\Lambda^qV,\qquad q\ge5\text{ odd}.
$$

Every degree-$q$ monomial containing at least one full pair is permitted; its remaining factors are arbitrary. In particular, their multiplication can change the singleton direction and occupancy of other pairs. The [commuting-pair obstruction](novel-bridge.md), read in full, preserves pair parity and does not cover this family. The [degree-band obstruction](degree-raising-join-and-channel-obstruction.md) does not cover its unrestricted bidegrees either.

The previous [cubic-Jacobian test](jacobian-ideal-witness.md) used three-dimensional blocks. Its common annihilator started above the center in the cofinal regime. Here the all-singleton space

$$
\bigotimes_{i=1}^kV_i\subset H_C^k
$$

is an actual zero-differential direct summand: $C$ kills it, while every boundary contains a full pair. Its dimension is $2^k$, and degree $k$ is inside the GCW window. Thus the corresponding common-cycle argument supplies no off-window obstruction.

Write $q=2h+1$. A more structured subfamily is the whole space

$$
\mathcal B_{k,h}=(I^h)_{2h+1},\qquad
C=\sum_{i=1}^k\bigl(x_i f_i(p_{\ne i})+y_i g_i(p_{\ne i})\bigr),
\tag{1}
$$

where $f_i,g_i$ are arbitrary squarefree degree-$h$ polynomials in the commuting $p_j$. Equivalently, write $C=\sum_{|T|=h,\ i\notin T}p_T(a_{iT}x_i+b_{iT}y_i)$. Every monomial has exactly $h$ full pairs and one singleton. A nonzero member requires $k\ge h+1$; this holds when $2k\ge q$.

This is an existing paired coefficient family. At $k=3h+1$, it is exactly the $B$ family of [paired endpoint top-seniority blocks](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/paired-endpoint-top-seniority-blocks.md), which studies $B+z\omega^h$. That source and [its explicit diagonal witness addendum](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/paired-explicit-diagonal-witness-with-cover-obstruction.md) were read completely. They prove local fixed-support diagonal nonsingularity, not full endpoint exactness. The explicit simultaneous diagonal witness has both a small linear cover and a cubic factor. No local Schur test from those sources is repeated here; the calculations below concern pure $B$ at arbitrary $k$.

## Exact block action and local change of basis

Use the ordered local basis $1,x_i,y_i,p_i$. Left multiplication by $\ell_i=a x_i+b y_i$ acts as

$$
1\mapsto a x_i+b y_i,\qquad
x_i\mapsto-bp_i,\qquad
y_i\mapsto ap_i,\qquad p_i\mapsto0.
\tag{2}
$$

Multiplication by $p_i$ sends $1$ to $p_i$ and kills the other three states. Let $(r,e,s)$ count full, empty, and singleton pairs, so $r+e+s=k$ and exterior degree is $k+r-e=2r+s$.

A term $p_T\ell_i$ in (1) is nonzero only if every pair in $T$ is empty. It then has exactly two channels:

$$
\begin{array}{c|ccc}
&\Delta r&\Delta e&\Delta s\\ \hline
i\text{ empty}&h&-(h+1)&+1\\
i\text{ singleton}&h+1&-h&-1.
\end{array}
\tag{3}
$$

The exterior sign is the sign in (2), multiplied by $(-1)^{\#\{j<i:j\text{ singleton}\}}$. All full-pair factors have even degree. Thus (3) describes the actual matrix blocks, including their shared coefficients.

Write the two channels as $d_+$ and $d_-$. Since they change singleton number by $+1$ and $-1$, respectively, the homogeneous components of $d_C^2=0$ give

$$
d_+^2=d_-^2=0,\qquad d_+d_-+d_-d_+=0.
\tag{4}
$$

This does not replace the total differential by one channel or by unrelated generic blocks.

A product of local $\mathrm{GL}(V_i)$ changes of basis makes every coefficient at site $i$ use one fixed singleton line if and only if

$$
\dim\operatorname{span}\{f_i,g_i\}\le1\quad\text{for every }i.
\tag{5}
$$

Indeed, this is exactly the rank-one condition on the coefficient vectors $(a_{iT},b_{iT})$. A local basis change acts invertibly on that two-dimensional space; changes at other sites only rescale each pair monomial by a nonzero determinant. Hence arbitrary bidirectional coefficients cannot be reduced to the one-direction family by such changes. This is not a statement about unrestricted $\mathrm{GL}(2k)$ transformations.

## A protected direct summand with no index excess

Let $P_{k,h}$ be the span of all basis states with

$$
r<h,\qquad e<h.
\tag{6}
$$

Every such state is a cycle because each summand of $C$ needs $h$ empty pairs. Every boundary has at least $h$ full pairs, so it has zero component in (6). The span of the other basis states is also preserved by $d_C$. Consequently there is an actual graded direct decomposition of complexes and cohomology

$$
(E,d_C)=(P_{k,h},0)\oplus(E',d_C),\qquad
H_C=P_{k,h}\oplus H(E',d_C).
\tag{7}
$$

This includes all incoming boundaries. Its Hilbert polynomial is

$$
\operatorname{Hilb}(P_{k,h};t)
=\sum_{\substack{0\le r,e<h\\r+e\le k}}
\frac{k!}{r!e!(k-r-e)!}\,2^{k-r-e}\,t^{k+r-e}.
\tag{8}
$$

The support lies in $[k-h+1,k+h-1]$, strictly inside the integer GCW window $[k-h,k+h]$. In particular, at $q=5$,

$$
h_C^{k-1},h_C^{k+1}\ge k2^{k-1},\qquad
h_C^k\ge2^k+k(k-1)2^{k-2}.
\tag{9}
$$

These protected dimensions never exceed the corresponding RC indices. Encode a full pair, an empty pair, and the two singleton states by the two-step words $UU$, $DD$, $UD$, and $DU$, with steps $+1$ and $-1$. A basis state in (6) gives a distinct walk of length $2k$ ending at

$$
2(r-e)=2\deg\alpha-2k.
$$

Every prefix height lies between $-(2e+1)$ and $2r+1$, hence strictly between $-q$ and $q$. The fixed conjecture's exact index lemma identifies the confined-walk count at this endpoint with the absolute central Euler index. All states of a fixed degree therefore inject into that index count. Large common-class multiplicities in (8) do not contradict RC.

With one spectator $z$, the full maximal-pair family is $C=B+z a(p)$, where $\deg_p a=h$. The same proof gives the zero-differential direct summand $P_{k,h}\otimes\Lambda\langle z\rangle$. Its support lies in $[k-h+1,k+h]$, inside the odd-dimensional window. Appending the spectator step preserves the strict confined-walk inequalities, so the index comparison also persists. No genericity assumption is used in these statements.

## A fixed paired contraction cannot supply a universal cycle

For fixed complex weights define

$$
\Lambda_w=\sum_jw_j\iota_{y_j}\iota_{x_j},
\qquad \iota_{y_j}\iota_{x_j}(p_j)=1.
$$

If $k\ge2h+1$, the identity

$$
C\wedge\Lambda_w(C)=0\quad\text{for every }C\in\mathcal B_{k,h}
\tag{10}
$$

holds if and only if all $w_j$ vanish. To prove necessity, fix $j$ and choose disjoint index sets $\{i\},\{j\},A,B$ with $|A|=h-1$, $|B|=h$. The permitted coefficient

$$
C=x_i p_jp_A+x_jp_B
$$

satisfies

$$
C\wedge\Lambda_w(C)=-w_jx_ix_jp_Ap_B.
\tag{11}
$$

Deleting a pair in $A$ leaves the repeated $p_j,x_j$ factors in the cross product; deleting a pair in $B$ has the same problem. The self-products repeat $x_i$ or $x_j$. Only deletion of $p_j$ from the first summand survives, giving (11). Its displayed monomial is nonzero. Since $j$ was arbitrary, necessity follows, and sufficiency is immediate.

This excludes only a nonzero fixed weighted paired contraction as a universal cycle-producing operation. It does not exclude coefficient-dependent contractions, correction terms, or more elaborate homotopies, and supplies no off-window cohomology class.

## Unresolved complement

The exact unknown is $H(E',d_C)$ in (7). The two channels in (3) must be controlled together. A concrete limitation is visible at the first lower forbidden degree $p_0=k-h-1$. The source block with no full pairs has $h+1$ empty pairs; its $d_+$ target has $h$ full pairs and no empty pair. Their dimensions have ratio

$$
\frac{\binom{k}{h+1}2^{k-h-1}}{\binom{k}{h}2^{k-h}}
=\frac{k-h}{2(h+1)}.
\tag{12}
$$

Thus this channel alone is necessarily noninjective when $k>3h+2$. Its vectors are not automatically total cycles: the $d_-$ image remains, and it meets the $d_+$ image of the next full-pair source block. Incoming boundaries occupy further blocks as prescribed by (3). Neither one-channel exactness, fixed-support diagonal tests, nor the protected direct summand controls this coupled complement.

No off-window class or actual uniform repair of this complement was established. The full ideal $I_q$ has still more occupancy channels than (1), so no failure of a narrower specialization would by itself exclude that full family. The bounded test closes with the exact direct summand, its index compatibility, and the stated limitation of fixed contractions; both full-family concentration questions remain open here.
