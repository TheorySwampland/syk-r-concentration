# Septic second-boundary certificate criterion

Date: 2026-10-06. This note specializes the accepted rank-$q$ cone theorem to the next septic and nonic gaps. Its hypotheses explicitly include the preceding even-dimensional concentration theorem. It supplies no new middle minor or unconditional concentration range.

## Target

Let $h_p(n,q)$ denote generic degree-$p$ cohomology of an odd $q$-form on $n$ variables. Conditional on the preceding GCW input specified in the table, a genuine minor in the actual middle matrix at odd dimension $n=q+2p$ suffices as follows.

| $q$ | $p$ | $n$ | Preceding input | Matrix size $M=\binom np$ | Incoming rank $b=\binom n{p-q}$ | Sufficient omission $s$ | Consequence |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $7$ | $9$ | $25$ | GCW24 and GCW25 | $2042975$ | $300$ | $s\le307$ | GCW26/27 |
| $9$ | $10$ | $29$ | GCW28 and GCW29 | $20030010$ | $29$ | $s\le38$ | GCW30/31 |

Here a minor with omission $s$ means any nonzero minor of size $M-s$, not necessarily a principal minor. The middle matrix uses the single shared exterior coefficient for each complement set. A matching in the structural graph by itself does not certify this nonvanishing.

The septic GCW25 input is imported and accepted, while GCW24 is the new [symmetric-certificate result](septic-strong23-concentration.md), whose independent certificate and full assembly reviews pass in [the final review](septic-symmetric-review.md). The nonic GCW28/29 input is the new [reviewed theorem](q9-first-boundary-review.md) in this unit. These preceding inputs do not supply the middle minor sought here.

## Cone theorem

The accepted [top-domain rank-$q$ source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-candidate.md), with its [source-bound review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-top-domain-rank-q-compressed-review.md), uses

$$
t=q-1,\qquad r=p-1,\qquad m=\lfloor r/q\rfloor.
$$

Both rows have $m=1$. The hypotheses $n\ge p+q+1$ and $q\ge m+3=4$ hold. Generic GCW at dimension $n$ gives $H_B^{p-1}=0$: its window starts at $p$. Generic GCW at dimension $n-1$ gives the same vanishing on a nonempty open of line quotients of a generic $B$.

For completeness, fix a line $v_0$. The quotient map on the full form coefficient spaces is surjective, so the inverse image of the GCW$(n-1)$ open is nonempty and open. On this inverse image, the quotient exactness locus in $\mathbb P(V)$ contains $[v_0]$ and is open. Thus the required quotient-line hypothesis is generic, and does not presume the theorem on every line.

The remaining boundary-resolution hypothesis involves only degree $r-q=p-q-1$. It is degree one for the septic row, and degree zero for the nonic row. In each case the required open of lines may be the entire $\mathbb P(V)$ for generic $B$, as proved below. Hence its complement satisfies the required codimension cutoff $m+3=4$.

Intersect these full coefficient opens with the open of minimal $h_p(n,q)$. Irreducibility gives a nonempty common open. On it, every nonzero class of $H_B^p$ has actual degree-$(q-1)$ coefficient evaluation rank at least $q$. The theorem and its literal cone give

$$
h_p(n+1,q)\le\max\bigl(0,h_p(n,q)-q\bigr).
$$

The old lower gap survives the cone: the actual long exact cone sequence in degree $j$ has outer terms $H_B^{j-1}$ and $H_B^j$, both zero for $j<p$. In particular the septic $H^8$ stays zero and the nonic $H^9$ stays zero. If $h_p(n,q)\le q$, the new degree-$p$ endpoint is removed too. Top-wedge duality removes the corresponding high degrees, leaving support in $[p+1,p+q]$, precisely the integer GCW window at $n+1=q+2p+1$.

To make the descent inequality explicit, put $h=\dim H_B^p$. The incidence of a nonzero class $[\alpha]$ killed by an actual coefficient $a\in\Lambda^{q-1}V$ has dimension at most

$$
(h-1)+\dim\Lambda^{q-1}V-q.
$$

Generic fibers therefore have projective dimension at most $h-q-1$, so the generic coefficient kernel has dimension at most $\max(0,h-q)$. Since $H_B^{p-1}=0$, the cone sequence identifies $H_{B+za}^p$ with this kernel. This proves the stated drop without assuming that the coefficient used in the rank estimate acts injectively on every class simultaneously.

