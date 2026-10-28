# The descended source and the explicit current product image

Date: 2026-10-28. Status: the literal special-source intersection, its weighted skew constraint, the closed ordinary primitives, and the redundancy of the endpoint detector below are proved. Uniform exclusion of the full descended intersection is not proved. The unit entry was reread in full; no finite parameter enumeration or numerical rank calculation was made.

The full ordinary presentation in [koszul-current-presentation.md](koszul-current-presentation.md) and the critical torsion containment in [koszul-critical-relation.md](koszul-critical-relation.md) are accepted inputs. The general first-coefficient colon problem is not rederived here. This note keeps the actual symmetric source and all ordinary and normalization corrections.

## The complete special source

Let $R=\mathbb C[a_0,\ldots,a_n]$, let $b_r=\sum_{i+j=r}a_i a_j$, and use the ordinary Koszul differential $de_r=b_r$. For a homogeneous coefficient source $Q(g_0,\ldots,g_{n+1})$ of degree $n$, retain

$$
Q(G(a,x))=\sum_{r=0}^{n}f_r(a)x^r,
\qquad G_j=a_j-xa_{j-1},\quad a_{-1}=a_{n+1}=0,
$$

$$
c_r=\frac{(-1)^rf_r}{\binom{2n}{r}},\qquad
z_Q=\sum_{r=0}^{n}c_re_r.
\tag{1}
$$

The actual row condition is $dz_Q=0$. Under the all-$h$ zero-lift premise, the source satisfies $Q\in J_G=(\beta_0,\ldots,\beta_n)$, where $\beta_l=\sum_{i+j=l}g_i g_j$. Its complete quadratic representative and coefficient matrix $c=A_Qb$ remain those in [descended-conductor-faithfulness.md](descended-conductor-faithfulness.md); no presentation of $Q$ is discarded.

Define the actual current cycles and their normalized row polynomials by

$$
\mu_j=\sum_{r=0}^{j}(3r-2j)a_{j-r}e_r,
$$

$$
K_j(a,x)=\sum_{r=0}^{j}(3r-2j)(-1)^r
\binom{2n}{r}a_{j-r}x^r.
\tag{2}
$$

For $r<s$, put

$$
Z_{rs}(a,x)=(-1)^s\binom{2n}{s}b_r x^s
-(-1)^r\binom{2n}{r}b_s x^r.
\tag{3}
$$

This is exactly the polynomial corresponding to $d(e_r\wedge e_s)$ under the normalization in (1).

## Literal intersection with the product-transgression image

The accepted critical torsion containment says that an all-$h$ candidate has ordinary class in the actual image of

$$
\tau_{ij}=a_0(i a_i\mu_j-j a_j\mu_i),
\qquad2\le i<j\le n.
$$

Therefore every such candidate must satisfy the complete polynomial identity

$$
\boxed{\begin{aligned}
Q(G(a,x))={}&a_0\sum_{2\le i<j\le n}
F_{ij}(a)\bigl(i a_i K_j(a,x)-j a_j K_i(a,x)\bigr)\\
&+\sum_{0\le r<s\le n}p_{rs}(a)Z_{rs}(a,x),
\end{aligned}}
\tag{4}
$$

where

$$
\deg F_{ij}=n-3,\qquad\deg p_{rs}=n-2.
$$

Conversely, (4) says precisely that the ordinary class of $z_Q$ belongs to that product image. It does not assert that the image is torsion, and it does not assert the restricted all-$h$ condition. The second line of (4) is a full ordinary boundary contribution and is essential.

The product term also has a coordinate-free literal expression. If $\iota_0$ contracts the exterior generator $e_0$, then

$$
\boxed{\tau_{ij}=-\frac{a_0}{2}\iota_0(\mu_i\wedge\mu_j).}
\tag{5}
$$

This follows from $(\mu_i)_0=-2i a_i$. In particular its $e_0$ coefficient is zero, before any boundary quotient.

## The exact weighted skew constraint

