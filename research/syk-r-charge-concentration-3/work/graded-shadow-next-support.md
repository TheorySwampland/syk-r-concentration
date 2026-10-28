# Graded rank-one shadows through the next support dimension

Date: 2026-10-28. Status: the complete pointwise graded tuple classification through shadow dimension \(p+2\), its actual ineffective-input conditions, and the generic one-dimensional double-contraction intersection are proved. Linear-family classification and actual Cartan elimination are separate.

The unit entry was reread in full. Nondecomposable critical forms and an active highest coefficient slot are retained. No finite exterior matrix or parameter-instance rank computation is used.

## One graded tuple and its joint support

Put \(p=2s\ge4\), \(V=W^*\), and consider

$$
0\ne\lambda=(\lambda_a,\lambda_b,\lambda_c,\lambda_d)
\in
\Lambda^pV\oplus(\Lambda^{p+1}V)^2\oplus\Lambda^{p+2}V.
$$

Its simultaneous contraction shadow is

$$
\partial\lambda
=
\{(\iota_v\lambda_a,\iota_v\lambda_b,
\iota_v\lambda_c,\iota_v\lambda_d):v\in W\}.
$$

Let \(S\subset V\) be the sum of the essential supports of all four components. Then

$$
\boxed{\dim\partial\lambda=\dim S.}
\tag{1}
$$

Indeed the kernel of the joint contraction map is precisely the annihilator of \(S\). Thus a rank-one coefficient response with shadow at most \(p+2\) is exactly a tuple supported on one space of dimension at most \(p+2\). The dimensions of the component shadows must not be added.

Every nonzero tuple in this range has one of the following three support dimensions.

## Support dimension \(p\)

There is a \(p\)-plane \(S\) and a nonzero volume \(\Omega\in\Lambda^pS\) such that

$$
\boxed{\lambda=(a\Omega,0,0,0),\qquad a\ne0.}
\tag{2}
$$

This is the pure critical decomposable case.

## Support dimension \(p+1\)

Choose \(0\ne\Omega\in\Lambda^{p+1}S\). Then uniquely

$$
\boxed{
\lambda=(\iota_\alpha\Omega,\ b\Omega,\ c\Omega,\ 0),
\qquad \alpha\in S^*,\ b,c\in\mathbf k.}
\tag{3}
$$

The support is exactly \(S\) if and only if \((b,c)\ne(0,0)\). If both odd scalars vanish, the remaining nonzero critical form is decomposable and has support dimension \(p\).

In particular the critical component is allowed to be zero. Its activity is not forced by the shadow bound.

## Support dimension \(p+2\)

Choose \(0\ne\Omega\in\Lambda^{p+2}S\). The complete tuple is uniquely encoded by

$$
\boxed{
\lambda=
(\iota_\Pi\Omega,\ \iota_b\Omega,\ \iota_c\Omega,\ d\Omega),
\qquad
\Pi\in\Lambda^2S^*,\quad b,c\in S^*,\quad d\in\mathbf k.}
\tag{4}
$$

The condition that \(S\) be its actual joint support is exactly one of the following:

* \(d\ne0\).
* \(d=0\) and \(b,c\) are independent.
* \(d=0\), \(\langle b,c\rangle=\mathbf k b_0\ne0\), and \(\Pi\wedge b_0\ne0\).
* \(b=c=d=0\) and \(\operatorname{rank}\Pi\ge4\).

To prove these assertions, an element \(u\in S^*\) annihilates the whole tuple precisely when

$$
u\wedge\Pi=0,\qquad u\wedge b=0,\qquad
u\wedge c=0,\qquad du=0.
\tag{5}
$$

These equations give the first three alternatives directly. A nonzero two-form \(\Pi\) has a nonzero vector wedge annihilator exactly when it is decomposable, of rank two; then that annihilator is its two-dimensional support. If \(\operatorname{rank}\Pi\ge4\), multiplication by \(\Pi\) on degree one is injective. This gives the last alternative.

Thus pure critical tuples of support \(p+2\) are genuinely nondecomposable and are indexed by the possible even skew ranks

$$
4\le\operatorname{rank}\Pi\le p+2.
$$

For rank \(2r\), their ordinary linear normal form is a common decomposable factor of degree \(p+2-2r\) times the \((r-1)\)-st power of a nondegenerate two-form on a \(2r\)-space. This is only a general-linear normal form; the relative position of the actual symplectic form is retained separately below.

## The actual \(D\)-conditions

For an actual coefficient-dual tuple, ineffective inputs are annihilated:

$$
\iota_D\lambda_a=0,\quad
\iota_D\lambda_b=0,\quad
\iota_D\lambda_c=0,\quad
\iota_D\lambda_d=0,
\tag{6}
$$

where \(D=\omega^s\) is the fixed degree-\(p\) form, viewed as a contraction tensor on \(V\).

For the representation (4), put

$$
\kappa=\iota_D\Omega\in\Lambda^2S.
$$

The exact four conditions become

$$
\boxed{
\iota_\Pi\kappa=0,\qquad
\iota_b\kappa=0,\qquad
\iota_c\kappa=0,\qquad
d\kappa=0.}
\tag{7}
$$

All contractions commute with \(\iota_D\) here because its degree \(p\) is even. Equation (7) retains the same actual ineffective-input relation across every component.

The two-form \(\kappa\) is volume-dual to the \(s\)-th power of the restricted symplectic bivector on \(S\). Its rank has three possibilities:

* If that restricted symplectic rank is at most \(p-2\), then \(\kappa=0\).
* If it is \(p\), then \(\kappa\) is decomposable of rank two.
* If it is \(p+2\), then \(\kappa\) is nondegenerate.

