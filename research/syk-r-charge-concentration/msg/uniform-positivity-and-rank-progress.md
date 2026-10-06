# Uniform positivity and rank progress

Date: 2026-10-06. This note studies a uniform positivity or noncommutative-rank route to the fixed RC conjecture. The RC applications concern odd $q\geq3$; the raw matrix-space theorem has a wider stated domain. It records exact analytic obstructions and a relation-preserving reduction. No numerical rank search, certificate replay, input edit, or new RC parameter claim is made. The Markdown style skill is applied.

## Result

Three uniform statements delimit the proposed route.

* The raw exterior multiplication matrix space has full noncommutative rank in every degree. A direct trace identity proves a stronger normalized expansion inequality for every subspace. For odd degree, this full rank coexists with the compulsory scalar boundary kernel, including the first unresolved boundary at $N=3q+1$.
* Two successive maps of the universal odd exterior complex cannot both be entrywise nonnegative in coefficient-independent real bases on a full-dimensional real-open coefficient set. This includes arbitrary fixed basis changes and simultaneous subtraction-free path models.
* Coefficients obtained as principal Pfaffians with one fixed odd auxiliary set produce zero or an odd form with a linear factor. At $N=3q+1$, at least $q+1$ such Gaussian summands are necessary for strict-lower exactness, even allowing their border closure.

The first statement is proved below. The complete companion proofs are [whole-complex positivity obstruction](whole-complex-positivity-obstruction.md) and [Gaussian Pfaffian factor reduction](gaussian-pfaffian-factor-reduction.md). These statements do not exclude a positive determinant on a coefficient-dependent boundary quotient or a sufficiently rich non-Gaussian coefficient family. They do show why unrestricted noncommutative rank, simultaneous fixed-basis positivity, and a single Gaussian Pfaffian family do not supply the desired scalar rank.

## Exterior matrix space

Let $V=\mathbb C^N$ with its standard Hermitian inner product, and let $q\geq1$ and $0\leq p\leq N-q$. Set

$$
U=\Lambda^pV,\qquad W=\Lambda^{p+q}V,
\qquad u=\binom Np,\qquad w=\binom N{p+q}.
$$

For each increasing $q$-set $S\subseteq[N]$, define

$$
A_S:U\longrightarrow W,\qquad A_S(v)=e_S\wedge v.
$$

Write $\mathcal A=\operatorname{span}_{\mathbb C}\{A_S\}$. The actual exterior map associated with a scalar coefficient vector is

$$
A(C)=\sum_{|S|=q}c_SA_S,\qquad C=\sum_{|S|=q}c_Se_S.
\tag{1}
$$

The raw noncommutative pencil instead regards the coefficients in (1) as free noncommuting indeterminates. This changes the coefficient algebra; it is not a statement about an individual exterior form.

## Exact normalization

In the orthonormal exterior monomial bases,

$$
\sum_{|S|=q}A_S^*A_S=aI_U,
\qquad
\sum_{|S|=q}A_SA_S^*=bI_W,
\tag{2}
$$

where

$$
a=\binom{N-p}{q},\qquad b=\binom{p+q}{q},
\qquad au=bw.
\tag{3}
$$

Indeed, $A_S^*A_S$ is the orthogonal projection onto the monomials whose support is disjoint from $S$. Each $p$-set is disjoint from exactly $a$ choices of $S$. Likewise, $A_SA_S^*$ is the projection onto the $(p+q)$-monomials containing $S$, and each target support contains exactly $b$ choices. This proves both identities without a representation-theoretic assumption.

Let $E\subseteq U$ be any complex subspace and put

$$
F=\mathcal A E=\sum_{|S|=q}A_SE\subseteq W.
$$

If $P_E$ denotes its orthogonal projection, the positive semidefinite operator

$$
M_E=\sum_{|S|=q}A_SP_EA_S^*
$$

satisfies

$$
0\leq M_E\leq bI_W,
\qquad \operatorname{im}M_E\subseteq F,
\qquad
\operatorname{tr}M_E=a\dim E.
$$

The trace identity follows by cyclicity and the first equation in (2). Its eigenvalues are at most $b$ and at most $\dim F$ of them are nonzero. Consequently

$$
\boxed{\quad
\dim(\mathcal A E)\geq\frac{a}{b}\dim E
=\frac{w}{u}\dim E
\quad}
\tag{4}
$$

