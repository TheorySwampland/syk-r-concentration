# Exact extremal one-site vectors at every label-two depth

Date: 2026-11-15. Status: the complete extremal scalar and vector contractions below have uniform derivations, pending independent review. The signed harmonic-weight formula also gives every interior contraction as a specified finite angular-momentum sum. The signs of those interior sums and the full compound normal remain unresolved.

The [entry](../ENTRY.md) was read in full. The actual embedding is the [uniform label-two next kernel](uniform-label-two-next.md), with the complete Frobenius inverse from [the primitive embedding](primitive-next-embedding.md). The scalar to be evaluated is the one in [the positive-depth normal](positive-depth-ward-normal.md). No finite physical-parameter enumeration or numerical rank certificate is used.

## Fixed actual normalization

Put $m=s+1$, assume $h\ge\max\{2,m\}$, and write

$$
H=h(h+1),\qquad Q=x_1^2+x_2^2+x_3^2.
$$

Use unit total sphere measure. Normalize the real harmonic coordinates $P_b$ of the matched Pfaffian vector to be an orthonormal basis of $\mathcal H_h$. Use the exact label-two body potential

$$
Q^{m-1}(2xx^{\mathsf T}-QI_3),
\qquad
\kappa_m=2^m(m-1)!(2m+1)!!.
\tag{1}
$$

For a sphere-normalized harmonic $f\in\mathcal H_j$, take the actual parameter

$$
R=Q^a f,
\qquad j=h+m-1-2a,\qquad0\le a\le m-1.
$$

Its actual embedded next-kernel vector is

$$
Y_R=\Phi_m^{-1}G_R,
\qquad
G_R=P_h(\partial)F_R,
\qquad
F_R=Q\nabla R-2m\,xR.
\tag{2}
$$

Here $\Phi_m$ is the full middle-body Frobenius map of (1), including all Cartan relations. The invariant parameter pairing is the spherical pairing of $f$, transported by $f\mapsto Q^af$. Define

$$
Y^tY\big|_{R_j}=\Gamma_a I,
\qquad
Y^tJ_{A,i}Y\big|_{R_j}=\gamma_aJ_i^{(j)}.
\tag{3}
$$

These are the same scalar and vector contractions as in the general normal reduction, now with every scalar normalization fixed.

## The two extremal contractions

Let $d=m-1$ and $j_+=h+d$, $j_-=h-d$. Define positive scalars

$$
\begin{aligned}
A_d^+&=(2h+1)(2d+1)
\frac{(2h)!(2d)!}{(2j_++1)!}
\left(\frac{j_+!}{h!d!}\right)^2,\\
A_d^-&=(2h+1)(2d+1)
\frac{(2j_-)!(2d)!}{(2h+1)!}
\left(\frac{h!}{j_-!d!}\right)^2,\\
C_+&=2^{h+m-1}\left(\frac32\right)_{h+m-1},\\
C_-&=2^{h+m-1}(m-1)!\left(\frac32\right)_h,\\
Z_\pm&=\frac{C_\pm^2A_d^\pm}{\kappa_m}.
\end{aligned}
\tag{4}
$$

The top parameter $a=0$ has the exact contractions

$$
\boxed{
\begin{aligned}
\Gamma_+&=-Z_+\,
\frac{4(2m+1)(3h^2+3hm-2m-1)}{m+2},\\
\gamma_+&=-Z_+\,
\frac{12h(h-1)(2m+1)(h+m+1)}{(m+2)(h+m-1)}.
\end{aligned}}
\tag{5}
$$

The bottom parameter $a=m-1$ has

$$
\boxed{
\begin{aligned}
\Gamma_-&=-Z_-\,
\frac{4(2m+1)(3h^2-3hm+6h-5m+2)}{m+2},\\
\gamma_-&=-Z_-\,
\frac{12(h+1)(h+2)(h-m)(2m+1)}{(m+2)(h-m+2)}.
\end{aligned}}
\tag{6}
$$

Consequently $\Gamma_+,\Gamma_-,\gamma_+$ are strictly negative throughout the stated range. The bottom vector coefficient is strictly negative when $h>m$, and is zero exactly when $h=m$, the canonical primitive endpoint. No vanishing scalar Gram is hidden at that endpoint.

The normalization-independent ratios have particularly simple forms. Put

$$
D_+=3h^2+3hm-2m-1,
\qquad D_-=3h^2-3hm+6h-5m+2.
$$

Then

