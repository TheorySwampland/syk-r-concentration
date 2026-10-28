# A cluster boundary for the actual rectangle map

Date: 2026-10-28. Status: proved below by polarization and explicit Vandermonde products; independent review pending. This records a limitation of extending the new cubic triangular proof by bounded cluster data. It is not a kernel of the actual map, and it gives no counterexample to the determinant or RC.

The [cubic rectangle theorem](rectangle-cubic-injection.md) injects the entire width-three source using two-cluster evaluations. Starting at width four, every such evaluation misses an explicit nonzero source. More generally, a fixed number of clusters and a fixed order of transverse derivatives miss entire source families as the number of variables grows. Some of these sources are already known to have nonzero actual images, by the inherited lower-width invariant theorem.

## Actual source and polarization

Let $p\ge2$, $n=p-1$, and $0\le d\le n$. Write

$$
\mathscr R_{p,d}
=\mathbb C[X_1,\ldots,X_p]^{S_p}_{\deg_{X_i}\le d},
\qquad
\Psi_pP(Y)=\sum_{r=0}^{d}\mu_r(Y)[x^r]P(Y,x),
$$

$$
\mu_r(Y)=\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}.
\tag{1}
$$

This is the fixed actual operator from [dirichlet-structure.md](dirichlet-structure.md). Every statement below retains these moments.

Put $V_d=\mathbb C^{d+1}$ and $v(t)=(1,t,\ldots,t^d)$. A homogeneous coefficient polynomial $Q\in\operatorname{Sym}^p(V_d^*)$ has a symmetric polarization $B_Q$, normalized by $B_Q(v,\ldots,v)=Q(v)$. The map

$$
Q\longmapsto P_Q(X)
=B_Q(v(X_1),\ldots,v(X_p))
\tag{2}
$$

is an isomorphism onto $\mathscr R_{p,d}$. Indeed, products of coordinate functionals polarize to the monomial symmetric basis, with nonzero multinomial factors. No representation-theoretic identification is being used without this explicit source map.

For an integer $k\ge1$, let $\Sigma_{k,d}\subseteq V_d$ be the closure of the sums

$$
\lambda_1v(c_1)+\cdots+\lambda_kv(c_k),
$$

and let $I_{k,d}$ be its homogeneous ideal. Thus $\Sigma_{k,d}$ is the affine cone over the $k$-point secant variety of the degree-$d$ rational normal curve.

## A squared secant ideal is invisible to cluster evaluation

**Proposition.** If $Q\in(I_{k,d}^2)_p$, then

$$
P_Q(Y,x)=0
\quad\text{whenever the alphabet $Y$ has at most $k$ distinct values},
\tag{3}
$$

as a polynomial in the free last variable $x$. In particular, every such cluster evaluation of $\Psi_pP_Q$ is zero.

To prove this, every first differential of $Q$ vanishes at each $f\in\Sigma_{k,d}$: this is immediate for a product of two elements of $I_{k,d}$ and hence for their sums. Fix arbitrary $c_1,\ldots,c_k$ and $w\in V_d$. Therefore

$$
0=dQ_{\lambda_1v(c_1)+\cdots+\lambda_kv(c_k)}(w)
=pB_Q\left(w,\left(\sum_j\lambda_jv(c_j)\right)^{p-1}\right).
\tag{4}
$$

The coefficient of every $\lambda_1^{a_1}\cdots\lambda_k^{a_k}$, with $\sum a_j=p-1$, is a nonzero multinomial factor times
$B_Q(w,v(c_1)^{a_1},\ldots,v(c_k)^{a_k})$. It must vanish. Taking $w=v(x)$ proves (3), and then (1) proves the output assertion.

Thus the limitation concerns the full one-variable slice before its actual moment contraction. Changing only the linear functional in $x$ cannot remove it.

## The first boundary at width four

For $d=4$, use coefficient coordinates $q_0,\ldots,q_4$ and the Hankel cubic

$$
J(q)=\det\begin{pmatrix}
q_0&q_1&q_2\\
q_1&q_2&q_3\\
q_2&q_3&q_4
\end{pmatrix}.
\tag{5}
$$

