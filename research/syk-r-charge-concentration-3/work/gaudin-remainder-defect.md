# A nonzero projection associator and the full resolvent kernel

Date: 2026-10-28. Status: the projection obstruction and complete generating-kernel formulas below are proved; independent review pending. Cancellation of the actual joint-kernel defect remains unproved.

The question is whether the two terms in [gaudin-remainder-closure.md](gaudin-remainder-closure.md), equation (12), cancel on $\ker\mathcal D_p\cap\ker\mathfrak B_h$. This note does not repackage that recurrence as a rank assertion. It identifies an actual nonzero obstruction to the ordinary ideal/socle shortcut and gives a smaller generating determinant retaining every remainder and every Schur column of $\mathfrak B_h$.

## The compressed products do not form an algebra action

Retain the actual finite operators

$$
\mathcal D=\mathcal D_p,\quad
\mathcal V=\mathcal V_p,\quad
\mathcal Q=\mathcal D\mathcal V,\quad
\Pi=I-\mathcal V\mathcal Q^{-1}\mathcal D.
$$

Their source is the finite Grassmannian ring $\mathcal G_p$. For a class $f$, define $\mathcal L_f=\Pi M_f|_{\ker\mathcal D}$. Then the exact associator is

$$
\boxed{
\mathcal L_f\mathcal L_g-\mathcal L_{fg}
=-\Pi M_f\mathcal V\mathcal Q^{-1}\mathcal D M_g
\big|_{\ker\mathcal D}.
}
\tag{1}
$$

It is nonzero for the actual finite projector, uniformly in $p$. Put $q_r=h_r[2X]$ and let $p_1$ denote the first power sum. The exact vertex formulas give

$$
\mathcal V1=q_p,\qquad
\mathcal Vp_1=p_1q_p-q_{p+1},
$$

$$
\mathcal Dq_p=p+1,\qquad
\mathcal Dq_{p+1}=-2p_1,\qquad
\mathcal D(p_1q_p)=(p-1)p_1.
\tag{2}
$$

For example, expand $q_r[2(Y+x)]=\sum_{a=0}^r(a+1)x^a q_{r-a}[2Y]$ and use the exact coefficient definition of $\mathcal D$. Equation (2) gives $\mathcal Qp_1=(p+1)p_1$ and hence the explicit class

$$
\boxed{
\eta_p:=\Pi q_{p+1}
=\Pi(p_1q_p)
=\frac{(p-1)q_{p+1}+2p_1q_p}{p+1}\ne0.
}
\tag{3}
$$

This class lies in $\ker\mathcal D$. Its coefficient of $x_1^{p+1}$ is $p(p+3)/(p+1)$, so it is a nonzero symmetric polynomial. Its degree $p+1$ is smaller than the first complete-function relation degree $2p$ in $\mathcal G_p$, so it remains nonzero in the finite quotient for every $p\ge2$.

Below degree $p$, $\Pi$ is the identity, while

$$
\Pi(p_1^p)=p_1^p-\frac{q_p}{p+1}.
$$

Therefore

$$
\boxed{
\mathcal L_{p_1}^{p+1}(1)
-\mathcal L_{p_1^{p+1}}(1)
=-\frac{\eta_p}{p+1}\ne0.
}
\tag{4}
$$

The class $\eta_p$ is outside the bounded separate-degree-$(p-1)$ rectangle, because of its nonzero $x_1^{p+1}$ coefficient. The accepted character comparison makes the quotient of the full test space by that rectangle one-dimensional in degree $p+1$; hence (3) is an explicit representative of the first missing direction.

Equations (1)--(4) rule out treating the $\mathcal L_f$ as an ordinary multiplication representation and then applying a usual ideal/socle argument. They also show why generation of the uncompressed polynomial ring by power sums does not automatically generate every compressed action with the same relations. They do not show that the actual joint kernel fails to be preserved; that kernel could be zero.

## A Cauchy kernel for every actual Schur column

Let $Y$ have $p-1$ variables and work over the actual output ring $G=\mathcal G_{p-1}$. Let

$$
\mathscr A_Y=G[v]/(F_S(v)),\qquad T=M_v,
$$

with $F_S$ and $F_Y$ as in the accepted remainder formula. Thus $T^N=0$ and

$$
\det(I-zT)=H_Y(z),\qquad
H_Y(z)^{-1}=E_Y(-z).
\tag{5}
$$

Introduce an auxiliary alphabet $X=(x_1,\ldots,x_p)$ and put

$$
D_X(v)=\prod_{x\in X}(1-xv),\qquad
P_X(Z)=\prod_{x\in X,z\in Z}(1-xz)^{-1}.
$$

The Cauchy expansion means that

$$
\boxed{
\mathscr K_h(X,Y):=\mathfrak B_h(P_X)(Y)
=\sum_{\lambda\subseteq(2p-1)^p}
s_\lambda(X)\,\mathfrak B_h(s_\lambda)(Y).
}
\tag{6}
$$

Thus this single generating kernel records every column of the full finite operator, not only the inherited rectangle.