$$
\boxed{
\frac{\gamma_+}{\Gamma_+}
=\frac h{h+m-1}\left(1-\frac{m+2}{D_+}\right),
\qquad
\frac{\gamma_-}{\Gamma_-}
=\frac{h+1}{h-m+2}\left(1-\frac{m+2}{D_-}\right).
}
\tag{7}
$$

The second ratio vanishes at $h=m$, since $D_-=m+2$ there. For $h>m$, $D_-=(h-m)(3h+6)+m+2>m+2$. The first denominator satisfies $D_+-(m+2)=3(h-1)(h+m+1)>0$. Thus all sign conclusions follow directly from (4)–(7).

When $m=1$, the two extrema are the same parameter constituent; the formulas coincide. They give $(H-2)/(H-1)$ for the ratio, consistent with the previously evaluated depth-zero label-two ratio after its channel-wide normalization is converted. The theorem above concerns arbitrary depth and does not infer any compound injection from these signs alone.

## Converting the full dual embedding to the sphere

Write $n=h+m$, $J=j(j+1)$, and

$$
C_a=2^{h+m-1}a!\left(\frac32\right)_{h+m-a-1},
\qquad A=H-J,
\qquad L_0=(m+1)(m+2).
$$

Let $\mathcal J_n$ be the componentwise Fischer-to-sphere conversion from the actual inverse construction. For a harmonic vector polynomial $g_\ell$,

$$
\mathcal J_n(Q^kg_\ell)
=2^n k!\left(\frac32\right)_{n-k}Q^kg_\ell,
\qquad \ell=n-2k.
\tag{8}
$$

The elementary harmonic decomposition

$$
x f=f_{j+1}^{+}+\frac{Q}{2j+1}\nabla f,
\qquad
f_{j+1}^{+}=xf-\frac{Q}{2j+1}\nabla f
$$

has $\Delta f_{j+1}^{+}=0$ componentwise. Since

$$
F_R=Q^a\bigl[Q\nabla f-kxf\bigr],
\qquad k=2(m-a)=j-(h-m+1)+2,
$$

equation (8) evaluates both harmonic pieces exactly. On $Q=1$, the result simplifies to

$$
\boxed{
\mathcal J_nF_R
=C_a\left[2(m+1)\nabla_{\mathbb S^2}f+(A-L_0)xf\right].
}
\tag{9}
$$

For completeness, the coefficient of $\nabla f$ before passing to the tangential gradient is $2(m+1)C_a$. The radial coefficient after using $\nabla f=\nabla_{\mathbb S^2}f+jxf$ is $(H-J-L_0)C_a$. These follow by cancellation of the two factorial ratios in (8).

Let $\Pi_m$ be the componentwise orthogonal projection onto restrictions of homogeneous degree-$m$ polynomials, namely harmonic degrees $m,m-2,\ldots$. The actual vector $u_R=\mathcal J_mG_R$ therefore obeys

$$
\boxed{
(u_R)^b=\Pi_m\left[P_b\,\mathcal J_nF_R\right].
}
\tag{10}
$$

Indeed, pairing both sides with any degree-$m$ vector polynomial $Z$ gives
$\langle P_b(\partial)F_R,Z\rangle_F=\langle F_R,P_bZ\rangle_F$.
After applying the exact Fischer-to-sphere conversion in the two respective degrees, this is precisely (10). Thus the projection is fixed by the original differential embedding; it is not a new ansatz for the critical body representative.

The complete Frobenius inverse gives the same exact ordinary Gram as in the retained primitive calculation:

$$
\boxed{
\langle Y_R,Y_R\rangle
=\frac1{\kappa_m}
\left[
\frac{2m+3}{(m+1)(m+2)}\|x\cdot u_R\|^2
-\frac1{m+1}\|u_R\|^2
\right].
}
\tag{11}
$$

The norms in (11) use the positive spherical product only to evaluate its two displayed terms. Their signed combination is the actual Frobenius Gram, and its negative contribution is retained.

## Exact electric and magnetic weight

For each auxiliary harmonic $P_b$, put

$$
f_{b,\ell}=\pi_\ell(P_bf),\qquad
g_{b,\ell}=\pi_\ell\{P_b,f\},
$$

where $\pi_\ell$ is scalar harmonic projection and
$\{P_b,f\}=x\cdot(\nabla_{\mathbb S^2}P_b\times\nabla_{\mathbb S^2}f)$.
Set $L=\ell(\ell+1)$.

The divergence identity

