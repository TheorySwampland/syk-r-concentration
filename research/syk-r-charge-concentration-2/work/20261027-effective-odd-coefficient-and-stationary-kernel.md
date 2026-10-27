# Effective odd coefficient and stationary kernel

Date: 2026-10-27. Author: Lacia.

Status: exact constant-kernel parity, exact coefficient translation radical, generic stationarity identities, and an actual normal-column rank-drop criterion. The first two compressed Schur rows vanish automatically at every generic constant corank. A nonzero kernel-cycle product would allow an even-column direction outside the symplectic-power orbit to lower that corank; the required nonvanishing remains unproved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank computation is used. This note develops the [constant secondary matrix](20261027-constant-secondary-kernel-schur-reduction.md).

## Setup

Let

$$
q=2s+3\ge5,\qquad N=6s+6,\qquad n=3s+3,
\qquad E=\Lambda W,
$$

where $W$ is symplectic of dimension $N$. Set

$$
D=L^s,\qquad
M=(D:E^q\xrightarrow{\sim}E^{2q-3})^{-1},\qquad
V=E^{q-3}/\mathbb CD,
\qquad A_\beta=\beta M\beta:V\longrightarrow V^*.
\tag{1}
$$

The matrix $A_\beta$ is alternating. Therefore, with $\kappa_\beta=\dim\ker A_\beta$,

$$
\kappa_\beta\equiv\dim V
=\binom{6s+6}{2s}-1\pmod2.
\tag{2}
$$

## Exact parity classification

**Proposition.** The dimension of $V$ is even exactly when

$$
\boxed{
s=4u,\qquad u\ge1,
\qquad\text{the binary expansion of $u$ has no adjacent ones}.
}
\tag{3}
$$

Equivalently, these are exactly the odd integers $q=8u+3$ with the same binary condition. On this family $\kappa_\beta$ is even and zero is permitted by parity. On every other odd $q\ge5$, $\kappa_\beta$ is odd and at least one.

**Proof.** Over $\mathbb F_2$,

$$
(1+t)^{6s+6}=(1+t^2)^{3s+3},
$$

so $\binom{6s+6}{2s}\equiv\binom{3s+3}{s}\pmod2$. The binary factorization
$\smash{(1+t)^m=\prod_{i:m_i=1}(1+t^{2^i})}$
shows directly that this coefficient is odd exactly when adding $s$ and $2s+3$ produces no binary carry. In bitwise notation this is

$$
s\mathbin{\&}(2s+3)=0.
\tag{4}
$$

If $s$ were odd, the lowest bit would violate (4). For even $s$, the lowest two bits of $2s+3$ are both one, so (4) also forces the second bit of $s$ to vanish. Hence $s=4u$. Now

$$
(4u)\mathbin{\&}(8u+3)
=4\bigl(u\mathbin{\&}(2u)\bigr).
$$

The last expression vanishes exactly when $u$ has no adjacent binary ones. Since $\dim V$ is one less than the binomial coefficient, this proves (3).

There are infinite families of both parities. For every integer $r\ge0$,

$$
q=2^{r+3}+3
\quad\Longrightarrow\quad\dim V\text{ is even},
$$

whereas

$$
q=24\cdot2^r+3
\quad\Longrightarrow\quad\dim V\text{ is odd}.
\tag{5}
$$

Every odd $q\not\equiv3\pmod8$ also has odd $\dim V$. These are statements about parity, not constructions of matrices attaining corank zero or one.

For completeness, among $0\le u<2^m$, the number with no adjacent binary ones is $F_{m+2}$, where $F_0=0,F_1=1$; this follows by separating binary strings according to their initial zero or initial pair $10$. Thus there are $F_{m+2}-1$ even-dimensional cases with $5\le q<8\cdot2^m+3$. Their natural density among odd integers is zero.

## Exact effective coefficient space

Polarize the actual quadratic coefficient map:

$$
\mathcal P(\beta,\eta)
=A_{\beta+\eta}-A_\beta-A_\eta
=\beta M\eta+\eta M\beta.
\tag{6}
$$

Its coefficient radical is

$$
\mathcal R=
\{\eta\in E^q:\mathcal P(\beta,\eta)=0
\text{ for every }\beta\in E^q\}.
$$

Because $\mathcal P(\eta,\eta)=2A_\eta$, this is exactly the space of directions satisfying $A_{\beta+t\eta}=A_\beta$ for every $\beta$ and every scalar $t$.

