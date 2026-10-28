# Raw closure of the linear and distinguished quadratic generators

Date: 2026-10-28. Status: the exact raw differential-module closure below is proved. It retains coefficient derivatives and every lower-degree term. No endpoint descent, vector-bundle splitting, global-section exclusion, or RC conclusion is inferred from this closure.

The unit [entry](../ENTRY.md) was reread in full. This note uses the surviving full skew response of [global-section-boundary-response.md](global-section-boundary-response.md) as an input and leaves that note unchanged. No finite parameter instance or numerical rank calculation is used.

## Actual graded kernel

Fix the actual base, source $P$, target $\overline T$, and coefficient maps $F_i:P\to\overline T$. The $F_i$ are constant under the first-layer coefficient derivatives. Write

$$
A=\sum_i a_iF_i,\qquad B=\sum_i b_iF_i,
\qquad \mathbb K=\mathbf k(a_i,b_i),
\qquad S=\mathbb K[x,y],
\qquad N=xA+yB,
$$

where $\mathbf k$ contains the fixed actual base coefficients. Put

$$
K_j=\ker[N:P\otimes S_j\longrightarrow\overline T\otimes S_{j+1}],
\qquad
Q_j=K_j/(xK_{j-1}+yK_{j-1}).
\tag{1}
$$

The actual common-column open has $K_0=0$, hence $Q_1=K_1$. Let $\mathscr K=\bigoplus_jK_j$ be the full graded polynomial kernel module.

The raw operators are

$$
\mathscr D_i=y\partial_{a_i}-x\partial_{b_i}.
\tag{2}
$$

They commute, fix $x,y$, raise binary degree by one, and preserve $\mathscr K$. Their induced actions $D_i:Q_j\to Q_{j+1}$ are $\mathbb K$-linear, as proved in [pencil-generator-constraint.md](pencil-generator-constraint.md). The raw operators are derivations over the coefficient field rather than $\mathbb K$-linear maps; that distinction is retained throughout.

In the remaining full skew branch there is a nonzero line $\mathbb K\bar q\subset Q_2$ such that

$$
D_i k=\lambda_i(k)\bar q
\quad(k\in K_1),
\tag{3}
$$

where $\lambda_i\in K_1^*$ span a space of dimension at least two. In fact the full skew normal form makes them span all of $K_1^*$, of dimension $p+1$.

Choose any rational representative $q\in K_2$ of $\bar q$. Its coefficients may depend on both generic first layers. No normalization making those coefficients constant is assumed.

## The induced action on the quadratic line

For completeness, (3), coefficient-field linearity of the induced actions, and their commutativity give

$$
\lambda_j(k)D_i\bar q
=\lambda_i(k)D_j\bar q
\quad\text{for every }k\in K_1.
\tag{4}
$$

Choose two independent functionals among the $\lambda_i$. A vector separating them first makes both corresponding actions on $\bar q$ zero. Pairing an arbitrary index with either nonzero functional then gives

$$
\boxed{D_i\bar q=0\quad\text{for every }i.}
\tag{5}
$$

By definition of $Q_3$, (5) says only

$$
\mathscr D_iq\in S_1K_2.
\tag{6}
$$

At this stage (6) still allows other quadratic minimal generators. Eliminating those additional components is the new raw closure step.

## The exact degree-three quotient

There is a natural isomorphism

$$
\boxed{
S_1K_2/S_2K_1\simeq S_1\otimes_{\mathbb K}Q_2.
}
\tag{7}
$$

Surjectivity and well-definedness are immediate. To prove injectivity, suppose $xu+yv\in S_2K_1$ for $u,v\in K_2$. Since $S_2K_1=xS_1K_1+yS_1K_1$, subtract elements of $S_1K_1$ from $u,v$ to arrange $xu+yv=0$. Coprimeness of $x,y$ in the free ambient module gives $u=yh$, $v=-xh$ for a degree-one source polynomial $h$. Since $Nu=0$, one has $yNh=0$, hence $Nh=0$ and $h\in K_1$. Thus both $u$ and $v$ were zero in $Q_2$, proving (7).

In particular,

$$
\frac{S_1K_2}{S_2K_1+S_1q}
\simeq S_1\otimes_{\mathbb K}(Q_2/\mathbb K\bar q).
\tag{8}
$$

