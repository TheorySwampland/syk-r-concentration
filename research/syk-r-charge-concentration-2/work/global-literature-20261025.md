# Cohomological strength and the moving-window obstruction

Date: 2026-10-25. Author: Lacia research team. Status: direct theoretical deduction using a published bounded-strength theorem; not independently reviewed. The unit entry, exact RC statement, and input authority record were read in full. No finite-instance enumeration or numerical rank calculation was performed. This note proves a statement about every coefficient in every dimension, but does not add an RC parameter range.

## Statement

Fix an odd integer $q\ge3$. For a finite-dimensional complex vector space $V$ and $C\in\Lambda^qV$, define

\[
\mu_q(C)=\min\{j:H_C^j\ne0\}.
\]

The minimum is finite, as proved below. Define exterior strength by

\[
\operatorname{str}(C)=\min\left\{r:C=\sum_{i=1}^r A_iB_i,
\quad A_i\in\Lambda^{a_i}V,
\quad B_i\in\Lambda^{q-a_i}V,
\quad 1\le a_i<q\right\}.
\]

This allows every positive degree split and concerns the coefficient $C$, rather than a cycle or a balanced-factor decomposition of a cycle.

**Theorem.** For every integer $p\ge0$, put

\[
m=q(p+1),\qquad
B(q,p)=m+\sum_{i=1}^{(q-1)/2}\binom{m}{q-i}.
\tag{1}
\]

For every finite-dimensional $V$ and every $C\in\Lambda^qV$,

\[
\boxed{\quad \mu_q(C)\le p\quad\Longrightarrow\quad
\operatorname{str}(C)\le B(q,p).\quad}
\tag{2}
\]

Equivalently, coefficient strength greater than $B(q,p)$ forces actual vanishing $H_C^j=0$ for every $0\le j\le p$. This statement requires no genericity assumption on $C$.