**Theorem.** The coefficient radical is exactly

$$
\boxed{\mathcal R=DE^3.}
\tag{7}
$$

The inclusion $DE^3\subseteq\mathcal R$ follows directly from
$M(D\theta\,a)=\theta a$ and $\beta\theta=-\theta\beta$ for $\theta\in E^3$; the two terms of (6) cancel. To prove equality, use the symplectic Lefschetz decomposition

$$
E^q=
\bigoplus_{j=0}^{s+1}L^jP^{q-2j},
\qquad
DE^3=L^sP^3\oplus L^{s+1}P^1.
\tag{8}
$$

The summands are pairwise nonisomorphic irreducible symplectic representations. Since $\mathcal R$ is a symplectic subrepresentation, it suffices to show that each summand indexed by $0\le j\le s-1$ contains a direction outside $\mathcal R$.

Choose Darboux coordinates $x_i,y_i$, with $z_i=x_iy_i$ and $L=\sum_i z_i$. Fix such a $j$, choose an index set $I$ of size $q-2j$, and choose $i\in I$. Set

$$
U=\{1,\ldots,n\}\setminus I,
\qquad |U|=s+2j,
\qquad L_U=\sum_{t\in U}z_t,
\qquad \eta=L^j x_I.
$$

Choose $A\subset U$ of size $2j+1$ and put $h=x_A$. This is possible since $s\ge1$, and $h$ is primitive on the symplectic space indexed by $U$. Its Lefschetz string has length $s-1$, so

$$
L_U^s h=0,\qquad L_U^{s-1}h\ne0.
$$

Take the actual source vector

$$
b=y_iL_U^{s-j-1}h\in E^{2s}.
$$

Then

$$
\eta b=\pm x_{I\setminus\{i\}}z_iL_U^{s-1}h,
\qquad
M(\eta b)=\pm\frac1s x_{I\setminus\{i\}}h.
\tag{9}
$$

The second identity follows by multiplying its right-hand side by $D$: all pairs indexed by $I\setminus\{i\}$ disappear, and

$$
(L_U+z_i)^s h=s z_iL_U^{s-1}h.
$$

Next choose any index set $B$ of size $2s-1$ and set $a=x_i y_B\in E^{2s}$. Since $\eta$ contains $x_i$, one has $\eta a=0$. But (9) gives

$$
aM(\eta b)-bM(\eta a)
=\pm\frac1s x_Ix_Ay_B\ne0.
\tag{10}
$$

All the displayed one-forms are distinct; $x_Ix_A$ uses $q+1=2s+4\le n$ different $x$-coordinates. Pairing (6) against $a,b$ yields

$$
\langle a,\mathcal P(\beta,\eta)b\rangle
=\int_W\beta\bigl(aM(\eta b)-bM(\eta a)\bigr).
\tag{11}
$$

A complementary exterior monomial $\beta\in E^q$ makes (11) nonzero. Thus $\eta\notin\mathcal R$ for every indicated $j$. This proves (7).

Consequently the actual effective coefficient space is

$$
\boxed{
E^q/(DE^3)
\simeq\bigoplus_{j=0}^{s-1}L^jP^{q-2j}.
}
\tag{12}
$$

The polarized coefficient map is faithful on this quotient: no nonzero coefficient direction annihilates its pairing with every other direction. This does not assert injectivity of the quadratic map $\beta\mapsto A_\beta$, or nondegeneracy of any particular $A_\beta$. In particular, the construction proves that every surviving primitive summand is active, while a witness attaining the parity-allowed minimal corank remains unknown.

## Generic stationary kernel

Let $r$ be the maximum rank of $A_\beta$ over the actual coefficient space, and choose $\beta$ on the nonempty open where this maximum is attained. Put

$$
K=\ker A_\beta,\qquad \kappa=\dim K,
\qquad w_c=M(\beta c)\quad(c\in K).
$$

Representatives of $c$ are taken in $E^{q-3}$; changing $c$ by a multiple of $D$ changes $w_c$ by a multiple of $\beta$. In particular $\beta w_c=0$.

**Stationarity identity.** At every coefficient in this maximum-rank open,

$$
\boxed{
k\,w_c=c\,w_k
\quad\text{in }E^{2q-3}
\qquad(k,c\in K).
}
\tag{13}
$$