$$
\pi_\ell\operatorname{div}_{\mathbb S^2}
(P_b\nabla_{\mathbb S^2}f)
=\frac{H-J-L}{2}\,f_{b,\ell}
$$

shows that the tangential gradient component of this vector is
$(L-A)\nabla_{\mathbb S^2}f_{b,\ell}/(2L)$.
Its tangential curl component is determined by $g_{b,\ell}$ and has squared norm $\|g_{b,\ell}\|^2/L$. The gradient and curl components are orthogonal.

For $\ell\le m-1$ with $h+j+\ell$ even, both orbital components of the electric vector survive $\Pi_m$. The contribution to $u_R$ is exactly

$$
C_a\left[(A-L_0)x f_{b,\ell}
+(m+1)\left(1-\frac A L\right)
\nabla_{\mathbb S^2}f_{b,\ell}\right].
\tag{12}
$$

At $\ell=m+1$, the only orbital component that could survive the cutoff is proportional to $\nabla\mathcal H_{m+1}$, and its coefficient is zero:

$$
(A-L_0)+(m+2)(m+1)\left(1-\frac A{L_0}\right)=0.
$$

Thus (12), with the indicated range, keeps the full Cartan constraint rather than discarding a nonzero boundary component. Larger electric degrees are removed by the componentwise cutoff. For magnetic degrees, the orbital degree is $\ell$ itself, so precisely $\ell\le m$ survives.

Define the two nonnegative coupling weights

$$
A_\ell=\sum_b\|f_{b,\ell}\|^2,
\qquad B_\ell=\sum_b\|g_{b,\ell}\|^2.
$$

The parameter harmonic has sphere norm one. In the usual unitary angular-momentum convention these are explicitly

$$
\begin{aligned}
A_\ell&=(2h+1)(2\ell+1)
\begin{pmatrix}h&j&\ell\\0&0&0\end{pmatrix}^{\!2},\\
B_\ell&=(2h+1)HJ(2\ell+1)
\begin{pmatrix}h&j&\ell\\1&-1&0\end{pmatrix}^{\!2}
\quad(h+j+\ell\text{ odd}).
\end{aligned}
\tag{13}
$$

The first identity follows by expanding the product of unit-sphere orthonormal harmonics and summing the Clebsch–Gordan squares over the auxiliary magnetic coordinate. For the second, write the Poisson bracket as the antisymmetric combination of the two tangential spin-weighted derivatives. Their reduced magnitudes are $\sqrt H$ and $\sqrt J$; the two magnetic-index orders cancel in even parity and double in odd parity. The same Clebsch–Gordan norm sum gives the second line. Equivalently (13) can be taken with the preceding projection-norm definitions, which fix its normalization without phase conventions.

Only two entirely explicit factorial coefficients occur in (13). If $r=0$ or $1$, their common convention can be written as

$$
\begin{aligned}
\begin{pmatrix}h&j&\ell\\r&-r&0\end{pmatrix}
={}&(-1)^{h-j}
\left[\frac{(h+j-\ell)!(h-j+\ell)!(-h+j+\ell)!}
{(h+j+\ell+1)!}\right]^{1/2}\\
&\times\left[(h+r)!(h-r)!(j-r)!(j+r)!(\ell!)^2\right]^{1/2}\\
&\times\sum_z\frac{(-1)^z}
{z!(h+j-\ell-z)!(h-r-z)!(j-r-z)!
(\ell-j+r+z)!(\ell-h+r+z)!}.
\end{aligned}
$$

The sum runs only over integers for which every factorial argument is nonnegative. An inadmissible triangle has coefficient zero. Thus the finite scalar sums below contain no unspecified body map, Gram inverse, recoupling normalization, or critical lift.

Substitution of (12) into (11) gives the full signed electric weight

$$
\boxed{
w_\ell^{\rm e}
=\frac{C_a^2}{\kappa_m}
\frac{(L_0-L)(L_0L-A^2)}{(m+2)L}\,A_\ell,
\quad \ell\le m-1,\quad h+j+\ell\text{ even}.
}
\tag{14}
$$

If $\ell=0$ is present, then $h=j$ and $A=0$; the displayed expression means its exact limiting value
$C_a^2L_0^2A_0/[\kappa_m(m+2)]$.
The magnetic contribution is

$$
\boxed{
w_\ell^{\rm m}
=-\frac{4C_a^2(m+1)}{\kappa_m L}\,B_\ell,
\quad1\le\ell\le m,\quad h+j+\ell\text{ odd}.
}
\tag{15}
$$

