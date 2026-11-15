# The exact highest-coordinate metric for the finite-spin kernel

Date: 2026-11-15. Status: the complete compact and Frobenius metrics on the stabilized one-site highest chart are evaluated uniformly. They retain the actual auxiliary lift and show exactly which metric must be used in a finite-spin graph or signature-continuation argument. They do not prove the remaining physical-wall sign theorem. Independent review is pending.

The [entry](../ENTRY.md) was read in full. The body is the actual $M_{s,2c}$, with the middle Riesz operator from [the primitive Frobenius theorem](body-primitive-frobenius-sign.md). The complete next-kernel parameter and its embedding remain those of [the higher-label inclusion](higher-label-next-embedding.md). No finite physical-parameter enumeration or numerical rank calculation is used.

## Stabilized highest chart

Put $m=s+c$ and let $h\ge m$. The full body Schur realization has tensor degree $2m$, so every flavor spin in every body degree is at most $m$. Fix a shifted one-site total spin

$$
j=h+d.
$$

At any body degree, let $V[d]$ denote the complete flavor-weight-$d$ subspace. Use the compact flavor operators $E,F,J_z$, with $E^\dagger=F$, and let $|h,h\rangle$ be a compact-unit auxiliary highest vector.

The exact highest-vector lift of $v\in V[d]$ is

$$
\boxed{
\mathcal I_{h,d}v
=\sum_{r\ge0}
\frac{(-1)^r}{r!(2h)_{\underline r}}
F_A^r|h,h\rangle\otimes E^rv.
}
\tag{1}
$$

The sum ends when $E^rv=0$. It has total weight $h+d$, and the auxiliary raising identity

$$
E_AF_A^r|h,h\rangle
=r(2h-r+1)F_A^{r-1}|h,h\rangle
$$

cancels consecutive terms of $(E_A+E)\mathcal I_{h,d}v$, proving that (1) is highest. Its leading auxiliary coordinate is exactly $v$. Conversely the highest equation determines every remaining auxiliary coordinate recursively from that leading coordinate. Thus (1) is the complete highest chart, including all copies of a body spin.

The condition $h\ge m$ ensures that all relevant denominators are positive and that every flavor summand whose weight-$d$ space is nonzero contributes its expected total spin $h+d$. It is satisfied throughout the positive-label physical range $h\ge s+2c-1$.

## Complete compact metric

Orthogonality of the auxiliary weight spaces and

$$
\|F_A^r|h,h\rangle\|^2=r!(2h)_{\underline r}
$$

give

$$
\boxed{
\langle\mathcal I_{h,d}v,\mathcal I_{h,d}w\rangle
=\langle v,G_{h,d}w\rangle,
\qquad
G_{h,d}=\sum_{r\ge0}
\frac{F^rE^r}{r!(2h)_{\underline r}}.
}
\tag{2}
$$

The operator is positive definite. It is diagonal in the full body-spin decomposition and acts identically on each multiplicity of a given body spin.

On the weight-$d$ line of body spin $L$, let $n=L-d$. The compact ladder gives

$$
F^rE^r=(L-d)_{\underline r}(L+d+1)_r.
$$

The terminating Vandermonde identity therefore evaluates the entire metric:

$$
\boxed{
g_{h,d}(L)
=\sum_{r=0}^{L-d}
\frac{(L-d)_{\underline r}(L+d+1)_r}
{r!(2h)_{\underline r}}
=\frac{(2h+L+d+1)_{\underline{L-d}}}
{(2h)_{\underline{L-d}}}>0.
}
\tag{3}
$$

To see the finite summation directly, rewrite its summand as $(-n)_r(L+d+1)_r/[r!(-2h)_r]$ and use $\sum_r(-n)_r b_r/(r!a_r)=(a-b)_n/(a)_n$. Every final denominator in (3) is nonzero in the displayed range. Thus (3) supplies the exact finite-spin chart metric, rather than replacing it by its limit as $h\to\infty$.

## Actual Frobenius metric in the same chart

On the middle body, the fixed potential gives

$$
B=4^m w_0,
\qquad w_0^\dagger=w_0,\quad w_0^2=1.
$$

The row operator $w_0$ commutes with flavor rotations. Hence it commutes with every term of $G_{h,d}$. Applying the same auxiliary orthogonality calculation as in (2) gives

$$
\boxed{
\langle\mathcal I_{h,d}v,(I\otimes B)\mathcal I_{h,d}w\rangle
=\langle v,BG_{h,d}w\rangle.
}
\tag{4}
$$

In particular, for the actual embedded next-kernel constituent $j_a=h+s-2a$, put $d=s-2a$ and let $v_{h,d}$ be the leading body coordinate of its normalized highest vector. Its one-site scalar is exactly

$$
\boxed{\Gamma_a=\langle v_{h,d},BG_{h,d}v_{h,d}\rangle.}
\tag{5}
$$

There is no unspecified sign in (5): the auxiliary highest vector, parameter norm, generator norm, and middle Frobenius normalization are all fixed. The positive multiplier $G_{h,d}$ cannot simply be omitted, because the actual kernel line moves among body-spin components as $h$ changes.

## The literal highest first factor

Use the matched coefficient convention

$$
\Omega_h=xF_A-yH_A-zE_A.
$$

On the auxiliary highest chart, $H_A=2h$, the term $xF_A$ has zero leading coordinate, and the highest equation gives $E_A=-E$ on that coordinate. Hence the complete first-factor map in (1) is represented by