The proof applies [Bik–Draisma–Eggermont, Theorem 9 and Remark 29](https://arxiv.org/html/1805.01816v2#S3.SS10) to a low-cohomology locus. Their theorem says that a proper closed subfunctor of $\Lambda^q$ consists of forms of bounded exterior strength. Their explicit bound is $m+\sum_{i=1}^{\lfloor q/2\rfloor}\binom m{q-i}$ whenever the subfunctor is already proper on an $m$-dimensional space. The new input here is that the low-cohomology locus is such a subfunctor, including in degrees with incoming boundaries.

## Specialization lemma

Let $V=U\oplus\mathbb Ce$ and write

\[
C=\beta+e\gamma,
\qquad \beta\in\Lambda^qU,
\qquad \gamma\in\Lambda^{q-1}U.
\]

Every degree-$j$ element is $a+eb$, where $a\in\Lambda^jU$ and $b\in\Lambda^{j-1}U$. Since $q$ is odd,

\[
C(a+eb)=\beta a+e(\gamma a-\beta b).
\tag{3}
\]

There is therefore an exact sequence of degree-$q$ complexes whose subcomplex is $e\Lambda U$, with differential $-\beta\wedge-$, and whose quotient is $(\Lambda U,\beta\wedge-)$.

In particular,

\[
H_C^j\ne0\quad\Longrightarrow\quad
H_\beta^j\ne0\ \text{or}\ H_\beta^{j-1}\ne0.
\tag{4}
\]

A direct cycle proof keeps track of the incoming image. Suppose both groups on the right vanish, and let $a+eb$ be a $C$-cycle. Write $a=\beta u$. Subtracting the boundary $Cu$ gives $e(b-\gamma u)$. Equation (3) implies $\beta(b-\gamma u)=0$, so $b-\gamma u=\beta v$. The remaining cycle is the boundary $-C(ev)$. This also works at the degree endpoints by taking all exterior powers of negative degree to be zero.

Thus quotienting by a line cannot increase $\mu_q$:

\[
\mu_q(C\bmod\mathbb Ce)\le\mu_q(C).
\tag{5}
\]

For an inclusion $U\hookrightarrow U\oplus T$ and a coefficient $\beta\in\Lambda^qU$, the spectator factor has zero differential, so

\[
H_\beta^j(\Lambda(U\oplus T))
\cong\bigoplus_{i\ge0}H_\beta^{j-i}(\Lambda U)\otimes\Lambda^iT,
\qquad
\mu_q(\beta\text{ on }U\oplus T)=\mu_q(\beta\text{ on }U).
\tag{6}
\]

Every linear map is a quotient followed by an inclusion, and every quotient is a composite of line quotients. Consequently,

\[
\boxed{\quad
\mu_q((\Lambda^q\phi)C)\le\mu_q(C)
\quad\text{for every linear map }\phi:V\to W.
\quad}
\tag{7}
\]

This is a statement about the least nonzero cohomology degree, rather than preservation of a chosen class under a chosen quotient.

## Closed subfunctor

Set

\[
X_{q,p}(V)=\{C\in\Lambda^qV:\mu_q(C)\le p\}.
\tag{8}
\]

Equation (7) proves stability under every linear map. For closedness, write $d_j(C):\Lambda^jV\to\Lambda^{j+q}V$. The relation $d_jd_{j-q}=0$ gives

\[
h_C^j=\dim\Lambda^jV-
\operatorname{rank}d_j(C)-\operatorname{rank}d_{j-q}(C).
\tag{9}
\]

The sum of ranks is the rank of the block diagonal matrix $d_j(C)\oplus d_{j-q}(C)$. Its entries are linear in $C$, so the condition $h_C^j\ge1$ is determinantal and closed. The locus (8) is the finite union of these closed loci for $0\le j\le p$. This proves that $X_{q,p}$ is a closed subfunctor of $\Lambda^q$.

It is proper for an elementary uniform reason. Let

\[
U=U_1\oplus\cdots\oplus U_{p+1},
\qquad \dim U_i=q,
\qquad C_*=\Omega_1+\cdots+\Omega_{p+1},
\tag{10}
\]

where $\Omega_i$ is a nonzero volume of $U_i$. The local complex $(\Lambda U_i,\Omega_i\wedge-)$ has cohomology exactly in degrees $1,\ldots,q-1$: its only nonzero differential is the isomorphism from degree zero to degree $q$. The total complex is the signed tensor product of these $p+1$ local complexes. The ordinary Künneth formula over $\mathbb C$ therefore gives

\[
\mu_q(C_*)=p+1.
\tag{11}
\]

Thus $X_{q,p}(U)\subsetneq\Lambda^qU$ with $\dim U=m=q(p+1)$. The bounded-strength theorem with the explicit bound in its Remark 29 proves (1)–(2).

More generally, any established coefficient witness in dimension $m_0$ with $H_C^j=0$ through degree $p$ replaces $m$ by $m_0$ in (1). This improvement is conditional only on that witness and requires no further uniformity in $V$.

## Consequence for the coefficient locus

For fixed $q,p$, the whole low-cohomology locus has bounded-strength geometry in every ambient dimension. For example, let

\[
D_q(N)=\max_{1\le a<q}
\left\{\binom Na+\binom N{q-a}-1\right\}.
\]

The product cone for one chosen split has dimension at most the sum of its two factor dimensions minus one, because reciprocal scaling of the nonzero factors fixes their product. There are only finitely many split sequences for a sum of $B(q,p)$ products. Consequently,

\[
\dim X_{q,p}(\mathbb C^N)
\le B(q,p)D_q(N)
=O_{q,p}(N^{q-1}).
\tag{12}
\]

The conclusion concerns actual strength even though a bounded-strength set need not be closed: the source theorem already bounds the strength of every point of the closed locus $X_{q,p}$. Equation (12) is a byproduct, not a claimed improvement over the unit's sharper restriction-based codimension estimates.

## Moving-window obstruction

The fixed-cutoff theorem does not become RC by substituting a central degree for $p$. There are two precise reasons.

First, for fixed $q$ the explicit bound (1) grows as

\[
B(q,p)=\Theta_q(p^{q-1}).
\tag{13}
\]

At the RC boundary $p\sim N/2$, it eventually exceeds the elementary universal bound $\operatorname{str}(C)\le N-q+1$. Thus the sufficient condition $\operatorname{str}(C)>B(q,p)$ becomes empty there. The fixed-degree theorem is valid for arbitrarily large $N$, but its available quantitative bound does not reach a degree proportional to $N$.

Second, taking a quotient-stable closure of the moving-window failure locus destroys all information. Define

\[
Y_q(V)=\{C\in\Lambda^qV:
H_C^j\ne0\text{ for some }2j<\dim V-q\}.
\tag{14}
\]

By top-wedge duality, this is also the locus of failure of the full closed-window support condition. This is a geometric locus of individual coefficients; it is not a claim that its generic point fills the full coefficient space.

**Proposition.** Any family of subsets of $\Lambda^q$ that contains every $Y_q(V)$ and is stable under linear quotients is the entire functor $\Lambda^q$.

To prove this, first note that $H_C\ne0$ for every $C$. If all cohomology vanished, the rank-counting identity from the exact problem statement would imply

\[
(1+t^q)\operatorname{Hilb}(\Lambda V/(C),t)=(1+t)^{\dim V}.
\tag{15}
\]

This is impossible: $1+t^q$ has a root different from $-1$, while $(1+t)^{\dim V}$ does not. Thus $b=\mu_q(C)$ is finite for every $C$.

For arbitrary $C\in\Lambda^qV$, adjoin a spectator space $T$ with

\[
\dim V+\dim T>2b+q.
\]

Equation (6) shows that $C$, regarded on $V\oplus T$, still has bottom cohomology in degree $b$. It therefore lies in $Y_q(V\oplus T)$. Quotienting out $T$ returns the original arbitrary coefficient $C$. This proves the proposition.

This obstruction applies to the proposed use of polynomial-functor strength theory, not to RC itself. The spectator coefficients are special witnesses used to prove the failure of functoriality; they are not generic counterexamples. A successful uniform argument through tensor strength must preserve additional dimension-sensitive information, rather than replace all central defects by a proper quotient-stable family.

## Source refresh

The source search on 2026-10-25 located a revision that postdates the input's 2026-10-08 baseline: [Chryssanthacopoulos–Vegh, arXiv:2608.12160v2](https://arxiv.org/abs/2608.12160v2), submitted 16 October 2026. [Appendix A.1](https://arxiv.org/html/2608.12160v2#A1.SS1) still states the rank formula as Conjecture A.1, and the walk/cohomology identification remains conditional. Its accompanying footnote explicitly relates the question to generic odd principal ideals and records that their Hilbert series remain unknown in general.

The new September–October 2026 papers [Snellman, Part I](https://arxiv.org/abs/2609.23605) and [Part II](https://arxiv.org/abs/2610.14985) describe convex hulls and counts of Hilbert functions for specified monomial exterior modules. Their stated results do not supply a principal odd-generator rank theorem. [Boij–Lundqvist, 2026](https://arxiv.org/html/2608.22823v1#S5) treats two generic quadratic exterior generators. These are distinct hypotheses from RC.

The stronger [Bik–Danelon–Draisma–Eggermont universality theorem, Theorem 2.5.2](https://pmc.ncbi.nlm.nih.gov/articles/PMC9054888/) would also yield a qualitative bounded-strength conclusion for (8). The older alternating-tensor theorem was used above because its Remark 29 provides the explicit constant in (1). The theorem and the moving-window obstruction are the substantive deductions of this note; the literature refresh alone neither proves nor refutes RC.
