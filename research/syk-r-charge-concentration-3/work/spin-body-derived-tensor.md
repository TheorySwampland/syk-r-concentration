# Derived tensor product as a diagonal symplectic module

Date: 2026-10-28. Status: the exact diagonal Koszul model, symplectic tensor identification, and body Tor gap below are proved. They do not replace the actual generic-\(\eta\) complex by body homology. Independent review pending.

The unit [entry](../ENTRY.md) was reread in full. This note supplies the derived-tensor mechanism used in [the complete body Tor calculation](spin-body-tor.md). It retains the actual three exterior two-forms and every primitive body channel. No positivity assumption or finite-parameter rank calculation is used.

## Actual body and scalar quotient

Let \(E\) be symplectic of dimension \(2r\), let \(H=\mathbb C^2\), and put

$$
Z=E\otimes H,\qquad W=Z\oplus\mathbb Cz,\qquad
S=\operatorname{Sym}(\operatorname{Sym}^2H).
$$

Each generator of S has physical degree two and acts on \(\Lambda Z\) by its actual exterior two-form in \(\omega_E\otimes\operatorname{Sym}^2H\). The [body decomposition](spin-body-decomposition.md) gives

$$
\Lambda Z=\bigoplus_{a,b\ge0,\ a+b\le r}
V_{\operatorname{Sp}(E)}(2^a,1^b)\otimes M_{a,b},
$$

$$
M_{a,b}\simeq\det^rH\otimes
V_{\operatorname{Sp}_4}(s+b,s),\qquad s=r-a-b.
\tag{1}
$$

The notation means that the Siegel nilradical \(\mathfrak n_+\simeq\operatorname{Sym}^2H\) acts by the actual three multipliers, and the Levi weights are shifted by \(\det^rH\). The determinant twist records physical degree; it is not a character of the full semisimple group.

For \(t\ge0\), define

$$
A_t=S/\operatorname{Ann}_{\mathrm{diff}}(Q^t),
\qquad
A_t\simeq\det^tH\otimes V_{\operatorname{Sp}_4}(t,t),
\tag{2}
$$

where Q is the dual invariant quadratic with the normalization fixed in the body note. The second identification is the invariant-channel case of the same body theorem, with generators in physical degree zero.

For the candidate \(q=2h+1\), \(r=h+1\), the scalar spin-Pfaffian quotient is \(A_{r-2}\). It is distinct from the body invariant algebra \(S\cdot1\simeq A_r\).

## Exact diagonal Koszul model

For any graded S-modules A and M, with variables acting by \(x_A,x_M\), there is an exact model

$$
\boxed{
\operatorname{Tor}_i^S(A,M)=
H_i\!\left(\Lambda^\bullet\mathfrak n_+\otimes
A\otimes_{\mathbb C}M,\ d_{\mathrm{diff}}\right),}
\tag{3}
$$

where a Koszul generator has physical degree two and its differential is the commuting difference action

$$
x_A\otimes1-1\otimes x_M.
\tag{4}
$$

This does not assume either module flat. The diagonal S-bimodule has the free \(S\otimes S\) Koszul resolution on \(x\otimes1-1\otimes x\). More explicitly, take a free S-resolution \(P_\bullet\to A\) and apply the difference Koszul complex to \(P_\bullet\otimes_{\mathbb C}M\). In each free summand, the difference variables form an exact Koszul sequence: its free polynomial variables can be translated by the commuting operators on M. Its zeroth homology is \(P_\bullet\otimes_S M\). Computing homology first in the other direction gives (3), because tensoring over \(\mathbb C\) is exact. Both calculations preserve the displayed grading.

## Actual symplectic tensor identification

The sign in (4) extends to the full symplectic action. The Levi element

$$
g=\operatorname{diag}(iI_H,-iI_{H^*})
\in\operatorname{Sp}(H\oplus H^*)
$$

conjugates \(\mathfrak n_+\) to its negative and preserves the Levi algebra. Twisting one factor by this inner automorphism turns (4) into the ordinary diagonal \(\mathfrak n_+\) action. This preserves Levi weights and physical grading.

Decompose the actual finite-dimensional tensor product

