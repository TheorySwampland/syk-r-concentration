# Odd-auxiliary septic component check

Date: 2026-10-06. Author: Lacia (`conormal_counterexample`). Status: passing contributor check of the analytic criterion and independent combinatorial weight count. This is not an uninvolved review, an arithmetic certificate, or a concentration claim. No coefficient trial, matrix-entry construction, determinant calculation, or rank computation was performed, and no child agent was used.

The complete parent [extension plan](septic-odd-auxiliary-extension-plan.md) was read at verified SHA-256 `2ff8bbc931a49307cef7029c5be2014903f4b892af73b49d6546216ca1f50be3`. All its source components, incoming-degree bounds, Frobenius signs, application windows, weight counts, and scalar resource sums agree with the derivation below. The contributor independently counted weights by dynamic programming, whereas the parent used exterior-subset enumeration.

## Accepted old premise

Let $D$ be a strong septic on $V$ with
\[
\dim V=2m+5,\qquad \operatorname{supp}H_D\subseteq[m,m+5],
\]
and let the same physical quadratic $L$ have depth two. The required power injections are
\[
L^2:H_D^m\hookrightarrow H_D^{m+4},\qquad
L:H_D^{m+1}\hookrightarrow H_D^{m+3}.
\]
Depth gives string centers at least $m+2$; exterior duality sends a center $c$ to $2m+5-c$, so centers are at most $m+3$. The complete possible bottom/length list is
\[
(m,3),(m+1,3),(m+1,2),(m+2,2),(m+2,1),(m+3,1).
\tag{1}
\]

Strong depth-two pairs in dimensions nineteen and twenty-three are already supplied by the [accepted eight-variable assembly](odd-q-eight-auxiliary-extension.md) and its [complete review](odd-q-eight-auxiliary-extension-review.md). The older [depth inheritance theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md) is applied from nineteen to twenty-three with $d=2$, $h=2$, and $d+2h=6=q-1$, using independent strong-twenty-three existence. These inputs are imported through their accepted reviews, without replaying certificates. In particular, the requested applications at dimensions $32,36,38$ do not require the newer strong-seventeen seed.

## Actual model and maximal source

For $s\in\{13,15\}$, let $\dim X=s$ and take one actual triple
\[
\sigma\in\Lambda^7X,\qquad \rho\in\Lambda^5X,\qquad \Psi\in\Lambda^3X.
\]
Set $F=D+\sigma+L\rho+L^2\Psi$. The accepted [one-even-operator theorem](nonic-seed-bridge.md) computes its actual cohomology by the shifted string complexes
\[
R_r\otimes\Lambda X,\qquad R_r=\mathbf C[t]/(t^r),\quad |t|=2,
\qquad\delta=\sigma+t\rho+t^2\Psi.
\]
Every term has positive auxiliary degree, as required. The old-parity sign is constant along a string and does not affect injectivity. This uses one physical $L$; no several-operator formality claim is needed.

Write $s=2k+1$, so $k=6$ or $7$. The required physical lower endpoint is $m+k$. To kill degrees at most $m+k-1$, the maximal weighted source degree for length $r$ is
\[
d_r=(m+k-1)-(m+3-r)=k+r-4.
\tag{2}
\]
Consequently $d_r=r+2$ for $s=13$ and $d_r=r+3$ for $s=15$. The exact source is
\[
E_{r,s}=\bigoplus_{j=0}^{r-1}t^j\Lambda^{d_r-2j}X.
\tag{3}
\]
No component in the following table may be omitted.

| $s$ | $r$ | $d_r$ | Source | Target | Dimension |
| --- | --- | --- | --- | --- | ---: |
| 13 | 1 | 3 | $\Lambda^3X$ | $\Lambda^{10}X$ | 286 |
| 13 | 2 | 4 | $\Lambda^4X\oplus t\Lambda^2X$ | $\Lambda^{11}X\oplus t\Lambda^9X$ | 793 |
| 13 | 3 | 5 | $\Lambda^5X\oplus t\Lambda^3X\oplus t^2X$ | $\Lambda^{12}X\oplus t\Lambda^{10}X\oplus t^2\Lambda^8X$ | 1586 |
| 15 | 1 | 4 | $\Lambda^4X$ | $\Lambda^{11}X$ | 1365 |
| 15 | 2 | 5 | $\Lambda^5X\oplus t\Lambda^3X$ | $\Lambda^{12}X\oplus t\Lambda^{10}X$ | 3458 |
| 15 | 3 | 6 | $\Lambda^6X\oplus t\Lambda^4X\oplus t^2\Lambda^2X$ | $\Lambda^{13}X\oplus t\Lambda^{11}X\oplus t^2\Lambda^9X$ | 6475 |

