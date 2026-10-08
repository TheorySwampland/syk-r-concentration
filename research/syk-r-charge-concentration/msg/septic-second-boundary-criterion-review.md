# Septic second-boundary criterion review

Date: 2026-10-06. Reviewer: Lacia (`upstream_map/septic_second_review`).

## Verdict

**PASS for the complete conditional criterion, including the nonic row. No source correction is required.** With the preceding GCW inputs stated in the source, a nonzero actual middle minor with omission at most $307$ at $(n,q,p)=(25,7,9)$ proves generic GCW and the fixed RC statement in dimensions $26$ and $27$. The corresponding nonic threshold is omission at most $38$ at $(29,9,10)$, proving those statements in dimensions $30$ and $31$.

This review verifies the reduction and its quantifiers. It certifies no new middle minor and makes no unconditional claim at those new dimensions. A separate certificate establishing such a minor can be combined with this criterion after its own review.

## Binding

The reviewed [criterion](septic-second-boundary-criterion.md) has SHA-256 `9ad8d28088318610dde4d3c68e65ffe84f21cde766808f26ba08fce34d4a478b`. The verdict applies to those exact bytes.

The following supporting files were read and their digests checked. All values are SHA-256.

| Source | Digest |
| --- | --- |
| [Accepted top-domain rank-$q$ theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md) | `3a19f79c34c02aa4d83f07d1a4d9872afb974917eb64e2d3c9adcbdd68ce07e5` |
| [Source-bound top-domain review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md) | `a0b7cf2edcd315d43c6cb99b60080f4ac66529af5e14316e5d4d04162de7656e` |
| [Uniform lower-degree injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) | `69daf43fd15a18a1dce931e3f44ec6dc539b24d35b70f3a73223d0b674f25079` |
| [Strong septic assembly](septic-strong23-concentration.md) | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| [Completed septic review](septic-symmetric-review.md) | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` |
| [Nonic first-boundary theorem](q9-first-boundary.md) | `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` |
| [Completed nonic review](q9-first-boundary-review.md) | `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4` |
| [Fixed conjecture](../input/conjectures.baseline.tex) | `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365` |

The complete top-domain theorem and its review, the complete lower-injection source, both preceding concentration assemblies and completed reviews, and the fixed baseline were read. The [weakened quotient hypothesis](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-partial-factor-weakened-quotient-hypotheses.md), [higher-degree cone source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-partial-factor-rank-and-cone-drop.md), [rank-$q$ domain refinement](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-rank-q-refinement.md), and [literal cone source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-cone-product-criterion.md) were also read in full. The accepted top-domain and injection conclusions are recorded in upstream `RESULTS.md`, items 71 and 46 respectively.

The preceding septic and nonic certificates are accepted inputs with completed independent reviews. Their exhaustive replays were not repeated. Exact binomial arithmetic and source hashes were checked locally. A separate scoped check by `incidence_parity_check` independently passed the quotient incidence, incoming-rank application, minor thresholds, parity, and baseline interpretation. The `style-markdown` skill was used for this review. No frozen source or input was edited.

## Hypothesis audit

The accepted theorem requires $q$ odd, $p\ge q$, $n\ge p+q+1$, and, with $r=p-1$, $t=q-1$, $m=\lfloor r/q\rfloor$, four conditions: $H_B^r=0$; degree-$r$ quotient exactness on a nonempty open of lines; exactness in each preceding boundary degree $r-aq$ on an open whose complement has codimension at least $m+3$; and $q\ge m+3$.

| Parameter | Septic case | Nonic case |
| --- | --- | --- |
| $(n,q,p)$ | $(25,7,9)$ | $(29,9,10)$ |
| $(t,r,m)$ | $(6,8,1)$ | $(8,9,1)$ |
| Strict dimension condition | $25\ge17$ | $29\ge20$ |
| Required codimension | $m+3=4$ | $m+3=4$ |
| Preceding boundary degree $r-q$ | $1$ | $0$ |
| Current GCW support | $[9,16]$ | $[10,19]$ |
| Quotient GCW support at $n-1$ | $[9,15]$ | $[10,18]$ |

Thus the current GCW input gives $H_B^8=0$ in the septic case and $H_B^9=0$ in the nonic case, together with the entire lower gap needed later. The preceding even-dimensional input gives the same vanishing on a generic quotient. Both inequalities $q\ge4$ hold. The boundary resolution has length one in both cases, so no other lower quotient degree is required.

For the generic-line hypothesis, fix one line $v_0$. The linear map $\Lambda^qV\to\Lambda^q(V/v_0)$ is surjective. Pulling back the nonempty quotient GCW open therefore gives a nonempty open in the full coefficient space. For every $B$ there, the degree-$r$ quotient-exactness locus in $\mathbb P(V)$ is open and contains $[v_0]$. This is the theorem's required nonempty open $W$. No assertion of degree-eight septic quotient exactness on every line is used.

The stronger uniform boundary condition is supplied by the separate argument below. Intersect its coefficient open with the current GCW open, the fixed-line pullback open, and the open where $h_B^p$ attains its generic minimum. Every set is nonempty and open in the same irreducible affine space $\Lambda^qV$, so their finite intersection is nonempty. The incoming-rank and any certified-minor opens may also be included. These observations justify the generic recurrence, rather than only a statement about an unspecified exceptional $B$.

The theorem's quotient target is the actual boundary quotient $\Lambda^{p+q-1}V/(B\Lambda^{p-1}V)$. For a cycle $\alpha$, its coefficient products are cycles, and this ambient quotient restricts to actual $H_B^{p+q-1}$. Hence the accepted rank bound is exactly the rank of the cohomological coefficient action used in the incidence argument.

## Uniform quotient boundary gap

For a fixed two-plane $L$, the degree-$q$ part of $(L)$ is the kernel of the surjection $\Lambda^qV\to\Lambda^q(V/L)$, so its codimension is $\binom{n-2}{q}$. As $L$ varies, these kernels form a vector bundle over $\operatorname{Gr}(2,V)$ of dimension $2(n-2)$. The incidence is closed in $\operatorname{Gr}(2,V)\times\Lambda^qV$, and its projection is closed because the Grassmannian is projective. Therefore its image has codimension at least

$$
\binom{n-2}{q}-2(n-2).
$$

The stated values are correct:

$$
\binom{23}{7}-46=245111>0,
\qquad
\binom{27}{9}-54=4686771>0.
$$

Choose $B$ outside that closed image. For every line $v$, its quotient $\bar B$ is nonzero: otherwise $B\in(v)\subset(L)$ for any two-plane containing $v$. If a nonzero $\bar w$ annihilates $\bar B$, split $V/v=\mathbb C\bar w\oplus W$. The decomposition of an exterior form into terms containing and not containing $\bar w$ shows

$$
\ker(\bar w\wedge-)=\bar w\wedge\Lambda^{q-1}(V/v).
$$

Thus $\bar B=\bar w\wedge\gamma$, and lifting puts $B$ in $(v,w)$, a contradiction. This establishes degree-one injection on **every line quotient of each $B$ in this nonempty full-space open**, and also degree-zero injection. Since both degrees lie below $q$, neither has an incoming differential. They therefore give the exact quotient-cohomology vanishings required by the theorem.

Taking $U=\mathbb P(V)$ makes its complement empty, satisfying the codimension-four requirement. This proof supplies only the boundary degrees zero and one and does not imply arbitrary lower-degree quotient exactness.

## Actual cone and incidence decrease

For a fixed admissible $B$, put $H=H_B^p$, $h=\dim H$, and $Q=\Lambda^{q-1}V$. The accepted theorem gives, uniformly for every nonzero $[\alpha]\in H$,

$$
\operatorname{rank}\bigl(Q\longrightarrow H_B^{p+q-1},\ a\longmapsto[a\alpha]\bigr)\ge q.
$$

If $h>0$, the incidence of $([\alpha],a)\in\mathbb P(H)\times Q$ with $[a\alpha]=0$ consequently has dimension at most $h-1+\dim Q-q$. Its projection to $Q$ is closed. If that projection is proper, generic $a$ has zero action kernel. If it dominates $Q$, the generic projective kernel has dimension at most $h-q-1$, so the vector-space kernel has dimension at most $h-q$. The case $h=0$ is immediate. In all cases,

$$
\dim\ker\bigl(a:H_B^p\to H_B^{p+q-1}\bigr)
\le\max(0,h-q)
$$

for generic $a$. This is a rank-seven decrease in the septic case and a rank-nine decrease in the nonic case. It chooses one coefficient acting on the whole cohomology space; it does not interchange the quantifiers over $a$ and $[\alpha]$.

For $F=B+z\wedge a$, the literal differential is

$$
F\wedge(x+z\wedge y)=B\wedge x+z\wedge(a\wedge x-B\wedge y).
$$

Its exact sequence in degree $j$ is

$$
H_B^{j-q}\xrightarrow{a}H_B^{j-1}\longrightarrow H_F^j
\longrightarrow H_B^j\xrightarrow{a}H_B^{j+q-1}.
$$

For every $j<p$, the adjacent terms $H_B^{j-1}$ and $H_B^j$ vanish by the current GCW input, so $H_F^j=0$ for every $a$. In particular, septic $H_F^8=0$ follows from $H_B^7=H_B^8=0$, with their incoming boundaries retained. Nonic $H_F^9=0$ follows from $H_B^8=H_B^9=0$. At $j=p$, $H_B^{p-1}=0$ identifies $H_F^p$ with the action kernel above.

Choosing $B$ in the minimal-cohomology open and then such an $a$ gives an actual witness. The generic minimum at dimension $n+1$ cannot exceed its cohomology dimension, proving precisely

$$
h_p(n+1,q)\le\max(0,h_p(n,q)-q).
$$

## Incoming rank and minor threshold

The accepted lower-degree theorem proves injection of $B$ on degree $d<q$ whenever $n\ge q+2d+1$. This injection statement has no upper restriction $n\le3q$; that restriction applies only to the concentration range deduced in the same source. Here $d=p-q$ is $2$ or $1$, and both numerical lower bounds on $n$ are $12$. Thus the incoming ranks on nonempty opens are

$$
r_2(25,7)=\binom{25}{2}=300,
\qquad
r_1(29,9)=\binom{29}{1}=29.
$$

At $n=q+2p$, top pairing identifies the actual outgoing degree-$p$ map with a square matrix of size $M=\binom np$. A nonzero $(M-s)$ minor of that shared-coefficient matrix gives a nonempty open on which $r_p\ge M-s$. Intersecting it with the incoming-rank open and using $B^2=0$ yields

$$
h_B^p=M-r_{p-q}-r_p\le s-b,
\qquad b=\binom n{p-q}.
$$

| Case | $M$ | $b$ | Sufficient omission | Sufficient minor size | Resulting endpoint bound |
| --- | ---: | ---: | ---: | ---: | --- |
| Septic | $2042975$ | $300$ | $s\le307$ | $M-s\ge2042668$ | $h_9(25,7)\le7$ |
| Nonic | $20030010$ | $29$ | $s\le38$ | $M-s\ge20029972$ | $h_{10}(29,9)\le9$ |

These are exactly the bounds needed to remove the endpoint in the cone. The minor can be nonprincipal. The specialization used to prove its polynomial nonvanishing need not also realize maximal incoming rank, because the two nonempty opens intersect. A structural matching without noncancellation in the actual repeated exterior coefficients proves no such minor.

## Parity

Swapping degree-$p$ arguments in the middle pairing multiplies it by $(-1)^{p^2}$. For the septic case $p=9$, the matrix is alternating and has even rank. On the incoming-rank open,

$$
h_9(25,7)=2042975-300-r_9
$$

is odd, hence positive. Consequently $r_9\le2042674=M-301$. This also bounds the rank at every specialization: a larger rank at one form would define a nonempty larger-rank open intersecting the incoming-rank open and contradicting the bound. A nonzero principal minor of an alternating matrix has even size, so its omission from odd $M$ is odd. The possible principal omissions within the sufficient interval are exactly $301,303,305,307$. The source does not assert existence of any of them.

The septic endpoint degrees $9$ and $16$ are the tied central degrees of residue $2\bmod7$ at $N=25$, whose Euler index is zero. Thus the unavoidable odd endpoint multiplicity is compatible with the preceding closed GCW statement and with fixed RC.

For the nonic case $p=10$, the pairing is symmetric. An odd rank $M-29=20029981$ is allowed; no alternating parity excludes endpoint vanishing. The source correctly makes no assertion that this rank is attained or that a positive endpoint lower bound follows.

## Window, spectator, and fixed RC

Once $h_p(n,q)\le q$, the cone has no cohomology in any degree $j\le p$. Top-wedge duality in dimension $n+1=q+2p+1$ then kills every degree $j\ge p+q+1$. Its support is therefore contained in $[p+1,p+q]$, exactly the integer points of its closed GCW window.

Adding one unused coordinate $e$ gives the literal direct-sum identity

$$
H_{F,n+2}^j\cong H_{F,n+1}^j\oplus e\wedge H_{F,n+1}^{j-1}.
$$

The support is contained in $[p+1,p+q+1]$, exactly the closed GCW window in dimension $n+2$. The four claimed windows are consequently correct:

| $(N,q)$ | Support window |
| --- | --- |
| $(26,7)$ | $[10,16]$ |
| $(27,7)$ | $[10,17]$ |
| $(30,9)$ | $[11,19]$ |
| $(31,9)$ | $[11,20]$ |

At each fixed dimension and each forbidden degree, cohomology vanishing is a Zariski-open condition in the full coefficient space, since $h_F^j=\binom Nj-r_{j-q}(F)-r_j(F)$ is upper semicontinuous. The constructed actual form belongs to all finitely many required opens. Their intersection is therefore nonempty and dense in the full affine space, even though the spectator witness belongs to a proper linear subspace.

In every nonzero-index residue, the baseline's closed window contains its unique nearest-to-middle degree. Euler–Poincare and the exact index sign put cohomology of dimension $|\chi_a(N,q)|$ there and zero in every other degree of that residue. This proves exactly the baseline `conj:RC`, with its full coefficient-space generic quantifier, at the four dimensions conditional on the stated minor. At odd dimension the zero-index residue imposes no extra endpoint requirement. Neither the cone criterion nor this review settles all dimensions.
