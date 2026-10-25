# Supported mixed column and shear identity

Date: 2026-10-25. Author: Lacia.

Status: the extended secondary identity, the weaker supported criterion, and the shared-body obstruction below are proved, awaiting independent review. The requested odd-base joint column injection remains open. The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Extended secondary map

Let \(q\ge5\) be odd, let \(R=W\oplus\mathbb Cz\) with \(\dim W=3q-3\), and assume that the actual coefficient \(\beta\in\Lambda^qW\) is injective through degree \(q-2\). Write

\[
\gamma=\beta+z\alpha,\qquad
M_i=F_i+zD_i,
\]

where \(F_i\in\Lambda^{q-3}W\) is even and \(D_i\in\Lambda^{q-4}W\) is odd. Define the actual maps

\[
A:H_\beta^q\longrightarrow(H_\beta^{2q-3})^k,
\qquad
B:H_\beta^{q+1}\longrightarrow(H_\beta^{2q-2})^k
\]

by multiplication by the \(F_i\), and put

\[
K=\ker B,\qquad Q=(H_\beta^{2q-3})^k/\operatorname{im}A.
\]

The [core secondary map](odd-core-column-residual.md) extends to

\[
\boxed{
C_{\alpha,D}:K\longrightarrow Q,
\qquad
[u]\longmapsto
\bigl([F_i y-\alpha b_i+D_i u]\bigr)_i
\pmod{\operatorname{im}A},
}
\tag{1}
\]

where every primitive is retained:

\[
\beta b_i=F_i u,\qquad \beta y=\alpha u,
\qquad \deg b_i=q-2,\quad\deg y=q.
\tag{2}
\]

The first primitive is unique by the lower gap. The second exists by exterior duality. The new term \(D_i u\) is a cycle because \(\beta D_i=-D_i\beta\). If \(u\) changes to \(u+\beta w\), choose \(b_i+F_iw\) and \(y+\alpha w\); the new contribution \(D_i\beta w=-\beta D_iw\) is a boundary. The other choice checks are those of the core map.

For the actual joint multiplier map \(G_{\gamma,M}\), the same lift calculation gives

\[
\boxed{
0\longrightarrow\ker A\longrightarrow\ker G_{\gamma,M}
\longrightarrow\ker C_{\alpha,D}\longrightarrow0.
}
\tag{3}
\]

Indeed, a lift of \([u]\in K\) is \(u+z(y+v)\), with \(v\) a \(\beta\)-cycle. The vertical part of its \(i\)-th image, after subtracting the boundary \(\gamma b_i\), is exactly

\[
F_i y-\alpha b_i+D_i u+F_i v.
\]

Thus the transverse parts of the actual multipliers can contribute to the secondary injection. They are not required to be zero.

## Shear identity

For \(\xi\in W^*\), denote contraction by \(\iota_\xi\). One has the exact identity

\[
\boxed{
C_{\iota_\xi\beta,0}([u])
=-\bigl([(\iota_\xi F_i)u]\bigr)_i
\pmod{\operatorname{im}A}.
}
\tag{4}
\]

To prove it, contract \(\beta u=0\). Since \(q\) is odd,

\[
\beta\iota_\xi u=(\iota_\xi\beta)u,
\]

so \(y=\iota_\xi u\) is an allowed lift primitive. Contracting the actual equation \(F_i u=\beta b_i\) gives

\[
(\iota_\xi F_i)u+F_i\iota_\xi u
=(\iota_\xi\beta)b_i-\beta\iota_\xi b_i.
\]

This proves (4), including its boundary term. Consequently

\[
\boxed{
C_{\alpha+\iota_\xi\beta,\,D+\iota_\xi F}
=C_{\alpha,D}.
}
\tag{5}
\]

Formula (5) is the concrete invariance under the coordinate shear \(w\mapsto w+z\xi(w)\). In particular, when \(F_i=\Omega_i^s\), the shear term is the actual odd multiplier

\[
\iota_\xi F_i=s(\iota_\xi\Omega_i)\Omega_i^{s-1}.
\tag{6}
\]

This identifies a specified family of secondary terms; it does not replace them by independent maps.

## Weaker supported criterion

Let \(F_1,\ldots,F_4\) be four core multipliers for which \(A\) is injective, as supplied by the [shifted paired-cube theorem](shifted-paired-cube-column.md), and let

\[
K_F=\ker\!\left[
H_\beta^{q+1}\xrightarrow{(F_i)}(H_\beta^{2q-2})^4
\right].
\]

It suffices to find six actual odd multipliers \(D_1,\ldots,D_6\) for which

\[
\boxed{
K_F\xrightarrow{(D_j)}(H_\beta^{2q-3})^6
\quad\text{is injective}.
}
\tag{7}
\]

Then, at the supported coefficient \(\gamma_0=\beta\), the ten even multipliers

