# Body-quotient isotropy forces an exponential second-block kernel

Date: 2026-10-27. Author: Lacia research team. Status: a decisive uniform obstruction for the entire common-factor free-row family, awaiting independent review.

The [unit entry](../ENTRY.md) was reread in full. This note concerns the full actual second-compound map, not a restricted bilinear form or a compressed Schur block. No finite instance, enumeration, numerical rank calculation, or review of an unchanged result is used.

Let $q=2m+1\ge5$, let $\dim A=q$, $\dim B=2q$, and let $\beta\in\Lambda^2A^*\otimes\Lambda^2B$ be an arbitrary actual skew two-form matrix. The second Wick block is the square map, after body Poincaré duality,
\[
\operatorname{Comp}_2(\beta):
\Lambda^2A\otimes\Lambda^{q-2}B
\longrightarrow
\Lambda^2A^*\otimes\Lambda^{q+2}B.
\tag{1}
\]

## Intrinsic quotient-isotropy theorem

Suppose there are a nonzero body vector $\ell\in B$ and a carrier subspace $E\subset A$ with
\[
\dim E=m+1,
\qquad
\beta(E,E)\subset\ell\wedge B.
\tag{2}
\]
Then the full actual block satisfies
\[
\boxed{\qquad
\operatorname{corank}M_2(\beta)
\ge
\frac{m}{2m-1}\binom{4m+1}{2m-2}
=\frac{q-1}{2(q-2)}\binom{2q-1}{q-3}.
\qquad}
\tag{3}
\]
No core nondegeneracy, positivity, pencil structure, or condition on the remaining entries is required.

To prove this, put $\overline B=B/\mathbb C\ell$ and let $\overline\beta$ denote the induced two-form matrix. Condition (2) says exactly that $E$ is isotropic for $\overline\beta$. Hence
\[
\overline\beta(E)\subset E^\circ\otimes\Lambda^2\overline B,
\qquad
E^\circ=\{\varphi\in A^*:\varphi|_E=0\},
\qquad \dim E^\circ=m.
\tag{4}
\]
Taking the second compound preserves this literal image inclusion:
\[
\operatorname{Comp}_2(\overline\beta)(\Lambda^2E)
\subset\Lambda^2E^\circ\otimes\Lambda^4\overline B.
\]

Saturation by $\ell$ identifies $\Lambda^k\overline B$ injectively with $\ell\wedge\Lambda^k\overline B\subset\Lambda^{k+1}B$. This is independent of the lift to $B$. Multiplying a saturated source by an entry of $\beta$ uses only that entry modulo $\ell$. Therefore (1) maps the actual source subspace
\[
\mathcal U
=\Lambda^2E\otimes
\bigl(\ell\wedge\Lambda^{q-3}\overline B\bigr)
\]
into the actual target subspace
\[
\mathcal V
=\Lambda^2E^\circ\otimes
\bigl(\ell\wedge\Lambda^{q+1}\overline B\bigr).
\tag{5}
\]
In particular, a kernel obtained from this rectangular map is a kernel of the full map (1); no orthogonal-compression assertion is being substituted for that fact.

Since $\dim\overline B=2q-1=4m+1$, its source and target dimensions are
\[
\begin{aligned}
\dim\mathcal U
&=\binom{m+1}{2}\binom{4m+1}{2m-2},\\
\dim\mathcal V
&=\binom m2\binom{4m+1}{2m+2}
=\binom m2\binom{4m+1}{2m-1}.
\end{aligned}
\]
Using
\[
\binom{4m+1}{2m-1}
=\frac{2m+3}{2m-1}\binom{4m+1}{2m-2},
\]
their difference is
\[
\dim\mathcal U-\dim\mathcal V
=\frac m2\left[(m+1)-(m-1)\frac{2m+3}{2m-1}\right]
\binom{4m+1}{2m-2}
=\frac m{2m-1}\binom{4m+1}{2m-2}>0.
\]
The kernel of the restriction in (5) has at least this dimension, proving (3).

## Application to every shared linear factor

Consider the actual split-core family
\[
\beta=\begin{pmatrix}K&v\\-v^{\mathsf T}&0\end{pmatrix},
\qquad
K=\operatorname{diag}(J\omega_1,\ldots,J\omega_m),
\qquad
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
\tag{6}
\]
The core two-forms $\omega_i$ are arbitrary. Let its free entries satisfy only
\[
v_{i,+}=\ell\wedge u_i,
\qquad u_i\in B,
\qquad
v_{i,-}=g_i\in\Lambda^2B
\tag{7}
\]
for one common nonzero $\ell$. The forms $u_i$ need not be equal, and the $g_i$ are completely unrestricted.

Take
\[
E=\operatorname{span}(a_{1,+},\ldots,a_{m,+},a_q).
\]
Its dimension is $m+1$. The core has no plus-to-plus entries, and every plus-to-$a_q$ entry vanishes modulo $\ell$. Thus (2) holds, and (3) applies to every coefficient in (6)--(7).

This includes the compatible family with every first entry equal to $f=x_1x_2$, by taking $\ell=x_1$. It also includes all simultaneous activations $v_{i,-}=\tau g_i$, with arbitrary independent second entries and arbitrary nonzero $\tau$. Changing the core forms cannot remove the obstruction, because (2) does not constrain them.

## Size and critical consequence

The bound is exponential in $q$. For example, selecting one element from each of $q-3$ disjoint pairs among $2q-1$ body indices gives
\[
\binom{2q-1}{q-3}\ge2^{q-3},
\]
so (3) is at least $2^{q-4}$.

It exceeds the current critical allowance uniformly for every odd $q\ge5$. Indeed, $2\le q-3\le q-1$ lies on the increasing half of the binomial row, so
\[
\frac{q-1}{2(q-2)}\binom{2q-1}{q-3}
>\frac12\binom{2q-1}{2}
=\frac{(2q-1)(q-1)}2
\ge4q-2
>q+\lfloor\sqrt{q-4}\rfloor.
\tag{8}
\]
Since the second Wick block is an actual direct summand, every coefficient in (6)--(7) fails the total-corank target, regardless of its other blocks.

The [simultaneous normal minor](20261027-second-wick-many-row-normal-minor.md) remains a valid rank increase from its chosen base point. There is no contradiction: the activated family can gain that rank while retaining the much larger kernel forced by (3). Likewise, zero common kernel across a larger free-row parameter space does not preclude these individual kernels inside the shared-factor subfamily.

The decisive condition to escape is the quotient isotropy (2). In the split-core construction, varying only the second entries or the core forms while the first entries retain one common linear body factor cannot produce a critical witness. A new family must break this structure; the present result does not claim an obstruction for arbitrary fully independent first entries without a shared factor.
