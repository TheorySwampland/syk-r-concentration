# Exact current straightening and its dominance boundary

Date: 2026-10-28. Status: the full normal-order formula, positive set-partition integral, exact top block, and two-sided dominance statement below are proved. They retain the actual operator and its finite quotient. No all-degree determinant theorem is obtained.

The unit entry was reread in full. The accepted [current-operator identification](gaudin-current-operator.md) and [covariant shift](gaudin-covariant-shift.md) fix the model and the actual map. No Weyl cyclicity or Hilbert-series match is used as a rank argument. There is no finite-parameter enumeration or numerical matrix calculation.

## Exact normal ordering before finite straightening

Retain $N=3p-1$ and the multiplication currents $E_i$, with

$$
\mathcal J=\sum_{i,j\ge1}E_{i+j}
\partial_{E_i}\partial_{E_j}.
$$

The accepted actual map is

$$
\overline A_h=
\frac{(-1)^p}{(p-1)!}\,
\pi_pF_0^{p-1}M_{\mathscr H_p},
$$

where

$$
\mathscr H_p
=p!\sum_{\lambda\vdash p}
\frac{E_0^{p-\ell(\lambda)}E_\lambda}
{(p+1)_{p-\ell(\lambda)}
\prod_i m_i(\lambda)!}.
$$

The target is identified with the actual quotient by $E_0$. Write an input monomial as

$$
\beta=E_0^aP_+,\qquad
P_+=E_{i_1}\cdots E_{i_b},\quad i_j\ge1,\qquad
a+b=p-1.
$$

All formulas below first give a polynomial in positive currents. That polynomial must still be mapped through the finite local-Weyl relations.

For a positive-current polynomial $P$ of Boolean degree $2p-1-A$, the exact lowering identity implies

$$
\boxed{
F_0^{p-1}(E_0^AP)\bmod E_0
=
\begin{cases}
(-1)^{p-1-A}\dfrac{(p-1)!\,A!}{(p-1-A)!}
\mathcal J^{p-1-A}P,&0\le A\le p-1,\\
0,&A\ge p.
\end{cases}}
\tag{1}
$$

One derivation uses the $\mathfrak{sl}_2$ commutation formula. In $F_0^nE_0^AP$, the term with no remaining $E_0$ has coefficient
$n_{\underline A}(h+n-2A+1)_A$ multiplying $F_0^{n-A}P$, where $h=N-2\deg P$. Here $n=p-1$ and $h=2A-p+1$, so the rising factorial is $(1)_A=A!$. On positive-current polynomials $F_0=-\mathcal J$. This proves (1).

Consequently the full normal-ordered representative of the actual map is

$$
\boxed{
\overline A_h(\beta)=
p!\sum_{\substack{\lambda\vdash p\\\ell(\lambda)\ge a+1}}
\frac{(-1)^{a+p-\ell(\lambda)+1}(a+p-\ell(\lambda))!}
{(\ell(\lambda)-a-1)!(p+1)_{p-\ell(\lambda)}
\prod_i m_i(\lambda)!}
\,
\mathcal J^{\ell(\lambda)-a-1}(E_\lambda P_+)
}
\tag{2}
$$

in the finite quotient by $E_0$. The right side is also a specified free-current polynomial before that quotient. In particular no division by the nilpotent current $E_0$ has occurred.

## A positive set-partition formula for the full free representative

Label the $p$ unit currents in the original $E_1^p$ by a set $H$ of size $p$, and label the $b$ positive input currents by a disjoint set $B$ of size $b$. Label $j\in B$ has weight $i_j$.

Let $\Pi$ run over set partitions of $H\sqcup B$ into exactly $p$ nonempty blocks. For a block $C$, put

$$
u_C=|C\cap H|,\qquad s_C=|C\cap B|,\qquad
w_C=u_C+\sum_{j\in C\cap B}i_j.
$$

Define polynomials

$$
\mathcal P_{0,s}(x)=s!\quad(s\ge1),
$$

$$
\boxed{
\mathcal P_{u,s}(x)
=u!\left.\frac{d^s}{dt^s}
\bigl[t^{s+1}(t-x)^{u-1}\bigr]\right|_{t=1}
\qquad(u\ge1).}
\tag{3}
$$

Then the entire free representative in (2) is

$$
\boxed{
\overline A_h(E_0^aP_+)
=(-1)^{p-b}\sum_{\Pi}
\omega_p(\Pi)\prod_{C\in\Pi}E_{w_C},
}
\tag{4}
$$

followed by the actual finite-current quotient, where

$$
\boxed{
\omega_p(\Pi)=
\frac{p!}{b!}\int_0^1
x^a(1-x)^b
\prod_{C\in\Pi}\mathcal P_{u_C,s_C}(x)\,dx>0.}
\tag{5}
$$

Coincident current indices cause no problem: the labelled sum automatically combines their multiplicities.

Here is a direct coefficient proof. An initial partition of $u$ unit labels into $k$ groups, with each group of size $v$ carrying weight $v!$, has total weight