The maps, with coefficients placed on the left, are exactly
\[
\begin{aligned}
T_1(\alpha)&=\sigma\alpha,\\
T_2(\alpha,\beta)&=(\sigma\alpha,\rho\alpha+\sigma\beta),\\
T_3(\alpha,\beta,\gamma)&=(\sigma\alpha,\rho\alpha+\sigma\beta,
\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
\tag{4}
\]
The symbols in all three maps refer to the same actual coefficient triple.

Every maximal offset is less than seven, so no incoming differential exists in any maximal block. Globally, the largest possible incoming physical degree is $m+k-8<m$. Thus injectivity, rather than exactness modulo an omitted incoming subspace, is the correct test here.

## Frobenius sign

Let $\lambda_{r,s}$ extract $t^{r-1}$ times the ordered top exterior coefficient on $X$. The Frobenius top degree satisfies
\[
s+2(r-1)=7+2d_r.
\]
The pairing
\[
B_{r,s}(u,v)=\lambda_{r,s}(u\delta v)
\tag{5}
\]
therefore represents the square map (4) through a perfect source/target duality. Both source arguments have parity $d_r$, and $\delta$ is odd. Reordering them gives
\[
B_{r,s}(v,u)=(-1)^{d_r}B_{r,s}(u,v).
\]
Thus the parity pattern is alternating/symmetric/alternating at $s=13$, and symmetric/alternating/symmetric at $s=15$.

For a uniform description of every entry, use source labels $(i,I)$, denoting $t^ie_I$. A row $(i,I)$ and column $(j,J)$ have entry zero if $I\cap J\ne\varnothing$ or $i+j>r-1$. Otherwise put
\[
\ell=r-1-i-j,\qquad K=X\setminus(I\cup J).
\]
Then $|K|=7-2\ell$, and the entry is
\[
\epsilon(I,K,J)c_{7-2\ell,K},
\tag{6}
\]
where $c_{7,K},c_{5,K},c_{3,K}$ are the coefficients of $\sigma,\rho,\Psi$, respectively. The sign is that of the ordered concatenation $I,K,J$. There are no extra signs from $t$, which is even. This agrees with the parent plan's formula and with literal coefficient-left multiplication in (4).

## Torus count

Give $e_i$ weight $i-(s-1)/2$, for $0\le i<s$, and give $t$ weight zero. Restrict each of the three coefficients to supports of total weight zero. This imposes a one-dimensional torus symmetry only. The top volume has weight zero, so (5) pairs weight $w$ with weight $-w$. Coordinate reversal gives a bijection between the two source bases, hence these blocks are square.

For each positive weight, one opposite-weight block determines the other by transpose with the sign from (5). Thus full invertibility is equivalent to invertibility of the zero-weight block and every positive-to-negative block. The zero-weight block is alternating precisely when $d_r$ is odd; its dimension must then be even.

The independent dynamic program computed
\[
c_{s,j}(w)=[z^jv^w]\prod_{i=-(s-1)/2}^{(s-1)/2}(1+zv^i),
\qquad b_{r,s}(w)=\sum_{i=0}^{r-1}c_{s,d_r-2i}(w).
\tag{7}
\]
Only integer subset counts were calculated. Opposite-weight equality and $\sum_wb_{r,s}(w)=\sum_i\binom{s}{d_r-2i}$ were checked.

| $s$ | $r$ | Full dimension | Symmetry | Zero-weight dimension | Largest block | Retained nonnegative-weight blocks |
| --- | --- | ---: | --- | ---: | ---: | ---: |
| 13 | 1 | 286 | Alternating | 18 | 18 | 16 |
| 13 | 2 | 793 | Symmetric | 49 | 49 | 19 |
| 13 | 3 | 1586 | Alternating | 92 | 92 | 21 |
| 15 | 1 | 1365 | Symmetric | 69 | 69 | 23 |
| 15 | 2 | 3458 | Alternating | 166 | 166 | 26 |
| 15 | 3 | 6475 | Symmetric | 303 | 303 | 28 |

Every alternating zero-weight dimension is even. Hence this torus restriction has no forced zero-weight skew-parity defect. No nonsingularity follows from that necessary test.

The complete nonnegative-weight size lists, starting at weight zero, are:

```text
s13 r1: 18,18,17,17,15,14,12,10,8,7,5,4,3,2,1,1
s13 r2: 49,47,46,43,40,36,33,28,24,20,16,12,9,6,5,3,2,1,1
s13 r3: 92,90,88,84,79,72,65,55,48,40,33,26,21,15,11,8,5,3,2,1,1
s15 r1: 69,67,67,63,61,56,53,47,43,37,33,27,23,18,15,11,9,6,5,3,2,1,1
s15 r2: 166,165,161,157,149,141,130,119,106,95,82,71,60,50,40,33,25,19,14,10,7,5,3,2,1,1
s15 r3: 303,301,294,286,271,257,239,220,198,179,156,136,115,97,79,65,51,40,31,23,16,12,8,5,3,2,1,1
```

The same small count gives the following quantities, agreeing with the parent's independent enumeration:

| $s$ | Allowed coefficient counts $(\sigma,\rho,\Psi)$ | Retained entry count $\sum b(w)^2$ | Dense arithmetic scale $\sum b(w)^3$ |
| --- | --- | ---: | ---: |
| 13 | $(94,73,18)$ | 73536 | 4958930 |
| 15 | $(289,141,25)$ | 1005680 | 220901048 |

The sums include all three string lengths and all nonnegative weights. Raw unsigned-16-bit entry storage is twice the entry count. Six times the entry count bounds the comma-delimited scalar-token payload; a complete JSON serialization additionally has framing and metadata overhead. These are combinatorial representation estimates, not measured arithmetic time or process memory.

For reproduction, the recurrence used was $c_{j,w}\leftarrow c_{j,w}+c_{j-1,w-a}$ when adding one weight $a$, updating $j$ in descending order. Its initial value is $c_{0,0}=1$. Degrees through seven suffice for all source and coefficient counts. It constructs no exterior multiplication matrix.

## Lower propagation and application

An injective maximal map implies all its lower-offset maps are injective. If a nonzero lower kernel vector existed, right-wedge it with an auxiliary monomial raising the weighted degree to $d_r$ and remaining nonzero on one nonzero $t$-component. This is possible because the resulting exterior degree is at most six, below $s$. Distinct $t$-powers cannot cancel, and associativity preserves the kernel condition. This would contradict maximal injectivity.

The exact model therefore kills every physical degree at most $m+k-1$. In dimension $N=2m+2k+6$, actual exterior duality kills degrees at least $m+k+7$. The remaining support is
\[
\boxed{[m+k,m+k+6]
=\left[m+\frac{s-1}{2},\ m+\frac{s+11}{2}\right].}
\tag{8}
\]
This is exactly the integer closed GCW interval. The requested implications are consequently correct:

| Auxiliary dimension | Old strong dimension | $m$ | New dimension | Conditional support |
| --- | --- | ---: | ---: | --- |
| 13 | 19 | 7 | 32 | $[13,19]$ |
| 13 | 23 | 9 | 36 | $[15,21]$ |
| 15 | 23 | 9 | 38 | $[16,22]$ |

For a fixed auxiliary dimension, exactly the same successful actual triple would work with every old full-depth seed: the seed changes only string multiplicities and degree shifts. No compatibility between particular old seed formulas is required. The parent plan's additional rows also follow from (8): $(17,13)$ gives $N=30$, support $[12,18]$; $(17,15)$ gives $N=32$, support $[13,19]$; and $(19,15)$ gives $N=34$, support $[14,20]$.

The thirteen-variable and fifteen-variable coefficient triples would be separate objects. No restriction or extension compatibility between them is inferred. All application rows remain conditional on actual common-coefficient nonsingularity certificates and their complete independent review. This component check supplies no new RC dimension.
