# Matching the remaining extreme weights in the high odd block

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform actual-family rank construction, awaiting independent review. For every odd $q\ge5$, a nonempty open satisfies $\operatorname{corank}M_{q-2}\le q+1+\epsilon_q$, where $\epsilon_q=\binom q3\bmod2$. The one-dimensional kernel left in each three-index block is coupled through independently controlled edges of a Johnson graph. The proof retains both successive Schur corrections inside the first variation and the final Schur correction for the actual Wick block.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, instance enumeration, or numerical rank certificate is used.

## Actual first variation

Let $q=2m+1\ge5$ and retain the actual coefficient

$$
\beta^0_{ij}=x_i y_j-x_j y_i,
\qquad
K=\operatorname{rad}M_{q-2}(\beta^0)
=\mathbb C\beta^0\oplus W_e\oplus W_s
$$

from the [first-deformation theorem](20261027-critical-high-odd-first-deformation.md). We use its congruent alternating form $\mathcal B_\beta=J_\beta^{\mathsf T}M_1(\beta)J_\beta$; the fixed block sign has no effect on rank. Write

$$
F_\eta(\delta,\varepsilon)
=\left.\frac{d}{dt}\right|_{t=0}
\mathcal B_{\beta^0+t\eta}(\delta,\varepsilon),
\qquad
\kappa_m=((m-1)!)^2\binom{2m-2}{m-1}\ne0.
\tag{1}
$$

This is the full actual derivative, including the moving-Jacobian terms. Its exact [triangle formula](20261027-high-odd-cartan-triangle.md) applies to every direction $\eta\in W_s$. In particular, its restriction to $W_s$ is the contraction of an invariant alternating three-form.

For each three-element set $T=\{a,b,c\}$, orient the three cyclic vectors

$$
u^a_T:\ (u^a_T)_{bc}=x_a y_a,
\qquad
u^b_T:\ (u^b_T)_{ca}=x_b y_b,
\qquad
u^c_T:\ (u^c_T)_{ab}=x_c y_c,
\tag{2}
$$

where $(a,b,c)$ is the increasing ordering of $T$. Every other independent coefficient is zero. Their weights are $2e_a-e_b-e_c$ and its cyclic versions. Put

$$
W_T=\langle u^a_T,u^b_T,u^c_T\rangle,
\qquad
W=\bigoplus_{|T|=3}W_T,
\qquad
M=\binom q3,
\qquad
\epsilon_q=M\bmod2.
\tag{3}
$$

The opposites of these weights are absent from the entire parameter space: a lower exterior pair cannot repeat an index. Thus $W$ is radical for the restriction to $K$ of any first variation whose direction has diagonal weight zero.

## The line left by a three-index block

Choose an actual direction

$$
\eta^1=\sum_{|T|=3}k_T,
\qquad
k_T=\sum_{a\in T}p_{T,a}u^a_T.
\tag{4}
$$

The known support calculation gives a direct sum on $W$:

$$
F_{\eta^1}|_W=\bigoplus_{|T|=3}F_{k_T}|_{W_T}.
\tag{5}
$$

The alternating three-form on $W_T$ is nonzero, with coefficient $\kappa_m$ in the cyclic convention (2). Consequently every nonzero $k_T$ gives rank two in (5), and its radical is exactly its own line. Therefore

$$
\operatorname{rank}(F_{\eta^1}|_W)=2M,
\qquad
R:=\operatorname{rad}(F_{\eta^1}|_W)
=\bigoplus_{|T|=3}\mathbb Ck_T.
\tag{6}
$$

We choose the coefficients so that a second actual direction controls each edge between adjacent three-element sets independently. Take distinct scalars $\alpha_1,\ldots,\alpha_q$ and distinct scalars $z_T$ indexed by the three-element sets, and put

$$
p_{T,a}=\alpha_a+z_T.
\tag{7}
$$

Choose them also so that no $k_T$ vanishes. This can be done uniformly with positive real scalars; for example $\alpha_a=a$ and $z_T=\sum_{j\in T}2^j$ suffice. The formula specifies actual coefficients for every $q$, without testing any finite instance.

## An independent coefficient on each exchange edge

Suppose $T=\{a,d,i\}$ and $U=\{a,d,j\}$, with $a,d,i,j$ distinct. Consider the single four-index direction

$$
\theta_{ad}^{ij}:\qquad
(\theta_{ad}^{ij})_{ad}=x_i y_j+x_j y_i.
\tag{8}
$$

