# Full power primitive radical and forced infinity reduction

Date: 2026-10-27. Author: Lacia research team. Status: exact specialization-level structure and a universal actual coefficient detector, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full. No finite physical instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

The positive symplectic-power radical classification extends from paired primitives to the entire primitive representation. It gives an exact linear reduction of the forced mixed branch to one actual coefficient map $Q_\beta$. The intersection of the kernels of these maps over all actual $\beta$ is zero. Injection for one $\beta$, or elimination of the full forced branch on the balanced and strong-alignment open, is not proved.

## Full primitive radical

Let

\[
q=2s+3\ge5,\qquad n=3s+3,\qquad
W=\bigoplus_{i=1}^n\langle e_i,f_i\rangle,
\qquad z_i=e_if_i,
\]

and put

\[
L=\sum_i z_i,\qquad A=\sum_i\lambda_i z_i,
\qquad D=L^s,\qquad\alpha=A^{s+1},
\qquad P=P_L^{2s+4}W.
\]

The real weights $\lambda_i$ are positive and pairwise distinct. Write $\rho$ for the symplectic Lie-algebra action and define

\[
K_\alpha=\{p\in P:\alpha\rho(g)p=0\text{ for every }g\in\mathfrak{sp}(W)\}.
\]

**Theorem.** On the full primitive space,

\[
\boxed{\qquad K_\alpha=P\cap\ker(A^s\wedge-).\qquad}
\tag{1}
\]