All rational factors in the following calculation are formal units in the auxiliary variables. The Cauchy input is first used coefficientwise in the accepted divided-symmetrization identity, so no separate truncation of its one-root factor is assumed. Its inverses on $\mathscr A_Y$ are finite because $T^N=0$. No inverse of a parameter difference or unknown matrix determinant is taken.

## Cancellation of the external beta factor

In the accepted $2p\times2p$ remainder determinant, use

$$
A(v)=F_Y(v)(1+uv),\qquad
B(v)=D_X(v)^{-1}(1-cuv),\qquad c=\frac{t}{1-t}.
$$

Factor the invertible companion operator

$$
M=D_X(T)^{-1}(I-cuT)
$$

from all $2p$ coefficient rows. The second column block becomes $1,v,\ldots,v^{p-1}$. Its determinant factor is

$$
\det M
=\left(\prod_{x\in X}E_Y(-x)\right)H_Y(cu).
$$

The external factor in the accepted beta formula is $E_Y(-cu)$, so it cancels $H_Y(cu)$ exactly. Swapping the two column blocks cancels the defining sign $(-1)^{p^2}$, and the remaining determinant is its high-degree $p\times p$ block. Therefore

$$
\boxed{
\begin{aligned}
\mathscr K_h(X,Y)
={}&p!p\left(\prod_{x\in X}E_Y(-x)\right)
\int_0^1(1-t)^{2p-1}[u^p]\det\mathsf M(u,c;X,Y)\,dt,\\
\mathsf M_{rj}
={}&[v^{p+r}]
\left(
v^jF_Y(v)D_X(v)\frac{1+uv}{1-cuv}
\bmod F_S(v)
\right),\qquad 0\le r,j<p.
\end{aligned}
}
\tag{7}
$$

Equation (7) is an exact reduction of the full actual remainder formula. In particular, each remainder stays inside the displayed matrix entry. Factoring the formal unit has not replaced the remainder by an unrestricted resultant.

Each auxiliary variable $x\in X$ occurs with degree at most $p-1$ in the prefactor and at most $p$ in the determinant. Hence the kernel has separate degree at most $2p-1$ in $X$, exactly the full input rectangle in (6).

## A finite mixed-minor formula

The beta integral in (7) can be performed explicitly without changing the coefficient. Define only $p+1$ matrices

$$
\boxed{
(\mathsf K_m)_{rj}
=[v^{p+r}]
\bigl(v^{j+m}F_Y(v)D_X(v)\bmod F_S(v)\bigr),
\qquad 0\le m\le p.
}
\tag{8}
$$

Since

$$
\frac{1+uv}{1-cuv}
=1+(1+c)\sum_{m\ge1}c^{m-1}u^mv^m,
$$

the coefficient $[u^p]$ uses only the matrices (8). For a tuple $\mathbf m=(m_0,\ldots,m_{p-1})$ with nonnegative entries and $\sum_jm_j=p$, let $\ell(\mathbf m)$ count its positive entries. Let $\det[\mathsf K_{m_j}^{(j)}]$ mean the determinant with column $j$ taken from $\mathsf K_{m_j}$. The complete formula is

$$
\boxed{
\mathscr K_h(X,Y)
=\left(\prod_{x\in X}E_Y(-x)\right)
\sum_{\substack{m_0,\ldots,m_{p-1}\ge0\\\sum m_j=p}}
\frac{(p!)^2(p-\ell(\mathbf m))!}{(2p-\ell(\mathbf m))!}
\det[\mathsf K_{m_j}^{(j)}].
}
\tag{9}
$$

Indeed a choice with $\ell$ positive column powers contributes $(1+c)^\ell c^{p-\ell}$. Multiplication by the beta weight gives $t^{p-\ell}(1-t)^{p-1}$, whose integral is $(p-\ell)!(p-1)!/(2p-\ell)!$. The factor $p!p$ yields (9).

Every scalar coefficient in (9) is positive, but the mixed minors are not asserted positive. The natural companion pairing is indefinite, as recorded in [gaudin-remainder-closure.md](gaudin-remainder-closure.md#a-finite-companion-pairing). A positivity conclusion would require an additional identity controlling this particular collection of minors.

The matrices (8) retain all remainders through the already explicit low-plus-Hankel formula. Powers $v^m$ with $m\ge N$ are zero, and the only nonzero overflow powers are $v^{2p},\ldots,v^{N-1}$. Thus (9) is a finite coefficient-dependent formula for every constant block in all degrees.

## What remains for the actual joint kernel

The desired cancellation is still

$$
\left(
\mathfrak B_{p_mh}
+\mathfrak B_h\mathcal V\mathcal Q^{-1}\mathcal D_{[p-m]}
\right)P=0
\qquad(P\in\ker\mathcal D\cap\ker\mathfrak B_h).
$$

The first new test direction (3) demonstrates that the screening correction already changes the multiplication algebra precisely where the full remainder problem begins. It prevents an ordinary socle proof based only on uncompressed generators. Formula (9) retains the actual coefficients needed to test or prove a stronger compressed identity, but no identity annihilating the two terms above has been derived.

No actual joint-kernel vector, kernel-preservation theorem, or all-degree rank theorem is claimed. Full determinant nonvanishing and universal RC remain unresolved. No finite physical instance, numerical rank, result-record edit, or repository commit was used.
