# Growing border-rank exclusion in the full radical

Date: 2026-10-27. Author: Lacia research team.

Status: a middle-contraction rank bound and a complexity-scaled exclusion from the actual full moving radical. In particular, the excluded exterior border rank grows exponentially with \(p\) in a uniform asymptotic regime. The total radical dimension remains unresolved.

The unit entry was reread in full. No finite exterior instance, enumeration, numerical rank calculation, or review of an unchanged result is used. All inequalities concern general scalar dimension formulas.

## Statement

Use the [higher-test theorem](symplectic-higher-test-commutator-height.md), with

\[
p=2m+1,\quad n=6m+4,\quad
Y=\Lambda^{2m}H,\quad a_0=\omega^m,
\quad Y_s=\omega^{m-s}\Lambda^{2s}H.
\]

Exterior border rank means the minimum number of decomposable \(2m\)-forms needed in a limiting sum. Put

\[
B_m=\binom{2m}{m},
\qquad
F_{m,s}=\binom{2s}{s}\binom{6m+4-4s}{m-s},
\]

\[
T_{m,s}=\binom{6m+4}{2s}-1,
\qquad g_m=\dim\operatorname{Gr}(2m,H)=8m^2+8m.
\]

Whenever the higher-test rank criterion \(R_{m,s}\ge T_{m,s}\) holds, define

\[
\boxed{
K_{m,s}=\min\left(
\left\lfloor\frac{F_{m,s}-1}{B_m}\right\rfloor,
\left\lfloor\frac{T_{m,s}}{g_m+1}\right\rfloor
\right).
}
\tag{1}
\]

**Theorem.** For generic actual \(\beta\), the full radical \(\ker S_\beta\) contains no nonzero symbol of exterior border rank at most \(K_{m,s}\).

There are two useful ranges.

* For degree-four tests \(s=2\), the criterion holds for every \(m\ge6\), or every odd \(p\ge13\). The explicit excluded rank in (1) grows as
    \[
    K_{m,2}\sim\frac{27}{4}m^2.
    \tag{2}
    \]
* Set \(s=\lfloor m/8\rfloor\). For all sufficiently large \(m\), the criterion holds and \(K_{m,s}\ge2^m\). Consequently,
    \[
    \boxed{
    0\ne a\in\ker S_\beta
    \quad\Longrightarrow\quad
    \operatorname{brank}_{\wedge}(a)>2^m
    }
    \tag{3}
    \]
    for generic \(\beta\), uniformly for all sufficiently large odd \(p=2m+1\).

The generic coefficient open in each statement is obtained from the actual projective incidence and uses the same \(\beta\) for every symbol. No mixed vector-annihilation equations are introduced.

## A middle-contraction bound on the test sector

For \(a\in\Lambda^{2m}H\), let

\[
\mathcal C_a:\Lambda^mH^*\longrightarrow\Lambda^mH
\]

be contraction by \(a\). This matrix depends linearly on \(a\).

**Lemma.** Every nonzero \(a\in Y_s\) satisfies

\[
\boxed{\operatorname{rank}\mathcal C_a\ge F_{m,s}.}
\tag{4}
\]

Write \(r\le s\) for the highest primitive level of \(a\). A generic symplectic transformation followed by a regular positive cocharacter degenerates its projective class to

\[
a_r=\omega^{m-r}e_1\cdots e_{2r}.
\]

The highest weight of this component dominates the lower primitive components. Contraction rank cannot increase in the degeneration.

Let \(U=\langle e_1,\ldots,e_{2r}\rangle\), and let \(W\) be the symplectic complement of the first \(2r\) pair planes. Then

\[
a_r=(e_1\cdots e_{2r})\omega_W^{m-r}.
\]

Restrict the input contraction to exactly \(r\) covectors from \(U^*\) and \(m-r\) from \(W^*\). Its output has exactly \(r\) factors in \(U\) and \(m-r\) in \(W\). On these subspaces, the contraction is the tensor product of the volume pairing on \(\Lambda^rU\) and the middle contraction by \(\omega_W^{m-r}\).

That latter contraction is an isomorphism on \(\Lambda^{m-r}W^*\). Indeed, complement duality turns it into the Lefschetz map

\[
\omega_W^{\frac12\dim W-(m-r)}\wedge-:
\Lambda^{m-r}W\xrightarrow{\sim}
\Lambda^{\dim W-(m-r)}W.
\]

Thus

\[
\operatorname{rank}\mathcal C_a
\ge\operatorname{rank}\mathcal C_{a_r}
\ge f_r:=\binom{2r}{r}\binom{n-4r}{m-r}.
\tag{5}
\]

These bounds decrease with \(r\). If \(N=n-4r\) and \(k=m-r\ge1\), then

\[
\frac{f_{r+1}}{f_r}
=\frac{2(2r+1)}{r+1}
\frac{k(N-k)(N-k-1)(N-k-2)}
{N(N-1)(N-2)(N-3)}
<\frac{4k}{N}<1.
\]

The last inequality uses \(N=2m+4+4k>4k\). Hence \(f_r\ge f_s=F_{m,s}\), proving (4), including \(r=0\).

