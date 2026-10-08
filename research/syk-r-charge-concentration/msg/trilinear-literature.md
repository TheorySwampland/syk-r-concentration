# Trilinear kernel literature

Date: 2026-10-06. Scope: primary-source statements about contraction kernels of a fixed alternating three-form, with an applicability check for the exterior-volume tensor. This is a bounded literature investigation, not a novelty claim or a proof of an endpoint bound.

Let \(W\) have complex dimension \(M\), let \(\omega\in\Lambda^3W^*\), and set

\[
A_x(u,v)=\omega(x,u,v),\qquad K_x=\ker A_x.
\]

Write \(r\) for the largest contraction rank, \(k=M-r\), and \(\Omega=\{x:\operatorname{rank}A_x=r\}\). Here “regular” means membership in \(\Omega\); it does not mean injectivity of any lower exterior multiplication map.

The exterior case is

\[
W=\Lambda^qV,\qquad \dim V=3q,\qquad
\omega(x,y,z)=[x\wedge y\wedge z]_{\mathrm{top}},\qquad q\ge3\text{ odd}.
\]

The [kernel geometry note](kernel-geometry-progress.md), [leaf regularity test](kernel-leaf-regularity-test.md), and [upstream commuting-operator argument](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-commuting-kernel-operators.md) were read. In particular, pairwise wedge-zero generic kernels, linear kernel fibers, commuting symplectic-self-adjoint quotient operators, and their hyperplane rank-drop arrangement are existing inputs here. No literature analogy below upgrades maximal endpoint rank and the lower gap to complete leaf regularity; that implication already has an actual cubic counterexample.

## Applicable maximal-rank theorem

Gow's Theorem 1 concerns a linear space \(\mathcal M\) of bilinear forms over a field \(F\), a member \(f\) of maximal rank \(r\), and \(|F|\ge r+1\). Every \(g\in\mathcal M\) vanishes on \(\operatorname{rad}_L(f)\times\operatorname{rad}_R(f)\). Constant rank of the entire space is **not** assumed. Lemma 2 further says that if \(\mathcal M_u=\{f:u\in\operatorname{rad}_L f\}\) contains a maximal-rank member, then \(\dim\mathcal M_u\ge\dim\mathcal M-r\); equality makes the right radicals of its maximal-rank members identical. [Gow, *Connections between rank and dimension for subspaces of bilinear forms*, Theorem 1 and Lemma 2, pp. 3–4](https://arxiv.org/pdf/1801.07529).

Apply this to \(\mathcal M=\{A_x:x\in W\}\). Over \(\mathbf C\), the field-size condition is automatic, and

\[
\omega(W,K_x,K_x)=0\qquad(x\in\Omega).
\]

In the exterior realization, perfect top pairing turns this into \(K_x\wedge K_x=0\). Hence \(y\in K_x\) implies \(K_x\subseteq K_y\), with equality if \(y\in\Omega\). These recover accepted structural facts and supply primary-source provenance; they do not bound \(k\) sharply.

## Singular-line bound and its limitation

Draisma–Shaw call \(U\subset W\) 2-singular when \(\omega(U,U,W)=0\), and call \(\omega\) nondegenerate when \(x\mapsto A_x\) is injective. For such a form, Theorem 4.1 gives

\[
\dim U\le\binom{M-\dim U}{2}.
\]

