# Exclusion of a quadratically divisible cycle

Date: 2026-10-23. Author: Lacia research team.

Status: a uniform theoretical deduction, not independently reviewed. The theorem excludes the common-factor compatibility net in [the four-column reduction](four-column-compatibility-net.md). The stronger combined [high-rank criterion](high-rank-compatibility-criterion.md) uses it to leave only ranks zero, five with a nondegenerate relation, and six. No RC conclusion is claimed.

The unit [entry](../ENTRY.md) was reread in full. No finite exterior instance, numerical rank calculation, or enumeration was used. The proof applies the primitive balanced-tensor method to a new multiplication map; it does not replace the actual residual boundary condition by an ambient joint-annihilator dimension.

## Statement

Let

\[
q=2s+3\ge5,\qquad m=3q-1=6s+8,\qquad n=m/2=3s+4,
\]

and let \(W\) be an \(m\)-dimensional complex vector space. Fix a symplectic two-form \(P\in\Lambda^2W\).

**Theorem.** A nonempty Zariski open of coefficients \(\beta\in\Lambda^qW\) satisfies

\[
\boxed{\quad
\beta P:\Lambda^{q-2}W\longrightarrow\Lambda^{2q}W
\quad\text{is injective}.
\quad}
\tag{1}
\]

Equivalently,

\[
\operatorname{Ann}(\beta)^q\cap P\Lambda^{q-2}W=0.
\tag{2}
\]

The equivalence uses ambient injectivity of multiplication by \(P\) in degree \(q-2\). Thus (1) excludes actual cycle representatives with a symplectic quadratic factor, rather than only excluding boundary classes.

Write \(\operatorname{Cat}_j=\frac1{j+1}\binom{2j}{j}\). The bad coefficient locus for fixed \(P\) has codimension at least

\[
\boxed{\quad
\delta_q R_s+1,
\qquad
\delta_q=\frac{2(4q^2+7q+1)}{3q(q+1)(q+3)}>\frac1q,
\quad
R_s=\frac{2(s+3)}{s+6}\operatorname{Cat}_{s+4}
\ge\operatorname{Cat}_{s+4}.
\quad}
\tag{3}
\]

Consequently, for every fixed four-dimensional subspace \(\mathcal L\subset\Lambda^2W\), one nonempty coefficient open satisfies (1) for every symplectic \(P\in\mathcal L\) simultaneously. This coefficient open may be intersected with the lower-gap, row-injectivity, and almost-Lefschetz opens used in the four-column construction.

For odd \(q\ge13\), one nonempty coefficient open satisfies (1) for every symplectic two-form on \(W\), without fixing \(\mathcal L\).

## Primitive tensor

For the fixed symplectic form \(P\), denote its primitive degree-\(r\) representation by \(\mathcal P^r\). As usual,

\[
\dim\mathcal P^r=\binom mr-\binom m{r-2}
\qquad(r\le n).
\]

Use the coefficient space and source space

\[
\mathcal A=\mathcal P^q,
\qquad
\mathcal B=\Lambda^{q-2}W
=\bigoplus_{j=0}^sP^{s-j}\mathcal P^{2j+1}.
\tag{4}
\]

The degree-\(2q\) exterior space has a top-string summand

\[
\mathcal T=P^{s+2}\mathcal P^{q-1}\cong\mathcal P^{q-1}.
\]

Indeed, \((q-1)+2(s+2)=2q\), and \(n-(q-1)=s+2\). Exterior multiplication followed by projection to this actual Lefschetz summand gives

\[
\mathcal A\otimes\mathcal B\longrightarrow\mathcal T,
\qquad (\beta,b)\longmapsto\pi_{\mathcal T}(\beta Pb).
\tag{5}
\]

Its slot dimensions are

\[
a=\binom mq-\binom m{q-2},
\qquad b=\binom m{q-2},
\qquad c=\binom m{q-1}-\binom m{q-3}.
\tag{6}
\]

Injectivity of (5) in the \(b\)-slot for a coefficient is stronger than (1), so it suffices to produce a nonempty coefficient open with that projected injectivity.

## Uniform block rank

Choose a Darboux basis with \(P=\sum_{i=1}^n e_if_i\). A highest-weight vector of the \(j\)-th summand in (4) is

\[
b_j=P^{s-j}e_1\cdots e_{2j+1},
\qquad 0\le j\le s.
\tag{7}
\]

Put \(I=\{1,\ldots,2j+1\}\), choose \(J\subset I\) with \(|J|=j+1\), and let \(Z\) be the symplectic span of the pairs whose indices are outside \(I\). Its rank is

