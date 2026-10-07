# Independent review of even Laughlin injection at its own degree

Date: 2026-10-08. Reviewer: Lacia (`/root/degree_ten_physical_review`). Verdict: **PASS for the complete corrected source and its stated scope.**

## Source binding

The reviewed source is [Even Laughlin injection at its own degree](even-laughlin-nontriangular-injection.md), frozen at SHA-256 `ba9b46985a2f895662569ed1ce8facfe8b1e5bc337933bbb340c031eaf617151`. Lacia read the complete initial source, identified one scope omission in its final application paragraph, and read the complete corrected source again after the author supplied this final hash. Every displayed equation and the arbitrary-enlargement claim were checked.

The initial version, SHA-256 `3cb44c0f234b6c994d212887a9c2dbcadc7f94868198f3a65de1efb332a9cc37`, did not explicitly restrict its imported cross-factor cutoff assertion to $m\ge9$. The author added that restriction and the exact dependency link. The new injection theorem and its proof were unchanged. The present verdict binds the corrected version only.

The reviewer did not contribute to the derivation. A fresh read-only check by `/root/degree_ten_physical_review/nontriangular_cycle_scope_review` independently verified the top-orbital contraction, absence of a two-orbital term, signs and degrees in equation (6), the spectator extension, and the cutoff consequence of the imported theorem. Its findings agree with this review. No rank computation, parameter scan, symbolic experiment, certificate replay, aggregate edit, or commit was used.

## Accepted dependency

The proof imports the even rational-field lemma from [Higher-degree Laughlin first-jet quotient](laughlin-higher-degree-first-jet-quotient.md), SHA-256 `f51bbeea89c179ef3f08c6daaa0fb61458117df2da8dec4e8727e769aae5df63`, whose [complete independent review](laughlin-higher-degree-first-jet-review.md) has SHA-256 `fec5e48200db476df69da1e9c2e57b012343c1f443f4c53bb8f65ff08249abc7`. Both were read, their hashes matched, and the exact operator and domain were checked. The accepted lemma is used as a premise; its earlier theorem is not replayed.

That premise gives injectivity of $I_r(g)$ on the entire rational function field for every even $r$ when $g\ne c(c+1)$ for all integers $c\ge0$. It permits arbitrary characteristic-zero constant fields and arbitrary additional pole divisors. In particular it applies to $g=2m$ and to the source quotient in this note, without a separate-degree restriction or a stability condition under an $SL_2$ operator. The exclusion in source equation (1) is exactly the required exclusion: the integral values $s(s-1)$ coincide with the values $c(c+1)$ for $c\ge0$.

The earlier [even first-power source](even-laughlin-first-lefschetz.md), SHA-256 `b55e850eeac830a13ee0c06e92caac58d88edb1ccc3c738265c0b8edee716f4d`, supplies the stated comparison through degree $r-1$. It is not needed as an additional premise for the new proof, which also propagates its degree-$r$ result downward.

The final application uses only the stated cross-factor conclusion of [Laughlin next-boundary simple pole](laughlin-next-boundary-simple-pole-contributor.md), equation (2), SHA-256 `f2247e4fa3b3c31265369e79a18f8019aadb5ed7095f6bd31ce6def52fb544e1`. Its [complete independent review](laughlin-next-boundary-simple-pole-review.md), SHA-256 `5e27ea0be660ffe0933361769a1b9b15b64bc5232aa96b1afb367d440b700932`, was read in full. This premise applies to odd nontriangular $m\ge9$. No part of its proof is required again here, and its range is not extended to $m=5,7$.

## Literal balanced coefficient

For an alternating source $\beta\in\Lambda^r\mathbb C[z]_{\le L}$, the quotient $R=\beta/\Delta_r^m$ is a well-defined symmetric rational function because $m$ is odd. The increasing Slater convention realizes the exterior product as the usual signed sum over subsets of $r$ target positions. There is no additional factorial in that sum.

In the target order $(x_1+\epsilon_1,x_1-\epsilon_1,\ldots,x_r+\epsilon_r,x_r-\epsilon_r)$, any assignment of $r$ positions to the $A$ block that fails to take one member of each pair must double some pair. The literal polynomial $A$ factor then contains $(2\epsilon_i)^m$, up to sign. Since the requested coefficient is linear in every $\epsilon_i$ and $m\ge3$, that assignment contributes zero. This elimination is performed before replacing a source factor by a rational quotient, so no artificial denominator can cancel its vanishing order.

For the balanced assignment choosing all plus positions, the selected indices are $1,3,\ldots,2r-1$. Its shuffle sign is

\[
(-1)^{\sum_{i=1}^r((2i-1)-i)}=(-1)^{r(r-1)/2}=\sigma_r.
\]

Changing a pair choice exchanges its two target positions. This reverses the shuffle sign and replaces $\epsilon_i$ by $-\epsilon_i$ in the base expression. The requested linear coefficient changes sign too, so all $2^r$ balanced contributions agree. Their sum is therefore exactly source equation (5).

The squarefree calculation can be made over $\mathbb C(x_1,\ldots,x_r)$ with commuting $\epsilon_i$ satisfying $\epsilon_i^2=0$. Rational Taylor expansion is legitimate there, since its constant denominators are nonzero field elements. For each $i<j$ the product of the two Vandermonde factors contributes

\[
(x_j-x_i)^{2m}\left(1+\frac{2m\epsilon_i\epsilon_j}{(x_i-x_j)^2}\right).
\]

A nonzero product of selected quadratic terms uses disjoint indices, hence is exactly a matching. The unselected indices are supplied by the Taylor coefficient of $R(x-\epsilon)$, with coefficient one and sign $(-1)^{r-2|M|}=+1$. All derivatives act on $R$, as stipulated in equation (3). This proves the exact identity

