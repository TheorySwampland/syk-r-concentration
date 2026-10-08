# An actual obstruction to a quadratic-coupled block network

Date: 2026-10-07. Author: Lacia (`/root/mixed_block_network`). Status: complete analytic contributor result, with the primitive, dimension, quotient, and RC arguments checked independently during development by `/root/mixed_block_network/network_annihilator`; root separately checked the lower primitive dimension bound. These are contributor checks, not a fresh whole-source review. No exterior matrix, coefficient scan, numerical rank calculation, old certificate replay, aggregate edit, or commit was performed. The Markdown style skill is applied.

## Result

Let $V=\bigoplus_{i=1}^kV_i$, where every $n_i=\dim V_i$ is either $13$ or $15$. Choose arbitrary actual forms

$$
C_i\in\Lambda^5V_i,\qquad L_i\in\Lambda^2V_i,
$$

and let $I=(L_1,\ldots,L_k)$ be their homogeneous exterior ideal in $\Lambda V$. For every actual quintic

$$
F=\sum_i C_i+R,\qquad R\in I\cap\Lambda^5V,
\tag{1}
$$

put $r_i=(n_i-1)/2$ and $p=\sum_i r_i$. Then

$$
\dim H_F^{p+t}\ \geq\ [z^t]\prod_{i=1}^k(\delta_i+\epsilon_i z),
\qquad 0\leq t\leq k,
\tag{2}
$$

where

| $n_i$ | $r_i$ | $\delta_i$ | $\epsilon_i$ |
| --- | --- | --- | --- |
| $13$ | $6$ | $339$ | $340$ |
| $15$ | $7$ | $886$ | $900$ |

In particular, **every form in (1) with $k\geq6$ violates fixed quintic RC**, as defined in the [fixed conjecture](../input/conjectures.baseline.tex). The conclusion includes all singular quadratics.

This applies to every directed or complete graph family

$$
F=\sum_iC_i+\sum_{i\ne j}\lambda_{ij}L_iS_j,
\qquad S_j\in\Lambda^3V_j,
\tag{3}
$$

with arbitrary shared coefficients. Strongness of the $C_i$, bottom injectivity of the $L_i$, and cubic isomorphisms supplied by the $S_i$ do not remove the obstruction: none of these extra hypotheses is needed for (2). The proof gives literal cycles and detects them in an actual quotient complex, so it includes every higher transfer effect. It does not identify a first-page tensor differential with the physical answer.

## Local primitive class

First suppose $L$ has maximal rank on a block of dimension $n=2r+1$. Choose $V=W\oplus\mathbf Cv$, where $\dim W=2r$ and $L\in\Lambda^2W$ is symplectic. Write

$$
E=\Lambda V,\qquad A=E/(L),\qquad
P=\ker\bigl(L:\Lambda^rW\longrightarrow\Lambda^{r+2}W\bigr).
$$

Symplectic Lefschetz decomposition gives

$$
\dim P=\binom{2r}{r}-\binom{2r}{r-2},\qquad
\Lambda^rW=P\oplus L\Lambda^{r-2}W.
\tag{4}
$$

Thus the quotient map $\pi:E\to A$ is injective on both $P$ and $vP$. One can check the crucial first injection without a dimension argument: if $\alpha=L\beta\in P$, then $L^2\beta=0$, while $L^2:\Lambda^{r-2}W\to\Lambda^{r+2}W$ is an isomorphism. The second injection follows by separating the summand containing $v$. Both $P$ and $vP$ are literally annihilated by $L$.

Let $C\in\Lambda^5V$ be arbitrary. Since $L$ is even, multiplication by $C$ preserves $\operatorname{Ann}_E(L)$. Consequently

$$
Z^-=\{\alpha\in P:C\alpha=0\}
$$

has dimension at least $\dim P-\dim\operatorname{Ann}_E(L)^{r+5}$. Its image in $A$ consists of $C$-cycles. Because $\pi$ is injective there and the incoming boundary space has dimension at most $\dim A^{r-5}$,

