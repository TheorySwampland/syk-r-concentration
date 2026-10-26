# Linear allowance from the root and extreme Schur lifts

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual-family theorem, awaiting independent review. For every odd $q=2m+1\ge5$, a nonempty open of the full two-form parameter space satisfies

$$
\boxed{\qquad
\operatorname{corank}M_{q-2}(\beta)\le m+4=\frac{q+7}{2}.
\qquad}
\tag{1}
$$

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, instance enumeration, or numerical rank certificate is used. This note assembles the new root and extreme deformations without changing their common coefficient or discarding a Schur correction.

## Common actual model

Use $\beta^0_{ij}=x_i y_j-x_j y_i$ and its complete high odd radical

$$
K=\mathbb C\beta^0\oplus W_e\oplus W_s.
$$

The [Cartan triangle formula](20261027-high-odd-cartan-triangle.md) gives the full first variation $F_\eta$ on $K$, including the moving-Jacobian terms. For every $\eta\in W_s$, it pairs $W_e$ only with $W_e$ and $W_s$ only with $W_s$, while $\beta^0$ remains radical.

Choose a circulation direction $c\in W_s$ in the common nonempty open from the [root and zero theorem](20261027-high-odd-root-zero-sector.md) and the [root Schur theorem](20261027-high-odd-root-schur-lift.md). Its first variation is nondegenerate on every root and four-index weight sector. Its remaining radical is

$$
W\oplus Z_s\oplus Z_e\oplus\mathbb C\beta^0,
\qquad
\dim W=3M,\quad M=\binom q3,
\qquad
\dim Z_s=m,\quad \dim Z_e\le m+1.
\tag{2}
$$

Here $W$ is the extreme-weight space, $Z_s$ is the skew centralizer of $c$ on $\mathbf1^\perp$, and $Z_e$ is the symmetric zero-sector radical. The root Schur theorem provides one fixed actual direction $\nu\in W_s$, supported on one opposite root pair, such that its quadratic Schur form on $Z_s$ has rank

$$
r_s=2\left\lfloor\frac{m-1}{2}\right\rfloor.
\tag{3}
$$

The extreme matching theorem provides actual directions $\eta^1,\eta^2\in W_s$. On $W$, the form $F_{\eta^1}$ has rank $2M$ and radical $R$ of dimension $M$. Its coefficients can be chosen so that

$$
\operatorname{rank}(F_{\eta^2}|_R)=M-\epsilon,
\qquad \epsilon=M\bmod2=m\bmod2.
\tag{4}
$$

The directions and their independently controlled Johnson edges are constructed in [the extreme matching note](20261027-high-odd-extreme-weight-matching.md).

## The combined direction

Use a single actual direction with two scalar parameters,

$$
\eta(\tau,u)
=c+\tau(\nu+\eta^1)+\tau^2u\eta^2.
\tag{5}
$$

Let $H$ be a nondegenerate complement to the radical in (2) for $F_c$. Restrict to $H\oplus W\oplus Z_s$; omitting $Z_e$ and the canonical line preserves them explicitly in the final allowance.

The order-$\tau$ block on $W$ is exactly $F_{\eta^1}|_W$. A root direction cannot pair two extreme weights, and all zero-to-extreme direct pairings vanish. Thus its rank at that order is $2M$, leaving the same residual $R$ as in (4).

After eliminating $H$, the order-$\tau^2$ block on $Z_s$ is precisely the quadratic form of rank $r_s$ in (3). The order-$\tau^2$ cross block between $Z_s$ and $W$ is zero. These assertions retain the inverse-matrix correction: the root Schur theorem computes that correction exactly. Its mixed terms vanish by weights, because a pair of selected roots sums to $0$ or twice that root, while two extreme weights cannot sum to a root. Extreme directions annihilate every zero-weight vector, since an opposite extreme weight is absent from the entire source.

Now eliminate the nondegenerate order-$\tau$ part of $W$. Its coupling to $Z_s\oplus R$ starts at order $\tau^2$, so this elimination changes their matrix only at order $\tau^3$. The resulting leading matrix on $Z_s\oplus R$ is

$$
\tau^2
\begin{pmatrix}
Q_{c,\nu}&0\\
0&uF_{\eta^2}|_R+Q_R
\end{pmatrix}
+O(\tau^3),
\tag{6}
$$

where $Q_R$ is a fixed retained Schur correction independent of $u$. The first block has the nonzero minor in (3). In the second block, a principal minor of size $M-\epsilon$ is a polynomial in $u$ with nonzero leading coefficient from (4). Therefore both minors are nonzero for generic actual $u$, and the resulting $\tau$-minor is nonzero.

It follows that generic actual values of $(\tau,u)$ give

$$
\operatorname{corank}(F_{\eta(\tau,u)}|_K)
\le 1+(m+1)+(m-r_s)+\epsilon.
\tag{7}
$$

The residual $m-r_s$ is one for odd $m$ and two for even $m$. Since $\epsilon=m\bmod2$, their sum is always two. The right side of (7) is consequently $m+4$.

## Passage to the full Wick block

Fix actual $(\tau,u)$ for which (7) holds and take

$$
\beta(t)=\beta^0+t\eta(\tau,u).
$$

Eliminating the complement of the old radical $K$ in the full high odd block leaves

$$
tF_{\eta(\tau,u)}|_K+O(t^2).
$$

Its higher-order correction cannot cancel the nonzero leading minor supplied by (7). The original coefficient matrix is polynomial in the actual parameters, so that minor is nonzero at generic actual $t$. This proves (1) on a nonempty open in the unrestricted two-form parameter space.

The construction uses the same actual $\beta$ throughout. Its open intersects the established Jacobian-injection and highest-even-block opens. The first block, the second block, and the other unclosed Wick blocks remain separate requirements; no rank assertion for them is inferred from (1).

## Total critical allowance

Let $c(q)$ count adjacent pairs of ones in the binary expansion of $q$. The total forced Wick floor is

$$
F_q=q+1-2^{c(q)},
$$

and the high odd block's forced minimum is $2-\epsilon$. If every other block attained its forced minimum, inserting (1) would give the conditional total upper bound

$$
F_q-(2-\epsilon)+(m+4)
=q+m+3+\epsilon-2^{c(q)}.
\tag{8}
$$

Thus the present high odd estimate is compatible with the required total allowance $q+\lfloor\sqrt{q-4}\rfloor$ whenever

$$
m+3+\epsilon-2^{c(q)}
\le\lfloor\sqrt{q-4}\rfloor,
\tag{9}
$$

provided those other block bounds are also proved. For the entire symbolic family $q=2^r-1$ with $r\ge4$, one has $2^{c(q)}=m+1$, $\epsilon=1$, and (8) becomes $q+3$, which satisfies the allowance. This is a conditional compatibility statement, not a witness: the necessary other-block opens have not all been established.

For general odd $q$, (8) still exceeds the allowance. The remaining same-family target is to reduce the explicit zero-sector residue further, while retaining the independent first- and second-block constraints.
