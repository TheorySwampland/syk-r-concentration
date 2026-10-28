# Coefficient boundary descent for every rectangle width

Date: 2026-10-28. Status: complete general derivation; independent review pending. This note gives a new fixed-map highest-space injection range for arbitrary source width, and an exact finite system for its successive coefficient boundary layers. Full rectangle injectivity and RC remain unresolved.

For even width $d=2k$, every kernel polynomial must belong to the coefficient ideal $(g_0,\ldots,g_k)$. For odd width $d=2k+1$, its restriction to $g_0=\cdots=g_k=0$ must be divisible by $g_{k+1}^2$. On a highest vector these conditions force explicit lower bounds on its highest weight. Their contrapositive gives injection through a range asymptotic to $\ell<p-O(d^2)$ at fixed width. This retains symmetric descent and the boundary coefficient $e_p=0$.

## Homogeneous coefficient model

Put $p=n+1\ge3$ and $0\le d\le n$. A symmetric polynomial in $p$ roots with separate degree at most $d$ is represented uniquely by a homogeneous polynomial

$$
Q(g_0,g_1,\ldots,g_p),\qquad \deg_g Q=d,
$$

after putting $g_0=1$ and taking $g_j$ to be the elementary functions of the roots. This is the elementary-coefficient form of the [symmetric descent model](cartan-divisor.md#exact-symmetric-descent).

Introduce homogeneous elementary coordinates $e_0,\ldots,e_n$ for the $n$ retained roots and put $e_{-1}=e_p=0$. Appending the root $x$ gives

$$
g_j=e_j+x e_{j-1}\qquad(0\le j\le p).
\tag{1}
$$

The actual operator is the homogeneous coefficient map

$$
\boxed{
\mathcal T_{n,d}Q
=\sum_{r=0}^{d}\frac{E_r(e)}{\binom{2n}{r}}
[x^r]Q(e_j+x e_{j-1}),
\qquad E_r(e)=\sum_{a+b=r}e_ae_b.}
\tag{2}
$$

It has coefficient degree $d+2$. Its value at $e_0=1$ is the fixed rectangle operator $\Psi_p$. Therefore its polynomial kernel is exactly the kernel of that fixed operator on width $d$; homogenization introduces no additional source.

Root-weight degree is recorded by $\operatorname{wt}(g_j)=j$. If $Q$ is homogeneous of root-weight degree $w$, its source highest weight is

$$
\ell=pd-2w.
$$

The translation-highest condition is the coefficient identity

$$
\mathcal D_p Q=0,\qquad
\mathcal D_p=\sum_{j=1}^p(p-j+1)g_{j-1}\partial_{g_j}.
\tag{3}
$$

The sign convention in (1) uses elementary coefficients, so all coefficients in (2) are positive. No positivity claim for an inverse matrix is used.

## Exact boundary recurrence

Fix $k$ with $0\le2k\le d$, and restrict (2) to

$$
e_0=\cdots=e_{k-1}=0.
$$

Write $E_j'=e_{k+j}$, $0\le j\le n-k$, and let $Q^{[k]}$ be $Q$ with $g_0,\ldots,g_{k-1}$ set to zero. Its remaining arguments are

$$
g_{k+j}=E_j'+xE_{j-1}',\qquad E_{-1}'=E_{n-k+1}'=0.
$$

The moment numerator vanishes below index $2k$, and its remaining coefficients are those of $(\sum E_j't^j)^2$. The binomial identity

$$
\binom{2n}{s+2k}^{-1}
=\frac{(s+2k)_{\underline{2k}}}{(2n)_{\underline{2k}}}
\binom{2n-2k}{s}^{-1}
$$

therefore proves the exact recurrence

$$
\boxed{
\left.\mathcal T_{n,d}Q\right|_{e_0=\cdots=e_{k-1}=0}
=\frac1{(2n)_{\underline{2k}}}
\sum_{s\ge0}\frac{\sum_{a+b=s}E_a'E_b'}{\binom{2n-2k}{s}}
[x^s]\partial_x^{2k}Q^{[k]}(E_j'+xE_{j-1}').}
\tag{4}
$$

The derivative is taken after the actual substitution. It is not silently replaced by a new symmetric source polynomial. Formula (4) is valid with exactly the coefficient dependence displayed.

## Even width boundary

Let $d=2k$. Only $s=0$ survives in (4), because the appended-root degree is at most $d$. Its value is

$$
\left.\mathcal T_{n,2k}Q\right|_{e_0=\cdots=e_{k-1}=0}
=\binom{2n}{2k}^{-1}e_k^2
Q(\underbrace{0,\ldots,0}_{k+1},e_k,e_{k+1},\ldots,e_n).
$$

The polynomial ring is a domain, so a killed source must satisfy

$$
\boxed{Q\in(g_0,\ldots,g_k)\qquad(d=2k).}
\tag{5}
$$

This is a condition on the full coefficient polynomial, not only on a single root specialization.

## Odd width boundary

Let $d=2k+1$. Put $q_j=e_{k+j}$, $0\le j\le n-k$, and write

$$
Q^{[k]}(g_k,g_{k+1},\ldots,g_p)
=B(g_{k+1},\ldots,g_p)
+g_kA(g_{k+1},\ldots,g_p)+g_k^2C.
$$

Here $B$ and $A$ have coefficient degrees $d$ and $d-1$. The two highest appended-root coefficients are

$$
[x^d]Q^{[k]}=B(q),\qquad
[x^{d-1}]Q^{[k]}
=q_0A(q)+\mathcal R B(q),
$$

where $\mathcal R=\sum_{j=0}^{n-k-1}q_{j+1}\partial_{q_j}$. The two surviving moments in (4) show that a killed source obeys

$$
q_0^2 A+q_0\mathcal R B+\alpha q_1B=0,
\qquad \alpha=\frac{d}{n-k}>0.
\tag{6}
$$

Setting $q_0=0$ first proves $B=q_0B_1$. Substitute this in (6), divide by $q_0$, and use $\mathcal R q_0=q_1$. The result is

$$
q_0(A+\mathcal R B_1)+(1+\alpha)q_1B_1=0.
$$

Setting $q_0=0$ again proves $B_1=q_0B_2$, since $1+\alpha\ne0$. Thus

$$
\boxed{
Q(0,\ldots,0,g_{k+1},\ldots,g_p)
\in g_{k+1}^2\mathbb C[g_{k+1},\ldots,g_p]
\qquad(d=2k+1).}
\tag{7}
$$

The restriction in (7) sets precisely $g_0,\ldots,g_k$ to zero. It need not vanish identically when $d>3$; the surviving quotient has coefficient degree $d-2$. Treating it as a scalar would lose the higher-width obstruction.

## A highest-weight bound for a coefficient ideal

**Lemma.** Suppose $Q\ne0$ is homogeneous of coefficient degree $d$, root-weight degree $w$, and satisfies (3). If $Q\in(g_0,\ldots,g_k)$, then

$$
\boxed{2w\le(d-1)p+(d+1)k,
\qquad\ell\ge p-(d+1)k.}
\tag{8}
$$

Choose the largest $t\le k$ such that the restriction of $Q$ obtained by setting $g_0,\ldots,g_{t-1}$ to zero is nonzero. Its further restriction at $g_t=0$ is zero, so it equals $g_tH$ for a nonzero homogeneous $H$ of degree $d-1$. The translation operator on the remaining variables has $g_t$ as its first basis vector and is the usual lowering operator of $\operatorname{Sym}^{p-t}\mathbb C^2$. Thus $H$ is highest for that action. Its relative root-weight degree is $w-dt$, which is at most the middle $(d-1)(p-t)/2$. This proves

$$
2w\le(d-1)p+(d+1)t\le(d-1)p+(d+1)k.
$$

If instead the nonzero restriction in (7) is $g_{k+1}^2H$, then $H$ is highest of coefficient degree $d-2$ for the truncated representation of degree $p-k-1$. The same argument gives

$$
\boxed{\ell\ge2p-(d+2)(k+1).}
\tag{9}
$$

Only the elementary weight symmetry of a finite-dimensional $\mathfrak{sl}_2$ representation is used here; no generic rank is inferred from a dimension comparison.

## Uniform fixed-map injection range

Let $H_{p,d,w}$ be the entire homogeneous translation-highest source space of width $d$ in root degree $w$, and let $\ell=pd-2w\ge0$.

**Theorem.** The actual fixed map $\Psi_p$ injects $H_{p,d,w}$ under either of the following literal conditions:

$$
\boxed{
d=2k,\qquad \ell<p-(d+1)k,}
\tag{10}
$$

or

$$
\boxed{
d=2k+1,\qquad
\ell<\min\{p-(d+1)k,\ 2p-(d+2)(k+1)\}.}
\tag{11}
$$

For even width, a nonzero kernel would contradict (5) and (8). For odd width, either the restriction in (7) is zero, giving (8), or it is nonzero, giving (9). Condition (11) excludes both alternatives.

These inequalities may give an empty range. The invariant-sector theorem, the established width-two theorem, and the established width-three range remain available independently; they are not new claims of this note. At a fixed width $d\ge4$ and large $p$, (10)--(11) detect highest weights below $p-O(d^2)$. This improves on the repeated-root polar criterion's range of order $p/\lceil d/2\rceil$ in that regime, while leaving larger highest weights unresolved.

The exact detected highest multiplicity is

$$
\dim H_{p,d,w}
=[t^w](1-t)\begin{bmatrix}p+d\\p\end{bmatrix}_t.
$$

The established total-derivative covariance propagates each detected highest space to its full original source strings. At the same highest degree, use the largest already certified space rather than adding overlapping lower-width multiplicities.

## An exact normal-layer system

Formula (4) can be complemented by the full coefficient expansion transverse to $e_0=0$. This keeps the data required to proceed beyond the last boundary restriction.

Write

$$
Q(g)=\sum_{a=0}^{d}g_0^aQ_a(g_1,\ldots,g_p),
\qquad\deg Q_a=d-a.
$$

Set $e_0=t$, retain $e_1,\ldots,e_n$, and define

$$
\phi_1(x)=e_1,\qquad
\phi_j(x)=e_j+x e_{j-1}\ (2\le j\le p),\qquad e_p=0,
$$

$$
E_r^0=\sum_{\substack{u+v=r\\u,v\ge1}}e_ue_v.
$$

For a polynomial $R(g_1,\ldots,g_p)$, put

$$
\mathcal B_bR
=\frac1{b!}\sum_{r=0}^{2n}\frac{E_r^0}{\binom{2n}{r}}
[x^{r-b}](\partial_{g_1}^bR)(\phi(x)),
$$

$$
\mathcal C_bR
=\frac2{b!}\sum_{r=1}^{2n}\frac{e_r}{\binom{2n}{r}}
[x^{r-b}](\partial_{g_1}^bR)(\phi(x)),
\qquad
\mathcal E R=R(e_1,\ldots,e_n,0).
$$

Out-of-range $e_r$, negative coefficient indices, and derivatives above the degree are zero; all sums are finite. Expanding $g_1=e_1+tx$ and

$$
E_r(e)=E_r^0+2te_r+t^2\mathbf1_{r=0}
$$

with $e_0$ in the linear term interpreted as zero, gives

$$
\boxed{
[t^m]\mathcal T_{n,d}Q
=\sum_{a+b=m}\mathcal B_bQ_a
+\sum_{a+b+1=m}\mathcal C_bQ_a
+\mathcal E Q_{m-2}.}
\tag{12}
$$

Here $Q_a=0$ outside $0\le a\le d$. The fixed-map kernel is equivalent to vanishing of (12) for every $0\le m\le d+2$. The system is triangular in the coefficient layers $Q_0,Q_1,\ldots,Q_d$: its first equation is $\mathcal B_0Q_0=0$, and each subsequent equation retains both lower-layer corrections.

The exact factor identity $\mathcal T(g_0R)=e_0\mathcal T(R)$ permits descent when an actual kernel has a common $g_0$ factor. No analogous division by $g_1$ or by an arbitrary coefficient is asserted.

## Remaining boundary

The even-width ideal condition, odd-width square divisibility, and injection ranges (10)--(11) are new consequences of the actual symmetric coefficient descent. Equation (12) specifies the complete normal corrections needed for a stronger iteration. Solving only its first equation would retain many coefficient-kernel vectors that do not descend to an actual fixed-map kernel.

No ordinary same-parameter KZ identification, pole cancellation, or positivity of matrix coefficients is used to infer injectivity. The remaining highest spaces, the full projected-power determinant scalar, and universal RC are open. All calculations are in free symbolic parameters; no finite physical matrix or parameter enumeration was performed.
