# Original Hankel multiplier: a triple-collision reduction

Research handoff, 2026-10-08. A collision of three nodes gives explicit constant blocks and a two-stage obstruction map. The resulting criterion retains an additional operator even when a weighted lower-degree joint map is invertible. This is a uniform reduction, not a completed induction or a nonvanishing theorem. No finite node evaluation, scan, or replay is used.

## Setup

Work in characteristic zero and let $d\ge2$, $n=3d-1$, and $N=n-3=3d-4$. Write

\[
\mathscr A=\mathbb K[x_1,\ldots,x_N]/(x_1^2,\ldots,x_N^2),
\qquad \ell=\sum_{i=1}^Nx_i,
\]

and let $A=\mathscr A\otimes\mathbb K[y_1,y_2,y_3]/(y_1^2,y_2^2,y_3^2)$. Put $Z=y_1+y_2+y_3$, so the full linear form is $L=\ell+Z$. The joint map is

\[
M=[\mu_{L^d},\mu_G]:A_{d-1}^{\,2}\longrightarrow A_{2d-1},
\qquad
G=\sum_{|I|=d}\Delta(t_I)^2x_I,
\]

where the three added variables use the three added nodes. All negative graded pieces and out-of-range binomial coefficients below are zero.

Fix distinct remaining nodes $t_1,\ldots,t_N$ and a point $c$ different from them. Define elements of $\mathscr A$ by

\[
F=\sum_{|I|=d}\Delta(t_I)^2x_I,
\]
\[
H(s)=\sum_{|I|=d-1}\Delta(t_I)^2
\prod_{i\in I}(t_i-s)^2x_I,
\qquad
J=\sum_{|I|=d-2}\Delta(t_I)^2
\prod_{i\in I}(t_i-c)^4x_I.
\tag{1}
\]

Write $H,H',H''$ for the value and first two derivatives at $s=c$. Split the three nodes as

\[
c+\varepsilon u_1,\quad c+\varepsilon u_2,\quad c+\varepsilon u_3,
\qquad u_1+u_2+u_3=0.
\tag{2}
\]

The centering in (2) removes motion along the collision locus. Distinct $u_i$ describe a genuine three-node splitting.

## Constant block

As a graded $S_3$-module with the commuting action of multiplication by $Z$, the cluster algebra decomposes as

\[
\mathbb K[y_1,y_2,y_3]/(y_1^2,y_2^2,y_3^2)
\cong
\mathbb K[Z]/(Z^4)
\oplus
V_{\rm std}\otimes\bigl(\mathbb K[Z]/(Z^2)\bigr)[-1].
\tag{3}
\]

The first summand is trivial under $S_3$. The two-dimensional standard representation starts in degree one; multiplication by $Z$ identifies its degree-one and degree-two copies. There is no sign representation. This is a module decomposition, not a direct-product decomposition of algebras.

At $\varepsilon=0$, the multiplier is $G_0=F+ZH$. Thus

\[
M_0=T\oplus(\operatorname{id}_{V_{\rm std}}\otimes S).
\tag{4}
\]

For the trivial block, write each source as $\sum_{r=0}^3Z^ra_r$ and $\sum_{r=0}^3Z^rb_r$, with $a_r,b_r\in\mathscr A_{d-1-r}$. Its row of cluster degree $r$ is

\[
T_r(a,b)=
\sum_{j=\max(0,r-d)}^r\binom d{r-j}\ell^{d-r+j}a_j
+Fb_r+Hb_{r-1},\qquad 0\le r\le3,
\tag{5}
\]

where $b_{-1}=0$. The target of this row is $\mathscr A_{2d-1-r}$.

One standard multiplicity block is

\[
S=
\begin{pmatrix}
\ell^d&0&F&0\\
d\ell^{d-1}&\ell^d&H&F
\end{pmatrix}.
\tag{6}
\]

Its source coordinates $(a_0,a_1,b_0,b_1)$ have degrees $(d-2,d-3,d-2,d-3)$, and its target is $\mathscr A_{2d-2}\oplus\mathscr A_{2d-3}$.

Put

\[
p=\binom{3d-4}{d-2},\qquad q=\binom{3d-4}{d-3},
\qquad
a=p-2q=\frac1{2d-1}\binom{3d-3}{d-1}.
\tag{7}
\]

The source and target dimensions of $S$ are $2p+2q$ and $3p$, respectively. Its target excess is therefore $a$. Since the entire map is square and $\dim V_{\rm std}=2$, the source excess of $T$ is $2a$. In particular,