$$
V_{\operatorname{Sp}_4}(t,t)\otimes
V_{\operatorname{Sp}_4}(s+b,s)
=\bigoplus_{m\ge n\ge0}
c^{m,n}_{t;s+b,s}V_{\operatorname{Sp}_4}(m,n).
\tag{5}
$$

Then

$$
\boxed{
\operatorname{Tor}_i^S(A_t,M_{a,b})
=\det^{r+t}H\otimes
\bigoplus_{m\ge n\ge0}c^{m,n}_{t;s+b,s}
H_i(\mathfrak n_+,V_{\operatorname{Sp}_4}(m,n)).}
\tag{6}
$$

Thus every Tor multiplicity is a specified symplectic tensor multiplicity followed by the exact abelian-parabolic homology. No independent matrix entries or maximal-rank assumption are introduced.

The four parabolic homology terms, with their homology convention, are derived in [the Tor note](spin-body-tor.md). Write \(R=r+t\). After the determinant twist in (6), their physical degrees are

$$
\boxed{
2R-m-n,\quad 2R+2-m+n,\quad
2R+4+m-n,\quad 2R+6+m+n.}
\tag{7}
$$

All \(\operatorname{Sp}(E)\) factors in (1) remain attached. The spectator contributes separately:

$$
\operatorname{Tor}_i^S(A_t,\Lambda W)
\simeq\operatorname{Tor}_i^S(A_t,\Lambda Z)
\oplus z\,\operatorname{Tor}_i^S(A_t,\Lambda Z).
\tag{8}
$$

Its second summand has physical degree shifted upward by one.

## Uniform critical body gap

For \(t=r-2\), one has \(R=2r-2\). Dominance gives \(m-n\ge0\) and \(m+n\ge0\), so (6)–(7) imply

$$
\boxed{\operatorname{Tor}_2^S(A_{r-2},\Lambda Z)_D=0
\quad(D<4r),}
$$

$$
\boxed{\operatorname{Tor}_3^S(A_{r-2},\Lambda Z)_D=0
\quad(D<4r+2).}
\tag{9}
$$

The same lower bounds hold for \(\Lambda W\), by (8). In particular,

$$
\boxed{\operatorname{Tor}_2^S(A_{r-2},\Lambda W)_{4r-1}=0.}
\tag{10}
$$

This is the body Tor group in the excess-kernel formula for the first spin compound at its central source degree. The separate scalar Pfaffian-vector image must still be retained when translating (10) into the multiplication statement.

The gap is sharp. At degree \(4r\), only diagonal tensor constituents \(V_{\operatorname{Sp}_4}(m,m)\) contribute. Their homology has \(\operatorname{SL}_2(H)\) type \(\operatorname{Sym}^{2m+2}H\), with the full body multiplicity determined by (5). These next groups are retained in [the critical Tor continuation](spin-body-critical-tor.md).

## Retaining the actual \(\eta\) complex

An actual odd form \(\eta\in\Lambda^qW\) commutes with the even S actions. The derived tensor product with the entire body complex therefore has the exact double-complex model

$$
\boxed{
A_t\otimes_S^{\mathbf L}(\Lambda W,\eta\wedge-)
\simeq
\left(\Lambda^\bullet\mathfrak n_+\otimes A_t
\otimes_{\mathbb C}\Lambda W,\
d_{\mathrm{diff}}+
(-1)^{\deg_{\mathrm{Koszul}}}(1\otimes1\otimes\eta\wedge-)\right).}
\tag{11}
$$

The signs make the differentials anticommute. This is the actual \(\eta\), acting on every body component, rather than a representation-preserving replacement. It may mix the \(\operatorname{Sp}(E)\) and Levi channels of (6).

Consequently (9)–(10) are statements for the body module \(\Lambda W\), not automatically for \(H_\eta(W)\). Passing to that homology retains the induced maps and higher corrections of (11). Scalar factors other than \(A_t\) in the full Pfaffian homology likewise need their own derived-module analysis.

The completed result is an exact tensor-product mechanism for the body Tor groups and its uniform critical gap. No full-\(\eta\) colon theorem, RC conclusion, or hyperkähler positivity assertion is inferred.
