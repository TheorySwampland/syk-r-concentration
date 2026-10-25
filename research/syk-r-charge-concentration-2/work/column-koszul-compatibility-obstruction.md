# Column Koszul compatibility obstruction

Date: 2026-10-25. Author: Lacia research team.

Status: two uniform dimension obstructions and an actual obstruction ladder are proved, awaiting independent review. They explain why ordinary Koszul compatibility and the small two-quadric chain defect do not by themselves align the principal column primitives. The requested joint principal injection remains open. The [unit entry](../ENTRY.md) was read in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

## Actual column equation

Let \(q=2s+3\ge5\), let \(\dim R=n=3q-2\), and put \(E=\Lambda R\). Fix actual even multipliers

\[
F_i=\Omega_i^s\in E^{q-3},\qquad 1\le i\le m,
\]

where at least \(\Omega_1\) has maximal rank. Let \(V=\mathbb C^m\), with basis \(e_i\), and define the actual Koszul cochain differential

\[
\delta(u\otimes\omega)=\sum_iF_i u\otimes(e_i\wedge\omega).
\tag{1}
\]

The even multipliers commute, so \(\delta^2=0\). Componentwise multiplication by the odd coefficient \(\gamma\in E^q\) commutes with \(\delta\) and squares to zero.

A representative of the requested common principal kernel satisfies

\[
\gamma a=0,\qquad \delta a=\gamma b,
\qquad a\in E^{q+1},\quad b\in E^{q-2}\otimes V.
\tag{2}
\]

On the balanced coefficient open, every component of \(b\) is unique. Applying \(\delta\) gives the necessary compatibility

\[
\gamma\delta b=0,
\qquad
\delta b\in E^{2q-5}\otimes\Lambda^2V.
\tag{3}
\]

Equation (3) is not the assertion \(\delta b=0\). Nor does it assert that \(\delta b\) is a \(\gamma\)-boundary. Both distinctions are substantial in the actual exterior algebra.

## Exponentially many nonboundary compatibility classes

Set

\[
B_q=\binom n{q-2},\qquad M=\binom m2.
\]

Consider all primitive tuples satisfying only the necessary condition (3), and their actual cohomological compatibility image

\[
\mathcal O_\gamma
=\left\{[\delta b]:\gamma\delta b=0\right\}
\subseteq\bigl(H_\gamma^{2q-5}\bigr)^M.
\tag{4}
\]

**Theorem.** For every actual coefficient \(\gamma\),

\[
\boxed{
\dim\mathcal O_\gamma
\ge(m-1)B_q
-M\left[\binom n3+\binom n{q-5}\right].
}
\tag{5}
\]

In particular, for ten multipliers and every odd \(q\ge9\),

\[
\boxed{\dim\mathcal O_\gamma\ge3\binom{3q-2}{q-2}.}
\tag{6}
\]

No genericity or lower-gap hypothesis on \(\gamma\) is needed. The claim concerns all compatible primitive candidates, not just those that admit an \(a\) in (2).

To prove (5), first note that \(F_1:E^{q-2}\to E^{2q-5}\) is injective. Write \(R=W\oplus\mathbb Cz\), with \(\Omega_1\) symplectic on \(W\) of half-dimension \(3s+3\). On the component without \(z\), the Lefschetz inequality is

\[
(q-2)+s=3s+1\le3s+3;
\]

the component with \(z\) is one degree lower and is also injective.

Restrict \(b\) to the subspace \(b_1=0\). The \((1,j)\)-component of \(\delta b\), for \(j>1\), is \(F_1b_j\), so \(\delta\) is injective on this \((m-1)B_q\)-dimensional subspace. Thus

\[
\operatorname{rank}\left[
\delta:E^{q-2}\otimes V\to E^{2q-5}\otimes\Lambda^2V
\right]\ge(m-1)B_q.
\]

Multiplication by \(\gamma\) from its image has target

\[
E^{3q-5}\otimes\Lambda^2V,
\qquad \dim E^{3q-5}=\binom n3.
\]

Its cycle kernel therefore has dimension at least \((m-1)B_q-M\binom n3\). The entire possible boundary space in this target degree is

\[
\gamma(E^{q-5}\otimes\Lambda^2V),
\]

of dimension at most \(M\binom n{q-5}\). Subtracting this full allowance proves (5).

For (6), the exact ratio satisfies

\[
\frac{\binom n{q-5}}{B_q}
=\frac{(q-2)(q-3)(q-4)}{(2q+1)(2q+2)(2q+3)}
<\frac18.
\tag{7}
\]

When \(q\ge9\), binomial unimodality gives

\[
\frac{B_q}{\binom n3}
\ge\frac{\binom n7}{\binom n3}
=\frac{(n-3)(n-4)(n-5)(n-6)}{840}
\ge209>120.
\tag{8}
\]

With \(m=10\), equations (5), (7), and (8) imply

\[
\dim\mathcal O_\gamma
>\left(9-\frac{45}{8}-\frac{45}{120}\right)B_q
=3B_q,
\]

which gives the stated weaker integral bound (6).

More generally, for each fixed \(2\le m\le15\), the lower bound in (5), divided by \(B_q\), tends to

\[
(m-1)\left(1-\frac m{16}\right)>0.
\tag{9}
\]