Its weight is $e_i+e_j-e_a-e_d$, so it belongs to $W_s$. The exact coefficient calculation in the triangle note gives, for the indicated ordered lower pairs,

$$
\begin{aligned}
F_{\theta_{ad}^{ij}}(u_{di}^{a},u_{aj}^{d})&=-\kappa_m,\\
F_{\theta_{ad}^{ij}}(u_{ai}^{d},u_{dj}^{a})&=\kappa_m.
\end{aligned}
\tag{9}
$$

Here $u^a_{di}$ denotes the vector with ordered entry $(d,i)$ equal to $x_a y_a$; sorting that pair changes its sign in the usual way. Passing to the cyclic convention (2), equation (9) becomes

$$
F_{\theta_{ad}^{ij}}(k_T,k_U)
=\sigma_{TU}\kappa_m
\bigl(p_{T,a}p_{U,d}-p_{T,d}p_{U,a}\bigr),
\qquad \sigma_{TU}\in\{1,-1\}.
\tag{10}
$$

The sign depends only on the fixed orientations. For (7), the determinant in (10) is

$$
(\alpha_a-\alpha_d)(z_U-z_T)\ne0.
\tag{11}
$$

The same coefficient in (8) affects no other pair of lines in $R$. Indeed, for two extreme weights $2e_r-e_b-e_c$ and $2e_s-e_e-e_f$ to pair under this direction, both repeated positive indices must be among its two lower indices. They must be distinct, so they are $a,d$. Each must occur among the other vector's lower indices, and the remaining lower indices must be $i,j$. Thus the two supporting three-element sets are exactly $T,U$. Equivalently, in the exterior coefficient calculation, the two Jacobian components already double physical indices $a,d$, and the form in (8) can complete top degree only for these two omitted-index patterns.

Conversely, every pair of distinct three-element sets sharing two elements has exactly one coordinate of the form (8). Different such pairs give different coordinates. Hence the restriction of a four-index direction to $R$ is an arbitrary alternating matrix supported on the Johnson graph

$$
J(q,3):\quad
\{T:|T|=3\},
\qquad T\sim U\iff |T\cap U|=2,
\tag{12}
$$

after the nonzero edge rescaling in (10). This is actual coefficient independence, not an unrestricted replacement of the Wick block.

## A uniform matching

The graph $J(n,k)$ has a path visiting every vertex once. A short recursive construction is enough here. Let $G(n,k)$ be the list formed by

$$
G(n,k)=G(n-1,k)\,,\quad
\operatorname{reverse}(G(n-1,k-1))+\{n\},
\tag{13}
$$

with the unique-list conventions for $k=0,n$. Its first set is $\{1,\ldots,k\}$ and its last is $\{1,\ldots,k-1,n\}$. Induction shows that consecutive sets share $k-1$ elements. At the join in (13), the two sets are $\{1,\ldots,k-1,n-1\}$ and $\{1,\ldots,k-2,n-1,n\}$, which also share $k-1$ elements. The trivial boundary cases have the same property. The two parts partition the $k$-element sets according to whether they contain $n$, so every set occurs exactly once.

Apply this construction with $n=q,k=3$, and pair consecutive vertices along the path. This gives a matching covering $M-\epsilon_q$ vertices. By (10), choose an actual four-index direction $\eta^2\in W_s$ which assigns coefficient one to each selected edge in the basis $\{k_T\}$ and coefficient zero to every other edge. Each prescribed coefficient is realized by dividing by the nonzero scalar in (10). Then

$$
\boxed{\qquad
\operatorname{rank}(F_{\eta^2}|_R)=M-\epsilon_q.
\qquad}
\tag{14}
$$

This is one uniform symbolic construction, not an enumeration of exterior instances.

## Two Schur corrections inside the direction

Let $\eta^0\in W_s$ have diagonal weight zero. Suppose its first variation on $K$ has radical

$$
\operatorname{rad}(F_{\eta^0}|_K)=W\oplus Z,
\tag{15}
$$

where $Z$ has weight zero. Choose a complement $H$ on which $F_{\eta^0}$ is nondegenerate, and restrict to $H\oplus W$. In this restriction the old radical is exactly $W$; the omitted $Z$ will be kept in the final corank estimate.

Use the actual direction

$$
\eta(s,u)=\eta^0+s\eta^1+s^2u\eta^2.
\tag{16}
$$

