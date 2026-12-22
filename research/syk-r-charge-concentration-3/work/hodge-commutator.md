# Primitive commutator and the locality obstruction to positivity

Date: 2026-10-28. Status: the identities and trace theorem below have complete derivations; independent review remains pending. They concern the actual critical Boolean multiplication map. They do not prove its injectivity or settle RC.

The primitive weighted raising operator has an exact commutator with weighted deletion. However, every Frobenius quadratic test constructed from fewer than $p$ distinguished sites is trace-free on the critical source $P_p$. Thus a nonzero real test in this class cannot be positive semidefinite. This includes all the usual tests obtained by applying fewer than $p$ weighted deletions and restoring degree with powers of $L$.

## Setup

Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
L=\sum_i z_i,\qquad f=\sum_i f_i,
$$

where $f_i$ deletes $z_i$ from squarefree monomials. It is a linear operator, not a derivation of Boolean multiplication. Write $n_i=z_if_i$, and give the squarefree basis the standard positive coefficient inner product. Then $f_i^*=M_{z_i}$.

For a weight vector $w$, set

$$
W=\sum_iw_i z_i,\qquad D_w=\sum_iw_if_i,\qquad
H_w=[f,M_W]=\sum_iw_i(1-2n_i).
\tag{1}
$$

For two weight vectors $v,w$, products such as $vw$ and $w^2$ mean entrywise products. The elementary commutators are

$$
[D_v,M_W]=H_{vw},\qquad [D_v,H_w]=-2D_{vw},\qquad
[H_v,L]=-2M_V.
\tag{2}
$$

Let $P_r=\ker(f:(T_N)_r\to(T_N)_{r-1})$, and let $\pi_r$ be coefficient-orthogonal primitive projection. The actual weighted primitive raising operator is

$$
A_w^{(r)}=\pi_{r+1}M_W|_{P_r}:P_r\longrightarrow P_{r+1}.
$$

Weighted deletion carries $P_r$ into $P_{r-1}$ and is adjoint to the corresponding primitive raising operator for real weights.

## Exact primitive raising formula

Assume $m=N-2r>0$ and $x\in P_r$. The usual primitive projector, applied in degree $r+1$, is

$$
\pi_{r+1}=\sum_{j\ge0}\frac{(-1)^jL^jf^j}{j!(m)_j}.
$$

Since $fx=0$, equations (1)--(2) give

$$
f(Wx)=H_wx,\qquad f^2(Wx)=-2D_wx,\qquad f^3(Wx)=0.
$$

Consequently

$$
\boxed{
A_w^{(r)}x=Wx-\frac{L}{m}H_wx
-\frac{L^2}{m(m+1)}D_wx.}
\tag{3}
$$

At the critical parameters $N=3p-1$, put

$$
g=\pi_{p-1}(W^{p-1}),\qquad h=\pi_p(W^p).
$$

Because $W^{p-1}-g$ is divisible by $L$, its product with $W$ disappears under $\pi_p$. Formula (3) therefore gives the exact correlated-coefficient identity

$$
\boxed{
h=Wg-\frac{L}{p+1}H_wg
-\frac{L^2}{(p+1)(p+2)}D_wg.}
\tag{4}
$$

More generally, successive primitive raising produces the actual projected powers: $\pi_a(W^a)=A_w^{(a-1)}\cdots A_w^{(0)}1$.

## Raising and deletion commutator

For $x\in P_r$ and $m=N-2r>0$, the exact relation is

$$
\boxed{
D_vA_w^{(r)}x-A_w^{(r-1)}D_vx
=\pi_r\left(H_{vw}-\frac1mH_vH_w\right)x
+\frac{2}{m(m+1)}A_v^{(r-1)}D_wx.}
\tag{5}
$$

Terms through $P_{-1}$ are interpreted as zero. To prove (5), apply $D_v$ to (3) and use

$$
D_vLH_w=LH_wD_v-2LD_{vw}+H_vH_w,
$$