For a nonzero decomposable \(2m\)-form, the middle contraction has rank exactly \(B_m\). Rank subadditivity and closedness of determinantal rank loci therefore give

\[
\operatorname{brank}_{\wedge}(a)\le k
\quad\Longrightarrow\quad
\operatorname{rank}\mathcal C_a\le kB_m.
\tag{6}
\]

Combining (4) and (6), the projective border-rank-\(k\) family is disjoint from \(\mathbb P(Y_s)\) whenever

\[
kB_m<F_{m,s}.
\tag{7}
\]

This replaces the support-only separation, which could handle only the first two secant families.

## Actual symbol incidence

Let \(\Sigma_k\subset\mathbb P(Y)\) be the closure of the sums of \(k\) decomposable symbols. Its projective dimension is at most

\[
\dim\Sigma_k\le k(g_m+1)-1.
\tag{8}
\]

Assume (7) and \(k(g_m+1)\le T_{m,s}\). Then \(\Sigma_k\) is disjoint from \(\mathbb P(Y_s)\), and every \([a]\in\Sigma_k\) is therefore subject to the higher-test complete-intersection bound:

\[
\operatorname{codim}_X
\{\beta:S_\beta(a,b)=0\text{ for every }b\in Y_s\}
=T_{m,s}.
\]

The full radical condition implies these scalar equations. Using (8), its incidence over \(\Sigma_k\) has dimension at most

\[
\dim X-T_{m,s}+k(g_m+1)-1<\dim X.
\]

Projection to the coefficient space is closed because \(\Sigma_k\) is projective. Its complement is a nonempty coefficient open, on which the full radical has no nonzero point of \(\Sigma_k\). The integer conditions are exactly those in (1), proving the theorem.

## Degree-four growth

The higher-test theorem proves \(R_{m,2}\ge T_{m,2}\) for every \(m\ge6\). The second term in (1) has asymptotic size

\[
\frac{\binom{6m+4}{4}-1}{8m^2+8m+1}
\sim\frac{27}{4}m^2.
\]

The first term grows exponentially. For example, putting \(t=m-2\), the estimate used below gives \(\binom{6m-4}{t}\ge9^t\) once \(t\ge7\). Therefore

\[
\frac{F_{m,2}}{B_m}
\ge\frac{6\cdot9^{m-2}}{4^m},
\]

which eventually exceeds every quadratic polynomial. Thus the second term eventually controls the minimum in (1), proving (2).

## An exponential excluded rank

Set \(s=\lfloor m/8\rfloor\), \(t=m-s\), and \(k_0=2s\). Then

\[
\frac m4-2\le k_0\le\frac m4,
\qquad t\ge\frac{7m}{8}.
\]

First, the higher-test rank criterion holds eventually even though \(s\) grows with \(m\). The primitive factor in \(R_{m,s}\) has positive dimension, so the central-binomial bound gives

\[
R_{m,s}
\ge\binom{2t}{t+1}
\ge\frac{4^t}{2(2t+1)}
\ge\frac{2^{7m/4}}{2(2m+1)}.
\tag{9}
\]

For \(m\ge34\), one has \((6m+4)/k_0\le32\). The elementary bound \(\binom Nk\le(eN/k)^k\), with \(e<3\), therefore gives

\[
T_{m,s}<96^{m/4}.
\]

The ratio of (9) to this upper bound grows at least as \((4/3)^{m/4}/(2(2m+1))\), which tends to infinity. Hence \(R_{m,s}\ge T_{m,s}\) for all sufficiently large \(m\).

Second, the secant-dimension threshold in (1) exceeds \(2^m\) eventually. Since \((6m+4)/k_0\ge24\),

\[
T_{m,s}
\ge24^{m/4-2}-1.
\]

After division by \(g_m+1\), its ratio to \(2^m\) grows as a positive constant times \((3/2)^{m/4}\) divided by a quadratic polynomial.

Third, the contraction threshold does the same. Write \(N'=6m+4-4s\). Then \(N'\ge6t\). By the arithmetic-geometric mean inequality,

\[
t!\le\left(\frac{t+1}{2}\right)^t,
\]

and consequently, for \(t\ge7\),

\[
\binom{N'}t
\ge\left(\frac{2(N'-t+1)}{t+1}\right)^t
\ge9^t.
\]

Together with \(\binom{2s}s\ge4^s/(2s+1)\) and \(B_m\le4^m\), this gives

\[
\frac{F_{m,s}}{B_m}
\ge\frac{(9/4)^t}{2s+1}
\ge\frac{(9/4)^{7m/8}}{2s+1}.
\tag{10}
\]

The base in (10) is strictly greater than two: equivalently, \(9^7>2^{22}\). Its ratio to \(2^m\) therefore tends to infinity despite the linear denominator. Both integer thresholds in (1) are at least \(2^m\) for all sufficiently large \(m\), proving (3).

## Remaining boundary

These estimates control symbol complexity in the full moving radical and allow the test degree to grow with \(p\). They do not bound the number of independent high-border-rank symbols in that radical. The full symbol space is still much larger than the test sector, so an endpoint nullity bound requires an additional argument beyond the exclusions established here.
