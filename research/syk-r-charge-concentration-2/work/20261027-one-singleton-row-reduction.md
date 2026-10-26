# One-singleton reduction of the power row map

Date: 2026-10-27. Author: Lacia research team.

Status: the highest-vector reduction, its exact Boolean block formula, and the two failed-ansatz criteria below are proved uniformly. Injectivity of the resulting Boolean maps is not proved. This is a reduction of the direct power-family row problem, not a new generic-rank or RC conclusion.

The [unit entry](../ENTRY.md) was read in full. No finite $(q,N)$ instance, enumeration, or numerical rank computation is used. This note uses the proved operators $R_s,B_s$ from the [two-power kernel parametrization](20261025-two-power-kernel-operator.md) without reproving that parametrization.

## Coefficient family

Retain $s\ge1$, $n=3s+3$, $W=\bigoplus_i(\mathbb Ce_i\oplus\mathbb Cf_i)$, and

$$
z_i=e_i\wedge f_i,\qquad
L=\sum_i z_i,\qquad
A=\sum_i\lambda_i z_i,\qquad
\alpha=A^{s+1},
$$

with distinct nonzero weights. Let $E^r=\Lambda^rW$ and

$$
M=(L^s:E^{2s+3}\longrightarrow E^{4s+3})^{-1}.
$$

The actual operator to be tested is

$$
\Phi_\beta(w)=\alpha M(\beta R_sw)-\beta B_sw,
\qquad w\in E^{2s-2},
\tag{1}
$$

where $\alpha R_s=L^sB_s$. Consider the coefficient subspace

$$
\boxed{
\beta=\sum_{i=1}^n e_iP_i(z_{[n]\setminus\{i\}}),
\qquad P_i\in(T_{[n]\setminus\{i\}})_{s+1},
}
\tag{2}
$$

and $T_I=\mathbb C[z_i:i\in I]/(z_i^2)$ denotes the Boolean algebra on an index set $I$. Each term in (2) has exactly one positive singleton and total exterior degree $2s+3$. The polynomials $P_i$ can be chosen independently, but their restrictions to different index subsets cannot.

## Highest-vector reduction

Let $U$ be the product of the commuting unipotent groups

$$
e_i\longmapsto e_i,\qquad
f_i\longmapsto f_i+t_i e_i.
\tag{3}
$$

Both $L$ and $A$ are fixed by $U$, as is every coefficient (2). All the operators in (1) therefore commute with $U$. In particular, $\ker\Phi_\beta$ is a $U$-stable subspace.

Every nonzero finite-dimensional space preserved by commuting nilpotent operators has a nonzero common kernel vector: take the kernel of one operator and repeat, noting that the remaining operators preserve it. Applying this to the infinitesimal generators of (3) gives

$$
\boxed{
\Phi_\beta\text{ is injective}
\quad\Longleftrightarrow\quad
\Phi_\beta|_{(E^{2s-2})^U}\text{ is injective}.
}
\tag{4}
$$

On an individual pair, the invariant subspace is spanned by $1,e_i,z_i$. Thus the domain in (4) has the direct decomposition

$$
(E^{2s-2})^U
=\bigoplus_{a=0}^{s-1}\ \bigoplus_{|S|=2a}
e_S(T_{[n]\setminus S})_{s-a-1},
\tag{5}
$$

where $e_S$ is ordered increasingly. Multiplication by (2) can only add one positive singleton to such a monomial; it cannot remove a negative singleton because none is present. The operators $R_s,B_s,M$ preserve each singleton pattern. Consequently the summand indexed by $a$ in (5) maps into the output with exactly $2a+1$ positive singletons. Different values of $a$ do not interact.

Set $j=s-a$. After replacing each Boolean target by its complementary-degree vector space, the relevant dimensions are those of

$$
\bigoplus_{|S|=2a}(T_{[n]\setminus S})_{j-1}
\longrightarrow
\bigoplus_{|J|=2a+1}(T_{[n]\setminus J})_j.
\tag{6}
$$

The formula below keeps the actual high-degree output instead, so no choice of complement identification enters the operator itself.

## Local Boolean operator

Fix an output singleton set $J$ of size $2a+1$, put $U_J=[n]\setminus J$, and abbreviate $U=U_J$. Then

