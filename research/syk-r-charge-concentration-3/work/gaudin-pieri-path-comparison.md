# Channel cancellation in the actual Pieri cofactor

Date: 2026-10-28. Status: the full channel-minor formula, repeated-channel cancellation, explicit opposite-sign surviving minor families, and first-channel elimination below are proved; independent review pending. They do not decide \(\gamma_{p-1}\ne0\).

This continues the exact actual cofactor in [gaudin-gamma-pairing.md](gaudin-gamma-pairing.md), without replacing its complementary determinants by diagonal entries. Put \(p=n+1\), and retain

\[
T=T_n=\sum_{r=0}^{p-1}c_rM_{E_r}d_r,\qquad
c_r=\binom{2p-2}{r}^{-1},\qquad
E_r=e_r[2X],\qquad d_r=M_{q_r}^{*},\quad q_r=h_r[2X].
\]

Choose positive normalizations of the orthogonal parameter-\(1/2\) Jack basis, with \(J_a=q_p\), \(a=(p)\), and \(J_b=e_p\), \(b=(1^p)\). Thus

\[
\gamma_{p-1}=(p+1)(T^{-1})_{ab}.
\tag{1}
\]

The frozen pairing note proves entrywise Jack positivity, positivity of every principal minor of \(T\), and the exact simple-path expansion of this inverse entry.

## A full rank-one channel decomposition

For every \(1\le r\le p-1\) and \(\nu\vdash p-r\), define a channel \(c=(r,\nu)\). Let \(\mathscr C\) be the set of these channels, and define rectangular matrices by

\[
U_{\lambda,(r,\nu)}
=c_r[J_\lambda](E_rJ_\nu),
\qquad
V_{\lambda,(r,\nu)}
=[J_\nu](d_rJ_\lambda).
\]

All entries are nonnegative, by the same actual horizontal and vertical Jack Pieri rules used in the pairing note. Exactly,

\[
\boxed{T=I+UV^{\mathsf t}.}
\tag{2}
\]

Positive rescaling of a lower-degree \(J_\nu\) rescales the corresponding columns of \(U\) and \(V\) reciprocally. Every formula below is independent of that choice.

Order the degree-\(p\) partitions so that \(a\) is first and \(b\) is last. For an interior vertex set \(S\), use the induced order in the row lists \((a,S)\) and \((S,b)\). For a channel set \(C\), use the same column order in both minors. The full inverse cofactor has the expansion

\[
\boxed{
\det T\,(T^{-1})_{ab}
=
\sum_{k\ge1}(-1)^k
\sum_{\substack{C\subset\mathscr C,\ |C|=k\\
S\subset V\setminus\{a,b\},\ |S|=k-1}}
\det U_{(a,S),C}\,
\det V_{(S,b),C}.
}
\tag{3}
\]

The sum is finite; terms with an impossible minor size vanish. Formula (3) retains all actual \(r\)-channels of \(T_n\).

To prove it, add a rank-one marker \(z e_b e_a^{\mathsf t}\) to (2). The coefficient of \(z\) in its determinant is \(\det T\,(T^{-1})_{ab}\). Apply the principal-minor expansion and Cauchy–Binet to the augmented rectangular matrices \([U,e_b]\) and \([V,z e_a]\). A nonzero term containing the marker must use both endpoint rows and \(k-1\) interior rows. Expanding the two marker columns gives the sign \((-1)^k\) in (3).

This is an exact alternative to the path expansion with complementary principal minors. In particular, it has not suppressed those minors: their entire permutation expansion is included before the Cauchy–Binet regrouping.

## The first local cancellation is exact

Introduce independent variables \(t_c\) and replace (2) by

\[
T(t)=I+\sum_{c\in\mathscr C}t_c\,u_cv_c^{\mathsf t}.
\]

Every determinant cofactor of \(T(t)\) is multiaffine in the \(t_c\), because the restriction of a rank-one update to a row-column minor still has rank at most one. Thus every contribution using the same channel twice cancels in the full cofactor expansion.

This explains the short opposite-parity detour exhibited in the frozen pairing note. Set

