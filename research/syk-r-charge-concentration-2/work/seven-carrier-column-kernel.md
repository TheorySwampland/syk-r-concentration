# Seven carrier forms for the common ambient kernel

Date: 2026-10-23. Author: Lacia research team.

Status: the ambient seven-form theorem below is proved for every \(s\ge1\), awaiting independent review. Seven is optimal in this multiplier architecture when \(s\ge3\). The statement retains all coupled \(H\)-Lefschetz-string components. It does not assert principal-cohomology boundary alignment.

The unit [entry](../ENTRY.md) was read in full. The proof uses symplectic Lefschetz theory and support hyperplanes in a fixed seven-dimensional carrier; no finite \((q,N)\) instance, enumeration, or numerical rank calculation is used.

## Statement

Let

\[
q=2s+3,\qquad s\ge1,\qquad
R=H\oplus U,\qquad
\dim H=6s,\qquad \dim U=7,
\tag{1}
\]

and fix a symplectic form \(x\in\Lambda^2H\). For a rank-six carrier form \(\eta\in\Lambda^2U\), put

\[
F_\eta=(x+\eta)^s\in\Lambda^{q-3}R.
\tag{2}
\]

Let \(K_\eta\subset U\) denote the six-dimensional support of \(\eta\), equivalently the image of the contraction map \(U^*\to U\) defined by \(\eta\).

**Theorem.** Choose seven rank-six forms \(\eta_1,\ldots,\eta_7\) for which

\[
\eta_1^3,\ldots,\eta_7^3
\quad\text{form a basis of }\Lambda^6U.
\tag{3}
\]

Then

\[
\boxed{\qquad
\bigcap_{i=1}^7
\ker\!\left(
F_{\eta_i}:\Lambda^{q+1}R\longrightarrow\Lambda^{2q-2}R
\right)
=P_H^{q+1}.
\qquad}
\tag{4}
\]

Here \(P_H^{q+1}\) is embedded as the pure-\(H\) primitive subspace. For \(s=1,2,3\), its degree \(q+1=2s+4\) exceeds the symplectic half-dimension \(3s\), and \(P_H^{q+1}\) means zero.

Condition (3) is a nonempty Zariski-open condition on seven carrier forms. Thus seven generic forms satisfy (4). The same seven explicit carrier forms can be used for every \(s\ge1\), equivalently every odd \(q\ge5\).

For every \(s\ge3\), no family of at most six powers (2) has the common kernel in (4). No optimality claim is made for \(s=1,2\).

## Support detected by one power

Fix a rank-six \(\eta\), choose any complement

\[
U=K_\eta\oplus\mathbb Ce,
\]

and set \(V_\eta=H\oplus K_\eta\). The form \(x+\eta\) is symplectic on \(V_\eta\), whose dimension is \(6s+6=2(3s+3)\).

Write an arbitrary source uniquely as

\[
a=a_0+e a_1,\qquad
a_0\in\Lambda^{q+1}V_\eta,\qquad
a_1\in\Lambda^qV_\eta.
\tag{5}
\]

The two components of \(F_\eta a\) retain their different \(e\)-degrees. Moreover,

\[
(x+\eta)^s:
\Lambda^qV_\eta\longrightarrow\Lambda^{2q-3}V_\eta
\tag{6}
\]

is a Lefschetz isomorphism, because

\[
q+s=3s+3=\tfrac12\dim V_\eta.
\]

Consequently \(F_\eta a=0\) forces \(a_1=0\). In particular,

\[
\boxed{\qquad
\ker F_\eta\subseteq\Lambda^{q+1}(H\oplus K_\eta).
\qquad}
\tag{7}
\]

This argument applies to the entire source in (5). It therefore includes, without separating or dropping them, every mixture of \(H\)-string levels occurring at the same primitive body degree.

In fact, the remaining map in degree \(q+1\) is one step beyond the Lefschetz isomorphism range, so

\[
\ker F_\eta=P_{V_\eta}^{q+1},
\tag{8}
\]

with primitivity taken for \(x+\eta\). Only the support consequence (7) is needed below.

## Seven support hyperplanes

Choose a volume \(\nu\in\Lambda^7U\), and define \(\rho_i\in U^*\) by

\[
\eta_i^3 u=\rho_i(u)\nu.
\tag{9}
\]

The kernel of \(\rho_i\) is exactly \(K_{\eta_i}\). Condition (3) means that \(\rho_1,\ldots,\rho_7\) form a basis of \(U^*\), so

\[
\bigcap_i K_{\eta_i}=0.
\tag{10}
\]

For a covector \(\rho\) on \(R\), contraction satisfies

\[
\ker\!\left(\iota_\rho:\Lambda^kR\to\Lambda^{k-1}R\right)
=\Lambda^k(\ker\rho).
\tag{11}
\]

Extend the \(\rho_i\) to vanish on \(H\). By (7), a common kernel element is killed by every contraction \(\iota_{\rho_i}\). Since these covectors span \(U^*\), all its positive-carrier-degree components vanish. Hence

