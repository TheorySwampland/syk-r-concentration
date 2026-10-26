# Constant corank for the actual high odd Wick block

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual-family theorem, awaiting independent review. For every odd $q\ge5$, a nonempty open of the unrestricted two-form parameter space satisfies

$$
\boxed{\qquad
\operatorname{corank}M_{q-2}(\beta)
\le4+\epsilon_q\le5,
\qquad
\epsilon_q=\binom q3\bmod2.
\qquad}
\tag{1}
$$

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, instance enumeration, or numerical rank certificate is used. This note assembles the full zero-sector result with the actual extreme-weight matching. It supersedes the earlier linear upper bound for this block.

## One actual zero-weight direction

At $\beta^0_{ij}=x_i y_j-x_j y_i$, the complete high odd radical is

$$
K=\mathbb C\beta^0\oplus W_e\oplus W_s.
$$

Retain the full first variation

$$
F_\eta
=\left.\frac{d}{dt}\right|_{t=0}\mathcal B_{\beta^0+t\eta},
\qquad
\mathcal B_\beta=J_\beta^{\mathsf T}M_1(\beta)J_\beta.
$$

The fixed congruence sign between $\mathcal B_\beta$ and $M_{q-2}(\beta)$ is immaterial. The [same-sector trace identity](20261027-high-odd-cartan-triangle.md) and [mixed derivative identity](20261027-high-odd-mixed-derivative.md) retain all moving-Jacobian contributions.

The [full zero-sector reduction](20261027-high-odd-full-zero-cartan.md) identifies its noncanonical part, after invertible source and direction rescalings, with

$$
\mathcal A=
\{X\in\operatorname{Mat}_q:
X\mathbf1=X^{\mathsf T}\mathbf1=0,\quad\operatorname{diag}X=0\}
\subset\mathfrak{sl}(\mathbf1^\perp),
$$

and its exact alternating form with a nonzero multiple of

$$
\Omega_\xi(X,Y)=\operatorname{tr}(\xi[X,Y]),
\qquad X,Y,\xi\in\mathcal A.
\tag{2}
$$

The [explicit centralizer witness](20261027-high-odd-zero-centralizer-witness.md) gives a regular actual $\xi\in\mathcal A$ for which

$$
\mathcal A\cap\mathfrak z_{\mathfrak{sl}(\mathbf1^\perp)}(\xi)
=\mathbb C\xi.
\tag{3}
$$

The ambient commutator form has radical dimension $q-2$, while $\mathcal A$ has codimension $q-1$. The restricted-radical lemma therefore bounds the corank of (2) by three. Adding the canonical source line gives full zero-weight corank at most four.

This condition defines a nonempty open in the full zero-weight direction space $(W_e)_0\oplus(W_s)_0$. The nonzero opposite-weight pairings also define nonempty opens there: the existing pure-circulation witnesses remain available in this enlarged space. Intersect these opens. The result is one actual zero-weight direction $\eta^0$ whose first variation has radical

$$
\operatorname{rad}(F_{\eta^0}|_K)=W\oplus Z,
\qquad
\dim W=3\binom q3,
\qquad
\dim Z\le4.
\tag{4}
$$

Here $W$ is the entire extreme-weight space and $Z$ has weight zero. All root and four-distinct weight sectors are nondegenerate. The opposite of an extreme weight is absent from the source, so $W$ is orthogonal to all of $K$ for this zero-weight direction.

## The retained Schur assembly

The [extreme matching theorem](20261027-high-odd-extreme-weight-matching.md) applies to any actual zero-weight direction satisfying (4); it does not require that direction to lie only in $W_s$. It constructs actual directions $\eta^1,\eta^2\in W_s$ with the following properties. On the extreme space, $F_{\eta^1}$ is the direct sum of nonzero alternating three-dimensional blocks. The residual line in each block is coupled by $F_{\eta^2}$ through independent Johnson-graph edges, giving a matching that leaves at most $\epsilon_q$ lines.

Use

$$
\eta(s,u)=\eta^0+s\eta^1+s^2u\eta^2.
\tag{5}
$$

After eliminating a nondegenerate complement to $W\oplus Z$, the exact form on $W$ is

$$
sF_{\eta^1}|_W
+s^2\bigl(uF_{\eta^2}|_W+Q\bigr)+O(s^3),
\tag{6}
$$

where $Q$ is the retained correction from the first elimination and is independent of $u$. Eliminating the nondegenerate order-$s$ part of $W$ changes its residual only at order $s^3$. The residual leading matrix is consequently

$$
s^2\bigl(uF_{\eta^2}|_R+Q|_R\bigr)+O(s^3).
\tag{7}
$$

The matching minor in $F_{\eta^2}|_R$ makes the leading determinant in (7) a nonzero polynomial in $u$. Hence generic actual values of $(s,u)$ give

$$
\operatorname{corank}(F_{\eta(s,u)}|_K)
\le\dim Z+\epsilon_q\le4+\epsilon_q.
\tag{8}
$$

Finally set

$$
\beta(t)=\beta^0+t\eta(s,u).
$$

Eliminating the complement of the old radical $K$ in the full actual block leaves

$$
tF_{\eta(s,u)}|_K+O(t^2).
$$

Its higher-order correction cannot cancel the nonzero leading minor from (8). The original coefficient matrix is polynomial in the actual parameters. Therefore the rank bound holds for generic actual $t$, and its nonzero minor defines a nonempty open in the unrestricted two-form parameter space. This proves (1).

Every coefficient in this construction is an actual body two-form. No block is replaced by an independent matrix. The new open intersects the established Jacobian-injection and highest-even-block opens in the same irreducible parameter space.

## Critical allowance and remaining block

Write $c(q)$ for the number of adjacent pairs of ones in the binary expansion of $q$. The forced total Wick floor is

$$
F_q=q+1-2^{c(q)}.
$$

The block handled here has forced minimum $2-\epsilon_q$. Thus its new upper bound costs at most $2+2\epsilon_q$ above that minimum. If all other blocks attained their respective forced minima, one common coefficient would consequently satisfy

$$
\operatorname{corank}C
\le F_q+2+2\epsilon_q
=q+3+2\epsilon_q-2^{c(q)}.
\tag{9}
$$

The parity is

$$
\epsilon_q=
\begin{cases}
0,&q\equiv1\pmod4,\\
1,&q\equiv3\pmod4.
\end{cases}
$$

When $\epsilon_q=0$, the right side of (9) is at most $q+2$. When $\epsilon_q=1$, the last two binary digits of $q$ are both one, so $2^{c(q)}\ge2$ and it is at most $q+3$. In particular, for every odd $q\ge13$, estimate (9) is compatible with the required allowance

$$
q+\lfloor\sqrt{q-4}\rfloor.
$$

This compatibility is conditional on the other block bounds. The actual first block, the second block, and the remaining unclosed Wick blocks are still independent rank problems. The present theorem closes the high odd block's previously cubic contribution to a uniform constant; it does not construct the full critical coefficient or establish a new R-charge-concentration case.