At $q=\lambda v(c)+\eta v(b)$ the Hankel matrix is a sum of two rank-one matrices, so $J(q)=0$. The polynomial $J$ is nonzero, for example because its determinant contains $q_0q_2q_4$ with coefficient one. Consequently, for every $p\ge6$,

$$
Q_p=J^2q_0^{p-6}\ne0,
\qquad
P_{Q_p}\in\mathscr R_{p,4}\setminus\{0\},
\tag{6}
$$

and every two-cluster evaluation of $\Psi_pP_{Q_p}$ is zero by (3). This is one symbolic family for arbitrary $p$, not a finite rank computation.

The polarization of $J$ on three curve vectors is a nonzero multiple of

$$
\Delta(X_1,X_2,X_3)^2.
\tag{7}
$$

Indeed, substitute $q=\sum_{i=1}^{3}\lambda_iv(X_i)$ into (5). Cauchy–Binet gives $J(q)=\lambda_1\lambda_2\lambda_3\Delta(X)^2$, and comparison with polarization gives the assertion. The source (6) can therefore be written as a nonzero multiple of the symmetrized product of two disjoint triangle Vandermonde squares, with the remaining variables unused. With only one free variable $x$, two such blocks cannot both acquire three distinct values from a two-cluster $Y$.

No claim is made that (6) is killed by the actual map at general $Y$.

## Transverse jets must grow with the source

The same construction gives a uniform statement for any cluster count. Fix $k\ge1$, $m\ge2$, and

$$
p=m(k+1),\qquad d=2k\le p-1.
$$

Let $P_{k,m}\in\mathscr R_{p,2k}$ be the sum over partitions of the $p$ variables into $m$ unordered blocks of size $k+1$ of

$$
\prod_{B}\Delta(X_B)^2.
\tag{8}
$$

It is nonzero: at distinct real variables every summand is strictly positive. It is also an invariant for the separate-degree-$2k$ $\mathfrak{sl}_2$ action. Translation kills each Vandermonde square. Under a fractional linear transformation, a Vandermonde square on $k+1$ variables has denominator $\prod_{i\in B}(cX_i+d)^{2k}$, exactly the specified source weight. Products on disjoint blocks and their sum retain that invariance.

The [lower-width invariant theorem](rectangle-cartan.md#invariant-sector-at-every-lower-width) therefore gives

$$
\boxed{\Psi_pP_{k,m}\ne0.}
\tag{9}
$$

Now choose any base output alphabet $Y^0$ using at most $k$ values and any independent perturbations $Z=(Z_1,\ldots,Z_n)$. In a term of $P_{k,m}(Y^0+\varepsilon Z,x)$, at most one block contains the free variable $x$. Each of the other $m-1$ blocks has $k+1$ entries but at most $k$ base values. Two entries share a base value, and their squared difference is divisible by $\varepsilon^2$. Hence every summand, and then its actual contraction (1), is divisible by $\varepsilon^{2m-2}$:

$$
\boxed{
\Psi_pP_{k,m}(Y^0+\varepsilon Z)
\in\varepsilon^{2m-2}\mathbb C[\varepsilon,Z].}
\tag{10}
$$

The moment coefficients $\mu_r$ are polynomials in $Y$, so they cannot lower this order. In particular every transverse derivative of total order less than $2m-2$ vanishes at every such cluster alphabet, despite the nonzero actual output (9).

For width four this uses $k=2$, $p=3m$. Thus no fixed order of two-cluster transverse derivatives detects the full width-four source uniformly in $p$. The number of derivatives must grow, or the test alphabet must have more distinct values. This is a limitation of the proposed test data, not of injectivity itself.

## Continuation

The cubic proof succeeds because its complete highest basis admits distinct two-cluster support thresholds. Equations (3) and (6) show that wider sources have a structural space invisible to that same data. Equations (9)–(10) strengthen the boundary: arbitrarily high vanishing along the cluster locus occurs even for sources already injected by the fixed actual map.

The full determinant still needs actual row independence beyond the detected high moment flags. A wider-rectangle continuation can use at least three clusters at width four, or a transverse jet argument whose required order is controlled in the source degree. A finite cluster calculation without this growing-order issue would leave an explicit source family untouched.