For odd \(M\ge5\), Theorem 3.2 says that the union of singular lines is either all of \(W\) or a hypersurface of degree \((M-3)/2\). Remark 3.3(5) discusses simple Lie algebras with the Cartan three-form \(\omega(x,y,z)=\kappa([x,y],z)\): their contraction kernels are centralizers, so the generic kernel dimension is the Lie rank, despite nondegeneracy and indecomposability with respect to direct-sum decompositions. [Draisma–Shaw, *The singular lines of alternating three-forms*, LAA 433 (2010), 690–697, Theorems 3.2 and 4.1 and Remark 3.3](https://arxiv.org/pdf/0909.5676).

The exterior tensor is nondegenerate in this sense: a nonzero coefficient of a \(q\)-form can be completed by two disjoint \(q\)-monomials to a nonzero top coefficient. Consequently the bound applies to \(U=K_x\), giving

\[
k\le\binom r2,\qquad M\le\binom{r+1}{2}.
\]

This is far weaker than the existing exterior-shadow estimate \(r\ge\binom{2q}{q}\). The odd-dimensional polynomial detects existence of a second independent vector in \(K_x\): it is identically zero whenever the generic \(k\ge3\). In that case it does not describe the proper locus where rank drops below the actual generic rank. The Lie example also rules out inferring uniformly tiny kernels from radical-freeness or indecomposability alone.

## Congruence theorem and the fixed-tensor issue

De Poi–Faenzi–Mezzetti–Ranestad study

\[
X_\omega=\{\ell\in\operatorname{Gr}(2,W):\omega(\Lambda^2\ell,W)=0\}.
\]

For a **general** three-form with \(M\ge7\), a range containing every exterior case here, Theorems 3.4 and 3.8 give a smooth variety of dimension \(M-2\), obtained as the zero locus of a section of \(Q^*(1)\). Their condition (GC4) is precisely this expected dimension; (GC5) additionally requires smoothness. Condition (GC2), injectivity of \(x\mapsto A_x\), is weaker. Proposition 4.4, again for a general form, describes the rank strata and the corresponding stars of singular lines. [De Poi–Faenzi–Mezzetti–Ranestad, *Fano congruences of index 3 and alternating 3-forms*, AIF 67 (2017), 2099–2165, Definition 2.9, Theorems 3.4 and 3.8, Definition 3.5, Proposition 4.4](https://aif.centre-mersenne.org/item/10.5802/aif.3131.pdf).

Here is a direct applicability test, independent of the generic-form theorem. Suppose \(k\ge2\). Singular lines through a regular point \([x]\) are parametrized by

\[
\mathbf P(K_x/\mathbf Cx)\cong\mathbf P^{k-2}.
\]

The incidence of such lines with their regular points therefore has dimension \(M+k-3\). Its fibers over lines are nonempty open subsets of \(\mathbf P^1\), so the locus of singular lines meeting \(\mathbf P(\Omega)\) has dimension

\[
\boxed{\dim X_\omega^{\mathrm{reg}}=M+k-4.}
\]

Thus, if \(k>2\), the expected-dimension hypothesis already fails. At the accepted cubic exterior endpoint, \(M=84\) and \(k=4\), this locus has dimension \(84\), whereas a congruence would have dimension \(82\). This is a concrete obstruction to applying the general-form conclusion to the fixed exterior tensor.

When \(k=1\), no singular line passes through a regular point, so the displayed incidence calculation has an empty domain and must not be used. When \(k=2\), it gives the expected dimension only for the component meeting the regular locus; it does not exclude larger components supported over special points. A generic \(B\in W\) varies the contraction point of one fixed \(\omega\), not the tensor \(\omega\) through a generic subset of \(\Lambda^3W^*\).

## Constant-rank theorem and a valid codimension consequence

Graham's Theorem 1.3 applies to a rank-\(M\) vector bundle \(E\) on a complex projective scheme \(X\), equipped with an \(L\)-valued alternating form of constant positive rank \(r\), under the ampleness hypothesis \(\Lambda^2E^*\otimes L\) ample. It gives \(\dim X\le2(M-r)\). Corollary 1.2 specializes to a vector space \(\mathcal A\) of alternating \(M\times M\) matrices whose **every nonzero** member has rank \(r\):

\[
\dim\mathcal A\le2(M-r)+1.
\]

[Graham, *Nonemptiness of skew-symmetric degeneracy loci*, Asian J. Math. 9 (2005), Theorem 1.3 and Corollary 1.2](https://arxiv.org/pdf/math/0305221).

The whole contraction family cannot be treated as constant rank merely because its rank is constant on \(\Omega\). Nevertheless, assume \(x\mapsto A_x\) is injective and the projective rank-drop locus

\[
D=\{[x]\in\mathbf P(W):\operatorname{rank}A_x<r\}
\]

is nonempty of codimension \(\delta\). A general \(\mathbf P^{\delta-1}\) misses \(D\), giving a \(\delta\)-dimensional vector space of constant-rank matrices. Graham then yields the valid consequence

\[
\boxed{\operatorname{codim}D\le2k+1.}
\]

This is an **upper** bound on codimension. It supplies neither the lower codimension estimates needed by the bad-leaf incidence argument nor an upper bound on \(k\). Restricting instead to a line in \(\mathbf P(K_x)\) does not produce a constant maximal-rank pencil: the already known positive-degree quotient Pfaffian has zeros on every such projective line.

## Trisymplectic terminology and obstruction

Jardim–Verbitsky's Definition 3.1 concerns a three-dimensional space \(\mathcal T\) of alternating forms on an even-dimensional complex vector space \(U\). A weakly trisymplectic structure contains a nondegenerate form and every nonzero degenerate member has rank \(\dim U/2\). A trisymplectic structure additionally has its degenerate set contained in a nondegenerate quadric in \(\mathcal T\), equivalently a smooth conic projectively. [Jardim–Verbitsky, *Trihyperkähler reduction and instanton bundles on* \(\mathbf{CP}^3\), Definition 3.1, p. 12](https://arxiv.org/pdf/1103.4431).

The full contraction family on \(W\) has no nondegenerate member, since \(x\in K_x\). Nor does passing to the natural regular-kernel quotient yield this structure. Assume \(k\ge3\), fix \(x\in\Omega\), put \(U=W/K_x\), and take a three-dimensional \(E\subset K_x\) containing \(x\). In the exterior case its induced forms on \(U\) are linearly independent: \(\overline A_\alpha=0\) implies \(A_\alpha=0\), since \(K_x\subseteq\ker A_\alpha\), and injectivity of contraction then gives \(\alpha=0\). The accepted commuting-operator factorization gives

\[
\operatorname{Pf}(\overline A_\alpha)
=c\prod_j\lambda_j(\alpha)^{m_j},\qquad
\lambda_j(x)=1,\quad m_j>0.
\]

Thus the degenerate set in \(\mathbf P(E)\) contains a projective line, and is a finite union of lines. It cannot lie in a smooth conic. This is a direct deduction from the existing factorization and the cited definition: the natural family is not trisymplectic in this sense. No conclusion about all possible auxiliary quotients or weaker structures is intended.

## Research consequence

The most directly applicable literature supports the existing square-zero and linear-fiber geometry. It adds a weak 2-singular dimension bound and the conditional upper bound \(\operatorname{codim}D\le2k+1\). General-form congruence results do not supply genericity of the fixed exterior tensor, and standard trisymplectic theory is incompatible with its natural quotient family. None of these sources proves \(k\le q+1\), controls the large-jump lower-singular reachable locus, or establishes complete lower regularity on every nonzero member of a generic kernel.

An independent scope review by `/root/critical_pfaffian/trilinear_literature/constant_rank` checked the three displayed geometric deductions and the relevant source hypotheses. The review passed after making the restrictions \(q\ge3\) and \(k\ge3\) explicit and spelling out injectivity of the induced quotient family. No finite rank search or new computation was used.
