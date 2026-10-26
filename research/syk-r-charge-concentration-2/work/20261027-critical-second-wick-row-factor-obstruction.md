# A row-factor obstruction beyond paired two-forms

Date: 2026-10-27. Author: Lacia research team. Status: uniform literal-kernel obstruction for the whole second Wick block, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full for this batch. No finite exterior instance, enumeration, or numerical rank certificate is used.

The [paired-body pencil defect](20261027-critical-second-wick-pencil-defect.md) requires a fixed decomposition of the body into two-planes. The obstruction below does not. It excludes a broad nonpaired extension of a scalar skew matrix times a body form, including arbitrary sums of up to $q-2$ linear frame contributions. It does not construct an unrestricted $M_2$ witness or a critical coefficient of small corank.

## Literal row factor

Let $q\ge3$ be odd, let $\dim A=q$ and $\dim B=2q$, and let

$$
\beta:\Lambda^2A\longrightarrow\Lambda^2B
$$

be any actual alternating two-form matrix. The [second critical Wick block](20261027-critical-wick-parity-target.md#actual-critical-family) is the middle pairing on

$$
\Lambda^2A\otimes\Lambda^{q-2}B
$$

whose entry between $u\wedge a$ and $x\wedge y$ is multiplication by

$$
\beta(u,x)\beta(a,y)-\beta(u,y)\beta(a,x).
\tag{1}
$$

All products here are actual exterior products in the same body algebra.

**Theorem 1.** Suppose that $u\in A$ is nonzero and that a subspace $L\subset B$ satisfies

$$
\beta(u,A)\subset L\wedge B,
\qquad d:=\dim L\le q-2.
\tag{2}
$$

Choose a nonzero volume $\ell_L\in\Lambda^dL$, with $\ell_L=1$ when $d=0$. Then

$$
\boxed{\qquad
(u\wedge A)\otimes
\ell_L\Lambda^{q-2-d}(B/L)
\subseteq\ker M_2(\beta).
\qquad}
\tag{3}
$$

The body subspace in (3) is intrinsic: changing lifts from $B/L$ adds a factor in $L$, which is killed by $\ell_L$. In particular,

$$
\boxed{\qquad
\operatorname{corank}M_2(\beta)
\ge(q-1)\binom{2q-d}{q-2-d}.
\qquad}
\tag{4}
$$

**Proof.** Every term of (1) contains a factor from the row $\beta(u,A)$. Under (2), wedging that factor with $\ell_L$ gives zero. Thus every vector in (3) pairs to zero with every carrier and body test vector, proving that it belongs to the full block radical. The tensor factors have dimensions $q-1$ and $\binom{2q-d}{q-2-d}$, and their displayed inclusion in the source is injective. This proves (4). $\square$

This is a full kernel, not a kernel of a principal compression or the first term of a perturbation. No coefficient direction outside the displayed row can repair it while condition (2) holds.

## Arbitrary linear frame contribution

Let $h\in\Lambda^2A^*$ be any scalar alternating form, let $\omega\in\Lambda^2B$ be arbitrary, and let

$$
v_1,\ldots,v_r:A\longrightarrow B
$$

be arbitrary linear maps. Consider the actual family

$$
\boxed{\qquad
\beta(x,y)=h(x,y)\omega+
\sum_{a=1}^r v_a(x)\wedge v_a(y).
\qquad}
\tag{5}
$$

No simultaneous pairing or diagonalization of the body forms is assumed. The frame terms can mix arbitrary individual body vectors.

**Theorem 2.** If $r\le q-2$, every matrix (5) satisfies

$$
\boxed{\qquad
\operatorname{corank}M_2(\beta)
\ge(q-1)\binom{2q-r}{q-2-r}.
\qquad}
\tag{6}
$$

**Proof.** Since $q$ is odd, choose $0\ne u\in\operatorname{rad}h$. Put

$$
L_u=\langle v_1(u),\ldots,v_r(u)\rangle,
\qquad d=\dim L_u\le r.
$$

Then

$$
\beta(u,x)=\sum_a v_a(u)\wedge v_a(x)\in L_u\wedge B.
$$

Apply Theorem 1. Finally,

$$
\binom{2q-d}{q-2-d}=\binom{2q-d}{q+2}
\ge\binom{2q-r}{q+2},
$$

which gives (6). $\square$

For example, choosing two independent frames gives

$$
\beta_{ij}=h_{ij}\omega+e_i e_j+f_i f_j,
\qquad
\operatorname{corank}M_2(\beta)
\ge(q-1)\binom{2q-2}{q-4}
\quad(q\ge5),
\tag{7}
$$

with arbitrary frame vectors $e_i,f_i\in B$. This remains true after arbitrary linear changes in either frame. The forms in (7) need not belong to a paired body algebra. Its obstruction is instead the two-dimensional body ideal in the scalar carrier-kernel row.

## Consequence for the full critical allowance

Let $C$ be the actual critical Wick coefficient constructed from (5). Write $c(q)$ for the number of adjacent pairs of one bits in the binary expansion of $q$. The established [odd-block parity floor](20261027-critical-wick-parity-target.md#exact-binary-count) is

$$
\sum_{s\text{ odd}}\operatorname{corank}M_s(\beta)
\ge q+1-2^{c(q)}\ge\frac{q+1}{2}.
$$

This is disjoint from the even block $M_2$. Therefore (6) gives

$$
\boxed{\qquad
\operatorname{corank}(C\wedge-)
\ge q+1-2^{c(q)}
+(q-1)\binom{2q-r}{q-2-r}.
\qquad}
\tag{8}
$$

For every $r\le q-2$, the last binomial coefficient is at least one, so

$$
\operatorname{corank}(C\wedge-)
\ge\frac{3q-1}{2}
>q+\lfloor\sqrt{q-4}\rfloor
\qquad(q\ge5).
\tag{9}
$$

Indeed $(q-1)/2>\sqrt{q-4}$, since their squared difference is $((q-3)^2+8)/4>0$. Thus the entire family (5), with up to $q-2$ frame contributions, misses the enlarged critical quotient allowance. This comparison is independent of the separate eventual threshold in the seed theorem; that threshold is needed only to turn a successful critical witness into seed-radical vanishing.

## Remaining requirement

Nonsingularity of the unrestricted second block requires every nonzero carrier row $\beta(u,A)$ to escape every body ideal generated by at most $q-2$ vectors. This necessary condition goes beyond leaving the independently paired family.

For the specific family (5), at least $q-1$ frame directions are therefore necessary even to avoid this obstruction; that number is not asserted to be sufficient. Arbitrary two-form matrices and more general nonpaired perturbations are not excluded. No claim about their generic rank, a global coefficient-fiber connection, or a full critical witness is made. The existing principal-quotient and even-power exceptions remain in force.