Write the product-current coefficient vector in (4) as $v=(v_1,\ldots,v_n)$, so its cycle is $\sum_jv_j\mu_j$. Extending $F_{ij}$ skew-symmetrically and setting its entries involving index one to zero gives

$$
\boxed{v_j=a_0\sum_{i=2}^{n}i a_iF_{ij},\qquad v_1=0.}
\tag{6}
$$

Thus

$$
\boxed{a_0\mid v_j\text{ for every }j,\qquad
\sum_{j=2}^{n}j a_jv_j=0.}
\tag{7}
$$

These conditions characterize the literal product-current vectors of the indicated degree over $R$. Indeed, divide a vector satisfying (7) by $a_0$. It is a syzygy among the regular sequence $2a_2,3a_3,\ldots,na_n$ in the polynomial ring. Its Koszul syzygies give a skew $F_{ij}$ of degree $n-3$, proving (6). Empty negative-degree families are interpreted as zero.

This characterization does not pass to a quotient by replacing actual ordinary relations with arbitrary relations among the $a_j$. It is applied to the literal coefficients in (4), while the ordinary boundary in that equation is retained separately.

## Complete ordinary correction from the full current presentation

For a row-killed source, finite BGK generation supplies an actual decomposition

$$
z_Q=\sum_{j=1}^{n}u_j\mu_j+d p^{(0)},
\qquad\deg u_j=n-1,\qquad\deg p^{(0)}_{rs}=n-2.
\tag{8}
$$

The full current presentation makes membership in the product image exact: it is equivalent to the existence of a vector $v$ satisfying (6), together with

$$
\boxed{u-v=\sum_{w=1}^{n}\alpha_w P_w
+\sum_{w=3}^{n+1}\beta_w Q_w
+\sum_{r=0}^{n}b_r W_r,}
\tag{9}
$$

where $W_r$ is an $n$-component vector, $\deg\alpha_w=\deg\beta_w=n-2$, and its components have $\deg W_{rj}=n-3$. The symbols $P_w,Q_w$ here are the complete relation vectors of the accepted current presentation, not the source polynomial $Q$.

There are particularly simple closed primitives for those relation vectors:

$$
\boxed{\pi_w=\sum_{\substack{r<s\le n\\r+s=w}}(s-r)e_r\wedge e_s,
\qquad d\pi_w=\sum_{i+j=w}a_i\mu_j,\quad w\le n,}
\tag{10}
$$

$$
\boxed{\sigma_w=\frac12\sum_{\substack{r<s\le n\\r+s=w}}
rs(s-r)e_r\wedge e_s,
\qquad d\sigma_w=\sum_{i+j=w}i(w-2i)a_i\mu_j,
\quad3\le w\le n+1.}
\tag{11}
$$

For (10), the coefficient of $e_r\wedge e_s$ in $[E\Theta E]_w$ is $s-r$. For (11), the coefficient in the accepted primitive $[E\Theta^3E+\tfrac32(\Theta E)(\Theta^2E)-w^2E\Theta E]_w$ is

$$
(s^3-r^3)+\tfrac32rs(s-r)-w^2(s-r)=\tfrac12rs(s-r).
$$

The factor $r$ removes the unretained index-zero endpoint at $w=n+1$, so (11) includes the last actual current relation without extending the Koszul sequence.

Equations (8)–(11) give the literal ordinary primitive in (4):

$$
\boxed{p=p^{(0)}+\sum_w\alpha_w\pi_w+\sum_w\beta_w\sigma_w
+\sum_{r,j}W_{rj}\,e_r\wedge\mu_j.}
\tag{12}
$$

Every coefficient has degree $n-2$. Since $d(e_r\wedge\mu_j)=b_r\mu_j$, equation (12) proves $z_Q=\sum_jv_j\mu_j+dp$ with all current corrections present. Different BGK decompositions in (8) lead to the same ordinary membership test through the complete relation module in (9).

## The endpoint detector adds only the constant component

The product term has zero $e_0$ coefficient. Thus (4) forces