$$
\boxed{D_h=zE-2hy.}
\tag{6}
$$

This same literal operator acts between the actual critical, middle, and next weight-$d$ spaces. Since $[E,z]=2y$ and $[E,y]=x$, its square is

$$
\boxed{
D_h^2=z^2E^2+(2-4h)zyE-2hzx+4h^2y^2.
}
\tag{7}
$$

Both source and target in (7) retain their complete body relations. The formal expression $D_h=z^{h+1}Ez^{-h}$ may motivate identities in a free localization, but it is not a conjugation on the finite body module, where $z$ is nilpotent. It cannot be used to remove the actual quotient or prove invertibility.

At a next-kernel weight, the vector in (5) is the actual line

$$
v_{h,d}\in\ker(D_h:M_m[d]\to M_{m+1}[d]).
\tag{8}
$$

Thus a finite-spin signature argument has two separately explicit inputs: the polynomial matrix (6) determining its moving line and the rational positive multiplier (3) determining its exact signed metric.

## Exact Casimir form of the highest first factor

There is a finite-spin reduction more precise than bounding the graph operator by its norm. Write $C=\mathbf J_{\rm b}^{2}$ for the flavor Casimir and use a distinct symbol for the grade-one quadratic vector component,

$$
\mathcal V=2\mathbf J_{\rm b}\cdot\mathbf S
=-(zE-xF+yH_{\rm b}).
$$

This is the retained actual complement tensor; it is not the middle Riesz operator $B$. From $[E,y]=x$, $[F,y]=z$, $[E,z]=[F,x]=2y$, one gets

$$
[C,y]=zE+xF+2y.
$$

On body weight $d$, where $H_{\rm b}=2d$, equation (6) becomes exactly

$$
\boxed{
D_h=\tfrac12[C,y]-\tfrac12\mathcal V-(2h+d+1)y.
}
\tag{9}
$$

The vector operator $y$ connects only neighboring or equal flavor spins, while $\mathcal V$ is a flavor scalar. Therefore its full adjacent multiplicity blocks are

$$
\boxed{
\begin{aligned}
(D_h)_{L+1,L}&=-(2h+d-L)y_{L+1,L},\\
(D_h)_{L,L+1}&=-(2h+d+L+2)y_{L,L+1}.
\end{aligned}}
\tag{10}
$$

All body-degree source and target placements remain literal; the notation suppresses none of their multiplicity spaces. The exact metric ratio from (3) is

$$
\frac{g_{h,d}(L+1)}{g_{h,d}(L)}
=\frac{2h+d+L+2}{2h+d-L}.
$$

Thus passing to compact-normalized highest coordinates by $G_{h,d}^{1/2}$ changes both adjacent factors in (10) to the same strictly positive square-root magnitude

$$
\boxed{
\sqrt{(2h+d-L)(2h+d+L+2)}
=\sqrt{(h+j+1)^2-(L+1)^2}.
}
\tag{11}
$$

This equality concerns the scalar multipliers of the fixed actual $y$ blocks; it does not assert that the two differently placed body blocks are transposes in a substituted positive pairing.

For a diagonal spin $L>0$, covariance and $S_z=-y$ give

$$
y_{L,L}=-\frac{d}{2L(L+1)}\mathcal V_{L,L}.
$$

Substitution in (9), with $J=j(j+1)$ and $H=h(h+1)$, therefore yields

$$
\boxed{
(D_h)_{L,L}
=-\frac{L(L+1)-(J-H)}{2L(L+1)}\mathcal V_{L,L}.
}
\tag{12}
$$

The spin-zero diagonal is zero directly; no division by its Casimir is made. Equations (10)–(12) retain every representation boundary and express the exact first-factor matrix through fixed finite body blocks with explicit auxiliary-spin coefficients. They do not by themselves prove that the subsequent signed kernel form cannot vanish.

## Exact graph placement and the remaining obligation

Let $P$ be the compact projector onto $\ker(y:M_m\to M_{m+1})$, and let $S_y$ be the compact right inverse of $y$ with image $P^\perp$. For $h\ne0$, equation (8) is equivalent to

$$
\boxed{
v=Pv+\frac1{2h}T v,
\qquad T=S_yzE.
}
\tag{13}
$$

No graph formula is asserted at a pole. Whenever $I-T/(2h)$ is invertible, the kernel vector with prescribed primitive component $p$ is

$$
v=(I-T/(2h))^{-1}p.
$$

Its actual Gram is therefore the restriction to the primitive line of

$$
\boxed{
(I-T/(2h))^{-\dagger}\,BG_{h,d}\,
(I-T/(2h))^{-1}.
}
\tag{14}
$$

The primitive form itself has the proved sign $(-1)^c$, but (14) includes the complete off-primitive graph and the finite-spin chart multiplier. Neither invertibility of the graph map nor positivity of $G_{h,d}$ alone controls this restricted signed form.

For a continuous-$h$ signature route, (3), (6), and (7) define exact finite matrices throughout the stable real interval $h\ge m$. One would still need a theorem excluding Gram degeneracy or the corresponding same-auxiliary-square singularity throughout the relevant interval, with the actual rank conditions retained. The known eventual sign supplies an endpoint sign, not that missing noncrossing theorem. No such physical-wall exclusion is established here.

The result of this note is the exact metric and graph formulation required for that further Shapovalov or Dirac argument. It neither upgrades the eventual sign theorem to the full physical range nor treats the unresolved finite-spin inequality as a norm-estimate optimization.
