# Second-order closure at the accepted seed

Date: 2026-10-25. Author: Lacia research team. Status: direct theoretical deduction from the accepted generic seed and full coefficient variation; awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. This note strengthens the necessary structure of a raw common radical; it does not prove its cohomological quotient vanishes.

## Setup

Use the notation and full-coefficient constant-rank open of [primitive annihilation](seed-radical-primitive-annihilation-20261025.md). Thus $q\ge3$ is odd, $N=3q+1$, $p=q+1$ is even, $E=\Lambda V$, and

\[
\mathcal R_\beta
=\{a\in\ker(\beta:E_p\to E_{2q+1}):aK_\beta^p=0\},
\qquad R=\mathcal R_\beta/(\beta V).
\]

The accepted gap gives $\ker(\beta:E_q\to E_{2q})=\mathbb C\beta$. For $a\in\mathcal R_\beta$, choose local regular primitives, linear in $A\in E_{q-1}$,

\[
\beta P_A=Aa,
\qquad aP_A=0,
\qquad
W_a=\mathbb C\beta+\operatorname{im}P
=\{P\in E_q:\beta P\in aE_{q-1}\}.
\tag{1}
\]

The second equality in (1) is the additional primitive-annihilation theorem. Write $W_a^2$ for the linear span of products $PQ$ with $P,Q\in W_a$, not for the set of such products.

## Product closure

Extend $a$ locally to a section $a(\beta)$ of the raw radical bundle, and let $D_a(\eta)=\partial_\eta a$. Differentiating $\beta a=0$, $a^2=0$, and $aP_A=0$ gives

\[
\beta D_a(\eta)=-\eta a,
\qquad aD_a(\eta)=0,
\qquad D_a(\eta)P_A=-a\,\partial_\eta P_A.
\tag{2}
\]

Multiplying the last identity by $P_B$ proves

\[
\boxed{\quad D_a(\eta)W_a^2=0
\quad\text{for every actual coefficient direction }\eta\in E_q.\quad}
\tag{3}
\]

This is a top-degree identity: $p+2q=N$. It also covers products involving $\beta$, since $D_a(\eta)\beta P_A=-\eta aP_A=0$.

For $b\in\mathcal R_\beta$, the mixed primitive identity $bP_A=-aP_b(A)$ similarly gives

\[
\mathcal R_\beta W_a^2=0.
\tag{4}
\]

Every product in $W_a^2$ is a $\beta$-cycle in degree $2q$, by (1). The boundary part of this product space has the stronger property

\[
\boxed{\quad
W_a^2\cap\beta E_q
\subseteq\beta\operatorname{Ann}(a)^q.
\quad}
\tag{5}
\]

Indeed, write $X=\beta U\in W_a^2$ with $U\in E_q$. Equation (3) and (2) imply

\[
0=D_a(\eta)X
=D_a(\eta)\beta U
=-\eta aU
\qquad\text{for every }\eta\in E_q.
\]

Perfect top-wedge pairing gives $aU=0$. Every lift $U$ has this property, since two lifts differ by a multiple of $\beta$.

Put $M=\binom Nq$, $r_j(a)=\operatorname{rank}(a:E_j\to E_{p+j})$, and

\[
b_a=\dim(W_a^2\cap\beta E_q).
\]

The kernel of $\beta$ on $\operatorname{Ann}(a)^q$ is exactly $\mathbb C\beta$, so (5) implies

\[
\boxed{\quad r_q(a)+b_a\le M-1.\quad}
\tag{6}
\]

Because $\beta W_a=aE_{q-1}\subset W_a^2\cap\beta E_q$, this strengthens $r_q(a)+r_{q-1}(a)\le M-1$ whenever $b_a>r_{q-1}(a)$.

There is also a consistent second primitive. From (2),

\[
T_{\eta,A}=D_a(\partial_\eta P_A)\in E_p,
\qquad
\beta T_{\eta,A}=D_a(\eta)P_A,
\qquad aT_{\eta,A}=0.
\tag{7}
\]

Any other primitive differs by a vector of $K_\beta^p$, which $a$ annihilates. Equation (7) follows from the already established first derivatives; it is not an independent additional restriction and does not require a new high-degree exactness argument.

## Canonical derivative map

Set

\[
H=H_\beta^p,
\qquad \overline H=H/R=K_\beta^p/\mathcal R_\beta.
\]

For each $A\in E_{q-1}$, the coefficient vector field $P_A$ yields a cycle

\[
\widetilde C_A=D_a(P_A)\in K_\beta^p,
\qquad
C_a(A)=[\widetilde C_A]\in\overline H,
\tag{8}
\]

because $\beta D_a(P_A)=-P_Aa=0$. The map $C_a:E_{q-1}\to\overline H$ is intrinsic to the raw pair $(\beta,a)$:

* Two local raw-radical sections with the same value at $\beta$ have derivatives differing by a vector of $\mathcal R_\beta$.
* Changing $P_A$ by $c\beta$ changes $D_a(P_A)$ by $cD_a(\beta)$. Scale invariance $\mathcal R_{t\beta}=\mathcal R_\beta$ implies $D_a(\beta)\in\mathcal R_\beta$.

Differentiating $\beta P_B=Ba$ in direction $P_A$ gives

\[
B\widetilde C_A=P_AP_B+\beta\,\partial_{P_A}P_B.
\]

Consequently, in the actual cohomology,

