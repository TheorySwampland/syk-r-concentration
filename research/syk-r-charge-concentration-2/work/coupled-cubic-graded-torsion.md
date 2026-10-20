# Local cohomology elimination in the cubic ideal grading

Date: 2026-10-20. Author: Lacia research team. Status: direct exploratory proof, not independently reviewed. This continues the [coupled cubic construction](coupled-cubic-ideal-route.md). It proves a partial rank bound using the actual coefficient space; the full wall bound remains open.

## Result

Fix the four disjoint cubics on blocks of dimensions \(7,9,9,10\), on the nonempty local open specified in the [singleton-stratum argument](coupled-cubic-singleton-stratum.md). This includes the recorded rank profiles and the nondecomposability conditions used by the compression argument below. Put \(E=\Lambda V\), \(J=(a_1,a_2,a_3,a_4)\), and

\[
C=\sum_{i=1}^4a_i b_i,\qquad b_i\in E^8.
\]

There is a nonempty open of this actual coefficient space on which

\[
\operatorname{rank}(C:(J^2)^{12}\longrightarrow E^{23})
\ge623380.
\tag{1}
\]

Equivalently, the \(9,010,001\)-dimensional second ideal layer has kernel of dimension at most \(8,386,621\). This is a partial bound and remains far from the wall target. Its additional contribution beyond the existing third-layer injection is the \(597,348\)-dimensional local cohomology part of the second associated graded layer.

The subsequent [quadratic Jordan certificate](coupled-quadratic-jordan.md) adds free-quotient rank at least \(7,810,232\). The resulting combined generic-family bound is

\[
\operatorname{rank}(C|_{(J^2)^{12}})\ge8,433,612,
\qquad
\dim\ker(C|_{(J^2)^{12}})\le576,389.
\tag{1a}
\]

The [multi-active transfer argument](coupled-cubic-multiactive.md) independently checks the filtration addition. Its parameter-space argument allows the local cubics to vary on their rank-profile open, because the stored rational cubic sample has not been tested for the extra local geometric conditions used below.

More precisely, the associated graded second layer has a natural filtration by local cubic cohomology. Generic actual coefficients are injective on its entire one-cohomology associated quotient, whose dimension is \(597,348\). The elementary incidence argument below covers \(551,142\) dimensions:

* Every contribution from the seven-dimensional block.
* Every contribution from the ten-dimensional block.
* The contributions of local degree at least four from either nine-dimensional block.

The degree-three cohomology contributions from the nine-dimensional blocks have dimension \(23,103\) each. The additional local compression bound supplied by the parallel route covers these remaining \(46,206\) dimensions as well. Thus the complete second associated graded kernel maps injectively into its free quotient after removing the \(171\)-dimensional fixed common annihilator.

The coefficient open in (1) intersects the earlier incoming-separation and singleton-stratum opens. No arbitrary-matrix replacement is used. All the incidence arguments below vary the same actual eight-form multipliers.

## Exact associated graded algebra

For each block define

\[
K_i=\operatorname{Ann}_{E_i}(a_i),\qquad
Q_i=E_i/(a_i),\qquad
M_i=E_i/K_i,\qquad
H_i=K_i/(a_i).
\]

Here \(H_i\) is an ideal of \(Q_i\), and \(Q_i/H_i=M_i\). Multiplication by \(a_i\) identifies the graded vector space \(M_i[3]\) with the ideal \((a_i)\). Since \(a_i^2=0\), the local associated graded ring is

\[
\operatorname{gr}_{(a_i)}E_i
=Q_i\oplus t_iM_i,
\qquad
t_i^2=0,\quad t_iH_i=0,
\]

where \(t_i\) is odd of physical degree three and ideal degree one. Tensoring the local descriptions gives the exact ring

\[
G:=\operatorname{gr}_J E
\cong
Q[t_1,t_2,t_3,t_4]/(t_i^2,t_iH_i),
\qquad Q=\bigotimes_iQ_i,
\tag{2}
\]