\[
\lambda=(2,1^{p-2}),\qquad
\mu=(3,1^{p-3}),\qquad
\delta=(2,2,1^{p-4}),\qquad
\nu=(2,1^{p-3}).
\]

The direct edge \(\lambda\to\mu\) and both edges of the detour \(\lambda\to\delta\to\mu\) can use the same channel \(c=(1,\nu)\). Its direct-edge weight times its diagonal weight at \(\delta\) equals its two-edge detour weight:

\[
(u_\mu v_\lambda)(u_\delta v_\delta)
=(u_\mu v_\delta)(u_\delta v_\lambda).
\tag{4}
\]

In the determinant expansion, the direct path together with the \(\delta\)-diagonal use of this channel has the opposite sign to the detour. Their remaining complementary permutation terms agree. For example, after assigning every other entry to \(R=T-u_cv_c^{\mathsf t}\), both terms multiply exactly the same determinant \(\det R_C\) on the remaining complementary set \(C\). They cancel by (4). Terms with still more uses of the channel cancel by the same multiaffinity statement.

Accordingly, the aggregate sign conflict in the frozen path expansion is not an obstruction to every local regrouping. This particular same-channel detour is removed exactly. Formula (3) performs all such repeated-channel cancellations at once.

## Opposite signs remain after that cancellation

The fully regrouped expansion (3) still has nonzero summands of both signs for every \(p\ge5\). This statement concerns individual channel-minor products, not the sum of all products with a fixed channel set.

First, the ordinary hook chain

\[
(1^p)\to(2,1^{p-2})\to\cdots\to(p)
\tag{5}
\]

uses \(p-1\) distinct \(r=1\) channels. Take \(S\) to be its interior vertices and \(C\) its lower-degree predecessor partitions. In path order, the corresponding \(U\)- and \(V\)-minors are upper and lower bidiagonal matrices with positive diagonal entries. Their determinant product is positive. The sign in (3) is \((-1)^{p-1}\).

There is also the following uniform path of length \(p\):

\[
\begin{aligned}
(1^p)
&\to(2,1^{p-2})
\to(2,2,1^{p-4})
\to(3,2,1^{p-5})\\
&\to(4,1^{p-4})
\to(5,1^{p-5})
\to\cdots\to(p).
\end{aligned}
\tag{6}
\]

All its edges use \(r=1\) channels. The complete predecessor list, in path order, is

\[
(1^{p-1}),\quad
(2,1^{p-3}),\quad
(2,2,1^{p-5}),\quad
(3,1^{p-4}),\quad
(4,1^{p-5}),\ \ldots,\ (p-1).
\tag{7}
\]

These \(p\) channels are distinct. The displayed degree-\(p\) vertices are also distinct.

Take \(S\) to be the interior vertices of (6) and \(C\) the channels (7). Each interior vertex has exactly its incoming and outgoing predecessor among (7). The shape \((3,2,1^{p-5})\), when it has a removable bottom singleton, has one additional predecessor \((3,2,1^{p-6})\), which is not in (7). No other extra predecessor belongs to the selected channel set.

Therefore these \(U\)- and \(V\)-minors are again bidiagonal in path order, with positive diagonals. Their product is strictly positive. Moving the row endpoint to the front of the \(U\)-minor and the column endpoint to the end of the \(V\)-minor contributes the same permutation sign twice, so the product remains positive in the convention of (3). Its total sign is \((-1)^p\), opposite to (5).

Thus the repeated-channel cancellation has not produced a termwise fixed-sign formula. A further comparison must relate different channel sets or different interior-row sets, or use a larger determinant identity. No cancellation of the full coefficient of a fixed channel monomial is ruled out by this result.

## What a shortcut comparison must actually control

There is a direct identity retaining the complementary principal minors. Fix a path segment \(\lambda\to\mu\), a prospective extra vertex \(\delta\), and let \(C\) be the complement after the detour vertex has been removed. The unsigned shortcut-minus-detour contribution, with the common remainder of the path omitted, is

