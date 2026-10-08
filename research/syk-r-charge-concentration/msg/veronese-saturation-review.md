# Saturation addendum independent review

Date: 2026-10-06.

Reviewed source: [work/veronese-saturation.md](../work/veronese-saturation.md), SHA-256 **09ac6735487290e3df06a3e5949d953a73fe4a0be1b52c63d1d782b23f1ea8b5**.

Verdict: **passes in full, with no mathematical correction required**. The strict incidence estimate proves codimension at least two for the incoming rank-drop locus. The maximal-minor argument then proves saturation of the whole incoming image, and the stated torsion-free, stable-width, and finite-degree conclusions follow. This is a reduction and structural result; it proves no new RC parameter pair.

The full unit entry, input guide, and fixed conjecture were read during the preceding bridge review. This review read the entire addendum and the complete cited [uniform proof through \(3q\)](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-concentration-through-3q.tex), using its accepted product-density estimate and checking the strengthening of its incidence argument. The previously [reviewed bridge](veronese-review.md) is used without replay. A separate independent subaudit checked the saturation and finite-degree arguments assuming the incidence bound, and reached the same conclusion. No author consultation or source edit was used.

## Parameter range

The assumptions are precisely

\[
p=q+t,\qquad 0\le t<q,\qquad N>q+2p=3q+2t.
\]

Since all parameters are integers, \(N\ge3q+2t+1\). This implies \(p<(N-q)/2<N/2\), so \(p\) is strictly below the closed GCW window. It also implies the weaker condition needed for incoming injection, \(N\ge q+2t+1\).

Set \(u=N-t-q\), \(b=\binom Nt\), and \(a=\binom Nq\). Both \(q\) and \(u\) lie in \([t+1,N-t-1]\). Binomial unimodality therefore gives the displayed estimate

\[
\theta=b\left(\binom Nu^{-1}+\binom Nq^{-1}\right)
\le\frac{2(t+1)}{N-t}<1.
\]

The last inequality is strict because \(N-t\ge3q+t+1>2t+2\). This includes \(t=0\), where the exact parameter is \(2/a\). There is no endpoint equality hidden in the parameter conversion.

## Incidence bound

For \(0\ne\alpha\in E_t\), multiplication \(E_q\to E_{q+t}\) has positive rank \(\rho\). Choosing a nonzero monomial coefficient of \(\alpha\) and a disjoint \(q\)-subset proves this: the resulting union coefficient cannot cancel with a different support of \(\alpha\).

Top pairing turns the same multiplication tensor into

\[
M_\alpha:E_u\longrightarrow E_q^*,\qquad
M_\alpha(x)(y)=[\alpha\wedge x\wedge y]_{\mathrm{top}},
\]

up to a harmless sign. It has the same rank \(\rho\). Its two kernels \(K_u\) and \(K_q\) each have codimension \(\rho\) in their respective domains.

At a rank-\(\rho\) point, the differentials of the \((\rho+1)\)-minors force the kernel-to-cokernel block of a matrix variation to vanish. Restricting these equations to variations induced by \(\eta\in E_t\) gives

\[
T_\alpha Z_{\le\rho}\subseteq
\{\eta:[\eta\wedge K_u\wedge K_q]_{\mathrm{top}}=0\}.
\]

This inclusion holds for the reduced determinantal locus as used in the accepted proof; independent matrix entries or smoothness of the restricted locus are unnecessary. Since \(u+q=N-t\), perfect top pairing and product density give

\[
\dim_\alpha Z_{\le\rho}
\le b-\dim(K_u\wedge K_q)
\le \theta\rho.
\]

The exact-rank locus is locally open in this locus and is invariant under nonzero scalar multiplication. Its projectivization consequently has dimension at most \(\lfloor\theta\rho\rfloor-1\). Positivity of the integer \(\rho\) and strictness \(\theta<1\) imply

\[
\lfloor\theta\rho\rfloor-1\le\rho-2.
\]

This is the specific improvement beyond generic injectivity. An empty rank stratum creates no issue.

Over a projective exact-rank stratum, the condition \(C\wedge\alpha=0\) imposes exactly \(\rho\) independent linear conditions on the coefficient vector \(C\in E_q\). The fibers have dimension \(a-\rho\), so each incidence stratum has dimension at most \(a-2\). There are finitely many ranks. Projection cannot increase dimension, and the full incidence projects to a closed set because its first factor is projective. Thus

\[
\operatorname{codim}_{E_q}\mathcal B_t\ge2
\]

is proved, rather than merely properness of the bad-injection locus.

## Saturation

Properness of \(\mathcal B_t\) gives full column rank \(b\) over the fraction field \(F\). Hence the universal incoming map \(J:S^b\to S^B\), where \(B=\binom Np\), is injective over the domain \(S\).