The [positive-power radical theorem](20261025-positive-power-moment-radical.md#power-specialization) proves (1) on the paired subspace. To treat every other component, use the diagonal torus in $G=\prod_i\operatorname{SL}(\langle e_i,f_i\rangle)$. It fixes $L$ and $A$, so $K_\alpha$ is torus-stable. Its weight-zero exterior subspace is exactly the paired subspace. Decompose a member of $K_\alpha$ into weights and consider a nonzero weight component $p_\mu$. Some diagonal generator $h$ has $\rho(h)p_\mu=c p_\mu$ with $c\ne0$. The radical equation gives

\[
\alpha p_\mu=0.
\]

Apply any $g\in\mathfrak{sp}(W)$ to this equality and use $\alpha\rho(g)p_\mu=0$. Since the action is a derivation,

\[
A^s(gA)p_\mu=0\qquad(g\in\mathfrak{sp}(W)).
\tag{2}
\]

Distinctness of the weights makes the forms $gA$ span every quadratic monomial using generators from two different Darboux pairs. For example, the cross-root operator $e_i\iota_{f_j^*}+e_j\iota_{f_i^*}$ gives $(\lambda_i-\lambda_j)e_ie_j$; the other cross-root operators give $e_if_j$ and $f_if_j$.

A form of degree at most $2n-3$ annihilated by all these cross-pair quadrics is zero. Indeed, a nonzero coordinate coefficient has at least three complementary generators. Two of them lie in different pairs, and multiplication by their quadratic monomial detects that coefficient. Apply this observation to $A^sp_\mu$, whose degree is $4s+4$ and whose complementary degree is $2s+2\ge4$. Equation (2) forces $A^sp_\mu=0$. Together with the paired theorem, this proves the forward implication in (1).

Conversely, $A^sp=0$ gives $\alpha p=0$. Differentiating the latter equality yields

\[
0=(s+1)A^s(gA)p+\alpha\rho(g)p=\alpha\rho(g)p,
\]

which proves the reverse implication without any restriction on the singleton pattern.

## Exact forced normal equation

Put

\[
U=\Lambda^{2s}W/\mathbb CD,\qquad V=\Lambda^{2s-1}W,
\]

and retain the actual primitive multiplication maps

\[
\alpha u\equiv L^{s-1}C_\alpha(u)\pmod D,
\qquad
\beta w\equiv L^{s-1}C_\beta(w)\pmod D,
\qquad \beta\in\Lambda^{2s+3}W.
\tag{3}
\]

Let $S_\alpha=C_\alpha(U)\subset P$. The primitive pairing

\[
J(p,p')=\operatorname{top}_W(L^{s-1}pp')
\]

restricts nondegenerately to $S_\alpha$ at these positive real coefficients, by the compact-real argument in the [actual image-radical theorem](20261025-positive-power-moment-radical.md#actual-multiplication-image). Let

\[
P=S_\alpha\oplus S_\alpha^{\perp_J},
\qquad \Pi:P\longrightarrow S_\alpha^{\perp_J}
\tag{4}
\]

be the resulting projection. This uses no reality or nondegeneracy assertion for $C_\beta(V)$.

For the special forced family $u_h=\tau u-vw$, set

\[
c=\alpha u-\beta w=Dr+L^{s-1}p,
\qquad p=C_\alpha(u)-C_\beta(w),
\qquad h=M(\beta u),\qquad a_v=M(vc),
\]

where $M=(D:\Lambda^qW\xrightarrow{\sim}\Lambda^{2q-3}W)^{-1}$. The [actual vector-Koszul reduction](20261025-fixed-column-linear-primitive-symbol.md#full-pencil-on-the-vector-koszul-family), with this sign convention, gives

\[
T_hu_h
=\tau\bigl[\tau^2\beta h-\tau(\beta a_v+v\alpha h)+v\alpha a_v\bigr].
\tag{5}
\]

Its first nonzero normal equation at $\tau=0$ is exactly $p\in K_\alpha$. In particular, this is a coefficient of the full pencil equation; the two separate infinity compatibility conditions for $\xi=\tau u_h$ already hold automatically.

Theorem (1) also gives $K_\alpha\subset S_\alpha^{\perp_J}$, because $A^sp=0$ implies $\alpha p=0$ and

\[
J(C_\alpha(u),p)=\operatorname{top}_W(\alpha u p)=0.
\]

Consequently the forced normal equation has the exact form

\[
\boxed{\qquad
C_\alpha(u)=(1-\Pi)C_\beta(w),
\qquad A^s\Pi C_\beta(w)=0,
\qquad p=-\Pi C_\beta(w).
\qquad}
\tag{6}
\]

Define the actual linear coefficient map

\[
Q_\beta=A^s\Pi C_\beta:
V\longrightarrow\Lambda^{4s+4}W.
\tag{7}
\]

If $\mathcal K_{\beta,\infty}\subset U\oplus V$ is the solution space of the forced normal equation, projection to $w$ gives the exact sequence

\[
\boxed{\qquad
0\longrightarrow\ker C_\alpha
\longrightarrow\mathcal K_{\beta,\infty}
\longrightarrow\ker Q_\beta
\longrightarrow0.
\qquad}
\tag{8}
\]

For every $w\in\ker Q_\beta$, the first equation in (6) has a solution by the definition of $S_\alpha$, unique modulo $\ker C_\alpha$. No injectivity of $C_\alpha$ is imposed. In fact its [known power-family kernel](20261025-two-power-primitive-kernel.md#statement) has dimension $\binom{3q-3}{q-5}$.

The coefficient slot in (7) retains the quotient

\[
\boxed{\qquad
\beta\in\Lambda^qW/(D\Lambda^3W+\alpha W).
\qquad}
\tag{9}
\]

The first summand has zero primitive image. For $\beta=\alpha x$, one has $C_\beta(w)=C_\alpha(xw)\in S_\alpha$, so the projection in (7) kills the second summand as well.

## Universal actual coefficient detector

**Theorem.** The maps (7), with the same fixed positive distinct-weight coefficient $\alpha$, satisfy

\[
\boxed{\qquad
\bigcap_{\beta\in\Lambda^qW}\ker Q_\beta=0.
\qquad}
\tag{10}
\]

The proof uses only primitive output sectors with $2s+2$ singleton pairs. Such a sector is absent from $S_\alpha$, because the diagonal map $C_\alpha$ preserves singleton patterns while its source has degree $2s$. Hence $\Pi$ acts as the identity on each of these output sectors.

The common kernel in (10) is $G$-stable: $L,A,\Pi$ are $G$-equivariant and the coefficient $\beta$ ranges through its entire actual exterior space. Decompose $V$ into its singleton-pattern representations. A nonzero common kernel would therefore contain a vector

\[
w=t_{S_0}f,
\qquad |S_0|=2a+1,
\qquad j=s-a-1,
\qquad f\in(T_I)_j,
\]

with a fixed singleton orientation $t_{S_0}$, $I=S_0^c$, and

\[
T_I=\mathbb C[z_i:i\in I]/(z_i^2),
\qquad |I|=s+2j+4,
\qquad 0\le j\le s-1.
\tag{11}
\]

Choose any $U_0\subset I$ of size $s+1$, put $T=I\setminus U_0$, and test the actual coefficients

\[
\beta=t_Tg,
\qquad |T|=2j+3,
\qquad g\in(T_{U_0})_{s-j}.
\tag{12}
\]

Their degree is $(2j+3)+2(s-j)=q$. Multiplication by $t_T$ kills every term of $f$ using a pair indexed by $T$. Thus, up to a fixed nonzero sign,

\[
\beta w=t_{S_0\cup T}\,f|_{U_0}g.
\]

The resulting singleton set has size $2s+2$, leaving exactly $s+1$ neutral pairs. Write $b=f|_{U_0}g\in(T_{U_0})_s$, and let $b_i$ be its coefficient on $U_0\setminus\{i\}$. In this sector the primitive projection has paired degree one. If $p=\sum_i p_i z_i$ with $\sum_i p_i=0$, the coefficient of $L_{U_0}^{s-1}p$ missing $i$ is $-(s-1)!p_i$. Subtracting the $L_{U_0}^s$ component therefore gives

\[
p_i=-\frac{b_i-\overline b}{(s-1)!}.
\]

Put $\mu_i=\lambda_i^{-1}$ and $\overline\mu_{U_0}=|U_0|^{-1}\sum_{i\in U_0}\mu_i$. Multiplication by $A_{U_0}^s$ now yields, up to a common nonzero scalar,

\[
\sum_{i\in U_0}(\mu_i-\overline\mu_{U_0})b_i
=\operatorname{top}_{U_0}\left[
\left(\sum_{i\in U_0}(\mu_i-\overline\mu_{U_0})z_i\right)f|_{U_0}g
\right].
\tag{13}
\]

If $w$ lies in the common kernel, this vanishes for every $g$ in (12). Perfect Boolean top pairing gives

\[
\left(\sum_{i\in U_0}(\mu_i-\overline\mu_{U_0})z_i\right)f|_{U_0}=0
\quad\text{for every such }U_0.
\tag{14}
\]

Fix a $(j+1)$-subset $J\subset I$ and take the coefficient on $J$. Equation (14) says

\[
\sum_{i\in J}\mu_i f_{J\setminus\{i\}}
-\overline\mu_{U_0}\sum_{i\in J}f_{J\setminus\{i\}}=0
\qquad(J\subset U_0).
\tag{15}
\]

Here $|U_0\setminus J|=s-j\ge1$, and there are more than $s-j$ available indices outside $J$. An exchange of one such index changes $\overline\mu_{U_0}$, since the weights are distinct. Comparing (15) for two such choices forces

\[
\sum_{i\in J}f_{J\setminus\{i\}}=0.
\]

This holds for every $J$, so $L_I f=0$. Boolean Lefschetz multiplication by $L_I$ is injective in degree $j$, because $|I|=s+2j+4>2j$. Thus $f=0$, contradicting the chosen nonzero kernel vector. This proves (10) uniformly for every $s\ge1$.

## Scope of the reduction

The remaining equations in (5), namely $\beta h=0$ and $\beta a_v+v\alpha h=0$, still use the same coefficient $\beta$ as (6)--(10). They have not been removed. The universal detector (10) permits a finite collection of actual coefficients to separate $V$; it does not show that one coefficient has an injective map $Q_\beta$. Cancellation between different moving source singleton sectors prevents treating the separate tests (12) as one automatic coefficient witness.

The positive-power specialization also has a nonzero $\ker C_\alpha$, so the strong injection $(u,w)\mapsto C_\alpha(u)-C_\beta(w)$ fails there for every $\beta$. No balancedness or intersection with the strong-alignment open is asserted for this specialization. The proved results sharpen the actual forced-branch obstruction and its coefficient detector; they do not eliminate the full forced socle or establish a new RC range.