\[
\bigcap_i\ker F_{\eta_i}\subseteq\Lambda^{q+1}H.
\tag{12}
\]

This is the step that removes all remaining coupled carrier and \(H\)-string components simultaneously.

## The remaining pure-body kernel

For \(s=1,2\), the carrier-degree-\(2s\) part of \(F_{\eta_i}a\), with \(a\in\Lambda^{q+1}H\), is \(a\eta_i^s\). Since \(\eta_i\) has rank six, \(\eta_i^s\ne0\), so vanishing forces \(a=0\). This proves (4) in those two ranges.

Now assume \(s\ge3\). For \(a\in\Lambda^{q+1}H\), the carrier-degree-six part of \(F_{\eta_i}a\) is

\[
\binom{s}{3}x^{s-3}a\,\eta_i^3.
\tag{13}
\]

Since \(\eta_i^3\ne0\) and \(s\ge3\), vanishing of any one such product implies

\[
x^{s-3}a=0.
\tag{14}
\]

The symplectic half-dimension of \(H\) is \(3s\). A primitive component of a Lefschetz decomposition of \(a\) has the form

\[
x^\ell p,\qquad p\in P_H^{2s+4-2\ell}.
\]

Its primitive string ends at exponent \(s-4+2\ell\). After multiplying by \(x^{s-3}\), the exponent is \(s-3+\ell\). This exceeds the string endpoint exactly when \(\ell=0\). Therefore

\[
\ker\!\left(x^{s-3}:\Lambda^{q+1}H\to
\Lambda^{q+1+2(s-3)}H\right)
=P_H^{q+1}.
\tag{15}
\]

At \(s=3\), the map in (15) is the identity and the right side is zero, so the formula remains valid.

Conversely, if \(a\in P_H^{q+1}\), its string endpoint is \(s-4\). Every possibly nonzero term of \(F_\eta\) has \(x\)-exponent at least \(s-3\), because \(\eta^4=0\) on the seven-dimensional carrier. Thus every term kills \(a\). Combining this with (12)–(15) proves (4).

## Explicit uniform choice

Fix a basis \(e_1,\ldots,e_7\) of \(U\), with indices read cyclically modulo seven. Set

\[
\boxed{\qquad
\eta_i=
e_{i+1}e_{i+2}
+e_{i+3}e_{i+4}
+e_{i+5}e_{i+6},
\qquad 1\le i\le7.
\qquad}
\tag{16}
\]

Each \(\eta_i\) is symplectic on the coordinate hyperplane omitting \(e_i\). Its cube is

\[
\eta_i^3=6e_{i+1}e_{i+2}e_{i+3}e_{i+4}e_{i+5}e_{i+6}.
\tag{17}
\]

These seven coordinate six-volumes form a basis of \(\Lambda^6U\). Thus (16) satisfies (3), independently of \(s\).

Equivalently, the nonvanishing determinant of the seven columns \(\eta_i^3\) is the required open condition. It is a fixed carrier-algebra condition, not a sequence of rank tests in growing exterior spaces.

## Optimality of seven

The primitive space \(P_H^q\) is nonzero for every \(s\ge3\), since

\[
q=2s+3\le3s.
\]

For \(p\in P_H^q\) and \(u\in U\), the \(H\)-string of \(p\) ends at exponent \(s-3\). Hence

\[
F_\eta(pu)
=\binom{s}{3}x^{s-3}p\,\eta^3u.
\tag{18}
\]

All lower carrier powers vanish by the string endpoint, and all higher powers vanish because \(\dim U=7\).

For any \(m\le6\) forms \(\eta_1,\ldots,\eta_m\), the \(m\) linear functionals

\[
u\longmapsto\eta_i^3u\in\Lambda^7U
\]

have a nonzero common kernel. Choose a nonzero \(u\) in that kernel and a nonzero \(p\in P_H^q\). Then \(pu\ne0\), and (18) puts it in every column kernel. Its carrier degree is one, so it does not belong to the pure-body subspace \(P_H^{q+1}\).

Thus seven is the minimum possible number of carrier powers giving (4).

More generally, when \(s\ge3\), for any finite family of rank-six carrier forms, equality with \(P_H^{q+1}\) holds if and only if their cubes span \(\Lambda^6U\). Spanning supplies a seven-member subfamily to which the theorem applies; failure to span supplies the nonzero vector \(u\) used in (18).

## Scope for the coefficient problem

The theorem determines the ambient common kernel exactly. For a fixed actual \(\gamma\in\Lambda^qR\), it also identifies the literal zero-product cycles among these sources:

\[
\left(\bigcap_i\ker F_{\eta_i}\right)
\cap\ker(\gamma:\Lambda^{q+1}R\to\Lambda^{2q+1}R)
=
P_H^{q+1}\cap\ker\gamma.
\]

It does not determine the common kernel after quotienting the target by the actual boundary space \(\gamma\Lambda^{q-2}R\). Equations \(F_{\eta_i}a=\gamma b_i\) with independent nonzero primitives \(b_i\) remain a separate boundary-alignment problem.
