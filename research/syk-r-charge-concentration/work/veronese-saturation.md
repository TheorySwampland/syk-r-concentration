# Saturation in the first incoming layer

Date: 2026-10-06.

Status: complete argument submitted for fresh review. A separate agent independently checked the incidence codimension bound and the elementary saturation proof before this source was assembled. This note does not modify the frozen [Veronese bridge](veronese-bridge.md), and it proves no new concentration range.

The notation is \(V=\mathbb C^N\), \(E_j=\Lambda^jV\), \(q\ge3\) odd, \(S=\operatorname{Sym}(E_q^*)\), and \(\mathcal C\in S_1\otimes E_q\) the universal form. Universal cohomology at physical degree \(p\) is denoted \(\mathcal H_p\), with coefficient-degree component \(\mathcal H_{d,p}\).

## Statement

**Theorem.** Suppose

\[
p=q+t,\qquad 0\le t<q,\qquad N>q+2p=3q+2t.
\tag{1}
\]

Then the incoming universal map

\[
J:S\otimes E_t\longrightarrow S\otimes E_p,
\qquad J(u)=\mathcal C\wedge u
\]

is injective, and its image is saturated. Consequently the universal cohomology module

\[
\mathcal H_p=
\ker(\mathcal C\wedge-:S\otimes E_p\to S\otimes E_{p+q})
\big/\operatorname{im}J
\]

is torsion-free.

Therefore, under exactly (1),

\[
h_{\mathrm{gen}}^p=0
\quad\Longleftrightarrow\quad
\mathcal H_p=0
\quad\Longleftrightarrow\quad
\mathcal H_{d,p}=0\text{ for every }d\ge0.
\tag{2}
\]

Here (1) is the strict lower-window condition together with \(q\le p<2q\). No torsion-free assertion for all physical degrees is being made.

## Incidence codimension

Set

\[
b=\binom Nt,\qquad a=\binom Nq,\qquad u=N-t-q.
\]

The product-density argument in the accepted [uniform proof through \(3q\)](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-concentration-through-3q.tex) applies to the coefficient-injection problem \(C\wedge-:E_t\to E_{t+q}\). Its numerical parameter is

\[
\theta=b\left(\frac1{\binom Nu}+\frac1{\binom Nq}\right).
\tag{3}
\]

Both \(q\) and \(u\) belong to the interval \([t+1,N-t-1]\), because \(t<q\) and (1) is stronger than \(N\ge q+2t+1\). Binomial unimodality therefore gives

\[
\theta\le
2\frac{\binom Nt}{\binom N{t+1}}
=\frac{2(t+1)}{N-t}<1.
\tag{4}
\]

For the final strict inequality, \(N-t\ge3q+t+1\), and \(3q+t+1>2(t+1)\) follows from \(t<q\) and \(q\ge3\). Formula (4) also covers \(t=0\); directly in that case \(\theta=2/a<1\).

For completeness, the rank-stratum step gives codimension at least two, not merely existence of one injective coefficient form. For a nonzero \(\alpha\in E_t\), let

\[
\rho(\alpha)=
\operatorname{rank}(\alpha\wedge-:E_q\to E_{q+t}).
\]

The rank is positive: choose a nonzero monomial coefficient of \(\alpha\) and a disjoint \(q\)-subset, which is possible since \(t+q\le N\).

Pair with top exterior degree to regard this as a matrix \(E_u\to E_q^*\). At a rank-\(\rho\) point, its kernels \(K_u\subset E_u\) and \(K_q\subset E_q\) both have codimension \(\rho\). The linearized determinantal equations put the tangent space to the rank-at-most-\(\rho\) locus in the annihilator of \(K_u\wedge K_q\). The exterior product-density bound gives

\[
\dim(K_u\wedge K_q)
\ge b\left(1-\frac{\rho}{\binom Nu}
-\frac{\rho}{\binom Nq}\right).
\]

Since \(u+q=N-t\), the perfect top pairing identifies the relevant annihilator inside \(E_t\). Thus the local affine dimension of the rank stratum is at most \(\theta\rho\). The projective exact-rank-\(\rho\) stratum consequently has dimension at most

\[
\lfloor\theta\rho\rfloor-1\le\rho-2,
\tag{5}
\]

where the improvement by one uses \(\theta<1\).

For each fixed projective \([\alpha]\), the coefficient equation \(C\wedge\alpha=0\) has codimension \(\rho\) in \(E_q\). Its incidence over that stratum has dimension at most

\[
(\rho-2)+(a-\rho)=a-2.
\]

There are finitely many ranks. The entire bad-injection locus

\[
\mathcal B_t=
\{C\in E_q:\ker(C\wedge-:E_t\to E_{t+q})\ne0\}
\]

is closed, since it is the projection of the closed incidence in \(\mathbb P(E_t)\times E_q\), with projective first factor. The dimension bound proves

\[
\operatorname{codim}_{E_q}\mathcal B_t\ge2.
\tag{6}
\]