In particular, an active highest slot \(d\ne0\) forces restricted symplectic rank at most \(p-2\); then all four conditions (7) hold automatically. This does not force the lower components to vanish or to be decomposable.

For (2)--(3), an active volume component likewise forces the \(s\)-th restricted symplectic power to vanish on its support. These conditions constrain the actual carrier; they do not change the pointwise classification.

## The generic double-contraction kernel

**Theorem.** For every nonzero graded tuple of joint support dimension at most \(p+2\),

$$
\boxed{
\partial\lambda\cap
\{\,\eta:\iota_v\eta_g=0\text{ in every slot }g\,\}
=
\mathbf k\,\iota_v\lambda
\quad\text{for generic }v\in W.}
\tag{8}
$$

Equivalently, modulo the common contraction kernel, the solutions \(u\) of

$$
\iota_v\iota_u\lambda_g=0\quad\text{for every }g
$$

form exactly the line generated by \(v\).

For support dimension \(p\), the critical volume component proves the assertion. For support dimension \(p+1\), one active odd volume component proves it.

Now use (4) on the \(m=p+2\) support. If \(d\ne0\), double contraction of the top volume is zero exactly when \(u,v\) are proportional.

If \(b,c\) are independent, the odd equations say

$$
b\wedge u\wedge v=0,\qquad
c\wedge u\wedge v=0.
$$

For generic \(v\) outside \(\langle b,c\rangle\), their common solution is \(u\in\mathbf kv\).

If the odd span is one line \(\mathbf kb_0\), then for generic \(v\) the odd equation puts \(u\) in \(\langle b_0,v\rangle\). Write \(u=av+bb_0\). The critical equation is

$$
b\,\Pi\wedge b_0\wedge v=0.
$$

Conciseness in (4) gives \(\Pi\wedge b_0\ne0\), and a generic \(v\) does not annihilate that nonzero three-form. Hence \(b=0\).

It remains to treat a pure critical tuple, where \(\operatorname{rank}\Pi\ge4\). Its equation is

$$
\Pi\wedge u\wedge v=0.
\tag{9}
$$

If \(u,v\) are independent, projecting \(\Pi\) to the quotient by their span gives zero. Thus \(\Pi\in\langle u,v\rangle\wedge S^*\), whose skew rank is at most four. This rules out independent \(u,v\) whenever \(\operatorname{rank}\Pi\ge6\).

When \(\operatorname{rank}\Pi=4\), let \(A\subset S^*\) be its four-dimensional support. Since \(p+2\ge6\), take generic \(v\notin A\). Write \(S^*=A\oplus B\) and subtract a multiple of \(v\) from \(u\). The component of (9) with two \(B\)-factors first makes the \(B\)-parts of \(u,v\) proportional. The remaining equation is \(\Pi\wedge u_A=0\), tensored with the nonzero \(B\)-part of \(v\). Multiplication by a rank-four two-form is injective on degree-one vectors in \(A\), so \(u_A=0\). Again \(u\) is proportional to \(v\). This proves (8) in every case.

The exceptional rank-four vectors \(v\in A\) may have a larger kernel. They are not discarded from the actual tensor; the theorem is the generic statement needed for polynomial extension arguments.

## Exact affine-fiber projection

Let

$$
\mathcal E=E_{p-1}W\oplus(E_pW)^2\oplus E_{p+1}W,
$$

and define the actual contraction map

$$
f_\lambda:\mathcal E\longrightarrow S,\qquad
f_\lambda(\tau)(v)=\sum_g\lambda_g(v\tau_g).
$$

Its image is exactly \(S\), by (1). For generic \(v\), let
\(\rho_v(\tau)=(v\tau_g)_g\). The theorem gives

$$
\boxed{
f_\lambda(\ker\rho_v)=S\cap v^\perp.}
\tag{10}
$$

Indeed the annihilator in \(S^*\) of this image is exactly the one-dimensional intersection in (8).

Consequently, for every \(t\in S\),

$$
\boxed{
\rho_v(f_\lambda^{-1}(t))
=
\{\theta\in\operatorname{im}\rho_v:
\lambda(\theta)=t(v)\}
\quad\text{for generic }v.}
\tag{11}
$$

The same formula holds after the prescribed ineffective-input quotient: \(\iota_v\lambda\) annihilates its larger kernel by (6), so the intersection remains exactly the same line.

This is the geometric input for the actual affine-fiber argument. If a homogeneous quadratic cycle \(Q_v(\tau)\) factors through \(\rho_v\) and vanishes on an entire fiber \(f_\lambda^{-1}(t)\) with \(t\ne0\), then for generic \(v\) with \(t(v)\ne0\), (11) makes its coefficient quadratic vanish on a nonzero affine hyperplane. Scaling extends that vanishing to all of \(\operatorname{im}\rho_v\). Polynomial dependence on \(v\) then makes every \(Q_v\) identically zero.

The implication uses the same fixed cycle and one whole affine fiber. It does not assert that a moving source has a fixed transport, or that a cycle is already a Cartan boundary.

## Scope for the next response

When the total coefficient-response rank is one, the shadow size is the joint support dimension and the complete classification above applies. The accepted bound for a two-dimensional row space gives \(2p-1>p+2\), so a response with shadow at most \(p+2\) indeed has rank one in the present range.

The remaining actual work may therefore use (8)--(11) for every pointwise tuple type, including inactive critical rows, active highest rows, and arbitrary even skew rank in the nondecomposable critical component. No such type is silently removed by a decomposable-form hypothesis.
