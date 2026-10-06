# Exterior principal-ideal route audit

Date: 2026-10-06. Scope: generic odd-degree forms over characteristic zero, with genericity in the full coefficient space. This pass read the immutable conjecture statement, the current mechanism map, and the earlier literature, obstruction, secondary-module, and endpoint audits before checking primary sources. It found no new uniform odd-principal-ideal theorem proving or refuting RC. This is a bounded literature-search outcome. No finite rank experiment or accepted certificate was replayed.

The new source checks concern Snellman's September 2026 convex-hull paper and Nguyen's exterior-hypersurface theorem. A version correction is also needed in the older Fröberg–Löfwall reference. The quotient/cohomology identity itself is already present in the baseline; the single-coefficient description below makes its consequence for the literature comparison explicit.

## Exact translation

Write $E=\Lambda\mathbb C^N$, $C\in E_q$, $q$ odd, $r_p=\operatorname{rank}(C\wedge:E_p\to E_{p+q})$, and $a_j=\dim(E/(C))_j$. Then

\[
a_j=\binom Nj-r_{j-q},\qquad
h_p=\binom Np-r_{p-q}-r_p
    =a_p+a_{p+q}-\binom N{p+q}.
\]

Consequently, for $A_C(t)=\sum a_jt^j$ and $P_C(t)=\sum h_pt^p$,

\[
(1+t^q)A_C(t)=(1+t)^N+t^qP_C(t).
\]

These are identities for every form, with no genericity assumption. They also distinguish three objects that should not be conflated: $E/(C)$ has coefficient $a_p$; $E/\operatorname{Ann}(C)$ has coefficient $r_p$; and $\operatorname{Ann}(C)/(C)$ has coefficient $h_p$.

Define a formal polynomial $B_{N,q}(t)=\sum_j b_jt^j$ by

\[
b_j=
\begin{cases}
\displaystyle\sum_{k\ge0}(-1)^k\binom N{j-kq},&j\le (N+q)/2,\\[4pt]
\displaystyle\sum_{k\ge1}(-1)^{k+1}\binom N{j+kq},&j>(N+q)/2.
\end{cases}
\]

