# Support restriction for a zero-product pencil

Date: 2026-10-22. Author: Lacia research team. Status: theoretical deduction, not independently reviewed. The unit entry was reread in full. No finite exterior-complex instance, numerical rank computation, or parameter enumeration was performed.

This note excludes two additional families from the remaining rank-one incidence in [square-zero-top-input.md](square-zero-top-input.md). At the relevant dimension scale, every nonzero pencil member must have essential support dimension at least $2q+2$, and the two forms together must have full support. The first statement uses a rank gain for every nondecomposable form; the second reuses the previously established critical incidence bound without reproving it.

## Setup

Let $q\ge5$ be odd and let $V$ have dimension

\[
n=3q+1,\qquad M=\binom nq.
\]

The target is an upper bound $M-n$ for the family of independent pairs $(h,d)\in(\Lambda^qV)^2$ satisfying $hd=0$, after the already excluded common-factor and pencil-factor families are removed.

The essential support of a form is the smallest subspace $U\subset V$ with the form in $\Lambda^qU$. Joint support means the smallest subspace supporting both forms.

## Rank gain

**Lemma.** If $0\ne h\in\Lambda^qV$ is not decomposable, then

\[
\operatorname{rank}(h\wedge-:\Lambda^qV\to\Lambda^{2q}V)
\ge R_q+S_q,
\qquad
R_q=\binom{2q+1}{q},\quad
S_q=\binom{2q-1}{q-1}.
\tag{1}
\]

**Proof.** Let $K=\{v\in V:vh=0\}$. If $\dim K=t$, successive splitting of linear factors shows that $h$ is divisible by a volume of $K$. Thus $t\le q$, with equality only when $h$ is decomposable. Under the hypothesis, $t\le q-1$, so

\[
\dim(hV)\ge n-q+1.
\]

Choose a multiplicative monomial order on the exterior algebra and let $I$ be the $q$-element support of the leading monomial of $h$. The initial ideal of the homogeneous principal ideal $(h)$ has the same graded dimensions as $(h)$: this follows by row reduction in each degree. It contains every monomial multiple of $I$.

There are only $n-q$ degree-$(q+1)$ monomials containing $I$. The preceding dimension inequality therefore gives a degree-$(q+1)$ monomial $J$ in the initial ideal with $I\not\subset J$. Choose $i\in I\setminus J$.

At degree $2q$, the multiples of $I$ contribute $\binom{n-q}{q}=R_q$ monomials. The multiples of $J$ avoiding $i$ contribute at least

\[
\binom{n-(q+1)-1}{q-1}=S_q
\]

further monomials. They do not contain $I$, so the two collections are disjoint. Initial ideals preserve the degree-$2q$ dimension, which is the rank of the displayed multiplication map. This proves (1). $\square$

## Pencil support

**Proposition.** The family of zero-product pairs whose pencil has a nonzero nondecomposable member supported on at most $2q+1$ dimensions has dimension at most

\[
M+q(2q+1)+1-S_q
\le M-11q-15
<M-n.
\tag{2}
\]

**Proof.** First choose the distinguished member as $h$. Every such $h$ is supported on some $(2q+1)$-plane, including when its minimal support is smaller. The Grassmannian and form parameters have combined dimension at most

\[
(2q+1)q+\binom{2q+1}{q}
=q(2q+1)+R_q.
\]

For each nondecomposable $h$, (1) bounds the dimension of its full annihilator in degree $q$ by $M-R_q-S_q$. Hence the distinguished-pair family has dimension at most $M+q(2q+1)-S_q$.

Allowing any nonzero member of the pencil adds at most one parameter. On two affine charts of its projective parameter line, replace $h$ by $h+t d$, or interchange the outputs first. This preserves the zero-product equation since the forms have odd degree. It also recovers every ordered pair under consideration, proving the first inequality in (2).

For $q\ge5$,

\[
S_q\ge\binom{2q-1}{4}
\ge2(q+4)(q+2).
\]

The last estimate follows directly from $2q-1\ge q+4$, $2q-3\ge q+2$, and $(2q-2)(2q-4)\ge48$. Substitution gives the second inequality in (2). $\square$

In the remaining incidence, every nonzero pencil member is already required to have no linear factor, so it is nondecomposable. Proposition (2) therefore removes all pencils with any nonzero member of support dimension at most $2q+1$. The previous threshold $2q+1$ for a surviving member improves to $2q+2$.

## Joint support

The accepted critical bound in [uniform-wall-component-kernel.md, equation (12)](uniform-wall-component-kernel.md) states that on a space $W$ of dimension $3q$,

\[
\dim\{(h,d)\in(\Lambda^qW)^2:hd=0\}
\le\frac43 A,
\qquad A=\binom{3q}{q}.
\tag{3}
\]

Every pair with proper joint support in $V$ is supported on a hyperplane. Varying that hyperplane adds $3q$ parameters. Consequently the entire proper-joint-support family has dimension at most

\[
\frac43 A+3q<M-n.
\tag{4}
\]

For completeness, the uniform comparison is

\[
\begin{aligned}
M-\frac43 A
&=\frac{q-1}{3(2q+1)}A\\
&\ge\frac{q(q-1)(3q-1)}6
\ge\frac{28q}{3}.
\end{aligned}
\]

The first lower bound uses $A\ge\binom{3q}{3}$ and $3q-2\ge2q+1$. Subtracting the hyperplane parameter dimension $3q$ gives a deficit at least $19q/3>3q+1=n$, proving (4). No new balanced-tensor argument is needed.

## Scope

These are dimension exclusions, not nonexistence statements. They show that families reaching the target scale must have full joint support and every nonzero pencil member of support dimension at least $2q+2$. They do not bound the full-support residual incidence, and they establish no new RC range.