$$
|U|=n-2a-1=s+2j+2.
$$

Write $L_U,A_U,A_U^{[2]},\Lambda_U,H_U$ for the restrictions of the usual pair operators to $T_U$, where

$$
\Lambda_U=\sum_{h\in U}\partial_h,
\qquad
H_U=\sum_{h\in U}\lambda_h(1-2z_h\partial_h).
$$

Here $\partial_h$ is Boolean lowering; it is not being used as a derivation of the quotient algebra. Define the central Lefschetz inverse

$$
M_U=(L_U^s:(T_U)_{j+1}\longrightarrow(T_U)_{s+j+1})^{-1}.
\tag{7}
$$

It exists because the two degrees sum to $|U|$. For $P\in(T_U)_{s+1}$, put

$$
\boxed{
K_{P,U}(x)=A_U^{s+1}M_U(Px)
-P M_U(A_U^{s+1}x),
\qquad x\in(T_U)_j.
}
\tag{8}
$$

Its value lies in $(T_U)_{s+j+2}$ and is annihilated by $L_U^s$.

For $i\in J$, the input associated to $S=J\setminus\{i\}$ has a unique expression

$$
w_S=w_0+z_iw_1,
\qquad
w_0\in(T_U)_{j-1},\quad w_1\in(T_U)_{j-2}.
$$

Use the zero space for a negative degree. Let $C=(s+2)(s+3)$. Restricting $R_sw_S$ to $z_i=0$ gives the explicit degree-$j$ polynomial

$$
\boxed{
\rho_{i,U}(w_S)=
\left(A_U^{[2]}-\frac{A_U(H_U+\lambda_i)}{s+2}
-\frac{A_U^2\Lambda_U}{C}\right)w_0
-\frac{A_U^2}{C}w_1.
}
\tag{9}
$$

Indeed, at $z_i=0$ the operator $H_A$ contributes $H_U+\lambda_i$ on $w_0$, while $\Lambda_Lw_S$ restricts to $\Lambda_Uw_0+w_1$. Every term still containing $z_i$ disappears.

The companion also has a simple restriction. Since $\alpha R_sw_S=L^sB_sw_S$, restriction to $z_i=0$ and (7) imply

$$
(B_sw_S)|_{z_i=0}
=M_U\bigl(A_U^{s+1}\rho_{i,U}(w_S)\bigr).
\tag{10}
$$

No additional companion choice is made here.

Define $\epsilon(i,J)$ by $e_i e_{J\setminus\{i\}}=\epsilon(i,J)e_J$. Equations (8)–(10) give the complete highest-vector block:

$$
\boxed{
(F_a w)_J
=\sum_{i\in J}\epsilon(i,J)
K_{P_i|_U,U}\bigl(\rho_{i,U}(w_{J\setminus\{i\}})\bigr),
\qquad U=[n]\setminus J.
}
\tag{11}
$$

The output lies in $\bigoplus_{|J|=2a+1}(T_{[n]\setminus J})_{s+j+2}$. To verify (11), the factor $e_S$ removes all variables indexed by $S$ from $P_i$, and the added factor $e_i$ removes every term containing $z_i$ from both $R_sw_S$ and its companion. The middle inverse on this output singleton pattern is exactly (7). Substitution into (1) then gives (8) with the displayed sign.

Combining (4), (5), and (11) proves the exact criterion

$$
\boxed{
\Phi_\beta\text{ is injective}
\quad\Longleftrightarrow\quad
F_a\text{ is injective for every }0\le a\le s-1.
}
\tag{12}
$$

This is a statement for every $s$, rather than a list of finite instances. It reduces the question to linked Boolean blocks; it does not establish their rank.

## Local constraint

The operators (8) are constrained skew forms. With the Boolean top pairing and $x,y\in(T_U)_j$, self-transposition of the central inverse gives

$$
\operatorname{top}_U\bigl(yK_{P,U}(x)\bigr)
=-\operatorname{top}_U\bigl(xK_{P,U}(y)\bigr).
\tag{13}
$$

For example, move $M_U$ in the first term of (8) across the pairing to obtain $\operatorname{top}_U(PxM_U(A_U^{s+1}y))$, and do the same with the second term. This is the negative of the expression with $x,y$ exchanged.