Here and below binomial coefficients outside their usual range vanish. This is the uncorrected $B(t)$ of [Lundqvist–Nicklasson, Corollary 3.3](https://arxiv.org/html/1803.03563v1#S3). The following equivalences are direct deductions from the baseline identity, rank duality, and the exact Euler-index statement:

* For even $N$, GCW holds for a form $C$ if and only if $A_C=B_{N,q}$.
* For odd $N$, GCW holds for $C$ if and only if

    \[
    A_C=B_{N,q}+\varepsilon t^{(N+q)/2}
    \]

    for some nonnegative integer $\varepsilon$. The cohomology contribution of this one quotient coefficient is exactly

    \[
    \varepsilon\bigl(t^{(N-q)/2}+t^{(N+q)/2}\bigr).
    \]

For completeness, exactness below $(N-q)/2$ recursively gives the lower formula for $b_j$. The identity

\[
a_j=\binom Nj-\binom N{j-q}+a_{N+q-j}
\]

then gives the upper formula. At odd $N$ the only undetermined quotient degree is $j=(N+q)/2$. Conversely, substituting these polynomials into the displayed quotient/cohomology identity leaves cohomology precisely in the closed window. Thus the all-dimensional RC objective is equivalent to realizing $B_{N,q}$ generically for every even $N$, while complete attainment of the proposed odd-dimensional Hilbert series additionally minimizes the allowed endpoint multiplicity. Fixed odd-dimensional RC alone imposes less than the second bullet.

There is also an exact diagnostic for a possible refutation. If $p$ is the first degree with cohomology and $p<(N-q)/2$, then

\[
a_j=b_j\quad(j<p+q),\qquad a_{p+q}=b_{p+q}+h_p.
\]

A first generic quotient excess strictly before $(N+q)/2$ is the relevant failure of lower exactness. An excess only at the odd central quotient degree is compatible with GCW.

## Primary theorem scope

| Source | What the inspected statement supplies |
| --- | --- |
| [Lundqvist–Nicklasson, Theorem 3.1, Corollary 3.2–3.3, Remark 3.4, Question 6.1](https://arxiv.org/html/1803.03563v1) | A lexicographic lower bound, with a possible single endpoint parity correction. Equality remains a question: “Is the bound in Corollary 3.3 equal to the minimal Hilbert series, except when $n=9$ and $d=3$?” A lower bound supplies no matching upper bound. |
| [Moreno-Socías–Snellman, Theorem 5.3 and Conjecture 6.1–6.2](https://arxiv.org/html/math/0007089v3) | The uniform principal-ideal Hilbert-series theorem concerns even degree. The two odd-degree statements are conjectures, with the first subsequently refuted. The even theorem does not concern the square-zero differential used in RC. |
| [Marchesi–Miró-Roig, Question 6.3 and Remark 6.4](https://arxiv.org/html/2501.15635v2#S6) | General contraction ranks are still posed as a question and related to the principal-ideal problem. The recalled $N=9,q=3$ kernel defect is the known middle defect. The current arXiv record remains v2, dated 13 September 2025. |
| [Fröberg–Löfwall, Theorem 2.11–2.12](https://arxiv.org/html/2504.13591v3) | The current version is v3, dated 19 July 2026. These are genericity/openness results, without an odd exterior principal-ideal formula. The older audit's v2 theorem numbering should not be transferred to v3. |
| [Boij–Lundqvist, Corollary 5.6](https://arxiv.org/html/2608.22823v1#S5) | A Hilbert series for two generic quadrics in even exterior dimension. Section 5 supplies the quadratic hypothesis. This is a different presentation type. |
| [Nguyen, Theorem 1.1 and its proof](https://arxiv.org/html/1406.0489v1#S1) | The substantive classification says a nonzero quadratic exterior hypersurface is Koszul exactly when the defining quadric is a product of linear forms. Standard Koszulness cannot supply odd-degree $q\ge3$ concentration: the quotient already has a minimal defining relation of degree $q$. |

The older generic exceptions do not alter this conclusion. The $(21,11)$ rank-parity defect occurs at $p=5=(21-11)/2$. At $(9,3)$ the kernel dimension is four, but the incoming boundary has dimension one, leaving $h_3=3$. Both are allowed endpoints. These source facts are established in [Lundqvist–Nicklasson, Section 5 and Proposition 4.4](https://arxiv.org/html/1803.03563v1). Neither is a nonzero-index failure.

Independently, at odd $N$ put $m=(N-q)/2$. The critical pairing is alternating when $m$ is odd. Under lower exactness,

\[
r_m=\sum_{j\ge0}(-1)^j\binom N{m-jq}-\varepsilon.
\]

Evenness of $r_m$ restricts $\varepsilon$ modulo two. It does not move cohomology outside the closed window. A structured example with additional lower cohomology likewise does not give a generic rank upper bound.

## New convex-hull source

[Snellman, arXiv:2609.23605v1, Theorem 39](https://arxiv.org/html/2609.23605v1#S8), dated 20 September 2026, describes a convex hull for quotients by proper monomial submodules. At rank one, [Corollary 16](https://arxiv.org/html/2609.23605v1#S5) gives exactly

\[
a_0=1,\qquad
1=\frac{a_1}{N}\ge\frac{a_2}{\binom N2}\ge\cdots\ge a_N\ge0.
\]

Passing to an initial ideal extends this necessary condition to every graded ideal with no linear generators, including $(C)$ for $q\ge3$. In rank language,

\[
\frac{r_{k-q}}{\binom Nk}\le
\frac{r_{k+1-q}}{\binom N{k+1}}.
\]

Applying the permissive version to $E/\operatorname{Ann}(C)$ gives the equivalent normalized-rank chain, by rank duality. The source concerns a convex hull: it supplies neither lattice-point realizability nor a principal-ideal realization. This is a necessary quotient-Hilbert-function condition, not an additional generic odd-form theorem.

For an independent analytical check of this condition on the formal profile, when both $b_i,b_{i+1}$ use the lower formula, direct binomial algebra gives

\[
(N-i)b_i-(i+1)b_{i+1}
=q\sum_{j\ge1}(-1)^{j+1}j\binom{N+1}{i+1-jq}.
\]

The right side has weighted alternating terms, which need not decrease termwise as $N$ grows. Pairing consecutive terms without further justification is not a proof of its nonnegativity.

The separate [quantum exterior Hilbert-function realization](quantum-exterior-hilbert-realization.md) now has a **PASS complete source-bound audit**. Its frozen source hash is `84b10d789612a4265095d65a16dd10f242747dcad5240991bbcec9463e59a477`; the [review against that exact source](quantum-exterior-hilbert-realization-review.md) is complete. The argument constructs, for every even $N\ge q$ and odd $q\ge3$, an ordinary exterior monomial ideal $J$ with

\[
\operatorname{Hilb}(E_N/J,t)=B_{N,q}(t).
\]

It identifies the root-of-unity comparison differential with left multiplication in a quantum exterior algebra, then transfers the leading supports of its principal right ideal to an ordinary exterior monomial ideal. Consequently the formal even-dimensional RC quotient satisfies the full exterior Kruskal–Katona restrictions and hence Snellman's convex-hull inequalities uniformly. This is stronger than checking the displayed weighted-binomial inequality separately.

The limitation is essential: this realizes a quotient by an arbitrary homogeneous ideal, not an ordinary principal odd-form ideal. For $N\ge q+3$, the resulting Hilbert function forces any monomial realization to have one degree-$q$ generator and exactly $q$ additional minimal generators in degree $q+1$. Moreover, $c^2=0$ in the quantum algebra does not by itself make the right ideal $cA_\omega$ square-zero. The quantum transfer alone therefore does not establish simultaneous square-zero-ideal or top-wedge-pairing structure.

A subsequent [lex-ideal strengthening](square-zero-lex-hilbert-realization.md), with its own [complete PASS review](square-zero-lex-hilbert-realization-review.md), does realize that additional structure: lexification and formal complementary-rank inequalities give an ordinary square-zero ideal $L$, its actual annihilator, and $\operatorname{Ann}(L)/L$ with the exact formal RC profile and top pairing. It also realizes a self-dual degree-$q$ linear differential with those image and kernel ideals. Principality and anticommutation with all linear wedge operators remain absent. Principal-specific numerical, Betti, and lifting constraints are consequently still possible obstruction mechanisms.

## Remaining uniform input

The inspected principal-ideal literature does not bypass the missing realization step. Its strict annihilator equality below $(N-q)/2$ is the target itself. A useful new theorem would have to impose additional structure specific to one actual odd exterior generator, produce a uniform realizing form, or force a generic quotient excess in a forbidden degree. Openness, a lower bound, even-degree Lefschetz theory, and ordinary quotient-Hilbert-function conditions do not supply that step by themselves.
