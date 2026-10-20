# Nonic gap propagation after the degree-eleven closure

Date: 2026-10-20. Author: Lacia research team.

Status update, 2026-10-20: the formerly conditional input (1) is now established by the [complete mixed-wall certificate](nonic-mixed-global-closure.md). The [concentration theorem](nonic-restored-concentration.md) therefore proves RC at $N=32$. The deduction below remains unchanged; its subsequent degree-twelve target is still open. This note supplements the [earlier consequence note](nonic-wall-consequence.md) with the [two-variable incidence theorem](uniform-wall-bootstrap.md).

## Conditional input

Assume that the completed mixed-orbit bounds prove a nonempty full-coefficient open with

\[
h_\beta^{11}\le274,\qquad \beta\in\Lambda^9\mathbb C^{31}.
\tag{1}
\]

Equivalently for the intended witness, raw wall nullity at most \(739\), together with the incoming-injection open of dimension \(\binom{31}{2}=465\), implies (1). Every orbit must have an accepted bound in the same irreducible family before this premise is available.

Intersect this rank open with the accepted [nonic action open](higher-layer-route.md#an-unconditional-nonic-action-bound). The action rank is at least \(455\) at every nonzero degree-eleven class. The one-variable incidence and cone therefore give

\[
h_{\beta+x\gamma}^{11}\le\max\{0,274-455\}=0.
\]

The inherited lower gap and duality then put the complete cohomology on \(32\) variables in \([12,20]\), proving full RC there. The quantitative margin in (1) does not by itself control degree twelve.

## Exact coverage

The [accepted coverage table](upstream-synthesis.md#main-result), together with (1), becomes

\[
q=9,\qquad 9\le N\le33,\qquad
N\in\{35,37,39,41,43\}.
\tag{2}
\]

Thus \(N=32\) is the sole strictly new full RC dimension obtained from the accepted implications. The first uncovered nonic dimension is \(34\). Neither all nonic dimensions nor any new interaction order follows.

For an actual RC coefficient \(C\) on \(32\) variables, adjoining \(s\) spectators gives

\[
H_C(\mathbb C^{32+s})
\cong H_C(\mathbb C^{32})\otimes\Lambda^\bullet\mathbb C^s,
\qquad
\operatorname{supp}H_C\subseteq[12,20+s].
\tag{3}
\]

For \(s=1\), this is the allowed window at \(N=33\), already covered. For \(s=2\), it permits degree twelve, whereas the required window at \(N=34\) is \([13,21]\). Spectators do give generic vanishing in every degree \(j\le11\) at every \(N\ge32\); the inherited \(N=33\) result already supplies that same fixed gap for \(N\ge33\). The cutoff does not rise with \(N\).

## Next wall target

The new \(N=32\) gap supplies the lower-gap premise of the [unified correction theorem](unified-correction-route.md) at

\[
(q,t,p,n)=(9,3,12,33).
\]

Its largest permitted star degree is \(r=2\), since \(2r+t\le q-1\). The primary and secondary action bounds are

\[
R_1=\binom{15}{2}=105,\qquad
R_2=\binom{16}{2}=120.
\tag{4}
\]

Consequently a **new** actual degree-twelve wall witness on \(33\) variables satisfying

\[
h_\beta^{12}\le105
\quad\text{or, sufficiently, raw nullity }\le
\binom{33}{3}+105=5561
\tag{5}
\]

would prove full RC at \(N=34\), and one spectator would give \(N=35\).

The newer two-variable incidence theorem instead permits

\[
h_\beta^{12}\le2R_1+R_2=330,
\quad\text{or raw nullity }\le5786,
\tag{6}
\]

but concludes only \(N=35\), which is already covered. It does not turn (1) into the missing bound (5).

The gap is explicit. At \(N=32\), the residue containing degrees \(3,12,21,30\) and full RC force

\[
\begin{aligned}
h_C^{12}
&=\binom{32}{12}-\binom{32}{21}
  -\binom{32}{3}+\binom{32}{30}\\
&=96\,763\,896.
\end{aligned}
\tag{7}
\]

The one-spectator coefficient on \(33\) variables has exactly that degree-twelve cohomology, since \(H_C^{11}=0\). It supplies this upper bound for the generic value, not a generic lower bound. Its value is far above both (5) and (6); a further physical rank improvement is still needed.

## Even-step obstruction

One may instead try to pass directly from \(32\) to \(34\) using the accepted [exact two-variable transfer](induction-route.md#exact-transfer). For actual

\[
F=C+xA+yB+xyD,\qquad
\deg A=\deg B=8,\quad \deg D=7,
\]

put

\[
K=\ker(A:H_C^{12}\to H_C^{20})
\cap\ker(B:H_C^{12}\to H_C^{20}).
\]

For \([a]\in K\), choose \(Cb=Aa\), \(Cc=Ba\). Full RC at \(34\) is equivalent, for this extension, to injectivity of the actual corrected map

\[
\kappa:K\longrightarrow H_C^{19},
\qquad
[a]\longmapsto[Da+Ac-Bb].
\tag{8}
\]

RC at \(32\) alone supplies no such injectivity. The [rank-locus criterion](uniform-wall-bootstrap.md#rank-locus-version) is a possible sufficient condition, but remains an additional unproved hypothesis. The binomial action theorem used in (4) requires \(n\ge2p+q=33\), so it cannot simply be applied to this \(n=32,p=12\) induction base.

The inherited [nonic depth transfer](../../syk-r-charge-concentration/msg/nonic-seed-bridge.md#depth-inheritance) likewise requires an independently strong odd target and injection by specified powers of the same quadratic. The spectator coefficient in (3) at \(N=33\) has endpoint classes of dimension (7), so it is not a strong seed with support \([13,20]\). The \(N=32\) closure supplies neither the missing strong target nor the required quadratic action.

The next obstruction is therefore concrete: degree-twelve vanishing at \(N=34\), achievable through a new wall bound such as (5) or a new injectivity theorem such as (8). The accepted propagation statements provide no automatic finite chain beyond the already known \(N=33\).
