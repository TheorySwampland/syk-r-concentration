# Two-variable incidence and the uniform bootstrap gap

Date: 2026-10-20. Author: Lacia research team.

Status: new exploratory deduction, not independently reviewed. This note uses the accepted [two-variable correction](induction-route.md) and [coefficient-action theorem](unified-correction-route.md); it does not recheck their proofs. The new result combines their primary and secondary conditions by projective incidence, retaining the dependence on the same actual coefficients. It gives a sufficient raw wall-kernel target of **1835** on 35 variables for undecic RC at **37** variables. No coefficient attaining this full-wall target is supplied here, and no new RC parameter is claimed.

The unit [entry](../ENTRY.md) was read in full. No exterior multiplication matrix was allocated. The numerical values below use only integer binomial coefficients.

## Quantitative transfer

Let \(q\ge3\) be odd, let \(V\) have dimension \(n\), and fix an actual coefficient \(\beta\in\Lambda^qV\). Suppose

\[
H_\beta^j=0\qquad(j<p).
\tag{1}
\]

Put \(H=H_\beta^p\) and \(h=\dim H\). For a nonzero class \(a\in H\), define the actual coefficient-action ranks

\[
\begin{aligned}
\sigma_1(a)
&=\operatorname{rank}\left(
\Lambda^{q-1}V\longrightarrow H_\beta^{p+q-1},
\quad A\longmapsto[Aa]\right),\\
\sigma_2(a)
&=\operatorname{rank}\left(
\Lambda^{q-2}V\longrightarrow H_\beta^{p+q-2},
\quad D\longmapsto[Da]\right).
\end{aligned}
\tag{2}
\]

Representatives of \(a\) may be used in these formulas: changing a representative by a \(\beta\)-boundary changes either product by a \(\beta\)-boundary. Suppose that, simultaneously for every nonzero \(a\),

\[
\sigma_1(a)\ge R_1,\qquad \sigma_2(a)\ge R_2.
\tag{3}
\]

On \(V\oplus\langle x,y\rangle\), use the full extension

\[
F=\beta+xA+yB+xyD,
\qquad
A,B\in\Lambda^{q-1}V,\quad D\in\Lambda^{q-2}V.
\tag{4}
\]

Then, for a nonempty Zariski-open set of the actual triples \((A,B,D)\),

\[
\boxed{\quad
h_F^p\le\max\{0,h-2R_1-R_2\}.
\quad}
\tag{5}
\]

In particular, \(h\le2R_1+R_2\) suffices for \(H_F^p=0\). The conclusion uses one common coefficient choice. The three terms in the bound are not assumed to be ranks of independent matrix blocks.

### Primary incidence

Put

\[
\mathcal A=\Lambda^{q-1}V,\qquad
K(A,B)=\ker(A:H\to H_\beta^{p+q-1})
\cap\ker(B:H\to H_\beta^{p+q-1}).
\]

For fixed \([a]\in\mathbb P(H)\), the condition \(a\in K(A,B)\) has codimension \(2\sigma_1(a)\) in \(\mathcal A^2\), since \(A\) and \(B\) are separate coefficient variables. Thus the closed projective incidence

\[
\mathcal I_1
=\{(A,B,[a]):Aa=Ba=0\text{ in cohomology}\}
\subset\mathcal A^2\times\mathbb P(H)
\]

has dimension at most

\[
2\dim\mathcal A+h-1-2R_1.
\]

The fiber over \((A,B)\) is exactly \(\mathbb P(K(A,B))\). The generic fiber-dimension theorem, discarding components not dominating \(\mathcal A^2\), gives

\[
\dim K(A,B)\le\max\{0,h-2R_1\}
\tag{6}
\]

on a nonempty open. If the incidence has no dominating component, the generic kernel is zero. This explains the endpoint case \(h=2R_1\) as well.

### Secondary incidence

Fix \(A,B\) satisfying (6). For \(a\in K(A,B)\), choose a cycle representative and actual primitives

\[
\beta b=Aa,\qquad \beta c=Ba,
\qquad b,c\in\Lambda^{p-1}V.
\]

The exact extension formula gives the linear secondary map

\[
\kappa_D:K(A,B)\longrightarrow H_\beta^{p+q-2},
\qquad
\kappa_D(a)=[Da+Ac-Bb],
\tag{7}
\]

and identifies