\[
\ell=3s+3-2j.
\]

The subspace

\[
f_J\mathcal P_Z^{q-j-1}\subset\mathcal P_W^q
\tag{8}
\]

is irreducible under \(\operatorname{Sp}(Z)\), and multiplication by \(Pb_j\), followed by the projection in (5), is equivariant on this subspace.

That restriction is nonzero. Choose a subset \(T\) of the complement of \(I\), of size \(q-j-1\). For

\[
\beta=f_Je_T,
\qquad \gamma=e_{I\setminus J}e_T,
\]

the form \(\gamma\) is primitive of degree \(q-1\), and

\[
\beta P b_j\quad\text{is a nonzero scalar multiple of}\quad P^{s+2}\gamma.
\tag{9}
\]

There are \(s+2\) pair indices in the symplectic complement of \(\gamma\). The product already contains the \(j+1\) pairs from \(J\); the power \(P^{s-j+1}\) fills exactly the remaining ones. This proves (9), including its nonvanishing in the projected target. Irreducibility makes the restriction (8) injective.

Put \(d=s+1-j\ge1\). Then

\[
\ell=s+1+2d,
\qquad q-j-1=s+1+d.
\]

Inside \(Z\), choose a symplectic subspace \(X\) of rank \(s+3\). Its symplectic complement has rank \(2(d-1)\). Wedge multiplication by the volume of \(d-1\) independent isotropic vectors in this complement gives an injection

\[
\mathcal P_X^{s+2}\hookrightarrow\mathcal P_Z^{s+1+d}.
\tag{10}
\]

The product remains primitive because contraction vanishes on each factor separately, and disjoint supports make the wedge map injective. Therefore every highest-weight block has rank at least

\[
\begin{aligned}
R_s
&=\dim\mathcal P_X^{s+2}\\
&=\binom{2s+6}{s+2}-\binom{2s+6}{s}
=\frac{2(s+3)}{s+6}\operatorname{Cat}_{s+4}
\ge\operatorname{Cat}_{s+4}.
\end{aligned}
\tag{11}
\]

For arbitrary nonzero \(b\in\mathcal B\), take its largest nonzero primitive index \(j\), move that component so its highest-weight coefficient is nonzero, and apply a strictly dominant symplectic one-parameter subgroup with positive weights on the \(e_i\). Projectively, this degenerates \(b\) to the line (7). The largest index has strictly larger highest weight than every smaller-index summand. Rank is constant along the orbit and can only decrease in a limit. Hence

\[
\boxed{\qquad
\operatorname{rank}\bigl(\mathcal A\xrightarrow{\,Pb\,}\mathcal T\bigr)
\ge R_s\qquad(b\ne0).
\qquad}
\tag{12}
\]

## Balanced rank stratum

The coefficient and target representations in (5) are irreducible, while the summands of \(\mathcal B\) are pairwise inequivalent irreducible representations. With invariant Hermitian inner products for a compact symplectic subgroup, the tensor Gram operators are scalar on the coefficient and target slots and on each source summand. All source scalars are positive by (9). Rescaling the inner product on each source summand makes its Gram operator scalar on all of \(\mathcal B\), while preserving the other two scalar-Gram properties.

The constant-rank projection inequality then gives

\[
\dim Y\le\theta r,
\qquad \theta=b\left(\frac1a+\frac1c\right),
\tag{13}
\]

for every smooth affine rank-\(r\) stratum \(Y\subset\mathcal B\). Explicitly, differentiating a local kernel section makes the tensor vanish on the tangent space to \(Y\), its right kernel, and its left kernel. The three slot dimensions are \(\dim Y,a-r,c-r\). The commuting-projection inequality and scalar Gram operators give

\[
\frac{\dim Y}{b}+\frac{a-r}{a}+\frac{c-r}{c}\le2,
\]

which is (13). A projective rank stratum has dimension at most \(\theta r-1\).

Adjacent-binomial ratios in dimension \(m=3q-1\) yield

\[
\theta
=\frac{q-1}{3(q+1)}
+\frac{2(q^2-1)}{3q(q+3)}
=1-\delta_q,
\tag{14}
\]

with \(\delta_q\) as in (3). It is positive. Moreover, \(\delta_q>1/q\), since after clearing positive denominators this is

\[
5q^2+2q-7>0.
\tag{15}
\]

For a point \([b]\) of a projective rank-\(r\) stratum, the condition \(\pi_{\mathcal T}(\beta Pb)=0\) imposes at least \(r\) independent linear conditions on the full coefficient space \(\Lambda^qW\). Its restriction to \(\mathcal A\) already has that rank. Thus the bad-pair incidence has dimension at most

