# Tangent cancellation and the first coefficient at the Schur pole

Date: 2026-10-28. Status: the tangent-normal cancellation, exact left repair, and necessary pole-nullity bound below are proved. The generic pole dimension and the full order-$\nu$ determinant coefficient remain undetermined. No full projected-power or RC conclusion is claimed.

The unit entry was reread in full on resumption from checkpoint 28623f0. The [hierarchy determinant](gaudin-hierarchy-determinant.md) and [corrected Schur operator](gaudin-hierarchy-schur.md) are accepted inputs. Their pole rank is not assumed. This note retains the full correlated coefficient and uses no finite-instance matrices or ranks.

## The actual pole family

Work in $T'=T_{3p-2}$, $p\ge2$, with old-site raising $L$, deletion $f$, and weighted operators

$$
W=\sum_{i<3p-1}a_i z_i,\qquad
f_a=\sum_i a_i f_i,\qquad S_1=\sum_i a_i.
$$

Adjoin $z=z_{3p-1}$ and set $q=z-L/p$. Retain

$$
G=\pi_{p-1}(W^{p-1}),\qquad
H=\pi_p(W^p),\qquad Q=\pi_{p-1}f(W^p),\qquad
B_0=-\frac Q{p+1}.
$$

The actual normalized pencil is

$$
A+\epsilon E=M_{qG}+\epsilon M_{H+qB_0}:
P_p(T_{3p-1})\longrightarrow T_{2p}(T_{3p-1}).
\tag{1}
$$

Its determinant has the inherited form

$$
\det(A+\epsilon E)=c_p\,\epsilon^\nu u(\epsilon),
\qquad \nu=\binom{3p-2}{p-2},\qquad u(0)\ne0,
\tag{2}
$$

over the old-weight rational field, with fixed nonzero scalar and Vandermonde factors included in the unit. The same order statement holds for the accepted $2\nu$ Schur square.

## The $qB_0$ term is tangent at first normal order

Define the parameter vector field

$$
\mathscr D_2=\sum_i a_i^2\partial_{a_i}.
$$

Literal Boolean deletion gives

$$
f(W^p)=pS_1W^{p-1}-p(p-1)W_2W^{p-2}
=p(S_1-\mathscr D_2)W^{p-1},
\qquad W_2=\sum_i a_i^2z_i.
$$

Primitive projection commutes with parameter differentiation, so

$$
\boxed{Q=p(S_1-\mathscr D_2)G,\qquad
B_0=\frac p{p+1}(\mathscr D_2-S_1)G.}
\tag{3}
$$

Let $\mathcal K=\ker A$ and $\mathcal C=\operatorname{coker}A$ over the rational old-weight field. A vector $k\in\mathcal K$ satisfies

$$
(\mathscr D_2A)k=-A(\mathscr D_2k).
$$

Parameter differentiation preserves the fixed primitive source. Because $q$ has no weight dependence, equation (3) therefore gives

$$
M_{qB_0}k=-\frac p{p+1}A(\mathscr D_2k).
$$

Equivalently, on any constant-rank generic old-weight open, a local kernel section gives the same identity by differentiation. It follows that the actual first normal is

$$
\boxed{
\mathcal N:\mathcal K\longrightarrow\mathcal C,\qquad
k\longmapsto[M_Hk].}
\tag{4}
$$

No value of $\dim\mathcal K$ is used. The explicit source correction $p\mathscr D_2k/(p+1)$ removes the $qB_0$ contribution at this one order.