Moreover,

$$
K_{P,U}=0
\quad\text{if}\quad
P\in L_U^s(T_U)_1+\mathbb C A_U^{s+1}.
\tag{14}
$$

For $P=L_U^s\ell$, the first inverse in (8) is $\ell x$, and the second term becomes $\ell A_U^{s+1}x$ after commuting $L_U^s$ through $\ell$. The two terms cancel. The case $P=A_U^{s+1}$ is immediate. When $a=0$, so $j=s$, every $K_{P,U}$ also kills $L_U^s$.

Both restrictions matter. The blocks in (11) cannot be replaced by arbitrary skew matrices, nor can the polynomials $P_i|_U$ be chosen independently for different $U$. The [universal row-radical theorem](20261025-two-power-universal-row-radical.md) proves detection by coefficients that may depend on the input, and does not supply the simultaneous injectivity required in (12).

## Singleton transversal obstruction

There is a uniform obstruction for sparse or factored structured coefficients. Choose $r$ distinct pair indices $I$, and on each choose one direction $g_i\in\{e_i,f_i\}$. Suppose

$$
1\le r\le2s-2,
\qquad
\beta\in(g_i:i\in I)\subset\Lambda W.
\tag{15}
$$

Equivalently, every coordinate monomial of $\beta$ contains at least one of the chosen singleton directions. Let $g_I$ be their exterior product and let $W_{I^c}$ be the sum of the other symplectic pairs. Then

$$
\boxed{
g_I\wedge\Lambda^{2s-2-r}W_{I^c}\subseteq\ker\Phi_\beta,
\qquad
\dim\ker\Phi_\beta\ge
\binom{6s+6-2r}{2s-2-r}.
}
\tag{16}
$$

Indeed, $R_s$ and $B_s$ preserve the fixed singleton directions $g_i$. Both $\beta R_sw$ and $\beta B_sw$ vanish for every displayed $w$, since each monomial of $\beta$ repeats one of those directions. Equation (1) then vanishes term by term.

For the family (2), a sufficient failure condition is a set of at most $2s-2$ positive directions meeting every exterior monomial of $\beta$. In particular, any member of (2) with at most $2s-2$ nonzero exterior monomials fails: select one positive direction from each monomial and discard repetitions. This observation does not obstruct dense choices of the $P_i$.

## Lagrangian bidegree obstruction

Let $X=\langle e_1,\ldots,e_n\rangle$ and $Y=\langle f_1,\ldots,f_n\rangle$. Relative to $W=X\oplus Y$, the operators $R_s$ and $B_s$ have bidegrees $(1,1)$ and $(2,2)$, while $M$ has bidegree $(-s,-s)$. Thus, if $\beta$ has bidegree $(r,2s+3-r)$, both terms of $\Phi_\beta$ send source bidegree $(p,2s-2-p)$ to

$$
(p+r+2,\ 4s+3-p-r).
\tag{17}
$$

This can be nonzero only when

$$
s-r\le p\le3s+1-r.
\tag{18}
$$

In particular, the seemingly large family of two pure Lagrangian forms always fails:

$$
\boxed{
\beta\in\Lambda^{2s+3}X+\Lambda^{2s+3}Y
\quad\Longrightarrow\quad
\Lambda^{s-1}X\otimes\Lambda^{s-1}Y
\subseteq\ker\Phi_\beta.
}
\tag{19}
$$

For the $X$-supported part, set $r=2s+3$ in (17); the first target degree is $3s+4>n$ on the indicated source. For the $Y$-supported part, the second target degree is $3s+4>n$. Hence both terms vanish. The forced kernel has dimension $\binom{3s+3}{s-1}^2$, and the statement includes $s=1$, where the entire one-dimensional source is killed.

## Remaining point

The one-positive-singleton coefficient family avoids this last pure-Lagrangian obstruction and admits the exact test (12). A witness would require one collection of polynomials $P_i$ for which all the linked maps (11) are injective. No such uniform collection has been established here. The reduction and obstructions delimit this direct power-family route without promoting universal class-dependent detection to a single-coefficient rank theorem.
