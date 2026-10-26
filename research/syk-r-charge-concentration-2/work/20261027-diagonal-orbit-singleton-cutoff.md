# Diagonal orbit cutoff for the forced primitive image

Date: 2026-10-27. Author: Lacia research team.

Status: a new uniform rank-open restriction on the actual diagonal orbit annihilator, and its resulting linear restriction on the forced coefficient $\xi$. The proof below eliminates every singleton sector in a specified interval using one diagonal coefficient. It does not eliminate the retained low-singleton or paired primitive image, and it does not prove full forced-kernel vanishing.

The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite $(q,N)$ instance, enumeration, or numerical rank calculation is used. This continues the [unrestricted forced resolvent](20261027-forced-linear-resolvent.md), particularly its diagonal nonpaired elimination.

## Orbit annihilator

Let

$$
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,\qquad L=\sum_i z_i.
$$

For $U\subset[n]$, put

$$
T_U=\mathbb C[z_i:i\in U]/(z_i^2),\qquad
L_U=\sum_{i\in U}z_i,\qquad
\Lambda_U=\sum_{i\in U}\partial_i.
$$

Here $\partial_i$ is Boolean lowering on the squarefree monomial basis. Write

$$
P=P_L^{2s+4}W,\qquad
K_\alpha=\{p\in P:\alpha\rho(g)p=0\text{ for all }g\in\mathfrak{sp}(W)\},
\qquad \alpha\in(T_{[n]})_{s+1}.
\tag{1}
$$

The group $G=\prod_i\operatorname{SL}(\langle e_i,f_i\rangle)$ fixes every diagonal coefficient and $L$. Consequently $K_\alpha$ is a $G$-submodule. For an even singleton set $I$, write

$$
|I|=2a,\qquad U=I^c,\qquad
k=s+2-a,\qquad m=|U|=s+2k-1.
\tag{2}
$$

The corresponding summand of $P$ is

$$
P_I=V_I\otimes H_U^k,\qquad
V_I=\bigotimes_{i\in I}\langle e_i,f_i\rangle,
\qquad H_U^k=\ker(\Lambda_U:(T_U)_k\to(T_U)_{k-1}).
\tag{3}
$$

In particular, any nonzero $G$-submodule in this summand contains a highest vector $e_Ih$ with $0\ne h\in H_U^k$.

**Theorem.** There is a nonempty Zariski-open subset of the diagonal coefficient space, defined over the reals, such that

$$
\boxed{
K_\alpha\cap P_I=0
\quad\text{whenever}\quad
s\le |I|\le2s+2,\qquad |I|\text{ even and nonzero}.
}
\tag{4}
$$

All these conditions hold for the same $\alpha$. By contrast, the all-singleton summands with $|I|=2s+4$ belong to $K_\alpha$ for every diagonal $\alpha$. Thus, on the open in (4),

$$
\boxed{
K_\alpha\subset
P_0\oplus
\bigoplus_{\substack{0<|I|<s\\ |I|\text{ even}}}P_I
\oplus
\bigoplus_{|I|=2s+4}P_I.
}
\tag{5}
$$

No vanishing of the first two terms is asserted.

## Actual coefficient block

Fix a nonempty $I$ and use only diagonal coefficients of the form

$$
\boxed{
\alpha=\sum_{i\in I}z_i\eta_i,
\qquad \eta_i\in(T_U)_s.
}
\tag{6}
$$

The coefficient vectors $\eta_i$ are independent blocks of one actual $\alpha$. They are not separately chosen replacements for its derivatives. For $p=e_Ih$ one has $\alpha p=0$ automatically. Therefore

$$
\alpha\rho(g)p=0\ \text{for all }g
\quad\Longleftrightarrow\quad
(\rho(g)\alpha)p=0\ \text{for all }g.
\tag{7}
$$

For distinct $i,i'\in I$, the cross-root calculation on $e_ie_{i'}h$ gives

