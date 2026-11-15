# Low cohomology forced by a sum of odd factors

Date: 2026-11-15. Status: the moving-cycle estimate and uniform factor-sum obstruction below have complete derivations, pending independent review. They extend the [common odd-factor obstruction](odd-factor-cohomology.md) to several odd factors with arbitrary overlapping support. They exclude structured coefficient families and do not give a generic RC counterexample.

The [entry](../ENTRY.md) was read in full. The proof uses symbolic seeds and actual polynomial deformations, without finite parameter enumeration or numerical ranks. The [linear-cover theorem](linear-cover-obstruction.md) is recovered when all odd factors have degree one.

## The coefficient family

Fix odd $q\ge3$, an integer $r\ge1$, and odd degrees $1\le d_i<q$. Put $d=\sum_{i=1}^r d_i$, and suppose $N\ge rq$. Allow arbitrary forms on the same $N$-dimensional space $V$:

$$
D_i\in\Lambda^{d_i}V,\qquad
B_i\in\Lambda^{q-d_i}V,\qquad
C=\sum_{i=1}^rB_iD_i.
\tag{1}
$$

The supports need not be disjoint, fixed, or small, and zero factors are allowed. Define

$$
\begin{aligned}
a_k&=[t^k]\left\{
\prod_{i=1}^r\left[(1+t)^{q-d_i}-t^{q-d_i}\right]
\cdot(1+t)^{N-rq}\right\},\\
m_k&=[t^{d+k-q}]
\left[(1+t)^q-1-t^q\right]^r(1+t)^{N-rq}.
\end{aligned}
\tag{2}
$$

Coefficients with negative exponent are zero. The theorem is

$$
\boxed{h_C^{d+k}\ge\max\{a_k-m_k,0\}\qquad(k\ge0).}
\tag{3}
$$

The same bound holds on the Zariski closure of the parameterized family (1). The bound concerns cohomology dimensions; it does not assert that the named product $D_1\cdots D_r$ remains nonzero or nonboundary at every specialization.

## A moving-cycle estimate

Let $d_t$ be a polynomial family of square-zero degree-$q$ differentials on a finite graded space. Suppose polynomial cycles $a_1(t),\ldots,a_b(t)$ in degree $p$ have linearly independent classes in $H_{d_0}^p$. Then

$$
\boxed{\dim H_{d_t}^p\ge b-\dim H_{d_0}^{p-q}}
\tag{4}
$$

at generic $t$ and hence at every complex $t$.

To prove this, choose a vector-space contraction of $d_0$ onto $H_{d_0}$. Formal perturbation by $d_t-d_0\in t\operatorname{End}(E)[[t]]$ gives a homotopy-equivalent differential on $H_{d_0}[[t]]$, with every coefficient of physical degree $q$. The transferred cycles have constant terms $[a_i(0)]$, so they are linearly independent over $\mathbb C((t))$. The entire incoming boundary space there has dimension at most $\dim H_{d_0}^{p-q}$. Their classes therefore span at least the right side of (4). Formal ranks equal generic ranks of the original polynomial matrices; upper semicontinuity gives (4) at every specialization. If the right side is negative, only the trivial lower bound is retained.

This also proves the zero-loss assertion without assuming that the cycle representatives are constant in $t$. It is the extra flexibility needed when the odd factors themselves vary. Incoming boundaries are the source of the explicit loss term, rather than being silently discarded.

## A uniform seed and its actual cycle space

Choose a decomposition

$$
V=T_1\oplus\cdots\oplus T_r\oplus S,
\qquad\dim T_i=q,\qquad\dim S=N-rq.
$$

Inside each $T_i$, choose a $d_i$-plane $L_i$ and a complement $W_i$. Let $D_i^0$ and $B_i^0$ be their respective volumes, so $C_0=\sum_iB_i^0D_i^0$ is a sum of disjoint $q$-volumes, up to fixed nonzero signs. Its exact cohomology is

$$
H_{C_0}\cong
\bigotimes_{i=1}^r\left(\Lambda^{>0}T_i/\Lambda^qT_i\right)
\otimes\Lambda S,
\tag{5}
$$

with Hilbert series equal to the polynomial used for $m_k$ in (2). Its bottom degree is $r$.

Write $D^0=D_1^0\cdots D_r^0$. The classes represented by