Because $F_\eta$ is linear in $\eta$, its matrix on $H\oplus W$ has invertible $H$ block at $s=0$, off-diagonal block of order $s$, and $W$ block

$$
sF_{\eta^1}|_W+s^2uF_{\eta^2}|_W.
$$

Eliminating $H$ leaves

$$
S_W(s,u)
=sF_{\eta^1}|_W
+s^2\bigl(uF_{\eta^2}|_W+Q\bigr)
+O(s^3),
\tag{17}
$$

where $Q$ is the fixed correction from the order-$s$ off-diagonal block. In particular, $Q$ is independent of $u$. This term is retained; it need not vanish.

Choose $W=L\oplus R$, with $F_{\eta^1}|_L$ nondegenerate and $R$ as in (6). In (17), the $L$ block has invertible leading term of order $s$, while the $L$--$R$ block starts at order $s^2$. A second elimination therefore changes the $R$ block only at order $s^3$. The resulting matrix on $R$ is

$$
S_R(s,u)
=s^2\bigl(uF_{\eta^2}|_R+Q|_R\bigr)+O(s^3).
\tag{18}
$$

Choose the nonsingular $(M-\epsilon_q)$-dimensional principal restriction in (14). The determinant of its leading matrix in (18) is a polynomial in $u$ whose leading coefficient is the corresponding nonzero determinant of $F_{\eta^2}|_R$. Thus it is nonzero for generic actual $u$. For such a choice, the formal $s$-rank is at least

$$
\dim H+2M+(M-\epsilon_q)
=\dim K-\dim Z-\epsilon_q.
\tag{19}
$$

The original entries are polynomial in $s,u$, so a nonzero minor over $\mathbb C((s))$ gives the same lower bound at generic actual parameter values. No Schur correction has been omitted.

## Passage to the whole actual block

Fix actual parameters $s,u$ for which (19) holds, and put $\eta=\eta(s,u)$. The final family is

$$
\beta(t)=\beta^0+t\eta.
\tag{20}
$$

Take a complement to the complete old radical $K$ on which $\mathcal B_{\beta^0}$ is nondegenerate. Its elimination leaves

$$
tF_\eta|_K+O(t^2).
\tag{21}
$$

The order-$t^2$ correction cannot cancel the nonzero leading minor supplied by (19). Hence a nonempty open of the unrestricted actual two-form parameter space satisfies

$$
\boxed{\qquad
\operatorname{corank}M_{q-2}(\beta)
\le\dim Z+\epsilon_q.
\qquad}
\tag{22}
$$

Thus the extreme-weight sector costs at most its parity remainder after the full actual deformation. The remaining estimate is entirely the zero-weight radical of the circulation first variation. The [root and zero-sector theorem](20261027-high-odd-root-zero-sector.md) supplies one actual circulation satisfying (15) with $\dim Z\le q+1$: all root and four-index pairings are simultaneously nondegenerate, and the zero sector is controlled by a regular skew matrix on $\mathbf1^\perp$ and a transverse symmetric centralizer. This proves (23) below.

Every coefficient in (16) and (20) is an actual body two-form. The resulting rank open can be intersected with the established Jacobian-injection and highest-even-block opens in the same irreducible parameter space. There is no rank assertion here for $M_1$, $M_2$, or the other remaining blocks.

## Total critical allowance

Using the zero-weight estimate in (22) gives

$$
\operatorname{corank}M_{q-2}(\beta)\le q+1+\epsilon_q,
\qquad
\epsilon_q=
\begin{cases}
0,&q\equiv1\pmod4,\\
1,&q\equiv3\pmod4.
\end{cases}
\tag{23}
$$

This linear bound alone does not give the critical total-corank witness. The [total Wick parity floor](20261027-critical-wick-parity-target.md) is $F_q=q+1-2^{c(q)}$, while this particular block's forced minimum is $2-\epsilon_q$. Even if every other block attained its forced minimum, inserting the upper estimate (23) would give only

$$
F_q-(2-\epsilon_q)+(q+1+\epsilon_q)
=2q+2\epsilon_q-2^{c(q)}.
\tag{24}
$$

That estimate generally exceeds the allowance $q+\lfloor\sqrt{q-4}\rfloor$. No new seed or R-charge-concentration case follows. The remaining same-family problem is to couple the explicit zero-weight radical further, while the first and second block conditions remain separate.