\[
H_F^p\cong\ker\kappa_D.
\tag{8}
\]

Only (1) is needed for this identification; the ambient dimension need not be even. Primitive changes are boundaries because \(H_\beta^{p-1}=0\), and the same lower gap removes cycles with zero leading class. These are exactly the lifting conditions in the [accepted correction formula](induction-route.md#exact-transfer).

For fixed \(A,B\), all their dependence is now retained in one fixed linear map

\[
\kappa_0(a)=[Ac-Bb].
\]

Thus \(\kappa_D=\kappa_0+m_D\), where \(m_D(a)=[Da]\). For fixed nonzero \(a\in K(A,B)\), the equation \(\kappa_D(a)=0\) either has no solution or is an affine subspace of the actual \(D\)-coefficient space of codimension exactly \(\sigma_2(a)\). In particular its codimension is at least \(R_2\). Projective incidence over \(\mathbb P(K(A,B))\) therefore gives

\[
\dim\ker\kappa_D
\le\max\{0,\dim K(A,B)-R_2\}
\]

for generic \(D\), proving (5).

The incidence is algebraic, not merely a pointwise set count. Choose once a linear section from \(H\) to \(\ker\beta\), a linear right inverse of \(\beta\) on its image, and representatives for the target cohomology quotients. On the closed locus \(Aa=Ba=0\), these choices make \(b,c\) linear in \(a\) and in the appropriate coefficient; (7) is polynomial in \(A,B,D\) and homogeneous linear in \(a\). The equation defining its zero set is consequently closed in the product with \(\mathbb P(H)\). The choice of sections does not change the resulting cohomology class. Upper semicontinuity of \(h_F^p\) then turns the existence established above into a nonempty open in the whole triple space.

This proof also permits different uniform primary bounds \(R_A,R_B\): its conclusion becomes \(h_F^p\le\max\{0,h-R_A-R_B-R_2\}\).

## Actual wall target

Let \(p=q+t\), \(n=2p+q=3q+2t\), and suppose the hypotheses of the [unified correction theorem](unified-correction-route.md) hold:

\[
r\ge2,\qquad q\ge3r,\qquad 2r+t\le q-1,
\]

and generic \(q\)-forms on \(n-1\) variables have \(H^j=0\) for all \(j<p\). The theorem gives one nonempty full-coefficient open, chosen before every class \(a\), on which

\[
R_1=\binom{q+t+r+1}{r},\qquad
R_2=\binom{q+t+r+2}{r}.
\tag{9}
\]

Both bounds belong to that same open: they use the coefficient degrees \(q-1\) and \(q-2\), respectively. Write

\[
B_{q,t,r}
=2\binom{q+t+r+1}{r}
+\binom{q+t+r+2}{r}.
\tag{10}
\]

One actual coefficient on \(n\) variables with

\[
\dim\ker\!\left(
\beta:\Lambda^pV\to\Lambda^{p+q}V
\right)
\le \binom nt+B_{q,t,r}
\tag{11}
\]

would imply generic full RC at \(n+2\).

Here is the order of the open-set choices. The witness in (11) defines a nonempty outgoing-rank open in the full irreducible space \(\Lambda^qV\). The accepted lower-gap theorem on \(n-1\), followed by spectators, defines a nonempty lower-gap open on \(n\). Since \(t<q\) and \(t<p\), this lower gap makes the incoming map \(\beta:\Lambda^tV\to\Lambda^pV\) injective, of rank \(\binom nt\). Intersect these opens with the common action open from (9), and then fix \(\beta\) in their intersection. Its actual cohomology dimension satisfies \(h_\beta^p\le B_{q,t,r}\), so (5) supplies \(A,B,D\) with \(H_F^p=0\).

The auxiliary-variable filtration preserves vanishing below \(p\). Therefore \(H_F^j=0\) for \(j\le p\); top-wedge duality gives

\[
\operatorname{supp}H_F\subseteq[p+1,p+q+1].
\]

As \(n+2=2p+q+2\), this is exactly the closed RC window. The actual witness gives the required full-coefficient nonempty open in dimension \(n+2\). Euler indices supply all specified nonzero-index multiplicities.

| \(q\) | \(t\) | \(r\) | Wall dimension \(n\) | \(R_1\) | \(R_2\) | Cohomology allowance \(B_{q,t,r}\) | Sufficient raw kernel | Resulting dimension |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 9 | 2 | 3 | 31 | 455 | 560 | 1470 | 1935 | 33 |
| 11 | 1 | 3 | 35 | 560 | 680 | 1800 | 1835 | 37 |
| 13 | 1 | 4 | 41 | 3876 | 4845 | 12597 | 12638 | 43 |
| 15 | 1 | 5 | 47 | 26334 | 33649 | 86317 | 86364 | 49 |

The \(q=9,N=33\) conclusion is already inherited. The \(q=11,N=37\) target is separate from the sufficient raw kernel \(595\) for \(N=36\): reaching \(1835\) alone proves the odd-dimensional target, without asserting the missing even-dimensional parameter. The other displayed odd targets are likewise conditional. No full-wall certificate is supplied by the present note.

For every odd \(q\ge7\), the case \(t=1\) has its lower-gap premise from the accepted theorem through \(3q+2\). Thus (10) supplies a uniform, explicit relaxed target at the first odd dimension beyond that theorem, namely \(3q+4\). It still requires a uniform physical corank estimate.

## Rank-locus version

The uniform minima in (3) discard information about how rare the classes of small coefficient-action rank may be. For fixed \(\beta\), define the determinantal projective locus

\[
\Sigma_{u,v}
=\{[a]\in\mathbb P(H):
\sigma_1(a)\le u,\ \sigma_2(a)\le v\}.
\tag{12}
\]

The same incidence argument proves the stronger sufficient condition

\[
\boxed{\qquad
\dim\Sigma_{u,v}<2u+v
\quad\text{for every nonempty }\Sigma_{u,v}
\quad\Longrightarrow\quad
H_F^p=0\text{ for generic }(A,B,D).
\qquad}
\tag{13}
\]

To see this directly, stratify \(\mathbb P(H)\) by the exact pair \((\sigma_1,\sigma_2)=(u,v)\). Over each class in that stratum, the two primary equations have codimension \(2u\). On their solution space, the secondary equation either is inconsistent or contributes the additional affine codimension \(v\). The shared primary coefficients remain inside the fixed secondary translation in (7). Thus the total bad incidence over this stratum has dimension at most

\[
\dim(\mathcal A^2\times\Lambda^{q-2}V)
+\dim\Sigma_{u,v}-2u-v.
\]

There are finitely many possible ranks. Under (13), their incidence images have nondense closures. Equivalently, the closed total bad incidence has a proper image, giving one common open of triples with no nonzero kernel class.

**Continuation, 2026-10-20.** The [rank-locus continuation](uniform-wall-rank-locus.md#exact-obstruction-at-the-second-step) proves that this unrestricted condition cannot hold uniformly: it necessarily fails already at the seed \(n=3q+3\). Its [independent-primary-plane refinement, equation (16)](uniform-wall-rank-locus.md#independent-primary-plane), removes the forced exceptional coefficient component and tests only the smaller rank loci. Neither refinement establishes the missing first-step rank bounds. The quantitative transfer and raw-kernel targets above remain unchanged.

The following implication is therefore only conditional, with an all-step hypothesis now known to be unattainable for the unrestricted criterion. Start with the accepted even-dimensional coefficient space at \(n=3q+1\), and write \(n=2p+q-1\). If a coefficient \(\beta\) in its RC open satisfies (13), the same proof and duality give full RC at \(n+2\). If this rank-locus inequality could be established at every subsequent even step, induction would prove all larger even dimensions; one spectator would then supply every intervening odd dimension.

The missing assertion is therefore an upper bound for the dimensions of the low-action-rank loci in the actual cohomology quotient, not merely the existing pointwise lower bounds for \(\sigma_1,\sigma_2\). This version could apply even when \(h\) is much larger than \(2R_1+R_2\). No bound satisfying (13) at the general even step is proved here.

## Why the inherited seed bound does not close the gap

There are two distinct limitations, both quantitative.

First, take \(t=1\) and \(p=q+1\). The accepted RC coefficient \(\alpha\) on \(3q+1\) variables has bottom multiplicity

\[
J_q
=h_\alpha^{q+1}
=\binom{3q+1}{q+1}
-\binom{3q+1}{q}-3q.
\tag{14}
\]

This is its residue Euler index: the four degrees are \(1,q+1,2q+1,3q+1\). Extending \(\alpha\) by one spectator gives an actual coefficient \(\beta\) on \(3q+2\) variables with \(h_\beta^{q+1}=J_q\). Consequently the inherited seed supplies the generic upper bound \(J_q\), but no smaller bound by that argument alone.

At \(q=11\),

\[
J_{11}=262256247,\qquad B_{11,1,3}=1800.
\]

The separation grows exponentially with \(q\). With \(r=\lfloor q/3\rfloor\), Stirling's formula gives

\[
J_q=\Theta\!\left(q^{-1/2}(27/4)^q\right),\qquad
B_{q,1,r}
=\Theta\!\left(q^{-1/2}(4^{4/3}/3)^q\right).
\tag{15}
\]

For the second estimate, bounded changes caused by \(q\bmod3\) only alter the multiplicative constants. Their ratio has exponential base

\[
\frac{27/4}{4^{4/3}/3}
=\frac{81}{4^{7/3}}>1.
\]

Thus including both primary actions and the genuine secondary action does not make the spectator bound sufficient uniformly. This does not give a lower bound on the generic wall cohomology: generic perturbation may lower \(J_q\) dramatically. That reduction is exactly the missing physical estimate.

Second, the current reconstruction theorem itself requires \(t\le q-5\). At fixed \(q\), its literal correction range is finite. The two-variable incidence lemma remains valid outside that range, but the quoted binomial action estimates do not. A finite list of wall computations within the present range therefore cannot, by repeated use of that theorem alone, establish all \(N\).

## Exact limit of disjoint seed transfer

A separate elementary invariant identifies the precise failure of transfers using only spectators and disjoint sums. For a nonzero cohomology complex on \(n\) variables, write

\[
\mu(C)=\min\{j:H_C^j\ne0\},\qquad
\delta(C)=n-2\mu(C).
\]

Top-wedge duality makes \(\delta(C)\) the width between the lowest and highest nonzero cohomology degrees. For disjoint variable sets, Künneth gives

\[
\delta(C_1+C_2)=\delta(C_1)+\delta(C_2).
\tag{16}
\]

One spectator contributes \(1\). A nonzero \(q\)-variable volume has cohomology in degrees \(1,\ldots,q-1\), so it contributes \(q-2\).

Starting with one fixed seed on \(n_0\) variables of width \(\delta_0\), after adding \(a\) disjoint \(q\)-volumes and \(b\) spectators, one has exactly

\[
n=n_0+aq+b,\qquad
\delta=\delta_0+a(q-2)+b.
\tag{17}
\]

The closed RC window requires \(\delta\le q\). Hence this construction is restricted to

\[
n\le n_0+(q-\delta_0)
+2\left\lfloor\frac{q-\delta_0}{q-2}\right\rfloor
\tag{18}
\]

when \(\delta_0\le q\); if \(\delta_0>q\), no such transfer repairs it. This bound is attained within the stated construction by taking as many volume blocks as the width budget permits and using spectators for the remainder.

More generally, a finite stock of disjoint \(q\)-form seeds cannot give closed-window witnesses in arbitrarily large dimension. Every nonempty seed has nonzero cohomology: otherwise every residue index would vanish, which would make \(1+t^q\) divide \((1+t)^n\), impossible for \(q\ge3\). Also its cohomology cannot occupy only one degree, since the ordinary super Euler characteristic is \((1-1)^n=0\). Thus every seed has \(\delta\ge1\). Additivity in (16) bounds the number of seed blocks by \(q\), and the finite stock then bounds the total dimension.

This is a theorem about disjoint sums and spectators. Coupled port transfers, such as the [quintic fifteen-variable transfer](quintic-recurrence-route.md#genuine-quintic-target), contain additional coefficients and are outside its hypotheses. Their strong-seed and cohomological injection requirements remain separate inputs; the present argument does not rule out a uniform coupled transfer.

## Continuation

The immediate new usable consequence is the undecic raw target \(1835\) for \(N=37\). A bounded complete wall estimate meeting that threshold would yield a new odd-dimensional parameter even if it did not reach the raw target \(595\) for \(N=36\).

For universal RC, the viable new formulation is (13) on the even-dimensional induction chain. It asks for geometric control of actual low-action-rank class loci and retains the secondary term automatically. The existing uniform action ranks, the inherited spectator bound, and finite disjoint-seed transfers do not establish that inequality.