To prove it, fix an arbitrary coefficient direction $\eta\in E^q$. The kernel of $A_{\beta+t\eta}$ is a vector bundle near $t=0$, so $c$ extends to a local kernel section $c(t)$. Differentiating and pairing with $k\in K$ gives

$$
\begin{aligned}
0
&=\left\langle k,
\left(\eta M\beta+\beta M\eta\right)c\right\rangle\\
&=\int_W\eta\bigl(k w_c-c w_k\bigr).
\end{aligned}
\tag{14}
$$

The term containing $c'(0)$ vanishes because $k$ annihilates the image of $A_\beta$. Since (14) holds for every actual $\eta$ and exterior top pairing is perfect, it proves (13).

The expression in (13) is independent of the representatives: replacing $k$ by $k+tD$ changes it by $t(Dw_c-c\beta)=0$, and similarly for $c$. It already lies in $\operatorname{Ann}(D)$, since

$$
D(k w_c-c w_k)=k\beta c-c\beta k=0.
$$

Thus the gauge directions $DE^3$ impose no extra information in (14), while the faithful effective coefficient quotient detects the remaining expression.

Identity (13) is stronger than isotropy for a single scalar pairing. It is nevertheless an identity in an exterior algebra, which has zero divisors. It does not imply that $k,c$ are proportional, and no bound $\kappa\le1$ follows from it.

## Automatic compressed rows at every generic corank

Fix any actual even coefficient $\alpha$. Use the notation

$$
B_v=\beta M(v\alpha)+(v\alpha)M\beta,
\qquad C_v=(v\alpha)M(v\alpha),
$$