Thus the failure to eliminate these compatibility classes is exponential in the exterior dimension. It cannot be replaced by a polynomial-dimensional defect merely from balancedness or maximal rank of the powers.

## Exponentially large integrability defect

There is an independent distinction on the upper Koszul strand. Write

\[
\mathcal T_F
=\frac{\ker\left[
\delta:E^{2q-2}\otimes V\to E^{3q-5}\otimes\Lambda^2V
\right]}{\delta(E^{q+1})}.
\tag{10}
\]

This is the actual first Koszul cohomology in the strand beginning at exterior degree \(q+1\). For arbitrary actual even multipliers of degree \(q-3\), elementary rank bounds give

\[
\boxed{
\dim\mathcal T_F
\ge m\binom nq-\binom n{q+1}-\binom m2\binom n3.
}
\tag{11}
\]

For ten columns, the right side is asymptotic to \(8\binom nq\). More explicitly, for every odd \(q\ge7\),

\[
\boxed{\dim\mathcal T_F\ge4\binom{3q-2}q.}
\tag{12}
\]

Indeed, \(\binom n{q+1}/\binom nq=(2q-2)/(q+1)<2\), while

\[
\frac{\binom nq}{\binom n3}
\ge\frac{\binom n5}{\binom n3}
=\frac{(n-3)(n-4)}{20}\ge12.
\]

The bound in (11) is therefore greater than \((8-45/12)\binom nq>4\binom nq\).

For a tuple \(b\) satisfying (3), the element \(\gamma b\) is an upper-strand Koszul cycle. It admits an \(a\) satisfying the second equation of (2) precisely when

\[
[\gamma b]=0\quad\text{in }\mathcal T_F.
\tag{13}
\]

Thus ordinary compatibility leaves a large actual integrability obstruction. Even if (13) holds, the remaining condition \(\gamma a=0\) must still be checked. Neither (5) nor (11) supplies a counterexample to the desired principal column theorem: their large spaces need not satisfy both requirements in (2).

## Actual obstruction ladder

For a genuine principal kernel class, the first obstruction is canonical:

\[
\Xi_1:\ker G_{\gamma,F}
\longrightarrow\bigl(H_\gamma^{2q-5}\bigr)^M,
\qquad [a]\longmapsto[\delta b].
\tag{14}
\]

Uniqueness of \(b\) follows from the lower gap. Replacing \(a\) by \(a+\gamma v\), \(v\in R\), replaces \(b\) by \(b+\delta v\); hence \(\delta b\) is unchanged even as a literal exterior tuple. Formula (3) proves that (14) is a cohomology class.

If \(\Xi_1[a]=0\), choose \(a_2\in E^{q-5}\otimes\Lambda^2V\) with \(\gamma a_2=\delta b\). This primitive is unique on the lower-gap open. Its next obstruction is \([\delta a_2]\) in exterior degree \(2q-8\). Continuing in this way, with \(a_0=a\) and \(a_1=b\), gives

\[
\gamma a_{j+1}=\delta a_j,
\qquad
a_j\in E^{q+1-3j}\otimes\Lambda^jV,
\tag{15}
\]

and the next obstruction lies in

\[
H_\gamma^{2q-2-3j}\otimes\Lambda^{j+1}V.
\tag{16}
\]

Each next primitive is requested only if the preceding actual cohomology obstruction vanishes. For fixed \(m=10\) and large \(q\), all these exterior degrees remain inside the cohomological window; the lower gap does not make them vanish. In particular, an argument using the total complex of \(\gamma\) and \(\delta\) cannot infer disappearance of the initial common-column kernel merely from disappearance of its final surviving page. A class satisfying the original column equations may support a nonzero higher obstruction (14) or (16).

## Boundary alignment and the two-quadric comparison

Literal alignment would follow from two further statements: first, \(\delta b=0\); second, exactness of the actual lower Koszul strand

\[
E^1\xrightarrow{\delta}E^{q-2}\otimes V
\xrightarrow{\delta}E^{2q-5}\otimes\Lambda^2V.
\tag{17}
\]

These would give \(b=\delta v\), so \(a-\gamma v\) would be a literal common-kernel cycle. The [moving-support theorem](moving-support-ten-column-cycle.md) eliminates that last vector on its coefficient open for ten powers with independent support normals. Neither condition in (17) follows from the principal equations presently available. In particular, (5) proves that the first necessary compatibility (3) is far too weak to supply the first condition, even after quotienting by all actual \(\gamma\)-boundaries.

The [two-quadric chain defect](quadratic-chain-defect-20261025.md) is a different degree statement: it controls an ordinary quadratic Koszul homology and then bounds a compatible length-two quadratic chain by a polynomial defect. In the current power-column strands, (11)--(12) prove that the whole actual integrability defect is exponentially large. One cannot substitute that whole defect for the small quadratic-chain extension in the [robust source lemma](robust-quartic-cycle-exclusion.md). Any successful use of the two-quadric theorem must identify and restrict the particular subspace reached by \(\gamma b\), while retaining (13), the cycle condition on \(a\), and the actual higher obstruction.

The focused remaining task is therefore to control the actual multiplication map into \(\mathcal T_F\), or an equivalently strong restriction on its integrable primitive tuples. Ordinary pairwise Koszul compatibility alone cannot perform boundary alignment.
