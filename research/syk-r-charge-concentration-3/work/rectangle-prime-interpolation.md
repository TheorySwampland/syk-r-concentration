# Full rectangle injection at a prime alphabet size

Date: 2026-10-28. Status: proved and frozen at the Owner's quota stop. Independent review is pending. The theorem concerns the entire symmetric rectangle, in every total degree. It uses no modular inverse of the binary-square map and no modular semisimplicity theorem. No finite-prime instance, subset enumeration, or numerical rank calculation was performed.

The unit entry was reread in full. This proof is distinct from [the Gaudin prime congruence](gaudin-gamma-prime-congruence.md), whose owner confirmed that it treats the first uncovered constant block. The argument below treats the complete rectangle source simultaneously.

## The exact operator and source

Fix $n\ge2$ such that

$$
p=2n+1
$$

is prime. Over a coefficient ring in which the indicated binomial coefficients are units, let

$$
V_n=
\left\{P(X_1,\ldots,X_{n+1})\text{ symmetric}:
\deg_{X_i}P\le n\text{ for every }i\right\}.
$$

The actual rectangle map is

$$
\boxed{
\Psi_nP(Y_1,\ldots,Y_n)
=\sum_{r=0}^{n}
\frac{e_r[Y\sqcup Y]}{\binom{2n}{r}}
[t^r]P(Y_1,\ldots,Y_n,t).}
\tag{1}
$$

Here each retained root occurs twice in the elementary function. The original width bound n is imposed on every one of the $n+1$ source variables. No restriction to a homogeneous total-degree component, a factor family, or a highest-weight subspace is made.

**Theorem.** If $2n+1$ is prime, the map (1) is injective over $\mathbb F_p$. Consequently it is injective over $\mathbb Z_{(p)}$, $\mathbb Q$, and $\mathbb C$ for this n.

## The actual moments become coefficient extraction

For $0\le r\le2n=p-1$,

$$
\binom{2n}{r}=\binom{p-1}{r}\equiv(-1)^r\pmod p.
\tag{2}
$$

In particular, every denominator in (1) is a p-unit. Set

$$
F_Y(t)=\prod_{i=1}^{n}(t-Y_i),\qquad
F_Y(t)^2=\sum_{r=0}^{2n}(-1)^re_r[Y\sqcup Y]t^{2n-r}.
$$

Equations (1)--(2) give, over $\mathbb F_p$,

$$
\boxed{\Psi_nP(Y)=[t^{p-1}]\bigl(F_Y(t)^2P(Y,t)\bigr).}
\tag{3}
$$

The polynomial inside the coefficient extraction has t-degree at most $3n<2(p-1)$. For every polynomial G of degree less than $2(p-1)$, finite-field power sums give

$$
[t^{p-1}]G(t)=-\sum_{t\in\mathbb F_p}G(t).
$$

Indeed, the sum of $t^k$ is zero for $k=0$ and for positive k not divisible by $p-1$, while it is $-1$ for $k=p-1$. There is no other positive multiple of $p-1$ in the stated degree range. Thus

$$
\boxed{\Psi_nP(Y)=-\sum_{t\in\mathbb F_p}F_Y(t)^2P(Y,t).}
\tag{4}
$$

This is an identity for the full source (1); it has not replaced the source by its values at a special degree.

## Vandermonde evaluation is an isomorphism on the full source

Write $\mathcal U=\mathbb F_p$ as a set of p distinct nodes. For a finite subset X, let