\[
F_1,\ldots,F_4,zD_1,\ldots,zD_6
\tag{8}
\]

are jointly injective on \(H_{\gamma_0}^{q+1}\). Indeed, the four first horizontal components put the horizontal class in \(K_F\); the six final columns eliminate it by (7); the four vertical components then eliminate the remaining class by injectivity of \(A\). The [supported openness theorem](supported-coefficient-column-openness.md) promotes this actual witness to a nonempty balanced coefficient open.

Condition (7) asks less than requiring the odd multipliers to detect all of \(H_\beta^{q+1}\): it restricts the source to the actual common kernel \(K_F\). Therefore an obstruction to the stronger premise alone is not an obstruction to (7). The following calculation tests a natural candidate against this weaker requirement.

## Shared-body candidate

Put \(q=2s+3\), decompose

\[
W=H\oplus U,\qquad \dim H=6s,\quad\dim U=6,
\]

and choose a symplectic form \(x\) on \(H\). Give \(U\) a basis \(v_1,\ldots,v_6\), put

\[
\eta_i=v_{2i-1}v_{2i},\qquad
L=x+\eta_1+\eta_2+\eta_3,\qquad D=L^{s-1}.
\]

Consider the four even multipliers

\[
L^s,\quad\eta_1D,\quad\eta_2D,\quad\eta_3D
\tag{9}
\]

and six odd multipliers \(v_jD\). The four in (9) span the four actual powers used in the shifted theorem. The six odd conditions already imply the three pair conditions in cohomology, since \(\eta_iD\) is a vector multiple of one of the odd multipliers. Thus the horizontal condition in (7), for this candidate, is exactly the mixed condition

\[
[u]\longmapsto
\bigl([L^s u],([v_jD u])_{j=1}^6\bigr)
\quad\text{in }H_\beta^{2q-2}\oplus(H_\beta^{2q-3})^6.
\tag{10}
\]

The mixed family has exact ambient common kernel

\[
\boxed{
\ker(L^s|_{\Lambda^{q+1}W})
\cap\bigcap_{j=1}^6\ker(v_jD|_{\Lambda^{q+1}W})
=P_H^{q+1}.
}
\tag{11}
\]

Here the right side is zero when \(s<4\). To prove (11), hard Lefschetz makes

\[
D:\Lambda^{q+1}W\xrightarrow{\sim}\Lambda^{2q-4}W.
\]

The six vector equations give \(Du=\nu r\), where \(\nu=v_1\cdots v_6\) and \(r\in\Lambda^{4s-4}H\). The remaining equation is \(xr=0\). For \(s\le3\), multiplication by \(x\) in this degree is injective. For \(s\ge4\), its kernel is precisely

\[
x^{s-4}P_H^{2s+4}.
\]

For \(p\in P_H^{2s+4}\), the body string ends at exponent \(s-4\), so only the carrier-degree-six term survives in

\[
Dp=(x+\eta_1+\eta_2+\eta_3)^{s-1}p.
\]

That term is a nonzero scalar multiple of \(\nu x^{s-4}p\). Since \(D\) is an isomorphism, this proves (11).

## Actual supported obstruction

For every actual \(\beta\), the rank of multiplication by \(\beta\) on \(P_H^{q+1}\) is at most

\[
T_s=\dim\Lambda^{2q+1}W=\binom{6s+6}{2s-1}.
\]

The possible source boundary space \(\beta W\) has dimension at most \(6s+6\). On the other hand,

\[
\kappa_s=\dim P_H^{q+1}
=\binom{6s}{2s+4}-\binom{6s}{2s+2}.
\]

Writing \(B_s=\binom{6s}{2s}\), fixed-shift binomial ratios give

\[
\frac{\kappa_s}{B_s}\longrightarrow12,
\qquad
\frac{T_s}{B_s}\longrightarrow\frac{729}{128},
\qquad
\boxed{\frac{\kappa_s}{T_s}\longrightarrow\frac{512}{243}>1.}
\tag{12}
\]

Also \(T_s/(6s+6)\to\infty\). Therefore, for every sufficiently large odd \(q\), and for every \(\beta\),

\[
\dim\bigl(P_H^{q+1}\cap\ker\beta\bigr)>\dim\beta W.
\]

There is an actual nonboundary \(\beta\)-cycle in (11). All seven mixed products vanish literally on it. Consequently the full supported ten-column candidate (8), with (9) and \(D_j=v_jD\), fails for every coefficient in this range, including every coefficient on the lower-gap open.

This excludes the candidate under the weaker criterion (7), not merely under the older sufficient condition. It does not exclude the same multipliers at a nonsupported coefficient \(\beta+z\alpha\), where the additional actual coefficient can remove literal cycles. It also leaves open odd multipliers or even core multipliers whose restrictions to the large body vary.