with the \(t_i\) anticommuting. Thus

\[
G^p_{\mathrm{ideal}}
\cong
\bigoplus_{|S|=p}
\left(\bigotimes_{i\in S}M_i\right)
\otimes
\left(\bigotimes_{i\notin S}Q_i\right)[3p].
\tag{3}
\]

The leading action of \(C\) is the Koszul differential

\[
d=\sum_i t_i\overline b_i,
\tag{4}
\]

where \(\overline b_i\) is the image of the actual \(b_i\) in \(Q^8\). Formula (4), together with the quotient maps \(Q_i\to M_i\), retains the coefficient identities and all local annihilator relations.

Each \(M_i\) is a graded Frobenius algebra of socle degree \(\dim V_i-3\): its perfect pairing is

\[
(\overline x,\overline y)\longmapsto
\operatorname{top}_{V_i}(a_i x y).
\]

Indeed, this pairing has precisely \(K_i\) as its radical before quotienting. Consequently

\[
D=\bigotimes_iM_i
=E/\operatorname{Ann}(a_1a_2a_3a_4)
\]

is Frobenius of socle degree \(23\).

## Local cohomology filtration

In each summand of (3), filter the inactive \(Q_i\) factors by their submodules \(H_i\). Let \(F^r\) be the sum of tensors with at least \(r\) specified inactive \(H_i\) factors. These form a module filtration preserved by (4), since every \(H_i\) is an ideal and \(t_iH_i=0\).

This is a module filtration counting distinct blocks, not a claim that products within an individual \(H_i\) vanish. In particular, no square-zero assertion about \(H_9\) is needed.

Its successive quotients are

\[
\operatorname{gr}_F^rG^p_{\mathrm{ideal}}
\cong
\bigoplus_{\substack{T\subseteq\{1,2,3,4\}\\|T|=r}}
\left(\bigotimes_{i\in T}H_i\right)
\otimes
\left(\bigotimes_{j\notin T}M_j\right)
\otimes\Lambda^p\langle t_j:j\notin T\rangle.
\tag{5}
\]

The physical shift of the last exterior factor is \(3p\). The coefficients act on the \(H_i\) by their actual \(Q_i\)-module action. If the multipliers are chosen to have no variables in \(V_i\), then they act as the identity on the \(H_i\) factor.

The local cohomology Hilbert polynomials are

\[
\begin{aligned}
h_7(t)&=27t^3+27t^4,\\
h_9(t)&=3t^3+81t^4+81t^5+3t^6,\\
h_{10}(t)&=81t^4+162t^5+81t^6.
\end{aligned}
\tag{6}
\]

In ideal degree two and physical degree twelve, \(F^2\) has dimension \(171\). It is killed by every \(t_i\): two positions are already occupied by the exterior generators, and the other two are local \(H_i\) factors. This is the fixed common annihilator on this associated graded layer.

## An incidence lemma for the one-cohomology part

Fix a block \(i\). Write

\[
W_i=\bigoplus_{j\ne i}V_j,\qquad
A_i=\prod_{j\ne i}a_j,\qquad
D_i=\bigotimes_{j\ne i}M_j.
\]

Thus \(A_i\) has degree nine,

\[
D_i=\Lambda W_i/\operatorname{Ann}(A_i),
\tag{7}
\]

and multiplication by \(A_i\) embeds \(D_i\), with a degree-nine shift, in \(\Lambda W_i\).

For a nonnegative integer \(e\), suppose

\[
\binom{\dim W_i-9-e}{8}\ge3\dim D_i^e.
\tag{8}
\]

Then, for generic actual multipliers \(b_j\in\Lambda^8W_i\), \(j\ne i\), the map

\[
(D_i^e)^3\longrightarrow D_i^{e+8},
\qquad
(\beta_j)_{j\ne i}\longmapsto\sum_{j\ne i}b_j\beta_j
\tag{9}
\]

is injective.