\[
\operatorname{corank}M_0\ge2a.
\tag{8}
\]

Equality in (8) is equivalent to $T$ being surjective and $S$ being injective. These are substantive rank conditions; they are not assumed automatically from the dimension count.

## First two coefficients

Set

\[
U=\sum_i u_i y_i,\qquad p_2=\sum_i u_i^2,
\qquad W=\sum_i\left(u_i^2-\frac{p_2}{3}\right)y_i.
\]

The exact expansion through order two is

\[
G=G_0+\varepsilon G_1+\varepsilon^2G_2+O(\varepsilon^3),
\]
\[
G_0=F+ZH,\qquad G_1=UH',
\tag{9}
\]
\[
G_2=p_2\left(\frac Z6H''+\frac{Z^2}{2}J\right)
+W\left(\frac12H''+3ZJ\right).
\tag{10}
\]

To see this, a subset containing one cluster node contributes $y_iH(c+\varepsilon u_i)$. A subset containing two cluster nodes starts with $\varepsilon^2(u_i-u_j)^2y_iy_jJ$. A subset containing all three starts at order six. Centering gives

\[
\sum_{i<j}(u_i-u_j)^2y_iy_j
=\frac{p_2}{2}Z^2+3ZW,
\]

which yields (10). Two additional identities used below are

\[
Z^2U=Z^2W=0,\qquad
U^2=-2ZW-\frac{p_2}{6}Z^2.
\tag{11}
\]

All these identities hold directly in the three-variable square-zero algebra.

## Two-stage criterion

Assume for this section that $T$ is surjective and $S$ is injective. Define

\[
K=\ker T,\qquad C=\operatorname{coker}S,
\qquad \dim K=2a,\quad\dim C=a.
\]

The full kernel is the trivial representation $K$, and the full cokernel is $V_{\rm std}\otimes C$. For $\xi=(a_r,b_r)\in K$, define

\[
\mathcal A(\xi)=\bigl[(H'b_0,H'b_1)\bigr]\in C.
\tag{12}
\]

The induced first derivative is $U\otimes\mathcal A$. It has rank at most $a$, so a single first-order map cannot lift the full $2a$ defect.

For $\xi\in\ker\mathcal A$, solve uniquely

\[
S(\alpha_0,\alpha_1,\beta_0,\beta_1)
=(H'b_0,H'b_1).
\tag{13}
\]

Existence follows from (12), and uniqueness follows from injectivity of $S$. Define the second effective map

\[
\mathcal B(\xi)=
\left[
\left(
\frac12H''b_0,
\frac12H''b_1+3Jb_0+2H'\beta_0
\right)
\right]\in C.
\tag{14}
\]

For clarity about the sign, the first-order correction to the source vector is minus $\varepsilon U$ times the solution in (13). Multiplying this correction by $\varepsilon UH'$ and using (11) contributes $+2ZW H'\beta_0$ to the standard component at order two. The direct standard component of (10) supplies the other terms in (14). Trivial components can be removed using surjectivity of $T$ and do not alter (14).

**Criterion.** For distinct centered velocities, under the constant-rank assumptions above,

\[
\operatorname{ord}_{\varepsilon=0}\det M(\varepsilon)=3a
\]

if and only if $\mathcal A$ is surjective and $\mathcal B:\ker\mathcal A\to C$ is an isomorphism.

Indeed, the first effective coefficient is $U\otimes\mathcal A$. If its rank is $\rho<a$, the determinant order is at least $\rho+2(2a-\rho)=4a-\rho>3a$. If it has rank $a$, choose a complement $K_1$ of $\ker\mathcal A$. The first $a$ directions contribute at order one and the remaining $a$ directions contribute at order two precisely through (14). Thus the lowest possible order is $a+2a=3a$.

Use $\Delta(u)=\prod_{i<j}(u_j-u_i)$. In the standard basis $y_1-y_3,y_2-y_3$, centering gives

\[
\det(U,W)=\frac{\Delta(u_1,u_2,u_3)}3.
\tag{15}
\]

With compatible choices of bases, the coefficient at that lowest order is

\[
\kappa\left(\frac{\Delta(u)}3\right)^a
\det(\mathcal A|_{K_1})\det(\mathcal B|_{\ker\mathcal A}),
\tag{16}
\]

where $\kappa\ne0$ is the determinant of the invertible constant block together with the fixed basis changes. It depends on the remaining data and basis choices, not on the velocities. Formula (16) makes the directional factor $\Delta(u)^a$ explicit.