\[
\dim\Lambda^qW-r+\theta r-1
=\dim\Lambda^qW-\delta_q r-1.
\]

Projection over the projective source \([b]\) is closed. Equation (12) gives fixed-form bad-locus codimension at least \(\delta_qR_s+1\). This proves (3), and hence (1).

## Fixed quadric family

Scaling \(P\) does not change its kernel, and every symplectic form is equivalent under \(\operatorname{GL}(W)\). The fixed-form codimension in (3) is therefore uniform over any projective family of symplectic forms.

For the symplectic part of a fixed \(\mathbb P(\mathcal L)\), with \(\dim\mathcal L=4\), the parameter dimension is at most three. The bound in (3) exceeds that dimension throughout the stated range. Indeed,

\[
\delta_qR_s+1
>\frac{\operatorname{Cat}_{s+4}}{2s+3}+1
\ge\frac{42}{5}+1>3.
\tag{16}
\]

For the uniform inequality, the Catalan ratio \(\operatorname{Cat}_{s+5}/\operatorname{Cat}_{s+4}\) is greater than three, whereas \((2s+5)/(2s+3)<2\). Thus the ratio in the middle increases for \(s\ge1\), giving the displayed endpoint bound.

The incidence of coefficients bad for some symplectic member of \(\mathcal L\) consequently has closure of dimension smaller than \(\dim\Lambda^qW\). Its complement supplies the simultaneous nonempty coefficient open. The same argument applies to any fixed projective family whose dimension is less than \(\delta_qR_s+1\).

## Common-factor consequence

Use the fixed quartet \(\mathcal L\) from [the compatibility note](four-column-compatibility-net.md), and choose \(\beta\) on the additional nonempty open just proved. Suppose its common-factor reduction supplies

\[
Ur=0,\qquad \beta r=0,\qquad
\beta b=Q_1r,
\qquad \kappa_{1j}=-[Q_jb]\quad(j=2,3,4),
\tag{17}
\]

where \(U=\langle Q_2,Q_3,Q_4\rangle\) contains a symplectic member \(P\). This existence is part of the smooth-Pfaffian setup. Multiply the actual boundary relation in (17) by \(P\). Since the quadrics commute and \(Pr=0\),

\[
\beta P b=P Q_1r=Q_1Pr=0.
\]

The simultaneous injectivity (1) gives \(b=0\). Therefore

\[
\boxed{\qquad
\kappa_{12}=\kappa_{13}=\kappa_{14}=0,
\qquad Q_1r=0.
\qquad}
\tag{18}
\]

The other three compatibility classes already vanish in this normal form. Hence a compatibility tensor of rank three cannot have the common-factor type.

This deduction retains the equation \(\beta b=Q_1r\) and does not estimate an unrestricted ambient joint-annihilator space. It is stronger than needed with respect to the residual lift: the conclusion \(b=0\) holds without dropping or replacing the actual lift condition, because it follows before that condition is used. It does not assert \(r=0\). A surviving \(r\) after (18) belongs to the zero-compatibility branch and is annihilated by the whole quartet; that branch remains separate.

## Every symplectic form

For completeness, the same bound absorbs the entire symplectic parameter space once \(q\ge13\). For \(q\ge7\), one has \(\delta_q>2/q\): after clearing denominators, this is \(q^2-5q-8>0\).

For \(s\ge5\),

\[
\frac{2\operatorname{Cat}_{s+4}}
{(2s+3)\binom{6s+8}{2}}>1.
\tag{19}
\]

The endpoint ratio is \(9724/9139>1\). The numerator's successive Catalan ratio exceeds three. The successive ratio of the denominator is at most

\[
\frac{15}{13}\frac{44\cdot43}{38\cdot37}<3,
\]

because both factors decrease with \(s\). Thus (19) holds uniformly on \(s\ge5\). Equations (3) and (19) show that the fixed-form bad-locus codimension exceeds \(\binom m2-1\), the dimension of all projective symplectic forms. The same incidence projection proves the final assertion of the theorem.

The result directly removes the common-factor rank-three alternative. Its combination with uniform pair exactness is recorded in the [high-rank criterion](high-rank-compatibility-criterion.md); the distinct ambient proof for a nondegenerate net is in [nondegenerate compatibility exclusion](nondegenerate-compatibility-exclusion.md). The remaining zero-compatibility residual and high-rank alternatives are not eliminated here.