To prove this, fix a nonzero tuple \((\beta_j)\). At least one \(\beta_j\) is nonzero. By (7), \(A_i\beta_j\) is a nonzero \((9+e)\)-form. Varying that one multiplier gives an evaluation map whose rank is at least

\[
\binom{\dim W_i-9-e}{8}.
\]

This is the elementary exterior multiplication bound: a nonzero coefficient gives a triangular minor indexed by eight-subsets of its coordinate complement. The parameter point \([\beta]\) ranges over a projective space of dimension \(3\dim D_i^e-1\). Under (8), the coefficient incidence of a nonzero kernel vector has dimension smaller than the multiplier parameter space. Its projective projection is closed, hence proper. This proves (9).

For \(r=1,p=2\) in (5), the exterior factor has dimension three and the target exterior factor has dimension one. Up to its Koszul signs, the resulting map is exactly (9). If \(H_i\) has local degree \(d\), then

\[
e=12-6-d=6-d.
\tag{10}
\]

Choosing the multipliers outside \(V_i\) makes the map the tensor product of (9) with the identity on \(H_i^d\). Thus (8) proves injectivity on that entire local-degree contribution, independently of \(\dim H_i^d\).

## Application and dimension count

The necessary small Hilbert coefficients are

| Removed block \(i\) | \(\dim W_i\) | \(\dim D_i^0,\dim D_i^1,\dim D_i^2,\dim D_i^3\) |
| --- | ---: | --- |
| \(7\) | \(28\) | \(1,28,378,3267\) |
| \(9\) | \(26\) | \(1,26,325,2567\) |
| \(10\) | \(25\) | \(1,25,300,2264\) |

For the seven-dimensional block, the most demanding case is \(d=3,e=3\):

\[
\binom{16}{8}=12870>9801=3\cdot3267.
\]

For the ten-dimensional block, the most demanding case is \(d=4,e=2\):

\[
\binom{14}{8}=3003>900=3\cdot300.
\]

For either nine-dimensional block, the elementary bound covers every \(d\ge4\), beginning with

\[
\binom{15}{8}=6435>975=3\cdot325.
\]

Every higher \(d\) has a smaller source and a larger binomial bound. The elementary bound alone does not settle \(d=3\), since

\[
\binom{14}{8}=3003<7701=3\cdot2567.
\tag{11}
\]

The local compression argument strengthens the evaluation bound in this last case to \(8613>7701\); its precise proof and scope are recorded in the [companion multi-active calculation](coupled-cubic-multiactive.md). Applied to (9), it proves injection for \(e=3\) as well. This is a stronger analytic input than the elementary binomial bound, and the coefficient census treats it explicitly as such.

For a fixed \(i\), choose all three multipliers outside \(V_i\). The proved nonempty opens for the finitely many degrees \(e\) intersect in that coefficient space. The corresponding map is therefore injective simultaneously on every \(H_i^d\otimes(D_i^{6-d})^3\). This proves a nonempty coefficient open for the full one-cohomology contribution associated to \(i\). These are open conditions on all actual \(b_j\in E^8\). Intersecting the four resulting nonempty opens is legitimate because the full tuple space \((E^8)^4\) is irreducible. Thus a single actual coefficient tuple has all the asserted injections.

The dimensions of the covered one-cohomology submodules are

\[
\begin{aligned}
i=7:\quad&
3\cdot27(3267+378)=295245,\\
i=9,\ d\ge4:\quad&
3(81\cdot325+81\cdot26+3)=85302,\\
i=10:\quad&
3(81\cdot300+162\cdot25+81)=85293.
\end{aligned}
\]

The sum covered by the elementary estimate is

\[
295245+2\cdot85302+85293=551142.
\tag{12}
\]

Each \(H_9^3\) contribution has dimension \(3\cdot3\cdot2567=23103\). Including their compression bounds gives total dimension

\[
551142+2\cdot23103=597348.
\]

All counts are reproduced by the [small coefficient script](coupled-cubic-graded-torsion-census.py) and its [saved output](coupled-cubic-graded-torsion-census.json). The script builds no large exterior matrix.

## From the graded statement to the actual rank