This uses only the actual polynomial kernel and divisibility in $\mathbb K[x,y]$. No free-basis theorem or splitting of the entire kernel module is needed.

## Commutator with every lower term retained

Choose a rational $\mathbb K$-basis $k_1,\ldots,k_h$ of $K_1$. Equation (3) means that for every $i,a$ there are binary linear forms $\alpha_{i,ba}\in S_1$ with

$$
\mathscr D_i k_a
=\sum_b\alpha_{i,ba}k_b+\lambda_{i,a}q,
\qquad \lambda_{i,a}=\lambda_i(k_a)\in\mathbb K.
\tag{9}
$$

Both $\alpha_{i,ba}$ and $\lambda_{i,a}$ may depend rationally on all first-layer coefficients. Applying another raw operator gives the full expression

$$
\begin{aligned}
\mathscr D_i\mathscr D_j k_a
={}&\sum_b(\mathscr D_i\alpha_{j,ba})k_b
+\sum_{b,c}\alpha_{j,ba}\alpha_{i,cb}k_c\\
&+\sum_b\alpha_{j,ba}\lambda_{i,b}q
+(\mathscr D_i\lambda_{j,a})q
+\lambda_{j,a}\mathscr D_iq.
\end{aligned}
\tag{10}
$$

The first two sums lie in $S_2K_1$. The next sum and the derivative term $(\mathscr D_i\lambda_{j,a})q$ lie in $S_1q$. In particular, differentiating the functionals does not disappear; it contributes exactly one of the terms removed by this specified quotient. The derivative of $q$ itself remains in the last term.

Let

$$
\ell_i=[\mathscr D_iq]
\in S_1K_2/(S_2K_1+S_1q),
$$

which is defined by (6). Subtract the reversed expansion (10). Raw commutativity $[\mathscr D_i,\mathscr D_j]k_a=0$ gives

$$
\boxed{\lambda_{j,a}\ell_i-\lambda_{i,a}\ell_j=0.}
\tag{11}
$$

These identities are linear in the basis coordinates, so equivalently they hold with $\lambda_j(k),\lambda_i(k)$ for every $k\in K_1$. The same separating-vector argument as in (4) now applies in the exact quotient (8). Two independent $\lambda_i$ force their corresponding $\ell_i$ to vanish, and pairing an arbitrary index with a nonzero functional forces every remaining $\ell_i$ to vanish. Therefore

$$
\boxed{
\mathscr D_iq\in S_2K_1+S_1q
\quad\text{for every }i.
}
\tag{12}
$$

No component along any other quadratic minimal generator survives. Possible coefficient derivatives of the chosen basis, the functionals, and the quadratic representative have all been retained in (9)--(10).

## Exact module closure

Define the graded submodule

$$
\mathscr M=S K_1+S q\subseteq\mathscr K.
\tag{13}
$$

Its first two pieces are $\mathscr M_1=K_1$ and $\mathscr M_2=S_1K_1+\mathbb Kq$. Equations (9) and (12) imply

$$
\boxed{\mathscr D_i\mathscr M\subseteq\mathscr M
\quad\text{for every }i.}
\tag{14}
$$

Indeed, the raw operators preserve the polynomial coefficient ring $S$ and satisfy the Leibniz rule. Applying one to an arbitrary polynomial combination of the generators in (13) therefore stays in the same submodule.

The result is independent of the representative of the distinguished quadratic line. Replacing $q$ by $q'=f q+s$ with $f\in\mathbb K^*$ and $s\in S_1K_1$ leaves (13) unchanged. The term $(\mathscr D_if)q$ lies in $S_1q$, and differentiating $s$ uses (9) and lies in $S_2K_1+S_1q$. Rational changes of the basis of $K_1$ likewise change only the retained lower terms. Thus (14) concerns the actual submodule generated by the intrinsic degree-one space and the distinguished line in $Q_2$.

This is the exact closure requested by the boundary response. It does not show that the submodule extends to a split bundle on the full coefficient projective space. In particular, a line restriction with degrees $(-1)^h$ and $-2$ does not by itself distinguish a split bundle from an Euler-type bundle. Any endpoint descent or subsequent geometric exclusion must retain that distinction and the actual coefficient family.
