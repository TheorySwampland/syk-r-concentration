# Normal rank forces kernel growth on a line quotient

Date: 2026-10-22.

Status: exact conditional inequality from actual division and the one-variable cone. No uniform large-kernel codimension bound or new RC parameter is claimed. The unit entry was reread in full; no finite parameter instance or multiplication-rank computation was used.

## Setting

Let \(q\) be odd, \(U=W\oplus\mathbb Cx\), and write

\[
\beta=b+x\gamma,
\qquad b\in\Lambda^qW,
\qquad\gamma\in\Lambda^{q-1}W.
\]

Assume that multiplication by \(b\) is injective in degree \(q-1\). Put

\[
K_\beta=\operatorname{Ann}(\beta)^q,
\quad K_b=\operatorname{Ann}(b)^q,
\quad k=\dim K_\beta,
\quad k_x=\dim K_b.
\]

Choose \(a\in K_\beta\setminus\mathbb C\beta\), and write \(a=\alpha+x\delta\). Define the actual degree-\(q\) action rank

\[
r_a=\operatorname{rank}\left[
\Lambda^qU\xrightarrow{\ a\ }
\Lambda^{2q}U/\beta\Lambda^qU
\right],
\tag{1}
\]

and the lower-degree action rank on the line quotient

\[
\rho_x(a)=\operatorname{rank}\left[
\Lambda^{q-1}W\xrightarrow{\ \alpha\ }
\Lambda^{2q-1}W/b\Lambda^{q-1}W
\right].
\tag{2}
\]

Then

\[
\boxed{\qquad
r_a\ge\rho_x(a)-(k_x-k).
\qquad}
\tag{3}
\]

The difference \(k_x-k\) is the actual kernel increase on this line quotient, including the same incoming boundary line on both sides. There is no abstract-kernel replacement in (3).

## Cone calculation

Reduction modulo \(x\) maps \(K_\beta\) injectively into \(K_b\). Indeed, a cycle of the form \(xh\), with \(h\in\Lambda^{q-1}W\), gives \(bh=0\), hence \(h=0\).

The image of this reduction map is exactly the kernel of

\[
\Gamma:K_b\longrightarrow
\Lambda^{2q-1}W/b\Lambda^{q-1}W,
\qquad p\longmapsto[\gamma p].
\tag{4}
\]

To prove this explicitly, expand a degree-\(q\) form as \(p+xh\). Since \(q\) is odd,

\[
\beta(p+xh)=bp+x(\gamma p-bh).
\]

It is a cycle precisely when \(p\in K_b\) and \(\gamma p=bh\). Injectivity of \(b\) in degree \(q-1\) makes such an \(h\) unique whenever it exists. Consequently

\[
\dim\operatorname{im}\Gamma=k_x-k.
\tag{5}
\]

Also \(\alpha\notin\mathbb Cb\). Otherwise, after subtracting the corresponding multiple of \(\beta\), the nonzero cycle \(a\) would be divisible by \(x\), contrary to the injectivity just proved. Thus a lower action theorem for nontrivial quotient classes can be applied to \(\alpha\) whenever its other hypotheses hold.

## Division on a line star

Let

\[
D_a=\{\xi\in\Lambda^qU:a\xi\in\beta\Lambda^qU\},
\qquad
L_x=\{\eta\in\Lambda^{q-1}W:x\eta\in D_a\}.
\]

By (1), \(D_a\) has codimension \(r_a\), so

\[
\operatorname{codim}L_x\le r_a.
\tag{6}
\]

For \(\eta\in L_x\), choose an actual primitive \(P=p+xh\) with

\[
\beta P=a(x\eta)=-x\alpha\eta.
\]

The same expansion as above gives

\[
bp=0,
\qquad
\gamma p-bh=-\alpha\eta.
\]

Thus the lower-degree action in (2), restricted to \(L_x\), has image contained in \(\operatorname{im}\Gamma\). A different primitive changes \(P\) by an element of \(K_\beta\), whose reduction belongs to \(\ker\Gamma\); this ambiguity does not change the conclusion. Equations (5) and (6) now give

\[
\rho_x(a)
\le\operatorname{codim}L_x+\dim\operatorname{im}\Gamma
\le r_a+(k_x-k),
\]

which proves (3).

## Component consequence

Now take \(\dim U=n=3q+1\). Let \(X\) be a component of the degree-\(q\) bad locus, and let \(\beta\) be a smooth general point where the lower gap and all required ranks are constant. Write

\[
c=\operatorname{codim}X,
\qquad d=h_\beta^q=k-1.
\]

The actual conormal formula gives

\[
c\ge r_a
=\dim\bigl(a\operatorname{Ann}(\beta)^{q+1}\bigr).
\]

Therefore, if a proved lower action estimate \(\rho_x(a)\ge B_x\) applies to the actual quotient \(b\), then

\[
\boxed{\qquad c\ge B_x+k-k_x.\qquad}
\tag{7}
\]

In particular, on any family with uniform quotient lower action \(B\), a small component codimension forces

\[
k_x-k\ge B-c
\tag{8}
\]

on every good line where that lower action estimate applies. This conclusion uses the physical cone map (4), without an assumption on the last generator space of the annihilator ideal.

For comparison with the moving two-plane incidence target, suppose an independently proved wall action bound is \(R\). The required stratum inequality is

\[
c+R>2d+6q+1.
\tag{9}
\]

If some applicable line has a verified kernel-increase bound \(k_x-k\le D\), equations (7)–(9) give the sufficient range

\[
2d<R+B-D-6q-1.
\tag{10}
\]

Alternatively, an absolute quotient-kernel bound \(k_x\le L\) gives the sufficient range

\[
d<R+B-L-6q.
\tag{11}
\]

The strict inequalities in (10) and (11) retain the strict incidence requirement. The quotient action bound \(B\) must be checked on the actual quotient in question; generic validity in the unrestricted quotient coefficient space is not enough by itself.

## Limit

No uniform bound for \(k_x-k\) is established here. Consequently (3) is not a general large-\(d\) codimension theorem. Large exceptional kernels can evade this estimate by having sufficiently larger critical kernels on all applicable line quotients. The new content is the exact quantitative connection between that escape and the degree-\(q\) normal action, with the primitive ambiguity and incoming boundary retained throughout.
