# A pencil defect in the second Wick block

Date: 2026-10-27. Author: Lacia research team. Status: uniform whole-block obstruction and exact generic sector calculation, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, or numerical rank certificate is used.

The [top even Wick block](20261027-critical-wick-top-even-block.md) can be nonsingular inside an independently paired body family. The second block cannot: every such coefficient has the exponential defect in (2) below. The obstruction comes from complete symmetry components and an exact theorem for the mixed second compound of an odd skew pencil. It applies even though the relevant multiplicity forms are symmetric and have no forced alternating parity defect.

## Whole-block statement

Let $q=2m+1\ge3$, let $\dim A=q$, and write

$$
B=\bigoplus_{l=1}^q H_l,\qquad \dim H_l=2.
$$

Choose volume forms $z_l\in\Lambda^2H_l$ and arbitrary scalar alternating forms $h_l$ on $A$. Consider the actual two-form matrix

$$
\beta=\sum_{l=1}^q z_lh_l.
\tag{1}
$$

The [critical Wick construction](20261027-critical-wick-parity-target.md) gives its alternating block $M_2(\beta)$ on $\Lambda^2A\otimes\Lambda^{q-2}B$.

**Theorem 1.** Every coefficient (1) satisfies

$$
\boxed{\qquad
\operatorname{corank}M_2(\beta)
\ge m\binom q2 2^{q-2}.
\qquad}
\tag{2}
$$

The complete direct sum of the body singleton components with exactly $q-2$ occupied pairs has generic radical dimension exactly the right side of (2). This exact statement concerns that entire sum of symmetry components; other components of $M_2$ may have additional radicals.

Thus independently varying diagonal pair coefficients cannot supply nonsingularity of $M_2$ for any odd $q\ge3$. In particular, the odd-cycle paired specialization used for the top even block cannot extend to all even Wick blocks.

## Mixed second compound

Let $a,b$ be two alternating forms on a vector space $V$ of dimension $2m+1$. Define the symmetric bilinear form on $\Lambda^2V$

$$
Q(a,b)=[zw]\,\Lambda^2(za+wb).
\tag{3}
$$

Concretely,

$$
\begin{aligned}
Q(a,b)(u\wedge v,x\wedge y)
={}&a(u,x)b(v,y)+b(u,x)a(v,y)\\
&-a(u,y)b(v,x)-b(u,y)a(v,x).
\end{aligned}
\tag{4}
$$

**Theorem 2.** For every pair $(a,b)$,

$$
\boxed{\qquad \operatorname{corank}Q(a,b)\ge m.\qquad}
\tag{5}
$$

Equality holds on a nonempty open in the full space of pairs of alternating forms.

First, any two alternating forms on an $n$-dimensional space have a common isotropic subspace of dimension at least $\lceil n/2\rceil$. Here is a joint induction that includes singular pairs. The dimensions zero and one are immediate. If $n$ is odd, choose $0\ne v\in\operatorname{rad}a$ and set $W=\ker b(v,-)$. Both forms descend to $W/\mathbb Cv$, whose dimension is at least $n-2$. An isotropic subspace there lifts, together with $v$, to dimension at least $1+\lceil(n-2)/2\rceil=\lceil n/2\rceil$. If $n$ is even, choose any $v\ne0$ and take $W=\ker a(v,-)\cap\ker b(v,-)$. The quotient has dimension at least $n-3$, and the same argument gives at least $1+\lceil(n-3)/2\rceil=n/2$ dimensions. The actual quotient dimensions are nonnegative and smaller than $n$, including at the initial boundary.

Apply this to obtain a common isotropic $E\subset V$ of dimension $m+1$, and choose any complement $F$ of dimension $m$. Formula (4) shows that $\Lambda^2E$ pairs only with $\Lambda^2F$: its pairing with $\Lambda^2E$ and $E\wedge F$ vanishes. Therefore the kernel of

$$
\Lambda^2E\longrightarrow(\Lambda^2F)^*
$$

lies in the full radical of $Q(a,b)$. Its dimension is at least

$$
\binom{m+1}{2}-\binom m2=m,
$$

proving (5) for every pair, without a generic-pencil assumption.

## Exact open pencil

Choose bases $e_0,\ldots,e_m$ of $E$ and $f_0,\ldots,f_{m-1}$ of $F$. Define one actual alternating pencil by

$$
za+wb=
\begin{pmatrix}
0&A(z,w)\\-A(z,w)^{\mathsf T}&0
\end{pmatrix},
\qquad
A(z,w)f_i=ze_i+we_{i+1}.
\tag{6}
$$

Its second compound decomposes on

$$
\Lambda^2V=\Lambda^2E\oplus(E\wedge F)\oplus\Lambda^2F.
$$

The first and third summands pair with each other through

$$
D:\Lambda^2F\longrightarrow\Lambda^2E,
\qquad
D(f_i\wedge f_j)=e_i\wedge e_{j+1}+e_{i+1}\wedge e_j
\quad(i<j).
\tag{7}
$$