$$
\dim\operatorname{im}\bigl(Z^-\longrightarrow H_{\bar C}^{r}(A)\bigr)
\geq
\dim P-\dim\operatorname{Ann}_E(L)^{r+5}-\dim A^{r-5}.
\tag{5}
$$

Here $H_{\bar C}(A)$ is the cohomology of actual multiplication by the image of $C$ in the quotient algebra, with differential degree five. The incoming term in (5) is retained even when it is nonzero.

For the adjacent degree, write $C=C_0+vC_1$, with $C_0\in\Lambda^5W$ and $C_1\in\Lambda^4W$. On $vP$, multiplication by $C$ has image contained in

$$
v\operatorname{Ann}_{\Lambda W}(L)^{r+5},
$$

because the $vC_1$ contribution vanishes. Therefore

$$
Z^+=\{v\alpha:\alpha\in P,\ C(v\alpha)=0\}
$$

satisfies

$$
\dim\operatorname{im}\bigl(Z^+\longrightarrow H_{\bar C}^{r+1}(A)\bigr)
\geq
\dim P-\dim\operatorname{Ann}_{\Lambda W}(L)^{r+5}-\dim A^{r-4}.
\tag{6}
$$

All dimensions in these inequalities come from ordinary symplectic linear algebra. If $B_j=\binom{2r}{j}$, with $B_j=0$ outside its natural range, then

$$
\begin{aligned}
\dim\operatorname{Ann}_E(L)^{r+5}
&=(B_{r-5}-B_{r-7})+(B_{r-4}-B_{r-6}),\\
\dim\operatorname{Ann}_{\Lambda W}(L)^{r+5}
&=B_{r-5}-B_{r-7},\\
\dim A^d&=(B_d-B_{d-2})+(B_{d-1}-B_{d-3})
\qquad(d\leq r).
\end{aligned}
\tag{7}
$$

The two block sizes give the entire local count:

| $n$ | $\dim P$ | $\dim\operatorname{Ann}_E(L)^{r+5}$ | $\dim A^{r-5}$ | $\dim\operatorname{Ann}_{\Lambda W}(L)^{r+5}$ | $\dim A^{r-4}$ |
| --- | --- | --- | --- | --- | --- |
| $13$ | $429$ | $77$ | $13$ | $12$ | $77$ |
| $15$ | $1430$ | $440$ | $104$ | $90$ | $440$ |

Equations (5) and (6) give $(\delta,\epsilon)=(339,340)$ and $(886,900)$. In each degree choose a subspace $U^-\subset Z^-$ or $U^+\subset Z^+$ on which projection to quotient cohomology is injective, of the indicated dimension. These are spaces of literal $C$-cycles and literal $L$-annihilators.

## Actual tensor detection

For maximal-rank $L_i$ in every block, the natural quotient is a tensor product algebra,

$$
\Lambda V/I\simeq\bigotimes_i A_i.
$$

Every $R\in I$ vanishes there, so the quotient map is a chain map

$$
(\Lambda V,F\wedge-)\longrightarrow
\left(\bigotimes_iA_i,\ \sum_i\bar C_i\wedge-\right).
\tag{8}
$$

Take any exterior product of local representatives from the spaces $U_i^-\oplus U_i^+$. Each $C_i$ kills the corresponding local factor, so $\sum_iC_i$ kills the product. Each $L_i$ also kills its corresponding factor; hence every element of $I$, including $R$, kills the product. Thus these products are literal $F$-cycles in the original exterior algebra.

Over $\mathbf C$, the tensor complex on the right of (8) has cohomology $\bigotimes_iH_{\bar C_i}(A_i)$, with the usual exterior signs. The selected local subspaces inject into those local cohomology groups. Their tensor products therefore remain linearly independent in the quotient cohomology. In particular, none of their nonzero linear combinations can be an $F$-boundary upstairs, since (8) takes every such boundary to a quotient boundary.