$$
D_vL^2=L^2D_v+2LH_v-2V.
$$

The left side $D_vA_w^{(r)}x$ is primitive because $D_v$ commutes with $f$. Apply $\pi_r$ to its expansion. Every term with a left factor $L$ vanishes, while $\pi_rWD_vx=A_w^{(r-1)}D_vx$ and $\pi_rVD_wx=A_v^{(r-1)}D_wx$. The surviving terms are exactly (5).

For real $w$, taking $v=w$ and pairing with $x$ gives the norm identity

$$
\boxed{
\|A_w^{(r)}x\|^2
-\left(1+\frac{2}{m(m+1)}\right)\|D_wx\|^2
=\langle x,H_{w^2}x\rangle-\frac1m\|H_wx\|^2.}
\tag{6}
$$

The right side is an explicit occupation-weighted variance expression. It is not asserted to be nonnegative. In particular $H_{w^2}$ has both positive and negative diagonal entries on the full Boolean degree space. Formula (6) alone is not a coercive estimate for the critical multiplier $h$.

## Primitive marginal vanishing

Write $h=\sum_{|I|=p}h_Iz_I\in P_p$. For every subset $A$ with $|A|<p$,

$$
\boxed{\sum_{I\supseteq A}h_I=0.}
\tag{7}
$$

Indeed, this sum multiplied by $(p-|A|)!$ is the $z_A$ coefficient of $f^{p-|A|}h$, which vanishes because $fh=0$.

If $S$ has cardinality less than $p$, inclusion-exclusion strengthens (7) to every exact intersection pattern:

$$
\boxed{\sum_{I:\,I\cap S=A}h_I=0
\qquad(A\subseteq S).}
\tag{8}
$$

The left side is $\sum_{B\subseteq S\setminus A}(-1)^{|B|}\sum_{I\supseteq A\cup B}h_I$, and every inner sum is covered by (7).

## Trace theorem for bounded site tests

Now set $N=3p-1$, $p\ge2$, and write $\operatorname{top}$ for extraction of $z_1\cdots z_N$. For any linear map

$$
J:P_p\longrightarrow (T_N)_{p-1},
$$

define the symmetric Frobenius form

$$
B_{h,J}(x,y)=\frac12\operatorname{top}
\bigl(h(xJy+yJx)\bigr),\qquad x,y\in P_p.
\tag{9}
$$

The coefficient inner product identifies this form with a symmetric endomorphism of $P_p$.

**Theorem.** Suppose $J$ commutes with every permutation fixing a subset $S$ pointwise, where $|S|<p$. Then

$$
\boxed{\operatorname{tr}B_{h,J}=0\qquad\text{for every }h\in P_p.}
\tag{10}
$$

The same conclusion holds for a linear combination of such maps, with possibly different distinguished subsets.

**Proof.** Choose a real coefficient-orthonormal basis $x_\alpha$ of $P_p$. The trace is

$$
\operatorname{tr}B_{h,J}=\operatorname{top}(hR_J),\qquad
R_J=\sum_\alpha x_\alpha Jx_\alpha\in(T_N)_{2p-1}.
$$

The tensor defining $R_J$ is independent of the orthonormal basis. Since $J$ is equivariant under permutations of the complement of $S$, $R_J$ is invariant under those permutations. Its coefficient paired with $z_I$ therefore depends only on $I\cap S$. Grouping the trace sum by this intersection and applying (8) proves zero. Linearity proves the final assertion. $\square$

For real $h,J$, a nonzero form satisfying (10) is indefinite. In particular it cannot be positive semidefinite, since a positive semidefinite real symmetric matrix of trace zero is zero.

The theorem applies to all the mixed lowering tests

$$
\boxed{
J=L^{k-1}D_{w_1}\cdots D_{w_k}|_{P_p},
\qquad 1\le k\le p-1.}
\tag{11}
$$