for every $E\subseteq U$. Applying the same argument to the adjoint matrix space gives

$$
\dim(\mathcal A^*F)\geq\frac{u}{w}\dim F
\qquad(F\subseteq W).
\tag{5}
$$

These are inequalities for all subspaces, rather than just coordinate subspaces or a common-kernel calculation.

## Full noncommutative rank

The raw pencil in (1) has

$$
\operatorname{ncrk}\mathcal A=\min(u,w).
\tag{6}
$$

For clarity, the only external rank input is the rectangular linear-pencil criterion of [Fortin and Reutenauer, Theorem 1, page 4](https://www.mat.univie.ac.at/~slc/s/s52reut.pdf): rank at most $r<\min(u,w)$ over the free field is equivalent to a constant change of row and column bases exposing a zero rectangle of size $(w-i)\times(u-j)$ with $i+j=r$.

Suppose first that $w\geq u$. Such a rectangle produces subspaces $E\subseteq U$ and $F\subseteq W$ with

$$
\dim E=u-j,\qquad \dim F=i,\qquad
\mathcal AE\subseteq F,
\qquad i+j<u.
$$

It follows that $\dim\mathcal AE<\dim E$, contradicting (4). If $u\geq w$, the adjoint zero rectangle gives the corresponding contradiction to (5). This proves (6). Equivalently, for $p\leq(N-q)/2$, equation (4) excludes every shrunk subspace of the raw source.

The theorem holds for every positive $q$; the oddness condition enters when one compares the raw pencil with a differential.

## Scalar boundary gap

Now assume $q$ is odd. Write $\mu_C$ for multiplication on the full exterior algebra, whose degree-$p$ component is (1). The scalar coefficients commute, so

$$
\mu_C^2=\mu_{C\wedge C}=0.
$$

At exterior degree $p\geq q$, this is the actual complex relation

$$
\operatorname{im}\bigl(\mu_C:\Lambda^{p-q}V\longrightarrow\Lambda^pV\bigr)
\subseteq\ker\bigl(\mu_C:\Lambda^pV\longrightarrow\Lambda^{p+q}V\bigr).
\tag{7}
$$

For $C\neq0$ and $p\leq N$, the image on the left is nonzero: choose a nonzero coefficient of $C$ and extend its $q$-set by a disjoint $(p-q)$-set. The resulting $p$-coefficient of the product cannot cancel.

Thus throughout $q\leq p\leq(N-q)/2$, the raw pencil has full noncommutative column rank while every scalar specialization has a nonzero kernel. At the first boundary,

$$
N=3q+1,\qquad p=q,
$$

the statement is particularly sharp:

$$
\operatorname{ncrk}\mathcal A=\binom{3q+1}{q},
\qquad
\operatorname{crk}\mathcal A\leq\binom{3q+1}{q}-1.
\tag{8}
$$

The second inequality holds at $C=0$ as well. Strict-lower exactness in this degree asks whether the generic scalar kernel is exactly $\mathbb CC$; it does not ask for the raw full column rank in (6). Therefore neither the trace expansion nor the resulting noncommutative rank can distinguish the desired exactness from an additional scalar homology class.

There is also no nontrivial coefficient-independent linear quotient that removes this moving boundary for every $C$ in an open set: a linear map killing all such $C$ kills their span, which is all of $\Lambda^qV$. The companion positivity note gives the legitimate rational quotient chart and states precisely which positive models remain possible there.

## Relation-preserving substitution

There is an exact algebraic way to retain the missing condition. Fix any total order on the $q$-sets. For disjoint $S,T$, define

$$
e_Se_T=\epsilon(S,T)e_{S\cup T},\qquad \epsilon(S,T)\in\{1,-1\}.
$$

Let $X_S\in\operatorname{Mat}_d(\mathbb C)$ be arbitrary coefficient matrices, and define on the entire exterior algebra

$$
\mathcal D_X=\sum_{|S|=q}\mu_{e_S}\otimes X_S.
$$

Since $q$ is odd, pairing the two orders of every disjoint pair gives

$$
\mathcal D_X^2
=\sum_{|K|=2q}\mu_{e_K}\otimes R_K(X),
\tag{9}
$$

where

$$
R_K(X)=
\sum_{\substack{S\sqcup T=K\\|S|=|T|=q\\S<T}}
\epsilon(S,T)[X_S,X_T].
\tag{10}
$$

Consequently

$$
\boxed{\quad
\mathcal D_X^2=0
\ \Longleftrightarrow\
R_K(X)=0\text{ for every }K\in\binom{[N]}{2q}.
\quad}
\tag{11}
$$

Necessity already follows by applying (9) in exterior degree zero, where the $e_K$ are linearly independent. Sufficiency follows from (9) in all degrees. Pairwise commuting coefficient matrices satisfy (10); they are not asserted to be the only solutions.

Equivalently, the coefficient algebra for a universal matrix-valued odd exterior differential is the explicit quadratic quotient

$$
\mathscr R_{N,q}
=\mathbb C\langle x_S:|S|=q\rangle/
\bigl(R_K(x):|K|=2q\bigr).
\tag{12}
$$

Every scalar coefficient vector gives a one-dimensional representation of (12). Unrestricted free substitutions used by (6) need not give representations of this quotient.

For any relation-preserving $d$-dimensional substitution, the actual incoming and outgoing matrices obey

$$
\operatorname{rank}\mathcal D_{X,p}
\leq d\binom Np-\operatorname{rank}\mathcal D_{X,p-q}.
\tag{13}
$$

In particular, if $p=q$ and the stacked column $\mathcal D_{X,0}$ has rank $d$, then

$$
\operatorname{rank}\mathcal D_{X,q}
\leq d\left(\binom Nq-1\right).
\tag{14}
$$

For example, one invertible coefficient matrix $X_S$ guarantees that incoming rank. Thus an amplification that retains the quadratic relations also retains the corresponding boundary deficit. Equation (14) follows directly from the complex, independently of any conjectural rank theorem for (12).

This supplies the precise relation-preserving problem for a quiver or semi-invariant approach: it must prove exactness beyond the incoming image on the relation locus (11), and must provide a valid implication back to the scalar coefficient family. Neither a free noncommutative full-rank certificate nor a rank witness at an unrelated representation supplies that implication.

## Positivity scope

The [fixed-basis obstruction](whole-complex-positivity-obstruction.md) uses the elementary fact that if nonnegative matrices $B,A$ satisfy $BA=0$, then an intermediate index cannot carry both a nonzero incoming row of $A$ and a nonzero outgoing column of $B$. On a full-dimensional coefficient-open set, the first differential can be chosen with all coordinates strictly positive, forcing the second differential to vanish. This contradicts nonzero exterior multiplication when $N\geq2q$.

The [Gaussian reduction](gaussian-pfaffian-factor-reduction.md) instead treats a concrete coefficient family. For a skew matrix on the union of the physical labels and a fixed odd auxiliary set, eliminating the invertible part of the auxiliary block leaves its odd-dimensional radical. Extracting those radical variables forces linear physical factors. Its homogeneous degree-$q$ coefficient is therefore

$$
C=\gamma\,\ell_1\cdots\ell_r\,
\frac{\omega^{(q-r)/2}}{((q-r)/2)!},
\qquad r\geq1\text{ odd},
\tag{15}
$$

or zero. The companion proves (15), including a strictly positive coefficient example, the zero cases, and the $q+1$ summand lower bound at $N=3q+1$.

These are obstructions to specified constructions, not a universal obstruction to a scalar maximal minor. The surviving exact target is a boundary-quotient determinant with the actual shared coefficients, or a uniform scalar witness to exactness on the quadratic relation locus. This note does not construct either one.

## Provenance

The baseline and current route map were read, along with the relevant color/sign reports and the archived warnings about noncommutative port rank. The normalized raw exterior-space calculation here is distinct from those coefficient spaces acting on previously constructed cohomology. It does not replace their physical amplification or port constraints.

The matrix-space trace calculation received an independent analytic component check from the matching-probe contributor. The two companion sources contain their own proofs and component-audit provenance. A fresh uninvolved whole-source review remains required before promotion.

The companion source bytes used here are fixed by:

| Source | SHA-256 |
| --- | --- |
| `whole-complex-positivity-obstruction.md` | `d018bcf3c16b207e5b1d14869913cf78ce094644ea9a3d9dd1fc4c8147f3185d` |
| `gaussian-pfaffian-factor-reduction.md` | `878cec7bf807e1abc9a9486aa05c34652f0456a797649bfb4578b4a396849043` |