and choose $V=K\oplus H$, with the alternating restriction $A_H:H\to H^*$ invertible. The [actual compressed cross row](20261027-constant-secondary-kernel-schur-reduction.md#actual-compressed-cross-row) is

$$
\langle k,B_vc\rangle
=\int_W v\alpha(k w_c-c w_k).
$$

Consequently its restriction to $K\times K$ vanishes for every $\alpha$ and $v$ at a generic maximum-rank $\beta$, whatever the value of $\kappa$.

There is also a second automatic cancellation. Set

$$
F(v)=A_{\beta-v\alpha}=A_\beta-B_v+C_v.
$$

The rank of $F(v)$ never exceeds $r$, because every $\beta-v\alpha$ is an actual odd coefficient. Its $H$ block is invertible as a rational matrix near $v=0$. Block elimination therefore gives the rational identity

$$
\boxed{
F_{KK}(v)
-F_{KH}(v)F_{HH}(v)^{-1}F_{HK}(v)=0.
}
\tag{15}
$$

Its terms of degrees one and two in $v$ are, respectively,

$$
\boxed{
(B_v)_{KK}=0,\qquad
(C_v)_{KK}=(B_v)_{KH}A_H^{-1}(B_v)_{HK}.
}
\tag{16}
$$

Equivalently, with $R_v=A_H^{-1}\pi_HB_v$,

$$
\pi_KB_v|_K=0,\qquad
\pi_K(B_vR_v-C_v)|_K=0.
$$

Thus both early compressed conditions in the [quadratic Schur parametrization](20261027-constant-secondary-kernel-schur-reduction.md#exact-quadratic-reduction) vanish identically for every generic $\kappa$, not only for $\kappa=1$. In its notation, $c\in K$ and the linear $K$-valued family $k_1$ are unrestricted by those two conditions. The final raw row and the requirement that the leading quadratic lie in $\mathcal F_2=\{va(v)\}$ remain essential.

This is a consequence of the actual coefficient family having constant maximum rank near the chosen point. It does not construct a polynomial kernel: the rational kernel graph in (15) need not admit a section of polynomial degree two satisfying the infinity condition.

## Actual variation of the even column

The preceding stationarity does not cover all even-column directions. Let

$$
D_t=D+t\Delta,\qquad \Delta\in E^{q-3},
$$

and suppose $D_t:E^q\to E^{2q-3}$ remains invertible near zero. This is automatic for sufficiently small $t$, since it is invertible at $t=0$. Keep $\beta$ fixed and put

$$
M_t=(D_t:E^q\to E^{2q-3})^{-1},
\qquad A_t=\beta M_t\beta.
$$

Choose a fixed complement of $\mathbb CD$ in $E^{q-3}$. It also identifies $E^{q-3}/\mathbb CD_t$ near zero, so these alternating matrices can be differentiated on one fixed source. The inverse rule gives

$$
\boxed{
M'_0=-M\Delta M,\qquad
\langle k,A'_0c\rangle
=-\int_W\Delta\,w_k w_c
\qquad(k,c\in K).
}
\tag{17}
$$

The formula is independent of representatives, because $\beta w_c=\beta w_k=0$. It is an actual even-column variation, supported on the same hyperplane $W$; it does not replace the column by an independent alternating matrix.

The part tangent to the symplectic-power family is also constrained. The orbit of $L^s$ under $\operatorname{GL}(W)$ has tangent space

$$
L^{s-1}E^2\subset E^{q-3}.
$$

Indeed, nondegenerate two-forms form an open orbit, and differentiating the power map gives $sL^{s-1}\delta L$. By coordinate covariance, the maximum odd-coefficient rank is the same at every column in this orbit. For the fixed $\beta$, rank along an orbit curve is therefore at most $r$ and equals $r$ at zero. Its compressed derivative vanishes. Applying (17) to every such tangent direction proves

$$
\boxed{
L^{s-1}w_k w_c=0
\qquad(k,c\in K)
}
\tag{18}
$$

at every maximum-rank $\beta$ for the original power column.

Consequently the relevant product map is

$$
\boxed{
\begin{aligned}
\mathfrak p_\beta:\ \Lambda^2K
&\longrightarrow
\operatorname{Ann}(L^{s-1})_{2q},\\
k\wedge c&\longmapsto w_k w_c.
\end{aligned}
}
\tag{19}
$$

Its target is naturally dual, by top pairing, to the actual normal coefficient space

$$
\mathcal N_D=
E^{q-3}/\bigl(L^{s-1}E^2\bigr).
$$

Indeed, a form in $E^{2q}$ annihilates every $L^{s-1}\delta L$ if and only if its product with $L^{s-1}$ is zero. This isolates the directions transverse to the symplectic-power orbit.

The product map also respects the effective odd coefficient. Under $\beta\mapsto\beta+D\eta$, one has $w_c\mapsto w_c+\eta c$, and

$$
(w_k+\eta k)(w_c+\eta c)-w_k w_c
=\eta(k w_c-c w_k)=0
$$

by (13). Thus (19), at a generic coefficient, is unchanged by the full translation gauge.

## Conditional normal rank drop

For an actual direction $\Delta$, let $\mathfrak q_\Delta$ be the alternating form on $K$ given by the right-hand side of (17). If its rank is $a>0$, then for generic sufficiently small nonzero $t$,

$$
\boxed{
\operatorname{corank}A(D+t\Delta,\beta)
\le \kappa-a.
}
\tag{20}
$$

To see this, use the fixed decomposition $V=K\oplus H$. Its $H$ block remains invertible. The Schur complement on $K$ equals $t\mathfrak q_\Delta+O(t^2)$, so a nonzero $a\times a$ minor of its first coefficient gives a nonzero minor for generic $t$. The full rank therefore increases by at least $a$.

In particular, if some $w_k w_c$ is nonzero, perfect top pairing supplies an actual $\Delta$ with $\mathfrak q_\Delta(k,c)\ne0$. Since an alternating form has even rank, this gives a corank drop of at least two. By (18), that $\Delta$ must have a nonzero class in $\mathcal N_D$. The same hypothesis is equivalent to the nonzero normal product map in (19).

The nonzero-product hypothesis is not proved. If all the products $w_k w_c$ vanish, every first-order even-column compression in this chart vanishes as well; higher variation or the remaining full-pencil conditions would be needed. When $s=1$, the power orbit already fills the open set of even columns of degree two, $\mathcal N_D=0$, and (18) gives the zero product map automatically.

## Scope

The parity obstruction, exact effective coefficient quotient, and generic stationary identities are uniform statements about the actual exterior coefficients. They explain why further linear $\beta$ gauge reduction is unavailable and why the two early compressed rows do not reduce the generic constant kernel.

The normal product (19) gives a concrete sufficient condition for an actual full-even-column perturbation to decrease that kernel. Its nonvanishing, attainment of the parity-allowed minimal corank, elimination of the final quadratic obstruction, and a projected $9\rho$ bound remain open. No such conclusion follows from the faithfulness theorem or from stationarity alone.