\[
\boxed{\quad
[P_AP_B]=B[\widetilde C_A]
=-A[\widetilde C_B].
\quad}
\tag{9}
\]

Here $\partial_{P_A}P_B$ means the derivative at the point, applied to the value of the coefficient vector field; no derivative of $P_A$ is included.

The primary action $M_A:H\to H_\beta^{2q}\simeq H^*$ is the symmetric form

\[
M_A(x,y)=\operatorname{top}(Axy),
\]

since $p$ and $q-1$ are even. Its common radical is $R$, so it descends to a symmetric form on $\overline H$ with values in $R^\perp\simeq\overline H^*$. In this notation (9) says

\[
M_BC_a(A)+M_AC_a(B)=0,
\qquad M_AC_a(A)=0.
\tag{10}
\]

## Alternating tensor

Let

\[
U_a=\operatorname{im}C_a\subset\overline H,
\qquad k_a=\dim U_a,
\qquad
Q_a=\operatorname{span}\{[P_AP_B]:A,B\in E_{q-1}\},
\qquad h_a=\dim Q_a.
\]

The subspace $U_a$ is simultaneously totally isotropic for every residual primary form:

\[
\boxed{\quad M_A(U_a,U_a)=0\quad\text{for all }A.\quad}
\tag{11}
\]

To prove this, consider $T(A,B,D)=M_A(C_a(B),C_a(D))$. Equation (10) makes it skew in $A,B$, while symmetry of $M_A$ makes it symmetric in $B,D$. Alternating these two transpositions gives $T=-T$, hence $T=0$ in characteristic zero.

If $C_a(A)=0$, equation (9) gives $[P_AP_B]=0$ for every $B$. Thus (9) factors through a surjective alternating map

\[
\Phi_a:\Lambda^2U_a\longrightarrow Q_a,
\qquad
\Phi_a(C_a(A),C_a(B))=[P_AP_B].
\tag{12}
\]

This vector-valued alternating form has zero common radical. Indeed, if $u=C_a(A)$ and $\Phi_a(u,U_a)=0$, then $M_Bu=0$ for every $B$ by (9); the common radical of the residual pencil on $\overline H$ is zero, so $u=0$.

Equation (11) says that $Q_a\subset\overline H^*$ annihilates $U_a$. With $n=\dim\overline H$, one obtains

\[
\boxed{\quad
h_a\le\min\left\{\binom{k_a}{2},n-k_a\right\}.
\quad}
\tag{13}
\]

Moreover,

\[
C_a=0
\quad\Longleftrightarrow\quad
Q_a=0
\quad\Longleftrightarrow\quad
W_a^2\subset\beta E_q.
\tag{14}
\]

If these spaces are nonzero, then $k_a\ge2$ and $h_a\ge1$. If $k_a$ is odd, $h_a\ge2$: a scalar-valued alternating form on an odd-dimensional space cannot have zero radical.

Let $\delta$ be the generic corank of the residual primary form $M_A$ on $\overline H$. If $C_a\ne0$, then

\[
\boxed{\quad
\delta\ge\max\{1,k_a-h_a\}
\ge\max\{1,2k_a-n\}.
\quad}
\tag{15}
\]

For generic $A$, the nonzero vector $u=C_a(A)$ lies in $\ker M_A$. More precisely, by (9), $M_A|_{U_a}$ is, up to sign, contraction $\Phi_a(u,-)$, whose rank is at most $\min\{h_a,k_a-1\}$. Its kernel therefore has dimension at least $\max\{1,k_a-h_a\}$. This proves (15). The full primary corank is $\dim R+\delta$.

Thus generic primary corank equal to the common-radical dimension forces $C_a=0$ for every raw radical vector. Under that extra hypothesis, (5) applies to all products, and (6) becomes

\[
r_q(a)+\dim W_a^2\le M-1.
\tag{16}
\]

Without that hypothesis, the exact dimension bookkeeping is

\[
h_a=\dim W_a^2-b_a.
\tag{17}
\]

Equations (13), (15), and (17) restrict the possible nonboundary product space; they do not currently bound it tightly enough to eliminate $R$.

## Representative dependence

The canonicality in (8) concerns a fixed raw pair $(\beta,a)$. It does not assert descent under $a\mapsto a+\beta v$. There is a precise obstruction. For $a'=a+\beta v$, choose $P'_A=P_A+vA$. Then

\[
[P'_AP'_B]=[P_AP_B]+v[S_{A,B}],
\qquad
S_{A,B}=AP_B-BP_A\in K_\beta^{2q-1}.
\tag{18}
\]

The cycle assertion follows from $\beta S_{A,B}=ABa-BAa=0$. The correction in (18) can involve the surviving degree-$(2q-1)$ cohomology. Its vanishing is not supplied by the accepted lower gap or primitive annihilation. This is the same lower-socle layer dual to the unresolved degree-$(q+2)$ generator interaction.

## Remaining condition

The new unconditional conclusions are product-boundary lift closure (5), its rank bound (6), and the intrinsic raw-pair derivative tensor (8)–(15). An iterative primitive alone does not close the argument: nonboundary products $[P_AP_B]$ measure precisely the failure of primitive coefficient derivatives to remain inside the raw radical. A proof that these products vanish, or a useful bound on their alternating tensor combined with the actual exterior action, would be needed for a further step. No common-radical vanishing, jointly injective primary pair, or new RC range is claimed.