Adding one spectator to this actual even-dimensional witness gives

$$
H_{F,n+2}^j\simeq H_{F,n+1}^j\oplus e\wedge H_{F,n+1}^{j-1}.
$$

Its support lies in $[p+1,p+q+1]$, exactly the closed GCW window at $n+2=q+2p+2$. Thus the septic support is $[10,16]$ in dimension 26 and $[10,17]$ in dimension 27; the nonic support is $[11,19]$ in dimension 30 and $[11,20]$ in dimension 31.

At each new dimension, cohomology vanishing outside the given window is an open condition in the full irreducible form coefficient space. The constructed witness makes the finite intersection of these opens nonempty, so GCW holds generically in the full coefficient space. In every nonzero-index residue the window has its unique nearest-to-middle degree; Euler–Poincare gives the absolute index there. This is the fixed RC conclusion. The odd-dimensional zero-index residue imposes no extra endpoint-vanishing requirement.

## Uniform quotient boundary gap

For a vector space $V$ of dimension $n$, let $L\subset V$ be a two-plane. The degree-$q$ part of the exterior ideal $(L)$ is the kernel of

$$
\Lambda^qV\longrightarrow\Lambda^q(V/L),
$$

and therefore has codimension $\binom{n-2}q$. Allowing all $L\in\operatorname{Gr}(2,V)$ reduces this codimension by at most $2(n-2)$. The Grassmannian is projective, so the union of these coefficient subspaces is closed. Whenever

$$
\binom{n-2}q>2(n-2),
$$

its complement is a nonempty open in the full form coefficient space.

Suppose $B$ belongs to this complement. For every line $v\subset V$, the quotient form $\overline B\in\Lambda^q(V/v)$ is nonzero and has no degree-one annihilator. Indeed, if a nonzero $\overline w$ satisfies $\overline w\wedge\overline B=0$, the elementary exactness of wedge multiplication by $\overline w$ gives $\overline B=\overline w\wedge\gamma$. Lifting to $V$ puts $B$ in the ideal of $L=\langle v,w\rangle$, a contradiction. If $\overline B=0$, then $B\in(v)\subset(L)$ for any two-plane containing $v$, also a contradiction.

At $(n,q)=(25,7)$ the codimension of the excluded union is at least

$$
\binom{23}7-46=245111>0.
$$

This proves degree-one quotient exactness at every line, because there is no incoming differential in degree one. It also gives degree-zero exactness. At $(n,q)=(29,9)$ the same bound is $\binom{27}9-54=4686771>0$, although the simpler one-line-factor avoidance already suffices there.

This argument uses only the boundary degrees zero and one required here. It does not establish arbitrary lower-degree quotient exactness.

## Rank translation and parity

On a generic full coefficient open, the incoming degree-$(p-q)$ multiplication map is injective by the accepted uniform lower-degree theorem: $p-q=2$ in the septic row and $p-q=1$ in the nonic row, both less than $q$, with $n\ge q+2(p-q)+1$. Its rank is consequently $b=\binom n{p-q}$.

A nonzero $(M-s)$ minor gives a nonempty full coefficient open with outgoing middle rank at least $M-s$. Intersecting it with the incoming-rank open gives

$$
h_p(n,q)=M-r_{p-q}-r_p\le s-b.
$$

Thus $s\le b+q$ is sufficient for the cone consequence. The form used to certify the minor need not itself satisfy the incoming-rank condition.

There is an additional exact parity constraint in the septic row. The middle pairing

$$
(x,y)\longmapsto[B\wedge x\wedge y]_{\mathrm{top}}
$$

is alternating because $p=9$ is odd. Its rank is even, whereas $M=2042975$ is odd and $b=300$ is even. Therefore generic $h_9(25,7)$ is odd and cannot vanish. The best possible principal minor omits at least $301$ vertices; any certified principal omission among $301,303,305,307$ suffices for GCW26. The unavoidable odd endpoint at dimension 25 is allowed by its zero-index residue and does not contradict concentration there.

The nonic middle pairing has $p=10$ even and is symmetric. Its matrix size is even and incoming rank is odd, so a rank-$M-29$ middle matrix is not excluded by alternating parity. No additional endpoint lower bound is asserted in that row.
