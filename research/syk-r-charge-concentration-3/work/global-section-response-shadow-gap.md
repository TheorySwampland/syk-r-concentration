# A sharp small-rank gap for the full coefficient response

Date: 2026-10-28. Status: the uniform graded exterior-shadow inequality and its actual first-compatible-kernel consequences are proved. They bound the coefficient-response rank over an interval of first-obstruction ranks, independently of the number of line generators. No full Cartan closure or universal RC conclusion is claimed.

The unit [entry](../ENTRY.md) was read in full. The argument uses the full actual coefficient and omitted spaces and the accepted exact contraction-shadow identification. It contains no finite parameter instance or numerical exterior rank certificate.

## Actual graded dual space

Put $p=2s\ge4$, $\dim W=3p+2$, and retain the actual spaces and coefficient response from [joint-column-separation.md](joint-column-separation.md). For $k=xu_0+yu_1\in K_1$, write

$$
\Gamma_k:\mathcal A\longrightarrow\mathcal R,
\qquad
\Gamma_k(\theta)=[(F_\theta u_0,F_\theta u_1)],
\qquad r_k=\operatorname{rank}\Gamma_k.
$$

The coefficient-dual image is a subspace of the raw graded exterior space

$$
\mathcal L_k\subseteq
\Lambda^pW^*\oplus(\Lambda^{p+1}W^*)^{\oplus2}
\oplus\Lambda^{p+2}W^*.
\tag{1}
$$

Any ineffective coefficient relations are annihilated already in this image. They are not removed by replacing the actual quotient.

The exact first free response satisfies

$$
\boxed{
\operatorname{rank}\widehat E_k
=\dim\operatorname{span}\{\iota_v\ell:
v\in W,\ \ell\in\mathcal L_k\}.
}
\tag{2}
$$

The same vector contracts all four components; separate component ranks are not added without an independence argument.

## Exterior encoding and a two-space overlap count

Introduce two formal covectors $e,f$ and set $\widetilde W^*=W^*\oplus\mathbf ke\oplus\mathbf kf$. Encode the four summands in (1) by

$$
(\ell_a,\ell_b,\ell_c,\ell_d)
\longmapsto ef\ell_a+e\ell_b+f\ell_c+\ell_d
\in\Lambda^{p+2}\widetilde W^*.
\tag{3}
$$

This is a vector-space isomorphism. Contraction by $v\in W$ agrees with the original graded contraction, up to fixed signs in the odd slots. Thus its image dimension is unchanged.

Let $L$ be any $t$-dimensional subspace of the encoded space. Choose a diagonal one-parameter subgroup on a fixed basis of $\widetilde W^*$ with distinct weights on its degree-$(p+2)$ monomials. The limiting point of $L$ in the Grassmannian is a coordinate subspace spanned by $t$ distinct monomials. For example, distinct subset-sum weights can be chosen successively; the limit is given by the corresponding pivot monomials.

The diagonal transformations preserve $W$ and the two auxiliary lines. Hence the dimension of the $W$-contraction shadow is unchanged along the nonzero parameter and cannot increase at the limit. It suffices to bound the coordinate shadow.

Every degree-$(p+2)$ monomial contains at least $p$ basis covectors from $W^*$, since there are only two auxiliary covectors. It therefore has at least $p$ distinct nonzero $W$-contraction monomials. Two distinct monomials can share at most one contraction monomial: a common degree-$(p+1)$ deletion must be their common support, and two different such deletions would force the original supports to coincide.

For finite sets $A_i$, one has $|\bigcup A_i|\ge\sum|A_i|-\sum_{i<j}|A_i\cap A_j|$. Applying this to the deletion sets gives the parameter-uniform bound

$$
\boxed{
\dim\operatorname{span}\{\iota_v\ell:v\in W,\ell\in L\}
\ge tp-\binom t2.
}
\tag{4}
$$

This is an abstract degeneration and monomial support count in every dimension. No physical instance is enumerated and no exterior matrix is assembled.

## Sharp response-rank inequality

**Theorem.** For every actual line kernel $k$, every integer $1\le t\le r_k$ satisfies

$$
\boxed{\operatorname{rank}\widehat E_k\ge tp-\binom t2.}
\tag{5}
$$

In particular, with $t_0=\min\{r_k,p+1\}$,

$$
\boxed{\operatorname{rank}\widehat E_k
\ge t_0p-\binom{t_0}2.}
\tag{6}
$$

**Proof.** Apply (4) to any $t$-dimensional subspace of $\mathcal L_k$, then use (2). The function on the right increases through $t=p$ and has the same value at $t=p+1$, giving (6). $\square$

For $1\le t\le p+1$, the bound is sharp as a statement about graded exterior subspaces. Take a fixed $(p+1)$-dimensional $U\subset W^*$ and choose $t$ distinct degree-$p$ coordinate monomials in $U$, all in the critical slot. Each has $p$ deletions; any pair shares one deletion, and no three share a deletion. Their shadow dimension is exactly $tp-\binom t2$. This sharp exterior model is not asserted to be the response of an actual generic pencil kernel.

The first two nontrivial consequences are

$$
\boxed{
r_k\ge2\Longrightarrow\operatorname{rank}\widehat E_k\ge2p-1,
\qquad
r_k\ge3\Longrightarrow\operatorname{rank}\widehat E_k\ge3p-3.
}
\tag{7}
$$

Thus the jump from one to two coefficient-response directions costs almost another $p$ omitted directions. This improves the earlier general trace estimate specifically in the small-response-rank range.

## Consequence at the actual first-compatible kernel

Let $\Phi_\tau=c+E_\tau:K_1\to V$ be the complete affine first obstruction and let its generic rank be $R$. At any point $\tau$ of its maximal-rank open, the constant-rank derivative identity gives

$$
\operatorname{im}\widehat E_k\subseteq\operatorname{im}\Phi_\tau
\quad(k\in\ker\Phi_\tau).
\tag{8}
$$

This is the corrected compatible matrix, with its actual constant term retained. Combining (5) and (8) proves the uniform stratum restriction

$$
\boxed{
R<jp-\binom j2
\quad\Longrightarrow\quad
\operatorname{rank}\Gamma_k\le j-1
\quad\text{for every }k\in\ker\Phi_\tau,
}
\tag{9}
$$

for $2\le j\le p+1$. In particular,

$$
\boxed{
R\le2p-2
\quad\Longrightarrow\quad
\operatorname{rank}\Gamma_k\le1
\quad(k\in\ker\Phi_\tau).
}
\tag{10}
$$

There is no restriction on $h=\dim K_1$ in this assertion. At each such generic omitted point, the image of the entire linear first-compatible space under $k\mapsto\Gamma_k$ is a linear matrix space of rank at most one. If it is nonzero, the elementary rank-one-space lemma therefore gives either a common response output or a common coefficient functional on that first-compatible space. These common factors may depend on $\tau$; their descent to fixed coefficient data is not asserted.

Similarly, $R<3p-3$ forces pointwise coefficient-response rank at most two. Higher values of $j$ in (9) give an explicit hierarchy of possible response strata before any Cartan calculation.

This mechanism applies to the actual quotient and all four coefficient slots. It supplies a quantitative constraint for a higher-response analysis; it does not itself produce the coefficient-linear derivation family or the common response factorization required by the generalized active-carrier theorem.