\[
t_{\mu\lambda}\det T_{C\cup\{\delta\}}
-t_{\mu\delta}t_{\delta\lambda}\det T_C
=
\det T_C
\left(t_{\mu\lambda}s_\delta(C)-t_{\mu\delta}t_{\delta\lambda}\right),
\tag{8}
\]

where

\[
s_\delta(C)
=\frac{\det T_{C\cup\{\delta\}}}{\det T_C}
=t_{\delta\delta}-T_{\delta C}T_C^{-1}T_{C\delta}>0.
\tag{9}
\]

Thus comparing the two raw Pieri edge products does not suffice: the required local inequality is

\[
t_{\mu\lambda}s_\delta(C)
\mathrel{\gtrless}
t_{\mu\delta}t_{\delta\lambda}.
\tag{10}
\]

If the inherited accretivity constant in this degree is \(\varepsilon_p>0\), then \(s_\delta(C)\ge\varepsilon_p\). Indeed, in an orthonormal Jack basis use the vector with \(\delta\)-coordinate \(1\) and \(C\)-coordinates \(-T_C^{-1}T_{C\delta}\). Its quadratic form is \(s_\delta(C)\), while its norm is at least \(1\). This bound preserves the inverse correction in (9); it does not establish (10) with either sign for the whole actual path family.

## An exact first-channel elimination

There is one endpoint channel whose removal is controlled. In an orthonormal Jack basis, let

\[
c_0=(1,(1^{p-1})),\qquad
u=M_{q_1}\widehat J_{(1^{p-1})},\qquad
t=c_1.
\]

Then its contribution to \(T\) is \(tuu^{\mathsf t}\), since \(E_1=q_1\). The vector \(u\) has positive coordinates only at the column endpoint \(b\) and the adjacent hook \(h=(2,1^{p-2})\).

Put \(R=T-tuu^{\mathsf t}\). The inherited Hermitian-part estimate retains the \(r=1\) term exactly:

\[
\operatorname{Re}T
\ \ge\
\varepsilon_p I+c_1M_{q_1}M_{q_1}^{*}.
\]

Subtracting this one \(r=1\) channel therefore leaves \(R\) strictly accretive. Every principal compression of \(R\) is invertible.

The endpoint \(b\) has no other nonidentity input channel: \(d_re_p=0\) for \(r\ge2\), and \(d_1e_p\) is a multiple of \(e_{p-1}\). Hence

\[
Re_b=e_b,\qquad
R^{-1}e_b=e_b.
\]

Sherman–Morrison now gives the exact relation

\[
\boxed{
(T^{-1})_{ab}
=
-\frac{t\,u_bu_h}{1+t\,u^{\mathsf t}R^{-1}u}
(R^{-1})_{ah}.
}
\tag{11}
\]

The denominator is strictly positive: for real nonzero \(u\), strict accretivity of \(R^{-1}\) implies \(u^{\mathsf t}R^{-1}u>0\). Thus (11) removes the first endpoint step with a proved negative scalar factor.

Because the \(b\)-column of \(R\) is exactly \(e_b\), the remaining inverse entry in (11) is the \((a,h)\)-entry of the inverse principal compression \(R_{V\setminus\{b\}}\). This is still the full residual operator, including all \(r\ge2\) channels.

The analogous next column is not supported on one channel: at \(h\), both an \(r=1\) channel and an \(r=2\) channel remain. Equation (11) therefore does not yet iterate to a one-dimensional product. It provides a concrete first Schur step and isolates the next mixed-channel comparison.

## Remaining gap

The new exact cancellation removes repeated lower-partition channels from the entire actual cofactor, and the first endpoint elimination has a proved sign. The full channel-minor formula (3) still contains opposite-sign nonzero terms, witnessed by (5)--(7), so fixed-sign termwise positivity has not emerged.

To prove \(\gamma_{p-1}\ne0\), one must still compare those remaining channel minors, control the mixed \(r=1,2\) Schur step after (11), or find a larger signed determinant identity. No nonzero value, sign theorem for the full cofactor, first-uncovered-block injection, full projected-power determinant theorem, or RC conclusion is asserted. No finite-\(p\) enumeration, numerical rank, result-record edit, or repository commit is made.