The maximal minors define its rank-drop locus. If an irreducible polynomial divided all nonzero maximal minors, its hypersurface would be contained in \(\mathcal B_t\), contradicting codimension at least two. Thus the maximal minors have no common irreducible divisor.

Given \(Jz=v\) with \(z\in F^b\) and \(v\in S^B\), fix any irreducible \(\pi\in S\). Some maximal minor is a unit in the height-one local ring \(S_{(\pi)}\). Solving its selected rows gives \(z\in S_{(\pi)}^b\). Since this holds for every \(\pi\),

\[
z\in\bigcap_{\pi\ {\rm irreducible}}S_{(\pi)}^b=S^b.
\]

The final equality is coordinatewise unique factorization: a reduced nonunit denominator has an irreducible factor and fails membership at that factor's localization. This proves

\[
(F\,\operatorname{im}J)\cap S^B=\operatorname{im}J,
\]

and therefore torsion-freeness of \(S^B/\operatorname{im}J\).

There is no reflexivity gap: the intersection is taken in the free source for the uniquely determined rational preimage \(z\). No assertion that the cokernel is reflexive is needed. The source's formulation starting with \(fv=Jw\) produces exactly this rational preimage.

Because \(q\) is odd, the incoming image lies in the outgoing kernel. Therefore \(\mathcal H_p\) is a submodule of the torsion-free cokernel. Localization computes generic cohomology, and a torsion-free module of rank zero over a domain is zero. Equation (2) follows.

The distinction between universal homology and homology after coefficient specialization is preserved correctly. Saturation and universal vanishing do not imply vanishing for every specialized form.

## Width and physical scope

The accepted bridge identifies each \(\mathcal H_{d,p}\), after duality and determinant twist, with the retained stable Schur summands of width at most \(N\). Since a retained Schur functor is nonzero on \(\mathbb C^N\), termwise vanishing is equivalent to the multiplicity exclusions in equation (7). The addendum retains the necessary order: stable homology first, width restriction and transposition before physical evaluation.

For \(p<q\), there is no incoming image, and universal cohomology is already torsion-free. Combining that fact with the new theorem validates equation (7) for every strict lower physical degree \(p<2q\).

If \(q\le N\le5q\), then

\[
p<(N-q)/2\quad\Longrightarrow\quad p<2q.
\]

Thus all strictly lower GCW degrees are included, also at \(N=5q\). Exterior duality handles the upper degrees. At each fixed \((N,q)\), the finitely many generic rank conditions have a common nonempty open set, so the collection is equivalent to GCW. The addendum correctly avoids replacing GCW with fixed-parameter RC at odd \(N\), where the frozen RC statement can omit a zero-index residue.

This equivalence is not a claim that the width exclusions have been proved.

## Finite degree

The bound

\[
D=B-b-1,\qquad B=\binom Np,\qquad b=\binom Nt
\]

is nonnegative. Indeed \(t<p<N/2\), and the binomial coefficients strictly increase along this range, giving \(B>b\).

If generic cohomology is nonzero, the rational outgoing kernel has dimension at least \(b+1\), because the rational incoming image has dimension exactly \(b\). The outgoing matrix rank \(r\) therefore satisfies \(r\le D\).

A nonzero \(r\times r\) pivot minor and Cramer's rule produce polynomial kernel vectors homogeneous of coefficient degree \(r\), spanning the whole rational kernel. Independent pivot rows span the full rational row space, so these are solutions of every row. At least one lies outside the rational incoming image and hence represents a nonzero class in \(\mathcal H_{r,p}\). Torsion-freeness preserves this class after multiplication by any nonzero homogeneous polynomial of degree \(D-r\). This proves \(\mathcal H_{D,p}\ne0\).

The case \(r=0\) uses the empty determinant \(1\) and constant kernel vectors. Conversely, generic vanishing implies the entire module is zero by equation (2). This verifies both implications of equation (8). For \(t=0\), the bound specializes to the accepted bridge's \(\binom Nq-2\).

## Polynomial corollary and acceptance boundary

Equation (9), with nonnegative coefficient degree understood, is the already reviewed consequence of matching-complex vanishing:

\[
\mathcal H_{d,p}=0\quad\text{if}\quad N\ge p+q+d.
\]

It does not require saturation and does not supply vanishing at every coefficient degree. The addendum's comparisons with separate elementary linear and quadratic arguments are not dependencies of its proof and were not replayed.

The accepted additions are saturation and torsion-freeness throughout the strict lower first incoming layer, their exact stable-width criterion, and the finite coefficient-degree reduction. No width vanishing at the finite target degree is established, no new concentration range follows, and the full fixed RC conjecture remains unresolved.