$$
u!\binom{u-1}{k-1}/k!.
$$

Those group weights reproduce the coefficient of $\mathscr H_p$. If a final block contains those $k$ groups and $s$ input labels, its merge histories contribute $(k+s)!$, after the common interleaving factorial cancels the denominator in (2). If the initial $H$ partition has $p-j$ groups, its remaining scalar is

$$
(-1)^{p-b+j}\frac{(a+j)!}{(p+1)_j}.
$$

Use the exact beta integral

$$
\frac{(a+j)!}{(p+1)_j}
=\frac{p!}{b!}\int_0^1x^{a+j}(1-x)^b\,dx,
\qquad a+b=p-1.
$$

The sum over the initial groups inside one final block is

$$
u!\sum_{k=1}^u
\binom{u-1}{k-1}\frac{(k+s)!}{k!}(-x)^{u-k},
$$

which is exactly (3). A block containing only input labels contributes $s!$. This proves (4)--(5).

Positivity is literal. Leibniz expansion gives, for $u\ge1$,

$$
\mathcal P_{u,s}(x)
=
u!\sum_{j=0}^{\min(s,u-1)}
\binom sj
\frac{(s+1)!}{(j+1)!}
\frac{(u-1)!}{(u-1-j)!}
(1-x)^{u-1-j}.
\tag{6}
$$

Every coefficient is positive, and the polynomial is positive for $0<x<1$. Thus every weight (5) is strictly positive. The only common sign in (4) is $(-1)^{p-b}=(-1)^{a+1}$.

This proves positivity of the full normal-ordered free-current kernel. It does not assert positivity after finite straightening, nor a rank consequence from entrywise positivity.

## A precise failure of the natural dominance matching

There is a range in which finite relations cannot obscure a dominance calculation. At target parameter degree at most $2p-1$, every degree-$p$ current monomial is within the PBW bound $i_{\max}\le N-p=2p-1$. Moreover every PBW monomial in the source of multiplication by $E_0$ has maximum index at most that same total parameter degree. Its image is therefore an admissible target monomial containing $E_0$.

Consequently, in this range the positive-current monomials are an actual basis of the primitive quotient. Neither finite straightening nor the final quotient identifies any two of them.

For source parameter degree $d\le p-1$, the natural source-to-target partition matching is

$$
E_0^{p-1-b}E_{i_1}\cdots E_{i_b}
\quad\longleftrightarrow\quad
E_1^{p-b}E_{i_1+1}\cdots E_{i_b+1}.
\tag{7}
$$

It is a bijection of the two PBW bases in this range: subtract one from each of the $p$ positive target indices and discard zero parts.

Now suppose

$$
b\ge2,\qquad i_j\ge3,\qquad
d=\sum_j i_j\le p-1.
\tag{8}
$$

This gives a uniform family for every $p\ge7$. The output has the nonzero maximum-hook term

$$
\boxed{
[E_{d+1}E_1^{p-1}]\,\overline A_h(\beta)
=(-1)^{p-b}\,p(b+1)!(p-1-b)!.
}
\tag{9}
$$

Only the initial all-singleton $H$ partition can yield this term. All input labels and one of the $p$ unit labels must merge into its large block; the other unit labels remain singletons. Formula (5), or the merge-history count, gives (9).

It also has the nonzero term on the other side of the matched partition:

$$
\boxed{
\left[E_{i_1}\cdots E_{i_b}E_2^bE_1^{p-2b}\right]
\overline A_h(\beta)
=
(-1)^{p-b}
\frac{p!(p-b-1)!}{(p-2b)!\,b!}
\frac{(b+1)_b}{(p+1)_b}.
}
\tag{10}
$$

Condition (8) implies $2b\le p$. To obtain (10), every input label must remain in its own block: the sum of the output indices at least three is already $d$, leaving no positive unit label available for any such block. The unit labels form $b$ pairs and $p-2b$ singletons. Counting these partitions in (5) gives (10). Equivalently the alternating sum from (2) evaluates by Chu–Vandermonde to $(b+1)_b/(p+1)_b$.

Let $\lambda_*$ be the partition in (7), $\lambda_+$ the hook in (9), and $\lambda_-$ the partition in (10). Then

$$
\lambda_+\triangleright\lambda_*\triangleright\lambda_-
$$

strictly in dominance order. For the second inequality, its first $b$ partial sums differ by their indices, and the next $b$ differences decrease from $b$ to zero. The first inequality follows because all input weights are collected in the first hook part.

All three monomials lie in the relation-free quotient range proved above. Thus the actual constant block is not triangular in either dominance orientation under the natural add-one matching (7). This excludes that particular PBW triangular argument. It does not exclude a different, non-diagonal basis or a more refined elimination.

## Exact finite straightening at the top degree

The opposite boundary shows why overflow currents cannot be dropped. The top source PBW vector is

$$
\beta_{\rm top}=E_{2p}^{p-1},
$$