The second associated graded layer has dimension

\[
\dim (J^2/J^3)^{12}
=9010001-26066=8983935.
\]

Its free quotient has dimension

\[
6\dim D^6=6\cdot1397736=8386416.
\]

The one-cohomology layer has dimension \(597348\), and the two-cohomology layer has dimension \(171\). These sum to \(8983935\).

The injection on the entire \(597348\)-dimensional one-cohomology associated quotient proves that the leading differential

\[
d_2:(J^2/J^3)^{12}\longrightarrow(J^3/J^4)^{23}
\]

has rank at least \(597348\). This inference only uses a filtration preserved by the map. Therefore

\[
\dim\ker d_2\le8386587=8386416+171.
\tag{13}
\]

The projection of an actual \(C\)-cycle in \((J^2)^{12}\) to \((J^2/J^3)^{12}\) lies in \(\ker d_2\). The kernel of this projection on actual cycles is the actual kernel inside \((J^3)^{12}\). Intersect with the previously proved generic open where that kernel has dimension \(34\). Then

\[
\dim\ker(C|_{(J^2)^{12}})
\le8386587+34=8386621=8386416+205,
\]

which proves (1).

The tuple map \((E^8)^4\to J^{11}\) is surjective. All these actual rank conditions depend only on its image \(C\), so the conclusion defines a nonempty open of \(J^{11}\).

## Remaining mechanism

On the free quotient of (5), the leading second differential is

\[
\Lambda^2\mathbb C^4\otimes D^6
\longrightarrow
\Lambda^3\mathbb C^4\otimes D^{14},
\qquad
d=\sum_i t_i\overline b_i.
\tag{14}
\]

There is a sharper reduction than the numerical bound (1). Let \(A=\operatorname{Ann}(J)\), so that \(\dim(A\cap J^2)^{12}=205\). On the proved coefficient open, projection to the free associated quotient induces an injection

\[
\frac{\ker(C|_{(J^2)^{12}})}{(A\cap J^2)^{12}}
\lhook\joinrel\longrightarrow
\ker(d|_{\Lambda^2\mathbb C^4\otimes D^6}).
\tag{14a}
\]

Indeed, suppose an actual cycle has zero free projection. Its leading class lies in \(F^1\). Injectivity of the one-cohomology differential forces that class into \(F^2\). Every \(F^2\) source class lifts to an actual common annihilator: it is represented by two cubic factors and degree-three representatives in the other two local \(K_i\). Subtract such a lift. The resulting actual cycle lies in \(J^3\), where the existing third-layer theorem places it in \(A\). This proves (14a).

Thus injection of (14) would prove that the actual second layer has exactly its fixed \(205\)-dimensional kernel. This remains a statement about \(J^2\), not the complete wall source \(E^{12}\).

A sufficient condition for injection in (14) is injection of

\[
(D^6)^4\longrightarrow D^{14},
\qquad
(\beta_i)\longmapsto\sum_i\overline b_i\beta_i.
\tag{15}
\]

Its dimensions are \(5590944\to33228794\). There is no source in the preceding Koszul position at this total degree, since its coefficient degree would be \(-2\). Thus no incoming Koszul boundary forces a kernel here.

Neither (14) nor (15) has been proved injective. The [local quadratic obstruction](coupled-cubic-local-quadratic-obstruction.md) shows that (15) always fails if every \(b_i\) is a quartic in one fixed quadratic per block. That obstruction concerns a quotient complex; it does not, by itself, produce actual kernel vectors. The free quotient is now the remaining unresolved part of this graded approach.

The [quadratic Jordan calculation](coupled-quadratic-jordan.md) nevertheless proves that (14) has kernel dimension at most \(576184\) on a nonempty open. Combining this with (14a) gives the improved actual-layer bound \(576184+205=576389\) in (1a). Nonempty opens are intersected in the joint local-cubic and actual-multiplier space, as explained in the linked transfer argument; no claim is made that the recorded quartic tuple itself satisfies all the torsion conditions.
