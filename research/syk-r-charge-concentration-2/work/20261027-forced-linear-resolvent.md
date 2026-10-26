# Unrestricted coefficient resolvent for a forced linear kernel

Date: 2026-10-27. Author: Lacia research team.

Status: an exact reformulation of the full forced equations for unrestricted odd coefficients, together with a diagonal elimination of the nonpaired part of the constant coefficient. The reductions are proved below. They do not establish generic forced-kernel vanishing. The constant-row equation is retained explicitly.

The [unit entry](../ENTRY.md) was read in full. No finite $(q,N)$ instance, enumeration, or numerical rank calculation is used. This continues the [forced-family equations](20261025-fixed-column-linear-primitive-symbol.md#full-pencil-on-the-vector-koszul-family) and complements the [restricted compact positivity argument](compact-orbit-forced-image-positivity-20261027.md).

## Forced equation

Let $q=2s+3\ge5$, $\dim W=N=6s+6=2n$, and $D=L^s$. Set $E^r=\Lambda^rW$ and

$$
M=(D:E^q\to E^{2q-3})^{-1}.
$$

For the actual coefficients $\alpha\in E^{q-1}$ and $\beta\in E^q$, consider

$$
u(\tau,v)=\tau u_0+v\xi,
\qquad u_0\in E^{q-3}/\mathbb CD,
\quad \xi\in E^{q-4}.
$$

Choose a representative of $u_0$ and define

$$
a=\alpha u_0+\beta\xi,
\qquad b=M(\beta u_0),
\qquad a=Dc+L^{s-1}p,
\qquad p\in P_L^{q+1}W.
\tag{1}
$$

The Lefschetz decomposition makes $c\in E^{q-1}$ and $p$ unique. In particular,

$$
p=C_\alpha(u_0)+C_\beta(\xi)
$$

is the primitive image of these same actual data. Put

$$
d=\alpha b-\beta c\in E^{2q-1}=E^{4s+5}.
\tag{2}
$$

The full forced equation $T_{\tau,v}u(\tau,v)=0$ is equivalent to

$$
\beta b=0,\qquad
\beta M(va)+v\alpha b=0,\qquad
v\alpha M(va)=0
\quad(v\in W).
$$

For primitive $p$, the fixed Lefschetz identity is

$$
M(va)=vc+\frac1s\iota_vp.
$$

Thus the exact equivalent system is

$$
\boxed{
\beta b=0,\qquad
\beta\iota_vp=-svd\quad(v\in W),\qquad
\alpha\rho(\mathfrak{sp}(W))p=0.
}
\tag{3}
$$

The middle equation in (3) contains more information than its product with $v$. The following fixed resolvent recovers that information from the product condition and one explicit value of $d$.

## General orbit-annihilator resolvent

Let $p\in P_L^kW$, let $f\in E^d$ be homogeneous, and assume

$$
d<k\le n,\qquad t=d+k-2<N.
$$

On $E^t$, define

$$
\boxed{
\mathscr A_{d,k}=(N-t)\operatorname{id}-\frac2k\Lambda L.
}
\tag{4}
$$

This operator is invertible. More precisely, on a Lefschetz summand $L^rP_L^\ell W$, $2r+\ell=t$, its eigenvalue is

$$
\boxed{
\frac{(k-d)(N-t)+\ell(2n+2-\ell)}{2k}>0.
}
\tag{5}
$$

No irreducibility assumption on $f$ is required. The exact characterization is

$$
\boxed{
f\rho(\mathfrak{sp}(W))p=0
\quad\Longleftrightarrow\quad
f\iota_vp=(-1)^d v\,
\mathscr A_{d,k}^{-1}\bigl((\Lambda f)p\bigr)
\quad(v\in W).
}
\tag{6}
$$

Under these equivalent conditions,

$$
\boxed{
fp=-\frac2k L\,
\mathscr A_{d,k}^{-1}\bigl((\Lambda f)p\bigr).
}
\tag{7}
$$

These formulas permit arbitrary sums of the coefficient's Lefschetz components. The inverse in (4) depends only on the degrees and on the fixed symplectic form.

## Trace and divergence proof

Use $L=\sum_i e_if_i$, $\Lambda=\sum_i\partial_{f_i}\partial_{e_i}$, and

$$
\iota_{e_i}=\partial_{f_i},\qquad
\iota_{f_i}=-\partial_{e_i}.
$$

If the left side of (6) holds, the linear family $F(v)=f\iota_vp$ satisfies $vF(v)=0$. Polynomial vector-Koszul exactness gives a unique $r\in E^t$ such that

$$
f\iota_vp=vr.
\tag{8}
$$

Apply the symplectic trace $\sum_i[f_iF(e_i)-e_iF(f_i)]$. The exterior Euler identity on $p$ gives

$$
(-1)^d kfp=-2Lr,
\qquad fp=-\frac{2(-1)^d}{k}Lr.
\tag{9}
$$

Next apply ordinary coordinate divergence to (8). A direct exterior Leibniz calculation, using $\Lambda p=0$, gives

$$
\sum_i\left[
\partial_{e_i}(f\iota_{e_i}p)
+\partial_{f_i}(f\iota_{f_i}p)
\right]
=(-1)^{d-1}\bigl(\Lambda(fp)-(\Lambda f)p\bigr).
$$

The divergence of $vr$ is $(N-t)r$. Substituting (9) yields

$$
(-1)^d(\Lambda f)p
=\left((N-t)\operatorname{id}-\frac2k\Lambda L\right)r.
\tag{10}
$$

On $L^rP^\ell$, the operator $\Lambda L$ has eigenvalue $(r+1)(n-\ell-r)$. Substitution of $2r+\ell=d+k-2$ gives (5). Its numerator is positive because $k-d>0$, $N-t>0$, and the remaining term is nonnegative. Thus (10) determines $r$ uniquely and proves the forward implication in (6) and identity (7). Conversely, the right side of (6) becomes zero after multiplication by $v$, proving the rank-one orbit-annihilator condition. The rank-one generators span $\mathfrak{sp}(W)$, completing the equivalence.

For completeness, with $z=\mathscr A_{d,k}^{-1}((\Lambda f)p)$, contraction of (7) and (6) also gives

$$
\boxed{
(\iota_vf)p=-\frac2k L\iota_vz-\frac{k-2}{k}vz.
}
\tag{11}
$$

When $f$ is primitive, $z=0$ and these identities recover the gradient-annihilator statement $fp=f\iota_vp=(\iota_vf)p=0$. For a general coefficient, the explicit correction $z$ must be retained.

## Exact odd-coefficient correction

Apply the theorem with $k=q+1=2s+4$ and $d=q=2s+3$. On $E^{4s+5}$, formula (4) becomes

$$
\boxed{
\mathscr E_s
=2(s+1)\operatorname{id}-\frac{L\Lambda}{s+2}.
}
\tag{12}
$$

Its least eigenvalue is $2(s+1)/(s+2)>0$. The middle equation of (3) is therefore equivalent to the pair of conditions

$$
\beta\rho(\mathfrak{sp}(W))p=0,
\qquad
d=\frac1s\mathscr E_s^{-1}\bigl((\Lambda\beta)p\bigr).
$$

Consequently the full forced system has the exact reformulation

$$
\boxed{
\begin{aligned}
\beta b&=0,\\
\alpha\rho(\mathfrak{sp}(W))p&=0,\\
\beta\rho(\mathfrak{sp}(W))p&=0,\\
\alpha b-\beta c&=\frac1s\mathscr E_s^{-1}\bigl((\Lambda\beta)p\bigr),
\end{aligned}
}
\tag{13}
$$

where $b,c,p$ are still defined by (1). In particular, the three entries $\beta$, $\Lambda\beta$, and $C_\beta(\xi)$ come from one coefficient. They are not independent multiplication operators.

The corresponding product identity is

$$
\beta p=-\frac{s}{s+2}Ld.
\tag{14}
$$

For the even coefficient $\alpha$, the same theorem applies with $d=q-1$. Its operator on $E^{4s+4}$ is

$$
\mathscr E_s^{\rm even}
=\frac{(s+1)(2s+5)\operatorname{id}-L\Lambda}{s+2},
$$

with least eigenvalue $(s+1)/(s+2)>0$. Thus the second line of (13) also has the unrestricted equivalent form

$$
\alpha\iota_vp
=v(\mathscr E_s^{\rm even})^{-1}\bigl((\Lambda\alpha)p\bigr).
\tag{15}
$$

This keeps all Lefschetz components of a general diagonal $\alpha$ as well.

## Product consistency and gauge

The actual definitions imply $\beta a=D\alpha b$, so

$$
L^sd=L^{s-1}\beta p.
$$

Together with (14), this gives

$$
L^sd=0,\qquad L^{s-1}\beta p=0.
\tag{16}
$$

These are consistency consequences, not an extra independent exclusion. Indeed, $L^sp=0$ already makes $(\Lambda\beta)p$ lie in $\operatorname{Ann}(L^s)$, and the fixed resolvent preserves every Lefschetz summand and this annihilator. Thus (16) also follows directly from (13). Equivalently, $d$ has no lowest primitive-degree-one Lefschetz component.

The first line of (13) must remain separate. Multiplying its last line by $\beta$ cannot retain it: $\beta d=0$ is automatic by degree, since

$$
\deg(\beta d)=3q-1>\dim W=3q-3.
$$

The correction is also compatible with the actual coefficient gauge. For an odd cubic $\eta$, replace $\beta$ by $\beta+D\eta$. The [full-pencil gauge identity](20261027-forced-kernel-odd-ideal-obstruction.md#actual-coefficient-change) preserves the forced-kernel question. In the present variables,

$$
\boxed{
b'=b+\eta u_0,\qquad
c'=c+\eta\xi,\qquad
p'=p,\qquad
d'=d+L^{s-1}\eta p.
}
\tag{17}
$$

Directly, $\beta'b'=\beta b$. The primitive orbit-annihilator conditions are unchanged because $L^s\rho(g)p=0$. The last correction in (17) lies in $\ker L$. Moreover

$$
(\Lambda(D\eta))p=s(2s+1)L^{s-1}\eta p,
$$

and $\mathscr E_s$ acts by $2s+1$ on that $\ker L$ component, so the last line of (13) transforms exactly as in (17). This covariance does not permit replacing an unrestricted $\beta$ by a primitive coefficient: the direct gauge used here removes only $D E^3$.

## Diagonal nonpaired elimination

Now take $\alpha$ real diagonal and in the established open where $C_\alpha$ is injective on every nonzero singleton sector. Let $G=\prod_i\operatorname{SL}(V_i)$, where $V_i=\langle e_i,f_i\rangle$, and put $B=E^{2s}/\mathbb CD$ and $P=P_L^{2s+4}W$. Decompose the reduced source and primitive target into their paired and nonpaired parts:

$$
B=B_0\oplus B_{\ne0},\qquad
P=P_0\oplus P_{\ne0},\qquad
S_{\ne0}=C_\alpha(B_{\ne0}).
$$

The actual image is stable under compact conjugation. Its Hermitian primitive pairing is nondegenerate, so let $\operatorname{pr}_{S_{\ne0}}$ be its orthogonal projection inside $P_{\ne0}$.

For every primitive $p$ satisfying the second line of (13), the product $\alpha p$ is $G$-invariant:

$$
\rho(g)(\alpha p)=\alpha\rho(g)p=0
\qquad(g\in\operatorname{Lie}G).
$$

Therefore $\alpha p$ is paired. Multiplication by diagonal $\alpha$ preserves every singleton pattern, so each nonpaired component obeys $\alpha p_I=0$. By the transpose identity of the actual primitive multiplication map, this says

$$
p_{\ne0}\in S_{\ne0}^{\perp_J}.
\tag{18}
$$

Put $Z=C_\beta(\xi)$ and write $u_0=u_{0,0}+u_{0,\ne0}$. Since $p=C_\alpha(u_0)+Z$, equation (18) uniquely determines every nonpaired part of $u_0$:

$$
\boxed{
\begin{aligned}
u_{0,\ne0}
&=-\bigl(C_\alpha|_{B_{\ne0}}\bigr)^{-1}
\operatorname{pr}_{S_{\ne0}}Z_{\ne0},\\
p_{\ne0}
&=(1-\operatorname{pr}_{S_{\ne0}})Z_{\ne0},\\
p_0&=C_\alpha(u_{0,0})+Z_0.
\end{aligned}
}
\tag{19}
$$

The inverse in this display is only the inverse from the actual image $S_{\ne0}$ to $B_{\ne0}$. No injection on the paired source $B_0$ is assumed. The freely retained part of $u_0$ therefore has dimension at most $\binom{3s+3}{s}-1$.

This reduction does not discard the remaining orbit condition. Its kernel is $G$-stable, so the paired and nonpaired primitive components can be tested separately. On the nonpaired component, which already satisfies $\alpha p_{\ne0}=0$, the remaining condition is exactly

$$
\boxed{
(\rho(g)\alpha)p_{\ne0}=0\quad(g\in\mathfrak{sp}(W)).
}
\tag{20}
$$

Indeed, differentiate $\alpha p_{\ne0}=0$. For a cross-root generator the coefficient is an actual first derivative of the same diagonal form; for example,

$$
\rho(e_i\partial_{f_j}+e_j\partial_{f_i})\alpha
=e_ie_j(\partial_{z_i}\alpha-\partial_{z_j}\alpha)|_{z_i=z_j=0}.
$$

Thus (19)–(20) are a literal product-annihilator test on $\xi$, with the paired part of $u_0$ retained. They do not replace this gradient space by independently generic even forms.

## Remaining condition

Equations (13) and (19) reduce the forced branch to an explicit primitive system on the retained paired coefficient of $u_0$ and on $\xi$. The last identity in (13) is a fixed-resolvent compatibility condition; $\beta b=0$ remains the genuine constant-row condition. Every occurrence of $b,c,p$ is reconstructed from the same actual data in (1).

The reductions alone do not prove injection on this remaining source, and they do not justify dropping the nonprimitive components of $\beta$. Generic forced-kernel elimination requires a witness or incidence argument for this coupled system, or an additional same-family argument that forces $p=0$ and removes the residual kernel of the primitive image map.