$$
c_0=Q(a_0,\ldots,a_n,0)\in(b_1,\ldots,b_n).
\tag{13}
$$

On the complete remaining source $Q\in(J_G)_n$, this condition excludes exactly one coefficient direction and is otherwise redundant. Namely,

$$
\boxed{\operatorname{im}\left((J_G)_n\longrightarrow
\mathbb C[g_0,\ldots,g_{n+1}]/(g_{n+1},\beta_1,\ldots,\beta_n)\right)
=\mathbb C\,g_0^n.}
\tag{14}
$$

For the proof, the actual square-current identity gives, for $1\le j\le n$,

$$
\boxed{\beta_0g_j=\frac1{2j}
\sum_{k=1}^{j}(3k-2j)g_{j-k}\beta_k.}
\tag{15}
$$

It follows either by expanding $A(A^2)'-2A'A^2=0$, or directly from the BGK coefficient relation including its $k=0$ term. Modulo the ideal in (14), every $\beta_0R_0$ reduces to its pure $g_0^n$ term; all the other generators of $J_G$ already vanish. The class of $g_0^n$ is nonzero, as is seen by setting every positive-index $g_j$ to zero. This proves (14).

Every positive-root-weight component of $(J_G)_n$ therefore satisfies (13) automatically. The remaining root-weight-zero source is the constant root polynomial, whose actual moment image is nonzero. Thus an endpoint projection alone cannot exclude a new descended row kernel. The interior coefficients and the complete ordinary primitive in (4) must be used.

## Retaining every multiplier and normalization repair

Once (4) is fixed, the ordinary boundary condition for a multiplier $h\in R_n$ is exactly

$$
\boxed{hv\in I R^n+\langle P_w,Q_w\rangle_R,
\qquad I=(b_0,\ldots,b_n).}
\tag{16}
$$

This follows from the full current presentation and does not assume that every vector (6) is torsion. If (16) holds for every $h$, choose its relation coefficients linearly in $h$. Their degrees are $2n-2$ for the coefficients of $P_w,Q_w$ and $2n-3$ for the coefficients of $b_r u_j$.

Using the same fixed primitives (10)–(11), write these coefficients as $\alpha_{h,w},\beta_{h,w},W_{h,rj}$ and set

$$
\boxed{p_h=hp+\sum_w\alpha_{h,w}\pi_w+\sum_w\beta_{h,w}\sigma_w
+\sum_{r,j}W_{h,rj}\,e_r\wedge\mu_j.}
\tag{17}
$$

Then $dp_h=hz_Q$ literally, and every coefficient of $p_h$ has degree $2n-2$. This retains the contribution $hp$ of the ordinary boundary in (4). An ordinary boundary is not declared invisible to the normalized lift.

The complete restricted test is now applied coefficientwise to (17): take

$$
\left[\alpha_n^{-1}(b_0p_{h,rs})\right]\pmod{B_0}
\in\mathcal J_1
$$

and retain the full quotient by the jet differential from $\mathcal J_2\otimes\Lambda^3E_0$ and by the ordinary two-cycle image of $\operatorname{Tor}_2(S/L,R^{(2)})$. These are exactly the maps and ambiguities of [normalization-jet-complex.md](normalization-jet-complex.md). All expressions are tied to the same source $Q$, the same current vector $v$, and the same polynomial multiplier $h$.

## Remaining special-source intersection

The all-lift problem has therefore been narrowed to a literal simultaneous system: the symmetric incidence identity (4), the weighted skew condition (7), the complete ordinary relation test (16) for every multiplier, and the corrected normalization class of (17). This uses the full product-transgression image rather than a selected generator.

No proof has been obtained that the only descended solution of that system is $Q=0$, and no nonzero solution has been constructed. The endpoint calculation (14) shows why the most immediate projection of the product image cannot close the problem. General current-module saturation remains a separate task; its unresolved vanishing is not assumed here.

The separate implication from an ordinary row kernel to vanishing of every corrected normal response is also unchanged. No full rectangle or RC conclusion is claimed.