Choosing $t$ factors from $U_i^+$ and the others from $U_i^-$ gives total degree $p+t$. The different local degree choices are independent in the tensor cohomology. Summing their dimensions proves precisely (2), for every perturbation $R$ in (1). No transferred differential or comparison map is assumed in this argument.

## Singular quadratic

Write an arbitrary degree-five ideal element as $R=\sum_i L_iT_i$ with $T_i\in\Lambda^3V$. Consider the affine parameter space of all tuples $(C_i,L_i,T_i)$. The locus on which all $L_i$ have maximal rank is dense, and the preceding proof establishes every inequality (2) on that locus, with no restriction on $C_i$ or $T_i$.

For each fixed degree $d$ and integer $b$, the condition $\dim H_F^d\geq b$ is Zariski closed in these parameters. Indeed

$$
\dim H_F^d=\dim\Lambda^dV-\operatorname{rank}(F:\Lambda^{d-5}V\to\Lambda^dV)-\operatorname{rank}(F:\Lambda^dV\to\Lambda^{d+5}V),
$$

and the sum of the two ranks is the rank of their block diagonal matrix. The required upper rank bound is a polynomial minor condition. Each bound in (2) therefore extends from the dense maximal-rank locus to the whole parameter space. Every singular $L_i$ and every $R\in I\cap\Lambda^5V$ is covered by such a tuple.

## Fixed RC consequence

The total dimension and the protected bottom obey

$$
N=\sum_i(2r_i+1)=2p+k,
\qquad 2(p+t)-N=2t-k.
\tag{9}
$$

All coefficients on the right of (2) are positive. For $k\geq6$, degree $p$ is strictly below the closed quintic window. If $k$ is even, then $N$ is even and every residue has nonzero Euler index, so this class already contradicts fixed RC for $F$.

If $k$ is odd, the fixed index lemma says that degree $p$ lies in the omitted zero-index residue exactly when

$$
p\equiv\frac{N-5}{2}\pmod5
\quad\Longleftrightarrow\quad
k\equiv5\pmod{10}.
$$

For odd $k\geq6$ outside that congruence, degree $p$ again contradicts RC. In the remaining congruence, necessarily $k\geq15$. Use the protected degree $p+1$ instead: $2(p+1)-N=2-k<-5$, while

$$
(p+1)-\frac{N-5}{2}=\frac{7-k}{2}\equiv1\pmod5.
$$

Its residue therefore has nonzero index. This establishes the fixed RC failure for **every $k\geq6$**, including the odd-dimensional zero-index exception correctly.

## Scope and next constraint

The earlier [actual two-block gluing theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range.md) and [updated-quadratic iteration theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-fifteen-port-two-block-transfer-and-conditional-coverage-oct4.md) give exact positive transfers and a narrower sequential-construction limit. They are background, not premises in this proof. The present argument allows every graph edge at once, arbitrary shared coefficients, arbitrary cubic multipliers on the full space, and every higher physical effect. The local ideal generated by one quadratic in each prescribed block retains these cycles even when graph connectivity is unrestricted.

This terminates a uniform construction from arbitrarily many thirteen- and fifteen-variable blocks using only perturbations in $(L_1,\ldots,L_k)$. It does not classify the cases $k\leq5$. It also does not exclude constructions with growing block sizes: the crude local dimension bound used here need not remain positive, and in particular this report makes no obstruction claim for a twenty-five-variable block. Escaping (1) requires coefficients whose images in the quotient by all $L_i$ are nonzero, or a different block mechanism with a separately proved loss of the protected quotient class.

This is a restricted-family obstruction. It is not a counterexample to generic RC on the full affine space $\Lambda^5V$, and it supplies neither a new accepted RC parameter range nor a proof of the full all-odd-$q$ target.