$$
(\eta_i-\eta_{i'})h=0.
\tag{8}
$$

More explicitly, choose the remaining orientation so that $e_I=e_ie_{i'}H$. Then

$$
\rho(f_i\partial_{e_{i'}}+f_{i'}\partial_{e_i})(e_Ih)
=(z_i-z_{i'})Hh,
$$

and multiplication by (6) has coefficient $\eta_{i'}h-\eta_ih$ at $z_iz_{i'}H$.

For $i\in I$ and $j\in U$, use the symplectic cross root

$$
g_{ij}=e_j\partial_{e_i}-f_i\partial_{f_j}.
$$

Modulo terms whose product with $p$ is already zero, its action on (6) is $-f_ie_j\eta_i$. Thus (7) gives

$$
\boxed{
(\eta_i h)|_{z_j=0}=0
\qquad(i\in I,\ j\in U).
}
\tag{9}
$$

If $k\ge2$, the product in (9) has degree

$$
s+k=m-k+1<m.
$$

A squarefree polynomial of degree below $m$ whose restriction to every coordinate hyperplane is zero must vanish: each monomial omits some variable. Hence

$$
\boxed{
k\ge2\quad\Longrightarrow\quad \eta_i h=0\quad(i\in I).
}
\tag{10}
$$

In fact, for the coefficient family (6) and $k\ge2$, these conditions are equivalent to $e_Ih\in K_\alpha$. To see sufficiency, differentiate (6). A derivative falling on an $\eta_i$ retains its factor $z_i$ and therefore kills $e_Ih$. A derivative falling on $z_i$ contributes a linear factor times $\eta_i$; multiplication by $e_Ih$ is then zero by (10). This checks every Lie-algebra generator. The equivalence is not needed for the rank witness, but records the exact same-family restriction.

## Uniform witness

Let $\star_U:(T_U)_d\to(T_U)_{m-d}$ be squarefree complementation, $\star_U(z_A)=z_{U\setminus A}$. On the primitive space in (3), Boolean Lefschetz theory gives

$$
\boxed{
\star_U h=\frac{(-1)^k}{(s-1)!}L_U^{s-1}h,
\qquad
\star_U\bigl(z_t\star_Uh\bigr)=\partial_t h.
}
\tag{11}
$$

For the first formula, both sides are symmetric-group equivariant on the irreducible primitive module. Evaluation on the symbolic primitive product

$$
\prod_{r=1}^k(z_{2r-1}-z_{2r})
$$

fixes the sign and factorial, with $s-1=m-2k$ unused variables. Equivalently, (11) is the usual complement identity in the Boolean Lefschetz decomposition.

Suppose first that $k\ge2$ and $|I|\ge s$. Choose distinct $i_1,\ldots,i_s\in I$ and distinct $t_1,\ldots,t_s\in U$, and set

$$
\eta_{i_r}=L_U^{s-1}z_{t_r}\quad(1\le r\le s),
\qquad \eta_i=0\quad\text{on the remaining indices of }I.
\tag{12}
$$

There are enough neutral indices because $m=s+2k-1\ge s+3$. Conditions (10)--(12) imply

$$
\partial_{t_1}h=\cdots=\partial_{t_s}h=0.
$$

Hence $h$ uses only $m-s=2k-1$ variables. Its original primitive equation becomes the primitive equation on those remaining variables. Boolean Lefschetz lowering is injective in degree $k$ on $2k-1$ variables, so $h=0$.

For $k=1$, formula (2) gives $a=s+1$ and $m=s+1$. Choose one reference index $i_0\in I$ with $\eta_{i_0}=0$, and $s$ further indices carrying the values in (12). There are enough indices because $|I|-1=2s+1\ge s$. Condition (8) again gives $\partial_{t_r}h=0$ for $s$ neutral indices, and the remaining primitive equation gives $h=0$.

This proves the required injection for every fixed $I$ in the interval (4), at a real coefficient of the form (6). The linear map

$$
H_U^k\longrightarrow
\operatorname{Hom}(\mathfrak{sp}(W),\Lambda^{4s+6}W),
\qquad h\longmapsto\bigl[g\mapsto\alpha\rho(g)(e_Ih)\bigr]
\tag{13}
$$

has entries linear in $\alpha$. Its injection is therefore a nonempty real rank-open condition on the full diagonal coefficient space. Intersecting these finitely many nonempty opens proves that all conditions (4) hold at one real diagonal coefficient.

When $k=0$, a primitive vector in $P_I$ has $2s+4$ singleton pairs. A symplectic Lie-algebra generator can decrease this number by at most two. Multiplication by a diagonal coefficient cannot decrease the singleton count of a nonzero product. But an exterior form of degree $4s+6$ in $W$ can have at most

$$
2n-(4s+6)=2s
$$

singleton pairs. Consequently $\alpha\rho(g)P_I=0$ for every $g$. This proves the final assertion of the theorem.

## Forced coefficient consequence

Choose one real diagonal $\alpha$ in the intersection of the open in (4) with the established [nonzero-singleton injection open](20261027-diagonal-singleton-primitive-injection.md). Define

$$
B=\Lambda^{2s}W/\mathbb CL^s,\qquad
S_{\alpha,I}=C_\alpha(B_I)\subset P_I,
$$

where $B_I$ is the corresponding singleton summand. Set $S_{\alpha,I}=0$ when $|I|=2s+2$, since that singleton set is absent from $B$.

For an actual forced solution, retain

$$
p=C_\alpha(u_0)+C_\beta(\xi),\qquad
u_0\in B,\qquad \xi\in\Lambda^{2s-1}W,
\qquad Z=C_\beta(\xi).
$$

The even orbit equation $\alpha\rho(\mathfrak{sp}(W))p=0$ and (4) imply the new linear restriction

$$
\boxed{
\mathcal H_{\alpha,\beta}(\xi)=0,
\qquad
\mathcal H_{\alpha,\beta}:\Lambda^{2s-1}W
\longrightarrow
\bigoplus_{\substack{s\le |I|\le2s+2\\ |I|\text{ even and nonzero}}}
P_I/S_{\alpha,I},
\qquad
\xi\longmapsto\bigl([Z_I]\bigr)_I.
}
\tag{14}
$$

Every block in (14) is computed from the same actual $\beta$. On each summand in the indicated interval with $|I|\le2s$, the retained constant coefficient is determined by the stronger exact formula

$$
\boxed{
Z_I\in S_{\alpha,I},\qquad
u_{0,I}=-(C_\alpha|_{B_I})^{-1}Z_I,\qquad p_I=0.
}
\tag{15}
$$

The inverse here is only the inverse from the actual image. At $|I|=2s+2$, condition (14) is simply $Z_I=0$. Thus (14) controls $\xi$ before the freely retained paired part of $u_0$ is considered.

For comparison, the earlier projection formula only imposed that the nonpaired primitive image lie in $S_{\alpha,I}^{\perp_J}$. The new theorem removes that whole residual component on the interval (4). Its target multiplicity for $|I|=2a\le2s$ is

$$
\dim(P_I/S_{\alpha,I})/\dim V_I
=\binom{m}{k}-\binom{m}{k-1}-\binom{m}{k-2},
\tag{16}
$$

using the actual singleton injection theorem. No independence between the output blocks of (14) is claimed.

There is a useful support consequence for the one-singleton coefficient family. If every monomial of $\beta$ has exactly one singleton pair, then $C_\beta(\xi)$ has at most $2s$ singleton pairs. Lefschetz projection preserves singleton sets. The all-singleton term in (5) is consequently absent from the actual $p$, and any full forced solution in this family satisfies

$$
\boxed{
p\in P_0\oplus
\bigoplus_{\substack{0<|I|<s\\ |I|\text{ even}}}P_I.
}
\tag{17}
$$

This conclusion does not require $\beta$ to be primitive or to have one specified orientation.

## Retained equation

The cutoff does not establish that (14) is injective for one $\beta$. The low-singleton part of $p$, the paired part of $u_0$, and the possible all-singleton part of $p$ for an unrestricted coefficient remain.

In particular, the full same-coefficient system from the [resolvent note](20261027-forced-linear-resolvent.md#exact-odd-coefficient-correction) is still required:

$$
\beta b=0,\qquad
\beta\rho(\mathfrak{sp}(W))p=0,\qquad
\alpha b-\beta c
=\frac1s\mathscr E_s^{-1}\bigl((\Lambda\beta)p\bigr),
$$

along with the remaining even orbit conditions, where

$$
b=M(\beta u_0),\qquad
\alpha u_0+\beta\xi=L^sc+L^{s-1}p.
$$

Neither the genuine constant row $\beta b=0$ nor these actual definitions has been replaced by a freely varying coefficient test. The new result is the uniform sector cutoff (4) and its coupled source restriction (14), not forced-kernel vanishing.
