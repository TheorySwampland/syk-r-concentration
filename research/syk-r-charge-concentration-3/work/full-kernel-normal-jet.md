# Full-kernel transport and the missing transverse jet identity

Date: 2026-10-28. Status: the complete kernel-jet law, polynomial gauge-cleared interpolation, and paired-normal comparison criterion below are proved; independent review is pending. They do not prove that a full projected-power kernel produces $\Theta_h=0$ for every normalization multiplier.

The unit [entry](../ENTRY.md), [paired normal operator](paired-normal-operator.md), [normalization jet complex](normalization-jet-complex.md), and [square conormal comparison](square-equation-intersection.md) were read in full. The [binary-form bridge](binary-form-theorem-bridge.md) fixes the source and normalization conventions. No finite instance, numerical rank, result-record edit, or commit is used.

## Full polynomial kernel and exact parameter jet

Set $p\ge3$, $n=p-1$, and $N=3p-1=3n+2$. Use site parameters $\xi=(\xi_1,\ldots,\xi_N)$, keeping them distinct from the binary coefficient variables introduced below. Let

$$
T_N=\mathbb C[z_1,\ldots,z_N]/(z_i^2),\qquad
P_p=\ker f,\qquad
\mathscr C(\xi)=\pi_p\left(\sum_i\xi_i z_i\right)^p.
\tag{1}
$$

Suppose

$$
k(\xi)\in\mathbb C[\xi]\otimes P_p,
\qquad
\mathscr C(\xi)k(\xi)=0.
\tag{2}
$$

For a formal parameter displacement $\xi(t)=\xi+t v$, write Hasse expansions

$$
\mathscr C(\xi(t))=\sum_{j=0}^p C_jt^j,\qquad
k(\xi(t))=\sum_{j\ge0}k_jt^j.
$$

The coefficient is explicit:

$$
C_j=\binom pj\pi_p(W_\xi^{p-j}W_v^j),
\qquad
W_\xi=\sum_i\xi_i z_i,\qquad W_v=\sum_i v_i z_i.
\tag{3}
$$

The complete actual response is

$$
\boxed{
fk_m=0,\qquad
\sum_{j=0}^{\min(p,m)}C_jk_{m-j}=0
\quad(m\ge0).
}
\tag{4}
$$

For several displacement variables, if
$C(t)=\sum_\alpha C_\alpha t^\alpha$ and
$k(t)=\sum_\alpha k_\alpha t^\alpha$, the identical statement is

$$
\boxed{\sum_{\beta\le\alpha}C_\beta k_{\alpha-\beta}=0.}
\tag{5}
$$

In ordinary derivative notation this includes the corresponding multi-binomial coefficients. In particular,

$$
C_0k_1=-C_1k_0,\qquad
C_0k_2=-C_1k_1-C_2k_0.
\tag{6}
$$

The derivatives $k_1,k_2,\ldots$ are not discarded. The first equation in (6) does not say that either $k_1$ or $k_0$ is killed by the differentiated multiplier $C_1$.

Let $g(\xi)$ be any scalar polynomial. It gives another kernel family $gk$, but its complete response adds no independent equation. If
$\mathcal E_m(k)=\sum_j C_jk_{m-j}$, then

$$
\boxed{
\mathcal E_m(gk)
=\sum_{a=0}^m g_a\,\mathcal E_{m-a}(k).
}
\tag{7}
$$

The same convolution holds in every multi-index. Thus scalar multiplication and parameter differentiation preserve the full coupled hierarchy; they do not isolate the individual terms $C_jk_0$. This statement is only about the equations obtained by those operations, not about every possible structural consequence of a full kernel.

The companion [full-kernel width-response note](full-kernel-width-response.md) proves the distinct actual-family limitation that a nonzero polynomial kernel submodule cannot be closed under all parameter partial derivatives. Its proof does not identify that closure condition with the stronger all-$\Theta$ condition considered below.

## Exact Vandermonde normalization through collisions

Put