Indeed, expand the deletion product. Repeated sites vanish, so each term is a scalar times $L^{k-1}\prod_{i\in S}f_i$ with $|S|=k$. Each such map commutes with permutations outside $S$. The weights can be arbitrary and correlated with $h$; (10) holds pointwise and therefore remains valid for the actual $h=\pi_p(W^p)$.

The proof also permits equivariant Boolean operators inserted between the distinguished site operators, as long as the total number of distinguished sites stays below $p$ and the total degree shift is minus one. Thus taking more complicated sums of the low-order tests in (11) does not remove the trace obstruction.

## The first derivative test is nonzero and indefinite generically

For $J=D_w$, denote (9) by $Q_{h,w}$. Equation (10) proves trace zero for every primitive $h$ and every $w$, including nongeneric values. Nonzero forms in this family do occur uniformly for the actual projected-power coefficient.

Use the standard two-cluster witness $|C|=p$, $|D|=2p-1$, with $W=L_C$. The actual normalized primitive power has coefficients

$$
h=\lambda_p\sum_{u=0}^p(-1)^u\binom{p+u-1}{u}L_C^uL_D^{p-u},
\qquad \operatorname{sgn}\lambda_p=(-1)^p.
$$

This is the pinned [balanced Frobenius witness](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/projected-power-balanced-frobenius.md). On a separate primitive pair $(i,j)$, set $A=p-2i$, $B=2p-1-2j$, and $t=p-i-j$. Its global primitive lift exists for $0\le t\le\min(A,B)$ and has coefficients of alternating sign $(-1)^v$. Weighted deletion obeys

$$
f_CK_t=-t(B-t+1)K_{t-1}.
$$

For $t\ge1$, all surviving terms in $\operatorname{top}(hK_tf_CK_t)$ have sign $(-1)^{i+j+1}$. There is a nonzero term with the multiplier's $C$ power equal to $A$ and both source $C$ powers zero. Consequently $Q_{h,w}$ is nondegenerate on each pair type with $t\ge1$, with sign

$$
\boxed{\operatorname{sgn}Q_{h,w}|_{(i,j)}=(-1)^{i+j+1}.}
\tag{12}
$$

The $t=0$ types are killed by $f_C$. The admissible types $(i,j)=(0,p-1)$ and $(0,p-2)$ have $t=1,2$ and opposite signs. Their multiplicities are positive for every $p\ge2$. Thus the first derivative form is nonzero and indefinite at this uniform witness, and remains indefinite under sufficiently small real perturbations, including perturbations to distinct weights.

Adding a common constant to all weights does not change $h$ and does not change $D_w$ on $P_p$. Therefore these open real examples may also be chosen with all weights positive. Positivity of the weights does not repair this test. This does not assert that $Q_{h(w),w}$ is nonzero at every nonconstant real configuration.

## What the kernel condition supplies

If $x\in P_p$ satisfies $hx=0$, then every test (9) obeys

$$
B_{h,J}(x,x)=0.
\tag{13}
$$

This makes $x$ isotropic for the test. It does not make $x$ a radical vector: the off-diagonal value is generally $\tfrac12\operatorname{top}(hyJx)$. Nondegeneracy of an indefinite test therefore does not imply that $x=0$.

For weighted deletion, the exact obstruction to preserving the multiplier kernel is

$$
hD_vx=-[D_v,M_h]x\qquad(hx=0).
\tag{14}
$$

A proof that the right side vanishes for every weighted direction on a hypothetical generic kernel would be sufficient: the inherited ambient multiplication theorem makes $h:(T_N)_{p-1}\to(T_N)_{2p-1}$ injective on a nonempty generic coefficient open, so (14) would force all $D_vx=0$, hence $x=0$. Neither (5), (6), nor the trace theorem proves this preservation property.

The completed contribution is the exact primitive commutator and norm identity, together with the general locality obstruction (10)--(11). The critical kernel remains unresolved. A successful positivity or flat-connection mechanism must use additional structure beyond these low-order Frobenius tests and must retain the commutator in (14).
