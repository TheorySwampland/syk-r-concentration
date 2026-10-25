# Matching bound for a cube-zero exterior subspace

Date: 2026-10-25. Author: Lacia. Status: direct reduction to a verified primary-source theorem, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The estimate below is unconditional for a cube-zero subspace. Applying it to the common-radical problem requires the separate generic zero-derivative-image argument that supplies that cube-zero hypothesis.

## Theorem

Let $q\ge3$, let $V$ have dimension $N=3q+1$, and put $M=\binom Nq$. There is an absolute constant $\varepsilon>0$, independent of $q$, such that every linear subspace

\[
K\subseteq\Lambda^qV,
\qquad K^3=0\text{ literally in }\Lambda^{3q}V,
\]

satisfies

\[
\boxed{\qquad
\dim K\le\left(\frac23-\varepsilon\right)\binom{3q+1}{q}.
\qquad}
\tag{1}
\]

Here $K^3$ means the span of all products of three members of $K$. No parity hypothesis on $q$ is needed for this theorem; the SYK application uses odd $q$.

## Exterior degeneration

Fix $d=\dim K$. The condition $L^3=0$ is closed on $\operatorname{Gr}(d,\Lambda^qV)$: it is the zero condition on the restriction of exterior multiplication

\[
L^{\otimes3}\longrightarrow\Lambda^{3q}V
\]

to the tautological bundle. It is invariant under $\operatorname{GL}(V)$.

Choose a basis $e_1,\ldots,e_N$ and integral weights $w_i$ whose sums over distinct $q$-subsets are distinct, for example $w_i=2^{i-1}$. Let $\lambda(t)e_i=t^{w_i}e_i$. Properness of the Grassmannian supplies a limit

\[
K_0=\lim_{t\to0}\lambda(t)K.
\]

It has dimension $d$ and still satisfies $K_0^3=0$. The limit is fixed by $\lambda$, and the weight spaces on $\Lambda^qV$ are the individual monomial lines. Hence

\[
K_0=\operatorname{span}\{e_I:I\in\mathcal F\},
\qquad
\mathcal F\subseteq\binom{[N]}q,
\qquad |\mathcal F|=d.
\tag{2}
\]

The family $\mathcal F$ has no three pairwise disjoint members. Such a triple would have a nonzero product of its three exterior monomials, contradicting $K_0^3=0$. Consequently,

\[
\dim K\le f(3q+1,q,3),
\tag{3}
\]

where $f(n,k,s)$ is the maximum cardinality of a $k$-uniform family on $[n]$ with no $s$ pairwise disjoint members. The degeneration is used only for $K$; it does not assert that $K_0$ remains the full annihilator of a limiting form.

## Source theorem

Martin and Patkós, [*A note on the Erdős Matching Conjecture*, arXiv:2404.12971v2, Theorem 3](https://arxiv.org/html/2404.12971v2), prove that for every fixed $s\ge3$ there exists $\varepsilon_s>0$ such that

\[
f(sk+1,k,s)
\le\left(\frac{s-1}{s}-\varepsilon_s\right)\binom{sk+1}{k}
\qquad\text{for every }k.
\tag{4}
\]

Their proof makes the quantification explicit in terms of absolute constants $C,\delta_0>0$ from their Theorem 4. After taking $\delta_0$ sufficiently small, it permits

\[
\varepsilon_s
=\frac1{s+1}
\min\left\{
\frac{(s-2)\delta_0}{s^3(s-1)C},
\frac{s-1}{s}-\delta_0
\right\}>0.
\tag{5}
\]

Thus one may take

\[
\varepsilon=\varepsilon_3
=\frac14\min\left\{\frac{\delta_0}{54C},\frac23-\delta_0\right\}.
\tag{6}
\]

No numerical value for these absolute constants is claimed here. Equations (3)–(4) prove (1). The source theorem supplies a gap uniform in $q$, rather than a strict inequality whose improvement could shrink to zero as $q$ grows.

More generally, the same degeneration and (4) show that, for every fixed $s\ge3$, an $s$-fold-zero subspace $L\subseteq\Lambda^q\mathbb C^{sq+1}$ satisfies

\[
\dim L\le\left(\frac{s-1}{s}-\varepsilon_s\right)\binom{sq+1}{q}.
\tag{7}
\]

## Seed consequence

At the accepted even seed, let $a\in\mathcal R_\beta$ and

\[
K_a=\operatorname{Ann}(a)^q,
\qquad
r_q(a)=\operatorname{rank}\bigl(a:E_q\longrightarrow E_{2q+1}\bigr).
\]

Whenever the separate generic incidence argument establishes $K_a^3=0$, equation (1) gives

\[
\boxed{\qquad
r_q(a)\ge\left(\frac13+\varepsilon\right)\binom{3q+1}{q}.
\qquad}
\tag{8}
\]

Combining this with the [primitive-annihilation rank inequality](seed-radical-primitive-annihilation-20261025.md),

\[
r_{q-1}(a)+r_q(a)\le M-1,
\]

also yields

\[
r_{q-1}(a)\le\left(\frac23-\varepsilon\right)M-1.
\tag{9}
\]

In particular, a generic component on which the full derivative image vanishes cannot be supported on annihilator vectors with $r_q(a)<(\frac13+\varepsilon)M$. This is a conditional exclusion of a rank regime within that branch, not an exclusion of the entire branch.

## Remaining condition

The matching argument improves the balanced-tensor bound $\dim K\le2M/3$ by a uniform positive proportion. It supplies no upper bound for the common radical $R$ without further incidence information. It also does not replace the generic-component hypothesis by pointwise vanishing of the derivative map $G_a$: the latter alone only gives $W_a^2K_a=0$ in the [saturated primitive-action note](seed-radical-saturated-primitive-action-20261025.md).

The sharper extremal formula in the Erdős matching conjecture is not used. No numerical evaluation of $f(3q+1,q,3)$, no finite-parameter certificate, and no new RC coverage is asserted.