$$
F_\xi(t)=\prod_{i=1}^N(t-\xi_i),\qquad
r_I(\xi)=\frac{\Delta(\xi_I)^2}{\prod_{i\in I}F_\xi'(\xi_i)}
\quad(|I|=p),
\tag{8}
$$

using increasing index order and
$\Delta(x_1,\ldots,x_p)=\prod_{i<j}(x_j-x_i)$.
Writing $k=\sum_I k_Iz_I$, the normalized sample is

$$
P_I(\xi)=r_I(\xi)^{-1}k_I(\xi)
=D_I(\xi)k_I(\xi),
$$

where the internal Vandermondes cancel exactly:

$$
\boxed{
D_I(\xi)
=(-1)^{\binom p2}
\prod_{i\in I,\ j\notin I}(\xi_i-\xi_j).
}
\tag{9}
$$

This clearing factor is polynomial even when sites collide.

There is a unique symmetric interpolant of these samples in the full separate-degree box $N-p=2p-1$. More strongly, its coefficients are polynomial in $\xi$ whenever the original $k_I$ are polynomial:

$$
\boxed{
P_\xi(X)
=\frac1{\Delta(X)}
\sum_{\substack{I=\{i_1<\cdots<i_p\}\\|I|=p}}
\frac{k_I(\xi)}{\Delta(\xi_I)}
\det\left[
\frac{F_\xi(X_t)}{X_t-\xi_{i_s}}
\right]_{s,t=1}^p.
}
\tag{10}
$$

**Proof.** On the distinct-site chart, take the cardinal polynomials
$\ell_i(X)=F_\xi(X)/((X-\xi_i)F_\xi'(\xi_i))$.
The alternating cardinal interpolation formula has numerator
$\sum_I P_I(\xi)\Delta(\xi_I)\det[\ell_{i_s}(X_t)]$.
Substituting (8)--(9) gives exactly (10).

The determinant in each summand of (10) is alternating in the selected site variables and in the $X$ variables. Hence it is divisible by both displayed Vandermondes as a polynomial. The two sets of variables are independent, so both divisions can be performed polynomially. After division by $\Delta(X)$, its separate degree is at most
$(N-1)-(p-1)=N-p$. Evaluation at $X=\xi_J$ gives $P_J(\xi)$, because only $I=J$ has nonzero cardinal determinant. The usual alternating interpolation basis proves uniqueness. $\square$

Consequently,

$$
k(\xi)=R_p[P_\xi](\xi)
\tag{11}
$$

on the distinct-site chart, with exactly the rational-Vandermonde map of the inherited setup. Formula (10) is a full-width statement. It does not place $P_\xi$ in the narrower rectangle of width $p-1$.

That narrower placement is handled by the separate [full-kernel rectangle-descent note](full-kernel-rectangle-descent.md). Its additional exterior-span criterion must be satisfied before its fixed rectangle operator can be used. The full-width formula (10) does not bypass that condition.

That note also proves the converse: every fixed rectangle kernel has an actual polynomial full-kernel lift after multiplying its rational-Vandermonde vector by the global Vandermonde. Therefore, once a source is in the rectangle, the existence of a polynomial full-kernel origin is not an additional hypothesis beyond its fixed-row kernel equation. A proof of the transverse matching below would still be a new theorem about that actual kernel class.

For a formal path, the sample identity has the complete regular Taylor law

$$
\boxed{
[P_{\xi(t)}(\xi_I(t))]_m
=\sum_{a=0}^m [D_I(\xi(t))]_a[k_I(\xi(t))]_{m-a}.
}
\tag{12}
$$

At a point with $D_I\ne0$, its first derivative can also be written

$$
\frac{d}{dt}k_I(\xi(t))
=r_I\left(
\frac{d}{dt}P_{\xi(t)}(\xi_I(t))
-\frac{d}{dt}\log D_I\,P_{\xi(t)}(\xi_I(t))
\right).
\tag{13}
$$

The total derivative of the normalized polynomial includes both terms

$$
\frac{d}{dt}P_{\xi(t)}(\xi_I(t))
=
(\partial_t^{\mathrm{coefficient}}P_{\xi(t)})(\xi_I(t))
+\sum_{i\in I}\dot\xi_i
(\partial_{X_i}P_{\xi(t)})(\xi_I(t)).
\tag{14}
$$

Thus the coefficient motion, evaluation-point motion, and gauge derivative all remain. Iterating (12) gives all higher derivatives, including derivatives of the gauge itself.

If a collision path has
$D_I(\xi(t))=t^{\nu_I}d_I(t)$ with $d_I(0)\ne0$, then the normalized sample vanishes to order at least $\nu_I$. Its successive coefficients are those of $t^{\nu_I}d_I(t)k_I(t)$. Equation (13) cannot be evaluated at that collision by dropping its pole; the cleared identity (12) is the valid transport formula there.

## Independent binary coefficient multiplier

Now introduce the independent coefficient ring

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
\tag{15}
$$

The accepted map $\alpha_n:S_n\to R_{2n}$ is an isomorphism, and its ideal satisfies

$$
I=\ker\alpha,\qquad I_j=0\ (j\le n).
\tag{16}
$$

For a coefficient source $Q$ of degree $n$ on degree-$(n+1)$ binary forms, define

$$
Q((t-x)F(t))=\sum_{r=0}^nf_r(Q;a)x^r,\qquad
c_r(Q;a)=\frac{(-1)^rf_r(Q;a)}{\binom{2n}{r}}.
\tag{17}
$$

For an independent normalization multiplier $\eta\in R_n$, put

$$
H_{\eta,r}(Q)=\alpha_n^{-1}\bigl(\eta c_r(Q)\bigr),\qquad
\Theta_\eta(Q)=\sum_{r=0}^nB_rH_{\eta,r}(Q).
\tag{18}
$$

The symbol $\eta$ here denotes the multiplier called $h$ in the inherited $\Theta_h$ notation. It is different from the projected coefficient $\mathscr C(\xi)$ and from an external scalar multiplier $g(\xi)$ in (7).

If a whole full-kernel family passes the fixed-width descent criterion, its descended family $Q(\xi)$ satisfies the fixed row equation

$$
\mathcal B_nQ(\xi)=\sum_rb_rc_r(Q(\xi))=0.
\tag{19}
$$

Because this fixed operator does not depend on $\xi$, its external Taylor coefficients $Q_j$ are also fixed-row kernels. This conclusion concerns the descended family, not the raw source derivatives $k_j$ in (4). A pointwise width test without a family descent does not establish it.

For such a family, every external derivative gives only

$$
\Theta_\eta(Q_j)\in I_{n+1}.
\tag{20}
$$

The stronger assertion $\Theta_\eta(Q_j)=0$ is not part of (20).

If the normalization multiplier also varies,
$\eta(t)=\sum_a\eta_at^a$ and $Q(t)=\sum_bQ_bt^b$, then the canonical lift has exact coefficients

$$
\boxed{
[H_{\eta(t),r}(Q(t))]_j
=\sum_{a+b=j}\alpha_n^{-1}
\bigl(\eta_a c_r(Q_b)\bigr).
}
\tag{21}
$$

Thus both source and multiplier derivatives enter before applying the fixed normalization inverse. An external scalar may commute with that inverse; the independent factor $\eta(a)$ is inside it and cannot be removed.

## Complete paired-normal Taylor law

Let $F(t)$ be monic with distinct roots $Y=(y_1,\ldots,y_n)$, write $B^0=\operatorname{coeff}F^2$, and set
$F_i=F/(t-y_i)$. Splitting the $i$th double root in the ambient $2n$-root alphabet gives

$$
B(\epsilon)=B^0-\epsilon^2N_i,
\qquad
N_i=\operatorname{coeff}(v^2F_i^2).
\tag{22}
$$

These are transverse directions to the square locus, unlike the variations $F\mapsto F+\epsilon\dot F$, whose first image direction is $2F\dot F$.

For a moving descended source and multiplier, write

$$
\Theta_{\eta(\epsilon)}(Q(\epsilon);B)
=\sum_{j\ge0}\Theta_j(B)\epsilon^j,
$$

where every coefficient includes the full convolution (21). Taylor expansion in the independent ambient coefficient variables gives

$$
\boxed{
[\epsilon^m]\,
\Theta_{\eta(\epsilon)}(Q(\epsilon);B^0-\epsilon^2N_i)
=
\sum_{\ell=0}^{\lfloor m/2\rfloor}
\frac{(-1)^\ell}{\ell!}
D_{N_i}^{\,\ell}\Theta_{m-2\ell}(B^0).
}
\tag{23}
$$

Terms with derivative order greater than $n+1$ are zero. The analogous multivariable statement is obtained by the ordinary multivariate Taylor formula; all mixed source and coefficient derivatives remain.

In particular the first transverse coefficient is

$$
[\epsilon^2](\cdots)
=\Theta_2(B^0)-D_{N_i}\Theta_0(B^0).
\tag{24}
$$

If every $Q_j$ is a fixed-row kernel, (20)--(21) make
$\Theta_j\in I_{n+1}$ for all $j$. Then (24) reduces to

$$
\boxed{[\epsilon^2](\cdots)=-D_{N_i}\Theta_0(B^0).}
\tag{25}
$$

This reduction does not omit the moving-source term: that term is present in (24), and vanishes at the square only under the stated whole-family fixed-row premise.

At distinct roots the $N_i$ span the normal quotient. For a row-killed $Q_0$, the accepted $I_n=0$ argument therefore gives the exact criterion

$$
\boxed{
\begin{aligned}
&\Theta_\eta(Q_0)=0
\quad\text{for every }\eta\in R_n\\
&\Longleftrightarrow\
[\epsilon^2]\,
\Theta_{\eta(\epsilon)}(Q(\epsilon);B^0-\epsilon^2N_i)=0
\quad\text{for every }\eta_0=\eta,\ i,
\text{ and squarefree }F,
\end{aligned}}
\tag{26}
$$

provided the moving family satisfies the premise preceding (25). It is enough to test a basis of $R_n$ and the stated normal directions. This is a criterion for the required transport, not a proof that a full kernel supplies it.

The missing identification is now precise. An actual full-kernel row, with its chosen parameter path, row functional, and normalization factor, is identically zero by (4). To use it in (26), one must prove that its normalized transverse response equals the canonical expression in (23), to order two. If their difference is $\mathscr E_\eta(\epsilon)$, the exact requirement is

$$
[\epsilon^2]\mathscr E_\eta(\epsilon)=0
\quad\text{for every normalization multiplier and normal direction}.
\tag{27}
$$

The derivatives in (12)--(14) and (21) belong to that comparison. No equality in (27) follows merely from multiplying the original kernel family by scalars.

## Explicit normal response that the bridge must match

The criterion can be written without an unspecified extension of the square data. On the full width-$2n$ target box, let

$$
\mathcal N_fq
=-\kappa_2\mathcal S_f^{(2n)}\kappa_2^{-1}q
+2\mathcal S_f^{(n)}q
+\frac12\sum_i f'(y_i)\partial_{y_i}q,
\tag{28}
$$

with the exact paired-root operators of [paired-normal-operator.md](paired-normal-operator.md). Put

$$
A_{f,r}(Y)=\sum_i f(y_i)[t^{2n-r}]F_i(t)^2.
$$

The full normal derivative of (18) is

$$
\boxed{
\sum_i f(y_i)D_{N_i}\Theta_\eta(Q)(F^2)
=
\eta(F)\sum_rc_r(Q;F)A_{f,r}(Y)
+\sum_rb_r(F)\mathcal N_f(\eta c_r(Q))(Y).
}
\tag{29}
$$

The second term contains the complete normal derivative of the unique normalization lift. It is not a derivative of a frozen source coefficient. Therefore (26) is equivalent to vanishing of the full right side of (29), for every $\eta\in R_n$ and $f=1,t,\ldots,t^{n-1}$.

The other boundary jets from [normalization-jet-complex.md](normalization-jet-complex.md) are also fixed. With $a_1,\ldots,a_n$ held constant,

$$
\boxed{
[a_0^\ell]\alpha_n(H)
=
\left.
\sum_{2u+v=\ell}\frac{2^v}{u!v!}
\partial_{B_0}^u
\left(\sum_{r=1}^n a_r\partial_{B_r}\right)^vH
\right|_{B_0=0,\ B_r=\widehat b_r}.
}
\tag{30}
$$

This includes $B_0=a_0^2$ and every mixed term. If ordinary primitives are used, their restricted-coefficient obstruction must still be measured in the full normalization-defect complex, including its higher Koszul-boundary and ordinary-cycle ambiguity. The ordinary boundary input does not set these jet classes to zero.

## Why tangent jets alone cannot finish the implication

There is a uniform limiting statement independent of any hypothetical full kernel. The accepted first equation space $I_{n+1}$ is nonzero, while $I_n=0$. Choose $0\ne Z\in I_{n+1}$. For every formal binary-form path $F(s)$ and every scalar series $g(s)$,

$$
g(s)\,Z(F(s)^2)=0,
\tag{31}
$$

so all of its parameter jets vanish. Yet some first transverse normal derivative of $Z$ is nonzero on the squarefree chart. Otherwise its tangent derivatives and all normal derivatives would vanish there; every coefficient derivative would then belong to $I_n=0$. Homogeneity would force $Z=0$, a contradiction.

Thus even the complete hierarchy of tangent parameter jets, with arbitrary scalar multipliers, does not distinguish a nonzero minimal square equation from the zero polynomial. This does not construct a descended source or a full projected-power kernel with that behavior. It identifies exactly why an additional transverse comparison is necessary.

The full kernel provides (4)--(7), and its rational-Vandermonde normalization provides the regular identities (10)--(14). A family passing the fixed-width bridge provides (19)--(21). The further implication to all $\Theta_\eta=0$ requires the canonical transverse matching in (26)--(29). That implication has not been proved here, and it is not replaced by the scalar closure of the full kernel.