When a stratum is empty it contributes nothing; no assumption about existence of every rank is required.

## Saturation over the coefficient ring

Because \(\mathcal B_t\) is proper, \(J\) has full column rank \(b\) over \(F=\operatorname{Frac}(S)\), hence it is injective over \(S\).

The ideal of its \(b\times b\) minors cuts out \(\mathcal B_t\). Statement (6) implies that the nonzero maximal minors have greatest common divisor one in the polynomial unique factorization domain \(S\): a nonconstant common irreducible divisor would give a codimension-one component in their common zero set.

Suppose that \(f v=Jw\) for \(0\ne f\in S\), \(v\in S\otimes E_p\), and \(w\in S\otimes E_t\). Put \(z=w/f\in F\otimes E_t\). Then \(Jz=v\).

For every irreducible polynomial \(\pi\in S\), choose a maximal minor of \(J\) not divisible by \(\pi\). This minor is invertible in \(S_{(\pi)}\), so Cramer's rule applied to its selected rows gives

\[
z\in S_{(\pi)}\otimes E_t.
\]

A rational function in a polynomial unique factorization domain that lies in every height-one localization is polynomial. Equivalently, any irreducible denominator factor would fail membership in its own localization. Hence \(z\in S\otimes E_t\), and \(v=Jz\in\operatorname{im}J\).

This proves saturation, or equivalently that \((S\otimes E_p)/\operatorname{im}J\) is torsion-free. Since \(q\) is odd, \(\mathcal C\wedge\mathcal C=0\); thus \(\mathcal H_p\) is a submodule of this torsion-free quotient, and is torsion-free. Localization identifies its rank with generic cohomology, which proves (2).

The conclusion concerns universal cohomology and the generic coefficient point. It does not say that all specialized forms have vanishing cohomology: taking homology does not in general commute with specialization.

## Width-exclusion consequence

Let \(\mathcal K_{d,s}^{(q)}\) be the stable Veronese Koszul homology in the bridge, and let \(m_\mu(d,s,q)\) denote its Schur multiplicities. Applying the bridge with \(s=N-p\), (2) becomes

\[
h_{\mathrm{gen}}^p=0
\quad\Longleftrightarrow\quad
m_\mu(d,N-p,q)=0
\text{ for every }d\ge0\text{ and every }\mu_1\le N.
\tag{7}
\]

This is stronger than the general weighted Hilbert-growth criterion because universal torsion has now been excluded in the stated range. The stable complex must still be kept stable before imposing the width cutoff; evaluating it on an auxiliary space of dimension \(N\) would add the wrong length cutoff.

For \(p<q\), universal cohomology is already torsion-free because it is a submodule of a free module. Therefore (7) is valid in every strict lower physical degree \(p<2q\). In particular, when \(q\le N\le5q\), every degree strictly below the central window belongs to that range. In this dimension range, GCW is equivalent to the collection of exact universal width exclusions in (7), followed by exterior duality. At a fixed odd dimension RC may omit a zero-index residue, so this last statement is phrased as GCW.

## One finite degree

The Cramer-rule argument in the bridge extends to this layer. Under (1), put

\[
B=\binom Np,\qquad b=\binom Nt,\qquad D=B-b-1.
\]

The integer \(D\) is nonnegative: \(t<p<N/2\), so \(B>b\). Then

\[
h_{\mathrm{gen}}^p=0
\quad\Longleftrightarrow\quad
\mathcal H_{D,p}=0.
\tag{8}
\]

Indeed, if generic cohomology is nonzero, the outgoing matrix has kernel dimension at least \(b+1\), so its rank \(r\) is at most \(B-b-1=D\). An \(r\times r\) pivot minor gives homogeneous polynomial kernel vectors of coefficient degree \(r\) spanning the rational kernel. At least one lies outside the rational incoming image, so it determines a nonzero class in \(\mathcal H_{r,p}\). Torsion-freeness lets one multiply it to coefficient degree \(D\) without killing its class. Conversely, generic vanishing implies the whole module is zero by (2). This proves (8).

Consequently the width exclusion in (7) can be tested at coefficient degree \(D\) alone. This degree is usually much too large for direct computation, and no vanishing at that degree is established here.

## Polynomial-degree scope

The primary-source matching-complex vanishing used in the bridge gives the separate unconditional statement

\[
\mathcal H_{d,p}=0
\quad\text{whenever}\quad N\ge p+q+d.
\tag{9}
\]

Its proof uses the full stable Veronese functor before the width cutoff, so it does not require the saturation hypotheses (1). The \(d=1\) case agrees with the independently obtained elementary linear-cycle proof; the \(d=2\) case agrees with the separate quadratic calculation and gluing argument. This is a transfer of a known matching-complex vanishing theorem, with no novelty claim for that theorem. Saturation explains why excluding all coefficient degrees, or the finite degree in (8), is sufficient for the generic problem in the specified physical layer; (9) alone does not reach that finite degree.
