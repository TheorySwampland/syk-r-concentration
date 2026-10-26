# Mixed separation of the entire paired source

Date: 2026-10-27. Author: Lacia research team.

Status: the mixed coefficient blocks jointly detect every nonzero paired source class at every distinct nonzero power configuration. The source need not satisfy the infinity equation. This strengthens the fixed-source continuation in the [constant-kernel theorem](20261027-diagonal-mixed-constant-kernel.md), but does not eliminate general linear polynomial kernels.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Statement

Let $s\ge1$, $n=3s+3$, $W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle$, and

$$
z_i=e_if_i,\qquad L=\sum_i z_i,\qquad D=L^s,
\qquad A=\sum_i\lambda_i z_i,\qquad \alpha=A^{s+1},
$$

where the $\lambda_i$ are pairwise distinct and nonzero. Put $T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2)$ and let $M$ be the inverse of $D:E^{2s+3}\to E^{4s+3}$. For the actual mixed coefficient write

$$
\mathcal B_{\beta,v}(u)
=\beta M(v\alpha u)+(v\alpha)M(\beta u).
\tag{1}
$$

Let $\mathcal Z$ be the coefficient space whose monomials have exactly $2s+1$ singleton pairs and one full pair, as in the [mixed block construction](20261027-diagonal-mixed-constant-kernel.md#coefficient-block). Then

$$
\boxed{
u\in(T_n)_s,\quad
\mathcal B_{\beta,v}(u)=0
\text{ for every }\beta\in\mathcal Z,\ v\in W
\quad\Longrightarrow\quad u\in\mathbb CL^s.
}
\tag{2}
$$

In particular, the combined mixed matrix $u\mapsto(\mathsf M_U^\alpha(u))_U$ is injective on $(T_n)_s/\mathbb CL^s$. Its injectivity continues to a nonempty rank-open subset of arbitrary diagonal coefficients $\alpha\in(T_n)_{s+1}$. The explicit single coefficient $\beta_0$ in the constant-kernel theorem detects these matrices simultaneously, so it also separates this whole paired source by (1) on that open.

## Sharper linear quotient lemma

The linear quotient lemma from the [universal row-radical proof](20261025-two-power-universal-row-radical.md#linear-quotient-lemma) extends by one variable:

$$
\boxed{
L_\mu:(T_m/(L_0))_r\longrightarrow(T_m/(L_0))_{r+1}
\text{ is injective if }m\ge3r+2,
}
\tag{3}
$$

where $L_0=\sum_i z_i$ and $L_\mu=\sum_i\mu_i z_i$ with distinct $\mu_i$. At $r=0$ this is immediate, since $L_\mu$ is nonzero modulo $L_0$. Assume $r\ge1$.

Use the same rational-normal-curve apolar system as in the cited proof: degree $k=r+1$, ambient dimension $N=m-2$, and multiplicities $(r^m,r+1)$ at $N+3$ points. Its untruncated curve parameter is $k_C=3r+3-m\le1$, so every multiplicity is at least $k_C$. The exceeding number is zero, because there are exactly $N+3$ points. The actual base multiplicity is $k_C^+=\max(k_C,0)$; the dimension formula uses the untruncated $k_C$.

Effectiveness follows from the cone construction there. Projection from the last point gives a rational normal curve in $\mathbb P^{m-3}$, and

$$
m-3\ge3r-1\ge2r.
$$

Hence a Hankel determinant of size $r+1$ is available. Its cone has the required degree and multiplicities. In the [Laface–Postinghel–Santana Sánchez formula](https://arxiv.org/html/2205.04184#S2.Thmtheorem2.1), the summand has upper binomial entry

$$
N+k-t(m-2r)-2a-\epsilon,\qquad \epsilon\in\{0,1\}.
$$

Every term with $t\ge1$ is zero, because $k-(m-2r)=3r+1-m<0$. For $t=0$, the nonzero terms meet the subset bound because $2a+\epsilon\le k\le N$. The same generating-function sum gives

$$
\dim(T_m/(L_0,L_\mu))_{r+1}
=b_{r+1}-b_r,
\qquad b_j=\binom mj-\binom m{j-1}.
$$

The multiplication exact sequence proves (3), at every distinct configuration.

## Explicit mixed row

The following calculation works for an arbitrary diagonal $\alpha$. For an index $i$, let $V_i$ denote the set of all pair indices other than $i$, and put

$$
u_i=u|_{V_i},\qquad
t_i=(L_{V_i}^s)^{-1}(\alpha|_{V_i}\,u_i)
\in(T_{V_i})_{s+1}.
\tag{4}
$$

The inverse exists: $|V_i|=3s+2$, and $L_{V_i}^s:(T_{V_i})_{s+1}\to(T_{V_i})_{2s+1}$ is a central Boolean Lefschetz isomorphism. Thus, for either singleton vector $v_i$ in the $i$th pair,

$$
M(v_i\alpha u)=v_i t_i.
\tag{5}
$$

Now take $U$ of size $s+2$, put $S=U^c$, and define $B_U\in(T_U)_1$ by

$$
L_U^s B_U=\alpha|_U.
\tag{6}
$$

For a singleton monomial $h_S$ and $P\in(T_U)_1$, put $\beta=h_SP$. The middle inverse in the other term of (1) is

$$
M(\beta u)=h_S R_U(u)P,
\qquad
R_U(u)P=(L_U^s)^{-1}(Pu|_U)\in(T_U)_1.
\tag{7}
$$

Choose $i\in S$ and take $v$ to be the singleton opposite to the one in $h_S$ at $i$. The unique surviving exterior component has all pairs in $U\cup\{i\}$ full and retains the singletons in $S\setminus\{i\}$. After removing its fixed nonzero orientation sign, its scalar coefficient is

$$
\boxed{
\operatorname{top}_{T_U}
P\bigl(B_Uu|_U-t_i|_U\bigr).
}
\tag{8}
$$

Indeed, the first term of (1) contributes $-\operatorname{top}(Pt_i|_U)$. For the second, commutativity of the Boolean factors and (6)–(7) give

$$
\operatorname{top}(\alpha|_U\,R_U(u)P)
=\operatorname{top}(B_U L_U^s R_U(u)P)
=\operatorname{top}(B_U P u|_U).
$$

The top pairing between $(T_U)_1$ and $(T_U)_{s+1}$ is perfect. Consequently vanishing of all mixed rows is exactly

$$
t_i|_U=B_Uu|_U
\qquad(|U|=s+2,\ i\notin U).
\tag{9}
$$

Unlike the row-syzygy case, the polynomials $t_i$ in (4) need not arise as restrictions of one companion. Formula (9) retains their actual dependence on $i$.

## Descent on each deleted pair

Return to $\alpha=A^{s+1}$ and set $\mu_i=\lambda_i^{-1}$. Equation (6) gives

$$
B_U=\lambda_U\sum_{h\in U}
\left(\sum_{j\in U}\mu_j-(s+1)\mu_h\right)z_h,
\qquad \lambda_U=\prod_{h\in U}\lambda_h.
\tag{10}
$$

Fix $i$ and a subset $S_0\subset V_i$ of size $s+1$. In (9), vary $U=S_0\sqcup\{j\}$ over $j\in V_i\setminus S_0$. Define

$$
U_{S_0}=\sum_{h\in S_0}(u_i)_{S_0\setminus\{h\}},\qquad
V_{S_0}=\sum_{h\in S_0}\mu_h(u_i)_{S_0\setminus\{h\}}.
$$

The coefficient of $z_{S_0}$ in (9), divided by $\lambda_{S_0}$, is

$$
\frac{(t_i)_{S_0}}{\lambda_{S_0}}
=\lambda_j\left[
\left(\sum_{h\in S_0}\mu_h\right)U_{S_0}-(s+1)V_{S_0}
\right]+U_{S_0}.
\tag{11}
$$

The left side is independent of $j$. Distinctness of the weights forces the bracket to vanish. This is precisely

$$
L_{V_i}N_\mu u_i=sL_{\mu,V_i}u_i.
\tag{12}
$$

There are $3s+2$ variables in $V_i$, so (3) applies at degree $s$. Reduction of (12) modulo $L_{V_i}$ gives $u_i=L_{V_i}w$. Since $N_\mu$ is a derivation, cancellation of the outer $L_{V_i}$ gives the same equation in degree $s-1$. Boolean Lefschetz permits this cancellation throughout the descent, and (3) applies in every smaller degree. Thus

$$
u_i=c_i L_{V_i}^s.
\tag{13}
$$

For two distinct indices $i,j$, restriction to their common complement identifies $c_i=c_j$, since $L_{V_i\cap V_j}^s\ne0$. Every degree-$s$ monomial omits some index, so (13) gives $u=cL^s$. This proves (2).

## Continuation and limitation

All entries of the mixed matrices on the fixed source $(T_n)_s/\mathbb CL^s$ are linear in the diagonal coefficient $\alpha$. Equation (2) therefore gives a nonempty rank-open condition on that coefficient space without adjoining the infinity equations. On this open, the full-flattening coefficient $\beta_0$ from the constant-kernel theorem detects every paired class by its mixed coefficient alone.

For a linear polynomial source $u(\tau,v)=\tau u_0+u_1(v)$, however, the actual mixed equation involves the symmetrized expression $\mathcal B_{\beta,v}(u_1(v))$ together with the infinity action on $u_0$. The row indices in (8) can then collide with the extra vector slot. The present injection of constant paired classes does not remove that compatibility or prove linear-kernel vanishing.