$$
\Delta(X)^2=\prod_{\{x,x'\}\subset X}(x-x')^2.
$$

It is nonzero whenever the elements of X are distinct. Symmetry makes $P(X)$ unambiguous for an $(n+1)$-element subset.

**Lemma.** Evaluation on all $(n+1)$-element subsets of $\mathcal U$ is an isomorphism

$$
V_n(\mathbb F_p)\xrightarrow{\sim}
\mathbb F_p^{\binom{\mathcal U}{n+1}}.
\tag{5}
$$

**Proof.** Suppose every such evaluation is zero. Multiply P by the alternating Vandermonde in its $n+1$ ordered variables. The resulting polynomial has individual degree at most

$$
n+((n+1)-1)=2n=p-1.
$$

It vanishes on every tuple of distinct field elements by the hypothesis, and on every tuple with a repeated element by its Vandermonde factor. Tensor-product polynomial interpolation on $\mathbb F_p^{n+1}$ therefore makes it the zero polynomial. Multiplication by the nonzero Vandermonde is injective in the polynomial ring, so $P=0$.

The monomial-symmetric basis of $V_n$ is indexed by weakly ordered $(n+1)$-tuples from $\{0,\ldots,n\}$. Its cardinality is $\binom{2n+1}{n+1}$, equal to the number of subsets in (5). Injectivity therefore proves the isomorphism. Equivalently, this is the alternating-power evaluation map of the p-node Vandermonde matrix. $\square$

The argument uses interpolation over an arbitrary prime field of the stated size; it does not compute or enumerate an individual matrix.

## The weighted row is middle subset inclusion

Evaluate (4) on an n-element subset $Y\subset\mathcal U$. Terms with $t\in Y$ vanish. For $X=Y\cup\{t\}$ with $t\notin Y$,

$$
\Delta(X)^2=\Delta(Y)^2F_Y(t)^2.
$$

Define

$$
w_X=\Delta(X)^2P(X),\qquad
g_Y=\Delta(Y)^2\Psi_nP(Y).
$$

Then the exact evaluated row is

$$
\boxed{g_Y=-\sum_{\substack{X\supset Y\\|X|=n+1}}w_X.}
\tag{6}
$$

Complementing X gives an n-element subset $Z=\mathcal U\setminus X$. Put $v_Z=w_{\mathcal U\setminus Z}$. Equation (6) becomes

$$
g=-Kv,\qquad
(Kv)_Y=\sum_{\substack{|Z|=n\\Y\cap Z=\varnothing}}v_Z.
\tag{7}
$$

Thus the actual moment row is conjugate, by invertible diagonal evaluations and complementation, to the middle Kneser operator K. The squared Vandermonde removes every ordering sign.

## A uniform explicit inverse

For $0\le j\le n$, set

$$
a_j=\frac{(-1)^j}{(n+1)\binom nj}
=\frac{(-1)^j j!(n-j)!}{(n+1)!}.
$$

All denominators are p-units because $n+1<p$. Define

$$
\boxed{(K^{-1})_{Y,Z}=a_{|Y\cap Z|}.}
\tag{8}
$$

To verify the formula, fix $k=|Y\cap Z|$. Every n-element subset T disjoint from Y is obtained by omitting one element from the $(n+1)$-element set $\mathcal U\setminus Y$. There are $k+1$ omissions outside Z and $n-k$ omissions inside Z. Consequently the product of K with the proposed inverse has entry

$$
(k+1)a_{n-k}+(n-k)a_{n-k-1}.
\tag{9}
$$

When $k=n$, this equals $(n+1)a_0=1$. When $k<n$, put $j=n-k\ge1$; the expression is zero because

$$
(n-j+1)a_j+ja_{j-1}=0.
$$

Thus (8) is an inverse over $\mathbb F_p$. This is a direct symbolic inverse proof, not an eigenvalue, numerical rank, or semisimplicity assertion.

Combining (6)--(8) gives, if desired, the complete reconstruction of source values:

$$
\boxed{
P(X)=-\frac1{\Delta(X)^2}
\sum_{\substack{Y\subset\mathcal U\\|Y|=n}}
\frac{(-1)^{|X^c\cap Y|}}
{(n+1)\binom n{|X^c\cap Y|}}
\Delta(Y)^2\Psi_nP(Y).}
\tag{10}
$$

All factors being divided by are nonzero in the field. The interpolation isomorphism (5) then recovers the entire polynomial P, including all its total-degree components.

## Injection and characteristic-zero transfer

If $\Psi_nP$ is the zero polynomial, every $g_Y$ in (6) is zero. The inverse (8) gives every $w_X=0$. The Vandermonde factors are nonzero, so every source evaluation is zero, and (5) gives $P=0$. This proves the full characteristic-p theorem.

Finally use the monomial-symmetric lattice of the full source and any monomial-symmetric lattice containing the target. The coefficients of (1) belong to $\mathbb Z_{(p)}$ by (2). Injectivity modulo p gives a full-column minor that is a p-unit. The same minor is nonzero over $\mathbb Q$ and $\mathbb C$, proving the stated transfer. No arithmetic property of $\alpha_n^{-1}$ enters this step.

The conclusion applies to every n for which $2n+1$ is prime, and to the complete width-n rectangle for each such n. It does not establish the rectangle theorem for the remaining n, nor a universal RC conclusion. Arithmetic of the binary-square inverse and the adjacent normalization maps is a separate question; none is assumed in this proof.