This is equality of normal classes. It does not delete $B_0$ from the full pencil or from the all-order Schur expression. In particular it is compatible with, rather than a replacement for, the forced $KV_1$ correction in [the accepted Schur formula](gaudin-hierarchy-schur.md#first-corrected-normal).

## A universal pole cokernel row

Rows are identified with $\beta\in T_{p-1}(T_{3p-1})$ through the Frobenius functional

$$
\ell_\beta(y)=[z_1\cdots z_{3p-1}]\,\beta y.
$$

Put

$$
\boxed{\beta_0=L^{p-2}(L+2pz).}
\tag{5}
$$

It is a nonzero row. It annihilates multiplication by $qB$ on the primitive source for every $B\in P_{p-1}(T')$, not only $B=G$:

$$
\boxed{\ell_{\beta_0}M_{qB}=0.}
\tag{6}
$$

To prove this, write a primitive source as $k=u+qv$, with $u\in P_p(T')$ and $v\in P_{p-1}(T')$. The $z$ coefficient of $qB\,k\,\beta_0$ is $-L^{p-1}Bu$. Since $B$ has old Lefschetz length $p$,

$$
\star' L^{p-1}B=(-1)^{p-1}(p-1)!\,LB.
$$

Its coefficient pairing with the primitive $u$ vanishes. This proves (6), including its independence of $B$.

For the transverse coefficient $H$,

$$
\boxed{
\ell_{\beta_0}M_H(u+qv)
=2p(-1)^p(p-2)!\,\langle H,u\rangle.}
\tag{7}
$$

Indeed its $z$ coefficient is $2pL^{p-2}Hu-L^{p-1}Hv$. The second term is zero because the old primitive $H$ has Lefschetz length $p-2$; complementation evaluates the first term as displayed.

## An exact left repair for every $p\ge3$

For $p\ge3$ define a second actual row

$$
\boxed{\beta_1=WL^{p-3}(L+2pz).}
\tag{8}
$$

Then the full row identity is

$$
\boxed{\ell_{\beta_0}M_H+2p\,\ell_{\beta_1}M_{qG}=0.}
\tag{9}
$$

This holds on the entire primitive source, not only on its pole kernel. Its proof retains ordinary Boolean multiplication. For $k=u+qv$, the $z$ coefficient of $qGk\beta_1$ is

$$
-WL^{p-2}Gu.
$$

The $v$ contributions cancel exactly because the coefficient of $z$ in (8) is $2p$. Since $G$ has old Lefschetz length $p$,

$$
\star'(WL^{p-2}G)
=\frac{(-1)^{p-1}(p-2)!}{2}\,f_a(L^2G).
$$

The spin commutator gives

$$
f_a(L^2G)=L^2f_aG+2L(S_1-2N_a)G-2WG,
\qquad N_a=\sum_i a_i z_i f_i.
$$

Pairing with $u\in P_p(T')$ kills both terms containing $L$. Also

$$
H=\pi_p(WG),
$$

because $G-W^{p-1}$ is $L$-divisible. Consequently

$$
\ell_{\beta_1}M_{qG}(u+qv)
=-(-1)^p(p-2)!\,\langle H,u\rangle.
$$

Together with (7), this proves (9).

Equation (6) also gives $\ell_{\beta_0}M_{qB_0}=0$. Thus (9) is an exact repair for the full correlated pencil (1):

$$
\boxed{
(\ell_{\beta_0}+2p\epsilon\ell_{\beta_1})(A+\epsilon E)
=2p\epsilon^2\ell_{\beta_1}E.}
\tag{10}
$$

There is no unspecified source correction or generic replacement in (10). It is a nonzero left row section that vanishes through orders zero and one.

## A necessary bound on the true pole nullity

The row $\ell_{\beta_0}$ is a nonzero element of $\mathcal C^*$ by (6). Restricting (9) to $\mathcal K$ gives

$$
\ell_{\beta_0}M_H|_{\mathcal K}=0.
$$

Hence the actual first normal (4) has a nontrivial left kernel:

$$
\boxed{\mathcal N\text{ is never an isomorphism for }p\ge3.}
\tag{11}
$$

This conclusion does not assume the pole dimension. Let $r=\dim\mathcal K=\dim\mathcal C$ at the generic pole. If the pencil determinant is nonzero, its $r$ positive Smith exponents are at least one each. Equation (11) forces at least one exponent to be at least two, so

$$
\operatorname{ord}_{\epsilon=0}\det(A+\epsilon E)\ge r+1.
$$

Combining with the exact total order in (2) gives

$$
\boxed{c_p\ne0\ \Longrightarrow\
1\le r\le\nu-1\qquad(p\ge3).}
\tag{12}
$$

Equivalently, a future proof that the generic pole nullity is $\nu$ would force $c_p=0$, not prove its nonvanishing. The previously recorded conditional reduction to a first-normal determinant at nullity $\nu$ remains logically correct, but (11) shows that it cannot deliver a nonzero determinant in this range. A nonzero answer must involve unequal positive Smith exponents and higher corrected terms.

This is a constraint on the unknown pole dimension, not its determination. No conclusion that $c_p$ vanishes has been obtained.

## The second residual retains the other primitive component

The residual on the right of (10) is still actual:

$$
2p\,\ell_{\beta_1}E
=2p\,\ell_{\beta_1}(M_H+M_{qB_0}).
$$

For $k=u+qv$, its $H$ contribution is

$$
\ell_{\beta_1}M_Hk
=
[z_{[m]}]\left(
2pWL^{p-3}Hu-WL^{p-2}Hv
\right).
\tag{13}
$$

The final term in (13) is

$$
-(-1)^p(p-2)!\,\langle f_aH,v\rangle.
$$

It cannot be discarded by the primitive length of $H$. In contrast, the $qB_0$ contribution to this row has no $v$ term, by the same cancellation used in (9). Therefore continuing with rows of the sole form $W^jL^{p-2-j}(L+2pz)$ does not by itself repair this component. A further correlated row or Schur correction is needed.

The completed gain is the rigorous tangent cancellation (4), the full left repair (10), and the necessary bound (12). The next target is the actual second residual (13) and its higher corrections, together with a proof of the generic pole dimension. The full order-$\nu$ coefficient remains open.