\[
[\epsilon_1\cdots\epsilon_r](A\wedge\beta)
=2^r\sigma_r\Delta_r^{2m}I_r(2m)R.
\]

Both the sign and the nonzero scalar in equation (4) are correct. Every occupancy in the actual shuffle has been accounted for.

## Injection and arbitrary enlargement

If $A\wedge\beta=0$, its displayed coefficient vanishes. Since $2^r\sigma_r\Delta_r^{2m}$ is nonzero in the rational field, the accepted field lemma forces $R=0$, and hence $\beta=0$. This proves degree-$r$ injection for every polynomial cutoff containing $A$. The argument does not impose a degree bound on $R$ or assert that the paired restriction is itself injective on the entire target.

The downward argument is valid. Given a nonzero degree-$k$ source with a nonzero basis coefficient on an index set $I$, choose a disjoint set $J$ of size $r-k$. In its wedge with the basis monomial on $J$, the coefficient on $I\cup J$ is the original nonzero coefficient up to sign. No different source index set contributes to it, since it would have to equal $(I\cup J)\setminus J=I$. A killed source would therefore produce a nonzero killed degree-$r$ source, contradicting the proved injection. There are enough basis vectors in $W_0$ for this extension.

For an arbitrary finite-dimensional containing space, choose $V=W_0\oplus T$. The map on spectator degree $j$ is

\[
(A\wedge-)\otimes\operatorname{id}_{\Lambda^jT}:
\Lambda^{k-j}W_0\otimes\Lambda^jT
\longrightarrow
\Lambda^{k+r-j}W_0\otimes\Lambda^jT.
\]

Every first factor is injective when $k\le r$, and different $j$ lie in distinct direct summands. Thus no cancellation between spectator degrees is possible. This proves the full arbitrary-complement assertion, including complements without any polynomial or representation-theoretic structure.

## Odd-cycle application

Set $q=r+1$ and $d=m(q-1)$ as in the source. The coefficient of the highest power of the final variable in

\[
C(U,t)=\Delta_{q-1}(U)^m\prod_{i=1}^{q-1}(t-u_i)^m
\]

is $A=\Delta_{q-1}(U)^m$. Contracting the final Slater slot by the top-orbital covector contributes the sign $(-1)^{q-1}=+1$. The remaining separate cutoff is $m(q-2)=d-m$. Consequently the new theorem indeed gives injection by this fixed contraction through degree $q-1$ on the entire original space, with all higher orbitals retained as spectators.

The absence of a simultaneous $u=e_{d-1}$ and $v=e_d$ term in $C$ follows from its pair divisor and physical cutoff. For two chosen polynomial variables $a,b$, factor $(b-a)^m$ from $C$. The quotient has separate degrees at most $d-m$ in both variables, so $C$ has combined degree at most $2d-m<2d-1$. It has no coefficient with orbital degrees $d-1,d$, whose sum is $2d-1$. This verifies the stated absence for $m\ge3$ without an additional assumption.

Use the complement spanned by $e_0,\ldots,e_{d-2}$ for the displayed decompositions. The degrees are

\[
\deg C_0=q,\qquad
\deg A=\deg B=\deg\delta=q-1,\qquad
\deg\alpha_u=\deg\alpha_v=q.
\]

Moving $u,v$ to the front in the three possible terms of the actual product gives

\[
\begin{aligned}
C_0\wedge u\wedge v\wedge\delta
&=u\wedge v\wedge C_0\wedge\delta,\\
u\wedge B\wedge v\wedge\alpha_v
&=u\wedge v\wedge B\wedge\alpha_v,\\
v\wedge A\wedge u\wedge\alpha_u
&=-u\wedge v\wedge A\wedge\alpha_u.
\end{aligned}
\]

Thus equation (6) has precisely the signs $+,+,-$. Each of its terms has degree $2q-1$ in the complement. The terms involving $\alpha_u$ and $\alpha_v$ are part of the actual cycle equation and cannot be discarded when applying the new injection theorem.

For the corrected range $m\ge9$, write the imported divisibility as

\[
j_t\alpha(U)=Q(U,t)^{m-1}H(U,t),\qquad
Q(U,t)=\prod_{i=1}^{q-1}(t-u_i).
\]

The physical source has $\deg_{u_i}j_t\alpha\le d$ and $\deg_tj_t\alpha\le2d-2$. Polynomial degrees therefore give

\[
\deg_{u_i}H\le d-m+1,
\qquad
\deg_tH\le2d-2-(m-1)(q-1).
\]

The top orbital pair has Wronskian $t^{d-1}(d t^{d-1})-t^d((d-1)t^{d-2})=t^{2d-2}$. It is the unique pair attaining that degree, so $\delta=[t^{2d-2}]j_t\alpha$ with the source convention. Since $Q^{m-1}$ is monic in $t$, this equals the highest allowed coefficient of $H$ and inherits cutoff $d-m+1$. This proves the precise imported cutoff consequence in its stated range. It proves neither $A\wedge\delta=0$ nor an isolated equation for a second jet.

## Scope verdict

Accept injection by the fixed even Laughlin form $\Delta_r^m$ through source degree $r$, for every even $r\ge2$, every odd nontriangular $m\ge5$, and every finite-dimensional containing space. The conclusion includes $m=5,7$. The nontriangular exclusion belongs to the proof; no degree-$r$ assertion for excluded triangular exponents is added.

The three-adjacent-form Koszul-syzygy assertion is explicitly left unproved. Neither it, the cycle-jet image equality, later odd-form exactness, nor a new generic RC parameter follows from the accepted injection. The final source preserves those distinctions and uses the stronger imported cutoff only for $m\ge9$.