Every triangle restriction is already present in (13); unavailable weights are zero. Formula (14) may have either sign, whereas (15) is nonpositive. No positivity substitution has been made.

The complete uniform scalar and vector contractions are now

$$
\boxed{
\Gamma_a=\sum_\ell w_\ell,
\qquad
\gamma_a=\frac1{2j(j+1)}
\sum_\ell[H+j(j+1)-\ell(\ell+1)]w_\ell,
}
\tag{16}
$$

where $w_\ell$ is the applicable contribution (14) or (15). To prove the second identity, decompose the actual embedded spin-$j$ parameter by its body spin $\ell$. On that piece,
$\mathbf J_A\cdot\mathbf J_{\rm total}=[H+j(j+1)-\ell(\ell+1)]/2$.
Contracting $Y^t\mathbf J_A Y=\gamma_a\mathbf J^{(j)}$ with parameter angular momentum gives exactly the second formula. It applies to the signed Frobenius weights, not to an independently chosen compact embedding.

## Evaluation at the two extremes

For either extreme $j=h\pm d$, the triangle inequality leaves only electric body spin $\ell=d=m-1$ and magnetic body spin $\ell=m$. The scalar weight in (13) is precisely $A_d^\pm$ from (4). The adjacent Poisson weight has the exact ratios

$$
\boxed{
\frac{B_m^+}{A_d^+}=h(h+m)(2m+1),
\qquad
\frac{B_m^-}{A_d^-}=(h+1)(h-m+1)(2m+1).
}
\tag{17}
$$

One direct factorial derivation keeps every coefficient. For the top case $j=h+d$, the zero-index symbol has square

$$
\begin{pmatrix}h&h+d&d\\0&0&0\end{pmatrix}^{\!2}
=\frac{(2h)!(2d)!}{(2h+2d+1)!}
\left(\frac{(h+d)!}{h!d!}\right)^2.
$$

The neighboring symbol has triangle defect one, so its factorial sum contains precisely two terms. Their combination gives

$$
\frac{
\begin{pmatrix}h&h+d&d+1\\1&-1&0\end{pmatrix}^{\!2}}
{\begin{pmatrix}h&h+d&d\\0&0&0\end{pmatrix}^{\!2}}
=\frac{2d+1}{(h+d)(h+1)}.
$$

Together with (13), this proves the first formula in (17). Exchanging the first two spins gives the second, including its unchanged squared phase.

For the top case, divide the electric and magnetic weights by the common positive $Z_+$ of (4). They are respectively

$$
\begin{aligned}
e_+&=\frac{2(2m+1)}{m(m+2)}
\left[m(m+1)(m+2)-(m-1)(2h+m)^2\right],\\
b_+&=-\frac{4h(h+m)(2m+1)}m.
\end{aligned}
$$

For the bottom case they are

$$
\begin{aligned}
e_-&=\frac{2(2m+1)}{m(m+2)}
\left[m(m+1)(m+2)-(m-1)(2h-m+2)^2\right],\\
b_-&=-\frac{4(h+1)(h-m+1)(2m+1)}m.
\end{aligned}
$$

The scalar Gram is $Z_\pm(e_\pm+b_\pm)$. The vector scalar is obtained by weighting the electric term by $[H+J-m(m-1)]/(2J)$ and the magnetic term by $[H+J-m(m+1)]/(2J)$. Direct symbolic simplification gives exactly (5) and (6). All denominator factors are nonzero in the physical range, including the canonical endpoint $h=m$.

At that endpoint, $j_-=1$, $A_d^-=h$, and $C_-=\kappa_h/2$. Formula (6) becomes $\Gamma_-=-\kappa_hh(2h+1)$ for a sphere-unit degree-one parameter. Converting $f=v\cdot x$ to its Euclidean parameter normalization divides by three and reproduces [the canonical scalar Gram](label-two-canonical-vector-zero.md). Its vector coefficient is zero as proved there directly.

## Remaining normal question

The two extremal parameter scalars are fully evaluated and their zeros are completely classified. Formula (16) retains all interior scalars as explicit finite signed angular-momentum sums. Their general sign, nonzero locus, or closed simplification has not been proved here.

Even a common sign for every $\gamma_a$ would not by itself establish the full compound normal: the actual diagonal entries also contain $T(T+1)+j_a(j_a+1)-h(h+1)$, and the restriction is to the actual crossed radical with its antisymmetric critical lift. Inter-root spin-two couplings remain part of that complete problem. The present theorem supplies exact one-site data, with no new compound-injection or RC claim.