This map is injective. In a nonzero linear combination of its columns, take the smallest first index $i$ with a nonzero coefficient. The coordinates $e_i\wedge e_{j+1}$ cannot be canceled by a second term from a column with smaller first index, and they force all coefficients with that first index to vanish, a contradiction. Thus these two summands contribute exactly $m$ radical dimensions.

The middle summand is nondegenerate. Its matrix, with coordinates $x_{r,i}$ for $e_r\wedge f_i$, has kernel equations

$$
\mathbf1_{r<m}\,x_{i+1,r}
+\mathbf1_{r>0}\,x_{i,r-1}=0,
\qquad
0\le r\le m,\quad 0\le i\le m-1.
\tag{8}
$$

At $r=0$ these give $x_{i+1,0}=0$; at $r=m$ they give $x_{i,m-1}=0$. The interior equations propagate an alternating sign along every diagonal:

$$
x_{a,b}=-x_{a-1,b-1}
\qquad(1\le a\le m,\ 1\le b\le m-1).
$$

A diagonal with $a>b$ reaches a zero entry in the first column. A diagonal with $a\le b$ reaches a zero entry in the last column. Hence every $x_{r,i}$ vanishes, proving nondegeneracy.

This proves that (6) has corank exactly $m$. The universal lower bound (5), together with upper semicontinuity of nullity, proves generic equality in Theorem 2. For this explicit pencil the radical is wholly in $\Lambda^2E$; one basis is

$$
\rho_h=
\sum_{\substack{0\le r<s\le m\\r+s=2h+1}}
(-1)^{h-r}e_r\wedge e_s,
\qquad 0\le h\le m-1.
\tag{9}
$$

The recurrence in (7) verifies (9) directly. The calculation applies to every positive integer $m$, rather than to a finite list of pencils.

## Complete singleton component

Let $G=\prod_{l=1}^q\operatorname{Sp}(H_l)$. The matrix (1), the Wick congruence, and every Wick block are $G$-invariant. For $S\subset[q]$ with $|S|=q-2$, the complete corresponding isotypic component of $\Lambda^2A\otimes\Lambda^{q-2}B$ is

$$
V_S\otimes\Lambda^2A,
\qquad V_S=\bigotimes_{l\in S}H_l.
\tag{10}
$$

There are no additional paired factors in this component: its singleton degree already equals the whole body source degree $q-2$. The invariant form on $V_S$ is nondegenerate and alternating, because $q-2$ is odd.

Write $[q]\setminus S=\{r,t\}$. The pairing of two vectors in (10) already supplies the volume forms of all $H_l$ with $l\in S$. Every term of $\beta$ containing any of those $z_l$ therefore vanishes in the remaining coefficient calculation. The multiplicity form is exactly, up to a nonzero fixed scalar and basis signs,

$$
[z_rz_t]\,\Lambda^2(z_rh_r+z_th_t)=Q(h_r,h_t).
\tag{11}
$$

By Theorem 2, the radical in (10) has dimension at least $m\,2^{q-2}$. Distinct subsets $S$ give distinct irreducible $G$-modules, so these are orthogonal complete components and their radicals lie in the full radical of $M_2$. There are $\binom q2$ such subsets, proving (2).

For each pair $\{r,t\}$, the condition that (11) have corank exactly $m$ is a nonempty open in the actual parameter space $(\Lambda^2A^*)^q$: assign that pair the explicit pencil (6) to see nonemptiness. The parameter space is irreducible, so the finitely many opens have nonempty intersection. This proves exact generic attainment simultaneously in every component (10), with the same actual matrices $h_1,\ldots,h_q$ retained. It does not replace the different sectors by independently chosen matrices.

## Full critical consequence

The already established top singleton contribution with $q-1$ occupied body pairs lies in $M_1$, and has dimension at least $q\,2^{q-1}$; see the [paired-body theorem](20261027-critical-paired-body-parity.md#literal-cycle-in-the-top-singleton-sector). It is disjoint from the components (10). For the full critical Wick coefficient $C$, block orthogonality therefore gives the stronger bound

$$
\boxed{\qquad
\operatorname{corank}(C\wedge-)
\ge q\,2^{q-1}+\frac{q-1}{2}\binom q2 2^{q-2}.
\qquad}
\tag{12}
$$

This locates a large part of the paired-family obstruction in an even Wick block. It cannot be removed by varying the scalar entries of the diagonal two-form matrix independently. A construction closing $M_2$ must use two-form entries that couple individual body vectors beyond the fixed pair-volume algebra.

The exact generic calculation concerns the top singleton components of $M_2$, not its entire generic kernel. The unrestricted two-form matrix $\beta$ is not covered by (2), and the earlier nonempty open for $M_{q-1}$ when $q\ge5$ remains valid. The full critical witness, the general even-block rank question outside the paired body family, and the principal-quotient and even-power exceptions remain unresolved.
