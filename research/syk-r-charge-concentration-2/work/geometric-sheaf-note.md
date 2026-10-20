# Universal coefficient sheaf and acyclicity barrier

Date: 2026-10-20. Status: route comparison and precise reformulation, not a new RC theorem. The unit entry and specified proposition were read in full. This note records why standard coefficient-space sheaf exactness does not presently bypass the missing rank witness.

## First missing complex

Let \(q\ge3\) be odd, \(N=3q+3\), \(V=\mathbb C^N\), and
\[
S=\operatorname{Sym}((\Lambda^qV)^*),\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I.
\]
The relevant initial part of the universal residue-one complex, with its coefficient grading, is
\[
0\longrightarrow S(-2)\otimes V
\xrightarrow{J}S(-1)\otimes\Lambda^{q+1}V
\xrightarrow{D}S\otimes\Lambda^{2q+1}V,
\qquad
J(v)=\mathcal C\wedge v,\quad D(\alpha)=\mathcal C\wedge\alpha.
\tag{1}
\]
Write \(b=\binom N{q+1}\). The desired generic vanishing is exactly
\[
\operatorname{rank}_{\operatorname{Frac}S}D=b-N.
\tag{2}
\]
Indeed \(DJ=0\), and \(J\) has generic rank \(N\).

## The incoming quotient is already torsion-free

The rank-drop locus of \(J\) consists precisely of forms with a linear factor. Its incidence over \(\mathbb P(V)\) has dimension at most
\[
(N-1)+\binom{N-1}{q-1},
\]
so its codimension in \(\Lambda^qV\) is at least
\[
\binom{N-1}{q}-N+1>2.
\tag{3}
\]
Consequently \(J\) is injective over \(S\), and \(Q_{\mathrm{in}}=\operatorname{coker}J\) is torsion-free. For completeness, at height-one primes \(J\) splits; at a prime of height at least two, its length-one free resolution gives \(\operatorname{depth}(Q_{\mathrm{in}})\ge1\). Thus \(Q_{\mathrm{in}}\) has no associated prime of positive height.

The universal homology \(\mathcal H=\ker D/\operatorname{im}J\) is a submodule of \(Q_{\mathrm{in}}\), hence is torsion-free. Therefore
\[
\mathcal H\otimes_S\operatorname{Frac}S=0
\quad\Longleftrightarrow\quad
\mathcal H=0.
\tag{4}
\]
In this particular position, a nonboundary polynomial cycle cannot be dismissed as coefficient torsion. Conversely, specialization of an exact polynomial complex need not preserve exactness, so special coefficients with extra fiber cohomology do not contradict (4).

This is a weaker instance of the existing [upstream first-incoming reflexivity result](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/counterexample-geometry/first-incoming-reflexivity-and-covariant-lift.md). Its broader incoming-depth continuation is recorded in [upstream result 65](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/output/RESULT.md). The present calculation is not counted as new progress on those statements.

## What the acyclicity criterion still requires

For the length-two free complex (1), the Buchsbaum–Eisenbud criterion requires the rank equality \(\operatorname{rank}D+\operatorname{rank}J=b\), grade at least two for the maximal-rank minors of \(J\), and grade at least one for those of \(D\). See the original [Buchsbaum–Eisenbud theorem, Section 1](https://people.math.sc.edu/kustin/teaching/746/Buchsbaum-Eisenbud-What-makes-a-complex-exact.pdf).

Equation (3) supplies the condition on \(J\). Since \(S\) is a domain, once (2) holds, the required grade-one condition on \(D\) is automatic. Equivalently, the entire remaining criterion is
\[
I_{b-N}(D)\ne0.
\tag{5}
\]
Thus standard acyclicity has isolated precisely the original missing minor. Treating the coefficient entries as independent generic matrix entries would change \(D\): its entries repeat the same \(c_I\) with exterior signs, and the identity \(DJ=0\) is essential.

Passing to the sheaf complex on \(\mathbb P(\Lambda^qV)\) does not remove (5). A hypothetical generic homology sheaf has positive rank; high codimension of the incoming rank-drop locus supplies no reason for that rank to vanish.

## Existing stronger obstruction and next use

The source already treats the potentially stronger depth approach. Its [outgoing-cokernel syzygy criterion](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/outgoing-cokernel-syzygy-criterion.md) requires additional local depth of the actual outgoing cokernel. The [derived-dual calculation](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/outgoing-deficiency-derived-dual.md) shows that exterior duality can cancel unknown Ext groups through a transgression rather than force them individually to vanish.

Accordingly, this route becomes substantive only after an actual outgoing-minor construction, a new outgoing-depth estimate, or a nonboundary universal polynomial cycle is obtained. Reproving incoming saturation, invoking the sheaf complex alone, or checking only low coefficient degrees already covered by the inherited universal-cycle cutoff does not meet that requirement.