The [uniform collision divisor](original-hankel-cubic-lift.md) already gives $D_d=\Delta(t)^aS_d$. The three coalescing pairs contribute order $3a$, while all other Vandermonde factors remain units. Accordingly, under the rank assumptions in this section, the criterion identifies exactly when the residual polynomial $S_d$ stays nonzero on this triple-collision locus. No identification of that residual value with a lower-degree determinant has been established.

## Lower-degree residual

There is a further exact reduction of the standard block. Boolean hard Lefschetz makes

\[
P=\mu_{\ell^d}:\mathscr A_{d-2}\longrightarrow\mathscr A_{2d-2}
\]

an isomorphism: $N-2(d-2)=d$. Put

\[
\Theta=P^{-1}\mu_F:\mathscr A_{d-2}\longrightarrow\mathscr A_{d-2}.
\]

Eliminating $a_0$ from (6) reduces its injectivity to that of

\[
[\ell^d,\ F,\ H-d\ell^{d-1}\Theta]:
\mathscr A_{d-3}^{\,2}\oplus\mathscr A_{d-2}
\longrightarrow\mathscr A_{2d-3}.
\tag{17}
\]

Suppose in addition that the weighted lower-degree joint map

\[
K_0=[\ell^{d-1},H]:
\mathscr A_{d-2}^{\,2}\longrightarrow\mathscr A_{2d-3}
\tag{18}
\]

is invertible. Define operators $\Phi,\Psi:\mathscr A_{d-3}\to\mathscr A_{d-2}$ by

\[
K_0^{-1}\mu_F=(\Phi,\Psi).
\]

Applying $K_0^{-1}$ to (17) gives

\[
\ell a_1+\Phi b_1-d\Theta b_0=0,
\qquad \Psi b_1+b_0=0.
\]

Therefore $S$ is injective exactly when

\[
\mathcal R=[\ell,\Phi+d\Theta\Psi]:
\mathscr A_{d-3}^{\,2}\longrightarrow\mathscr A_{d-2}
\tag{19}
\]

is injective. More precisely,

\[
\operatorname{rank}S=2p+\operatorname{rank}\mathcal R.
\tag{20}
\]

Thus invertibility of (18) still leaves the explicit $F$-dependent condition (19). At a fixed $c$, (18) uses the weights $(t_i-c)^2$ in $H$. The substitution $x_i'=(t_i-c)^2x_i$ removes those weights but changes $\ell$ to $\sum_i(t_i-c)^{-2}x_i'$, so pointwise invertibility does not follow by that substitution from the unweighted lower-degree pair.

Generic invertibility of (18), however, follows from generic nonvanishing of the original lower-degree determinant. Define

\[
G_{d-1}^{\rm rest}=\sum_{|I|=d-1}\Delta(t_I)^2x_I,
\qquad
D_{d-1}^{\rm rest}=\det[\ell^{d-1},G_{d-1}^{\rm rest}].
\]

Since $N=3(d-1)-1$, this is exactly the original lower-degree joint map. As a polynomial in $c$, (1) gives

\[
H(c)=c^{2(d-1)}G_{d-1}^{\rm rest}+\text{lower powers of }c.
\]

There are $p=\dim\mathscr A_{d-2}$ columns in its second source block. Multilinearity of the determinant therefore gives

\[
\det K_0(t,c)=c^{2(d-1)p}D_{d-1}^{\rm rest}(t)
+\text{lower powers of }c.
\tag{21}
\]

If the original lower-degree determinant is not identically zero, (21) proves that $K_0$ is invertible on a nonempty Zariski open set of $(t,c)$, which can also be restricted to distinct remaining nodes and $c\ne t_i$. Thus the weighted map adds no generic induction hypothesis beyond lower-degree nonvanishing, although it need not be invertible at every fixed $c$.

## Boundary

The uniform conclusions are the constant-block decomposition, the corank bound $2a$, the exact two-jet expansion, the conditional criterion (12)–(16), and the further residual operator (19). They do not prove the required rank of $T$, $S$, $\mathcal A$, $\mathcal B$, or $\mathcal R$ in general.

The presence of exactly $3(d-1)-1$ remaining variables supplies a conditional induction step: original lower-degree nonvanishing gives generic invertibility of the weighted map by (21). The remaining rank conditions on $T$, $\mathcal R$ (equivalently $S$ under (18)), $\mathcal A$, and $\mathcal B$ still require proof. No higher-degree nonvanishing or universal obstruction is asserted here.