and the top target vector is $E_{2p-1}^p$. Every monomial in the free sum (4) for this input contains a current with index at least $2p$, because at least one final block contains an input label of weight $2p$. Thus every term exceeds the target PBW bound before straightening.

Nevertheless the actual answer is nonzero:

$$
\boxed{
\overline A_h(E_{2p}^{p-1})
=\frac{(-1)^p p!}{2p-1}\,E_{2p-1}^p.
}
\tag{11}
$$

Here is a straightening proof retaining the finite quotient. The Boolean-degree-$p$ invariant coinvariant space is the parabolic coinvariant ring on a $p$-subset, with its Schur basis in the rectangle $((2p-1)^p)$. A current monomial with index multiset $\lambda$ has subset coefficient $(\prod_jm_j(\lambda)!)m_\lambda$. The coefficient of the top Schur class is extracted by multiplying by the $p$-variable Vandermonde and selecting the staircase exponent vector

$$
(3p-2,3p-3,\ldots,2p-1).
$$

For a monomial to contribute, every one of its exponents must be at least $p$, because a Vandermonde exponent is at most $p-1$.

There are $p$ final blocks but only $p-1$ input labels. Thus at least one block contains only unit labels. To have index at least $p$, that block must contain all $p$ unit labels. There can be only one such block, and every input label must occupy its own other block. Hence only one set partition in (4) contributes to the top class. Its free-current contribution is

$$
-\frac{p\,p!}{2p-1}\,E_pE_{2p}^{p-1}.
\tag{12}
$$

Indeed $\mathcal P_{p,0}(x)=p!(1-x)^{p-1}$ and the beta integral in (5) has total exponent $2p-2$ on $1-x$.

The alternant extraction gives

$$
\int m_{(2p^{p-1},p)}=(-1)^{p-1}.
$$

There is a unique contributing Vandermonde permutation: the exponent $p$ must be paired with $p-1$ to make the smallest target exponent $2p-1$. Moving that largest Vandermonde exponent to the final position has sign $(-1)^{p-1}$. Therefore, in the top parabolic coinvariant component,

$$
E_pE_{2p}^{p-1}
=\frac{(-1)^{p-1}}p\,E_{2p-1}^p.
$$

Together with (12), this proves (11). The top target parameter degree is $p(2p-1)$, while $E_0\mathcal H_{p-1}$ has maximum degree $2p(p-1)$, so the final primitive quotient removes nothing at this degree.

The result agrees with the inherited rational-Vandermonde detection scalar. It is an exact current-straightening certificate for this block, not a new full-rank theorem.

## A positive circuit in the first finite quotient

The integral does not directly supply a positive Gram form on its monomial channels. At parameter degree $2p$, the exact finite relation is

$$
\boxed{
\sum_{\substack{i_1,\ldots,i_p\ge1\\i_1+\cdots+i_p=2p}}
E_{i_1}\cdots E_{i_p}=0
\quad\text{in }\mathcal H_p/E_0\mathcal H_{p-1}.}
\tag{13}
$$

It is the relation $[t^{2p}]E(t)^p=0$ after quotienting by $E_0$. All its coefficients are positive. Every monomial in (13) is PBW-admissible, since its maximum index is at most $p+1\le2p-1$.

This is exactly the first positive-current relation. Indeed, at parameter degree $2p$, the only source PBW monomial whose multiplication by $E_0$ exceeds the target current bound is $E_{2p}E_0^{p-2}$. All other source basis monomials map to distinct admissible target monomials containing $E_0$. The coefficient relation $[t^{2p}]E(t)^p=0$ straightens the one additional image and gives (13). Thus the positive-current subspace has precisely this one relation in that grade. Because it has at least two monomials, each individual monomial class in (13) is nonzero.

Consequently no Gram form on these nonzero monomial classes can have both positive diagonal and real nonnegative entries throughout this circuit: the squared norm of the positive linear combination in (13) would be strictly positive, although that combination is zero. In particular one cannot obtain a descended positive form by treating the positive integral channels as independent orthogonal contributions, or by keeping an entrywise nonnegative Gram matrix on them.

This does not exclude a signed, non-diagonal pairing after alternant straightening. It identifies the cancellations that such a pairing must encode. No such canonical pairing has been extracted from (5).

## Full-space boundary

Equations (2) and (4)--(6) describe the full actual operator before the mandatory finite quotient, in every parameter degree. Equation (11) shows that the finite quotient can turn a sum consisting entirely of overflow currents into a nonzero admissible vector. Equations (9)--(10) show that even in a range without any finite relation, the natural add-one PBW matching is not triangular by dominance.

The positive integral therefore supplies a concrete operator kernel, but not yet a nondegenerate pairing on the finite primitive quotient. The circuit (13) excludes a direct entrywise-nonnegative Gram descent in the current-monomial channels. A valid all-degree continuation must show that exact Grassmannian straightening converts this kernel into a nondegenerate signed pairing or a different triangular basis. No such pairing or total-positivity theorem has been established here. The unknown constant blocks, the determinant scalar, and RC remain open.
