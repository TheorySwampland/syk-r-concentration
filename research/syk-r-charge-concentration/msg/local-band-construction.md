# Local band construction

Date: 2026-10-07. Scope: an analytic test of the literal pure-creation family with fixed odd $q\ge3$, range $R=2q-2$, and arbitrary independent coefficients on the $q$-subsets $I\subset[N]$ satisfying $\max I-\min I\le R-1$. No physical rank computation or degree-by-degree enumeration is used. This note does not establish a cofinal concentration theorem or a counterexample for this entire family.

## Endpoint reduction

Write $E_n=\Lambda\langle e_1,\ldots,e_n\rangle$ and, for $n\ge R$,

$$
C_n=B+e_nA,
\qquad B=C_n|_{E_{n-1}},
\qquad
A\in\Lambda^{q-1}\langle e_{n-R+1},\ldots,e_{n-1}\rangle.
$$

The coefficients of $A$ are arbitrary and independent of those of $B$. Its support has dimension $R-1=2q-3$, so $A^2=0$. Since $q-1$ is even, multiplication by $A$ commutes with multiplication by $B$ and induces a degree-$(q-1)$ map on $H_B$.

For $u\in E_{n-1}^p$ and $v\in E_{n-1}^{p-1}$, the differential is

$$
d_{C_n}(u+e_nv)=Bu+e_n(Au-Bv).
$$

The resulting mapping cone gives the exact sequence

$$
0\longrightarrow
\operatorname{coker}\bigl(A:H_B^{p-q}\to H_B^{p-1}\bigr)
\longrightarrow H_{C_n}^p
\longrightarrow
\ker\bigl(A:H_B^p\to H_B^{p+q-1}\bigr)
\longrightarrow0.
\tag{1}
$$

Consequently, if $a_j$ denotes the rank of the actual induced multiplication $A:H_B^j\to H_B^{j+q-1}$, then

$$
h_{C_n}^p=h_B^{p-1}+h_B^p-a_{p-q}-a_p.
\tag{2}
$$

Equation (2) is an exact identity, not a recurrence involving known dimensions: the ranks $a_j$ have not been determined. In particular, $A^2=0$ alone does not determine these ranks or rule out the injections needed at a moving lower endpoint.

## Actual transferred operator

One can eliminate a single endpoint volume term without an infinite perturbation series. Let $U=\langle e_1,\ldots,e_q\rangle$, let $T=\langle e_{q+1},\ldots,e_N\rangle$, and assume that the coefficient of $\omega=e_1\cdots e_q$ is nonzero. Rescale that coefficient to one, put $d_0=\omega\wedge-$ and $\delta=(C-\omega)\wedge-$, and identify

$$
H(E_N,d_0)=\Bigl(\bigoplus_{j=1}^{q-1}\Lambda^jU\Bigr)\otimes\Lambda T=:M.
$$

Let $i:M\to E_N$ include the proper nonempty $U$-degrees, let $\pi$ project onto them, and let $h$ send the full $U$-volume to the empty $U$-state, with $d_0h+hd_0=1-i\pi$. It vanishes on every other $U$-degree. Every monomial of $C-\omega$ occupies strictly fewer than $q$ sites of $U$. Therefore

$$
h\delta h=0.
$$

With this homotopy convention, homological perturbation gives the exact transferred differential

$$
D=\pi\delta i-\pi\delta h\delta i.
\tag{3}
$$

Changing the sign convention for $h$ changes the displayed perturbation sign, not the following conclusion. The second term of (3) is genuinely needed in the proposed band family, for every odd $q\ge3$.

Indeed, take $N\ge2q$ and

$$
I=\{2,\ldots,q,q+1\},\qquad
J=\{q,q+2,\ldots,2q\},\qquad
C=\omega+a e_I+b e_J.
$$

Both $I$ and $J$ are allowed band edges: their enclosing interval lengths are $q$ and $q+1$, respectively, both at most $2q-2$. On the state $e_1\in M$, the ordered path

$$
e_1\xrightarrow{a e_I\wedge-}
\pm a\,\omega e_{q+1}
\xrightarrow{h}
\pm a\,e_{q+1}
\xrightarrow{b e_J\wedge-}
\pm ab\,e_qe_{q+1}\cdots e_{2q}
$$

survives $\pi$. The reverse order cannot contribute to this term, because $e_Je_1$ does not fill $U$ and is killed by $h$. Hence the coefficient of $e_qe_{q+1}\cdots e_{2q}$ in $\pi\delta h\delta i(e_1)$ is $\pm ab\ne0$. This is a formal coefficient calculation, not a rank test. A specialization is sufficient to prove that the quadratic operator is not identically zero on the full band coefficient space.

Thus endpoint elimination gives a differential with matrix coefficients on the boundary space $M$. It does not directly reproduce the original scalar pure-$q$-form family on a shorter interval.

## Closure problem

For a successive transfer, one must retain the actual boundary action and its relations. The vector-space sequence (1) does not canonically split as a module over the surviving exterior generators. Even knowing its kernel and cokernel as graded modules does not specify the extension furnished by the original complex. Transferring multiplication by a boundary generator through a vector-space contraction can introduce homotopy correction terms. A recursive argument therefore needs either a compatible chain-level boundary model or a proof that those extensions and transferred actions close in a controlled collection of models.

The fixed number of boundary sites by itself supplies neither such a closure theorem nor a concentration estimate. The outstanding positive step is to construct an explicit sequence of compatible boundary contractions and prove the needed injectivity of the actual maps in (1) for unbounded $N$. The outstanding negative step is to exhibit a nonzero class, with a nonboundary proof, outside $|2p-N|\le q$ for all coefficients or for a dense open of this band family along an unbounded sequence of dimensions. Neither step is proved here.

The sparse specialization used above has special cohomology and is only a test of the transferred operator. It is not evidence that every member of the full band family fails concentration. Likewise, an obstruction to an optional stronger odd-dimensional seed would not establish failure of the closed concentration window or of generic RC in the full space.

## Source boundary

A focused archive search found earlier uses of homological perturbation, including the [multicone framework](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-multicone-framework.md) and the [weighted transfer audit](weighted-primary-transfer-focused-audit.md). The mapping-cone identity and homological perturbation method are not new. The explicit calculation above tests their closure on this particular wider interval family.

La, Schoutens, and Shadrin prove a recursion for the nearest-triple annihilation supercharge in Theorem 2.2.1 of [Ground states of Nicolai and $\mathbb Z_2$ Nicolai models](https://arxiv.org/html/1808.02754v1). Their proof uses a terminal triple and the special terms that overlap it. It does not assert the same recursion after adding every triple in a four-site window, much less every $q$-subset in a $(2q-2)$-site window. Formula (3) and its nonzero quadratic term identify a concrete additional operator that such an extension must handle.