$$
D^0\wedge\Lambda^k(W_1\oplus\cdots\oplus W_r\oplus S)
\tag{6}
$$

are obtained by discarding exactly the monomials that contain the full volume of one $W_i$. On each block, a complete $W_i$ would complete $D_i^0$ to the contractible top volume; every proper $W_i$ subset gives a nonzero internal cohomology monomial. Hence the dimension of the image of (6) is precisely $a_k$. Choose monomials $u_1,\ldots,u_{a_k}$ giving a basis of those classes.

For arbitrary target factors in (1), interpolate each factor separately:

$$
D_i(t)=D_i^0+t(D_i-D_i^0),\qquad
B_i(t)=B_i^0+t(B_i-B_i^0),
$$

$$
C(t)=\sum_iB_i(t)D_i(t),\qquad
a_j(t)=D_1(t)\cdots D_r(t)u_j.
\tag{7}
$$

Every $a_j(t)$ is a literal cycle. Indeed each summand of $C(t)a_j(t)$ contains $D_i(t)^2=0$, because $d_i$ is odd and $B_i$ is even. The $C(t)$ differential squares to zero because its degree $q$ is odd. At $t=0$, the chosen classes are independent. Applying (4) in degree $p=d+k$ gives (3) at $t=1$. This works separately for every target tuple, so all coefficients in the image of (1) satisfy the same lower bound. Its persistence on the image closure follows because $h_C^{d+k}\ge b$ is a closed rank-sum condition for each integer $b$.

## Explicit low band and boundary loss

For $0\le k<\min_i(q-d_i)$, no $W_i$ top monomial is yet discarded, and

$$
a_k=\binom{N-d}{k}.
$$

If in addition $d-r+k<q$, the incoming seed degree $d+k-q$ is below $r$, so $m_k=0$. Thus

$$
\boxed{h_C^{d+k}\ge\binom{N-d}{k}
\quad\text{if }k<\min_i(q-d_i),\ d-r+k<q.}
\tag{8}
$$

In particular $d-r\le q-1$ gives $h_C^d\ge1$. Since all $q-d_i$ are positive even integers, their minimum is at least two. If $d-r\le q-3$, both $k=0,1$ have zero loss, and

$$
h_C^d\ge1,\qquad h_C^{d+1}\ge N-d.
\tag{9}
$$

The remaining limiting case is $d-r=q-1$. At $k=1$, the incoming seed group is precisely its bottom $H_{C_0}^r$, of dimension $q^r$. Therefore (3) gives the retained bound

$$
\boxed{h_C^{d+1}\ge\max\{N-d-q^r,0\}.}
\tag{10}
$$

No zero-loss claim is made at this boundary. Formula (10) retains the complete possible incoming source, even though it can overestimate the actual loss.

## Consequence for displayed RC

If $N>q+2d$, degree $d$ lies below the lower closed-window endpoint. For even $N$, (8) with $k=0$ disproves displayed RC throughout family (1) whenever $d-r\le q-1$. The same is true for odd $N$ unless degree $d$ lies in its unique zero-index residue.

If $d-r\le q-3$, (9) handles that last exception as well. In the tied case, the lower endpoint minus $d$ is a positive multiple of $q$, so $d+1$ is still below the window and belongs to a nonzero-index residue. Thus every coefficient in (1) fails displayed RC whenever

$$
\boxed{N\ge rq,\qquad d-r\le q-3,\qquad N>q+2d.}
\tag{11}
$$

At the boundary $d-r=q-1$, the same all-parity exclusion holds under the additional condition $N>d+q^r$, by (10). Consequently a bounded number of full-support odd factors cannot supply an all-dimensional witness in either stated range. This includes the Zariski closure of the corresponding factor-sum family.

For equal cubic factors and odd $q\ge5$, one has $d=3r$. Formula (11) excludes every sum of $r\le(q-3)/2$ arbitrary cubic factors times even $(q-3)$-forms for all $N\ge rq$ with $N>q+6r$. The limiting value $r=(q-1)/2$ is also excluded for all sufficiently large $N$, with the explicit additional threshold $N>3r+q^r$. No restriction to a fixed cubic support or a fixed even multiplier is imposed.

The factor number needed to represent a full generic $q$-form can grow with $N$. These structured-family exclusions therefore do not contradict the generic RC proposition and do not eliminate constructions with sufficiently many independent factors.
