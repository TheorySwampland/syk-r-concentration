# Uniform odd-product strength of square-zero exterior forms

Date: 2026-10-22. Author: Lacia research team. Status: theoretical deduction from a published structural theorem, not independently reviewed. The unit entry was read in full. No finite-parameter instance, rank calculation, or enumeration was performed.

For each fixed even exterior degree, square-zero forms have bounded odd-product strength independently of the ambient dimension. Moreover, for fixed even $p\ge4$, the locus without a linear factor has dimension of order $n^{p-2}$ as $n\to\infty$, whereas the linear-factor locus has dimension of order $n^{p-1}$. Consequently the latter is the unique largest irreducible component for all sufficiently large $n$, with no effective threshold supplied. These deductions establish no new RC range. They complement the local calculation in [square-zero-component-germ.md](square-zero-component-germ.md).

## Definition

Work over $\mathbb C$ and fix an even integer $p\ge2$. For a finite-dimensional vector space $V$, put

\[
Z_p(V)=\{\alpha\in\Lambda^pV:\alpha\wedge\alpha=0\}.
\]

Define the odd-product strength $S_{\mathrm{odd}}(\alpha)$ to be the least $r$ for which

\[
\alpha=\sum_{j=1}^r a_j\wedge b_j,
\qquad
a_j\in\Lambda^{e_j}V,\quad
b_j\in\Lambda^{p-e_j}V,
\qquad
e_j\in\{1,3,\ldots,p-1\}.
\tag{1}
\]

Both factors have odd degree. There is no requirement that the factors be decomposable, that their supports be small, or that their degrees be comparable.

**Proposition.** There is an integer $K(p)$ such that

\[
S_{\mathrm{odd}}(\alpha)\le K(p)
\quad\text{for every finite-dimensional }V\text{ and every }\alpha\in Z_p(V).
\tag{2}
\]

This is a consequence derived here, rather than a statement quoted from the source.

## Source

The input is Bik–Draisma–Eggermont–Snowden, [*The geometry of polynomial representations*, arXiv:2105.12621v2](https://arxiv.org/pdf/2105.12621v2), Proposition 5.6, printed page 21. It gives finitely many morphisms

\[
\phi_i:B_i\times\mathbb A^{\kappa_i}\longrightarrow X
\tag{3}
\]

jointly surjective on points over every extension field, for any closed $\mathrm{GL}$-subvariety $X$ of a polynomial representation space. Each $B_i$ is an irreducible ordinary affine variety and each $\kappa_i$ is a finite tuple of partitions.

The relevant qualifications are explicit in the source:

* Proposition 5.6(b) covers every point. The preceding Theorem 5.4 alone only covers an open subset.
* Section 2.4 defines morphisms as $\mathrm{GL}$-equivariant scheme morphisms. Thus (3) is regular and has full $\mathrm{GL}$ equivariance.
* The convention following Theorem 5.1 in the introduction makes ordinary varieties reduced and affine. Their $\mathrm{GL}$ action is trivial.
* Section 2.2 identifies polynomial representations with polynomial functors and extends their actions to linear endomorphisms.

Consequently shifts used in the proof do not weaken the equivariance of (3). Inverting functions in the construction is absorbed into $\mathcal O(B_i)$; (3) has no rational denominator in its representation inputs. No scheme-theoretic reducedness assertion about the original square-zero equations is needed: apply the theorem to their reduced zero locus.

## Covariant

We record the elementary representation-theoretic step needed to apply (3).

Let $R$ be a reduced $\mathbb C$-algebra with trivial $\mathrm{GL}$ action, and let $\kappa$ be a finite tuple of nonempty partitions. Empty partitions can be absorbed into the coefficient algebra. A polynomial $\mathrm{GL}$-equivariant map over $R$ from $\mathbb A^\kappa$ to the exterior representation of degree $d$ is an $R$-linear combination of wedge monomials in the exterior-power inputs of $\kappa$.

More precisely, assign a symbol $t_j$ of weight $d_j$ to each input partition of column shape $(1^{d_j})$. These covariants of weight $d$, for all $d$, form the graded-commutative algebra

\[
\mathcal A_R
=R[t_j:d_j\text{ even}]
\otimes_R
\Lambda_R(t_j:d_j\text{ odd}).
\tag{4}
\]

The product in this algebra is wedge product of the values of covariants. Inputs of noncolumn shape do not contribute.

**Proof.** Decompose the symmetric coordinate algebra of the input into its multihomogeneous pieces, one degree for each input copy. A covariant to an exterior power corresponds to a copy of the column representation $(1^d)$ in such a piece. Each piece is a direct summand of a tensor product of the input Schur representations.

The Littlewood–Richardson rule requires the diagram of each tensor factor to be contained in the diagram of the target. A column target therefore excludes every noncolumn input factor. For column inputs whose sizes sum to $d$, the column representation occurs in their tensor product with multiplicity one; its map on values is iterated wedge product. Interchanging two occurrences of a degree-$e$ input acts on this map by $(-1)^{e^2}=(-1)^e$. Passing to the symmetric power of that input therefore retains arbitrary multiplicities when $e$ is even and permits at most one occurrence when $e$ is odd. This proves the claimed list and multiplicity of monomials.

There are no further identities in the stable dimension. One can also check this directly: separate multidegrees by independently rescaling the inputs; for a surviving monomial, evaluate each even input as a sum of sufficiently many disjoint blades and each odd input on its own disjoint blade. The selected wedge product is a nonzero factorial multiple of a blade. Distinct input blocks are disjoint. This proves faithfulness over $\mathbb C$, and the monomial basis gives the assertion over $R$. $\square$

In the source's coordinate convention, $\mathbb A^{(1^d)}$ parametrizes compatible alternating forms on the standard space. At finite dimension its values are $\Lambda^dE^*$. Taking $E=V^*$ gives the convention $\Lambda^dV$ used here; the argument does not identify a representation with its dual equivariantly.

## Deduction

Let $E_\infty$ be the standard countable-dimensional vector space used in the source. Inside $\mathbb A^{(1^p)}$, let $X_p$ be the reduced common zero locus of the coordinates of the wedge-square map to $\mathbb A^{(1^{2p})}$. This is a closed $\mathrm{GL}$-subvariety: its coordinate algebra is a reduced quotient of $\operatorname{Sym}(\Lambda^pE_\infty)$ and is generated as a $\mathrm{GL}$-algebra by the image of $\Lambda^pE_\infty$.

Apply Proposition 5.6 to $X_p$, giving a finite family (3). Fix one member and write $R_i=\mathcal O(B_i)$. Compose $\phi_i$ with the inclusion into $\mathbb A^{(1^p)}$. The covariant lemma identifies this composite with a weight-$p$ element

\[
F_i\in\mathcal A_{R_i}.
\]

The image lies in $X_p$, so its wedge square vanishes as a morphism. Applying the covariant lemma also in target degree $2p$ shows that this is the identity

\[
F_i^2=0\quad\text{in }\mathcal A_{R_i}.
\tag{5}
\]

Let $J_i$ be the ideal generated by all odd-weight symbols. The quotient

\[
\mathcal A_{R_i}/J_i
\cong R_i[t_j:d_j\text{ even}]
\tag{6}
\]

is reduced. The image of $F_i$ in (6) has square zero by (5), hence is zero. Therefore $F_i\in J_i$. Assign each monomial of $F_i$ to one odd symbol occurring in it, and factor that symbol out. This gives

\[
F_i=\sum_{j\in O_i}t_jG_{i,j},
\qquad
\deg G_{i,j}=p-d_j,
\tag{7}
\]

where $O_i$ consists of odd-weight input symbols with $1\le d_j\le p-1$. Each complementary weight $p-d_j$ is odd and positive. By the covariant lemma, evaluating (7) gives an odd-product decomposition with at most $|O_i|$ terms.

For completeness, the all-point assertion also passes to the desired finite-dimensional statement. Extend $\alpha\in Z_p(V)$ by zero to a compatible alternating form on $E_\infty$, after identifying $V$ with the dual of a finite coordinate subspace. This is a $\mathbb C$-point of $X_p$. Proposition 5.6(b) supplies a point above it under some $\phi_i$. Restrict every lifted alternating-form input to that finite coordinate subspace. Polynomial-functor naturality, or directly the wedge formula (7), restricts its output to the original $\alpha$. Thus (7) becomes (1) on $V$.

Taking

\[
K(p)=\max_i|O_i|
\tag{8}
\]

proves (2). This constant is finite because both the family (3) and each input tuple are finite. $\square$

## Comparison

Bik–Draisma–Eggermont, [*Polynomials and tensors of bounded strength*, arXiv:1805.01816v2](https://arxiv.org/pdf/1805.01816v2), Theorem 9 and Remark 29, gives an explicit bound for ordinary exterior strength. If a proper functorial closed condition is already nontrivial on $U$, that bound is

\[
\dim U+\sum_{i=1}^{\lfloor p/2\rfloor}\binom{\dim U}{p-i}.
\tag{9}
\]

For the condition $\alpha^2=0$, take $\dim U=2p$: the sum of two disjoint $p$-blades has nonzero square. Formula (9) becomes

\[
2p+\sum_{i=1}^{p/2}\binom{2p}{p-i}.
\tag{10}
\]

Ordinary strength permits even-degree factors and linear factors, so (10) is not a bound for (1) with the same constant. At $\dim V=3p$ it is also weaker than the elementary ordinary-strength bound $\dim V-p+1=2p+1$.

## Dimension

Assume now that $p\ge4$ is even. Let $L_p(V)\subset Z_p(V)$ be the locus of forms having a linear factor, including zero. The following uses the same finite cover (3), with $p$ fixed.

**Proposition.** There is a function $D_p(n)=O_p(n^{p-2})$ such that

\[
\dim\bigl(Z_p(\mathbb C^n)\setminus L_p(\mathbb C^n)\bigr)
\le D_p(n).
\tag{11}
\]

**Proof.** Symbols of weight greater than $p$ do not occur in the weight-$p$ covariant $F_i$. A weight-$p$ symbol $z$ is even and can occur only in a term $a z$, with $a\in R_i$. The coefficient of $z^2$ in $F_i^2=0$ is $a^2$, so $a=0$ because $R_i$ is reduced. Thus all weight-$p$ inputs can be discarded.

List the weight-$(p-1)$ input symbols as $t_1,\ldots,t_s$. Their degree exceeds $1$, and $2(p-1)>p$, so uniquely

\[
F_i=\sum_{j=1}^s t_j\ell_j+G,
\tag{12}
\]

where each $\ell_j$ is an $R_i$-linear combination of the weight-$1$ symbols, and $G$ uses none of the $t_j$.

Fix a complex point $b\in B_i$. Coefficients of $t_jt_k$ and $t_j$ in the free graded-commutative identity $F_i(b)^2=0$ give, respectively,

\[
\ell_j(b)\ell_k(b)=0,
\qquad
\ell_j(b)G(b)=0.
\tag{13}
\]

If one $\ell_j(b)$ is nonzero, vanishing of the wedge of degree-$1$ forms implies that every $\ell_k(b)$ is proportional to it. Put $\ell=\ell_j(b)$. After a linear change among the weight-$1$ generators, $\ell$ is one exterior generator. In the free graded-commutative algebra its annihilator is precisely its principal ideal: the decomposition into the summands with and without that generator proves

\[
\operatorname{ann}(\ell)=(\ell).
\]

Equation (13) therefore implies that $G(b)$, and hence all of $F_i(b)$, is divisible by $\ell$. Every finite-dimensional evaluation then has a linear factor, or is zero if that evaluated factor is zero.

Let $B_i^0\subset B_i$ be the reduced closed subvariety on which every scalar coefficient of every $\ell_j$ vanishes. A factorless output can consequently arise only above $B_i^0$. On this reduced subvariety all weight-$(p-1)$ inputs disappear from (12), leaving only exterior inputs of degrees at most $p-2$. All noncolumn inputs were already absent by the covariant lemma.

Write $r_{i,d}$ for the number of remaining column inputs of degree $d$. Restricting (3) to $B_i^0$ and setting unused inputs to zero gives finite-dimensional polynomial maps with domains

\[
B_i^0\times\prod_{d=1}^{p-2}(\Lambda^d\mathbb C^n)^{r_{i,d}}.
\tag{14}
\]

Their images cover the factorless locus: lift a factorless point as in the preceding proof; if its lifted $b$ were outside $B_i^0$, the literal factorization just established would contradict factorlessness even after restriction to finite dimension. The dimension of a polynomial image is bounded by that of its domain. Thus one can take

\[
D_p(n)=\max\left(\{0\}\cup
\left\{\dim B_i^0+\sum_{d=1}^{p-2}r_{i,d}\binom nd:
B_i^0\ne\varnothing\right\}\right).
\tag{15}
\]

Only finitely many terms occur, proving the stated growth. Passing to the reduced $B_i^0$ preserves all complex points and avoids any nilpotents in the coefficient ideal. No rational map or choice of denominators enters (14). $\square$

## Sharpness

The exponent in (11) is attained by a uniform symbolic family. Split

\[
V=U\oplus T,\qquad U=\langle x,y,z\rangle,
\]

and take arbitrary $A,B,C\in\Lambda^{p-2}T$. Set

\[
\alpha=x\wedge y\wedge A+x\wedge z\wedge B+y\wedge z\wedge C.
\tag{16}
\]

Every product of two summands has degree $4$ in the three-dimensional space $U$, so $\alpha^2=0$ identically. The parameter map from $(A,B,C)$ to $\alpha$ is injective because $xy,xz,yz$ are independent in $\Lambda^2U$.

If $\dim T\ge2(p-2)$, a general $A$ has no linear annihilator. Indeed, the sum of volumes on two disjoint $(p-2)$-dimensional blocks has zero linear annihilator, as is seen by separating block degrees; injectivity of multiplication on degree $1$ is an open condition. A general triple $A,B,C$ is also linearly independent. These two nonempty open conditions meet in the irreducible parameter space.

For such a triple, suppose $(u+v)\wedge\alpha=0$ with $u\in U$ and $v\in T$. The part of $U$-degree $2$ gives

\[
v\wedge A=v\wedge B=v\wedge C=0,
\]

so $v=0$. The part of $U$-degree $3$ then gives

\[
u_xC-u_yB+u_zA=0,
\]

so $u=0$. A nonzero exterior form has a linear factor exactly when its degree-$1$ annihilator is nonzero, by splitting off that line. Therefore (16) is generically factorless, and for $n\ge2p-1$,

\[
\dim\bigl(Z_p(\mathbb C^n)\setminus L_p(\mathbb C^n)\bigr)
\ge3\binom{n-3}{p-2}.
\tag{17}
\]

Combining (11) and (17) gives the exact growth exponent

\[
\boxed{
\dim\bigl(Z_p(\mathbb C^n)\setminus L_p(\mathbb C^n)\bigr)
=\Theta_p(n^{p-2}).
}
\tag{18}
\]

This is an argument for an entire parameter family, without an instance enumeration or numerical rank calculation.

## Component

**Corollary.** For each fixed even $p\ge4$, there is an integer $n_0(p)$ such that $L_p(\mathbb C^n)$ is the unique largest irreducible component of the reduced square-zero variety for every $n\ge n_0(p)$.

**Proof.** The incidence variety

\[
\{([x],\alpha)\in\mathbb P(V)\times\Lambda^pV:
x\wedge\alpha=0\}
\]

is a vector bundle of rank $\binom{n-1}{p-1}$ over $\mathbb P(V)$. Its image is precisely $L_p(V)$. The projection is closed because $\mathbb P(V)$ is proper, and its image is irreducible.

For $n\ge2p-1$, a general form $x\wedge D$ in this image has a unique linear factor line: on a complement of $x$, a sum of two disjoint $(p-1)$-blades witnesses that $D$ can have zero degree-$1$ annihilator. Thus the incidence projection is generically one-to-one, and

\[
\dim L_p(\mathbb C^n)
=\binom{n-1}{p-1}+n-1
=\frac{n^{p-1}}{(p-1)!}+O_p(n^{p-2}).
\tag{19}
\]

Every irreducible component of $Z_p(\mathbb C^n)$ not contained in $L_p(\mathbb C^n)$ has a dense open factorless part, hence dimension at most $D_p(n)$. For sufficiently large $n$, (19) exceeds (15). An irreducible component containing $L_p$ must then equal $L_p$, since a strictly larger component would have dimension at most $D_p(n)$ while containing a variety of greater dimension. Every other component has smaller dimension. $\square$

The corollary concerns the reduced variety. It does not assert a uniform scheme-theoretic reducedness result along $L_p$, and does not identify $n_0(p)$.

## Scope

The argument fixes $p$ and is uniform in $\dim V$. It does not give an effective function $K(p)$, and the source's noetherian induction supplies no explicit growth estimate that can be compared with an exponential lower bound as $p$ grows.

The decomposition may use degree $1$. Neither excluding a single common linear factor nor requiring $\alpha$ to belong to a factorless component removes degree-$1$ terms from (7). Thus the [balanced odd-product incidence bound](generic-cycle-rigidity.md) does not contradict (2).

Nor does bounded odd-product strength bound the support dimension. For even $p\ge6$, take disjoint spaces $U,W$, let $a\in\Lambda^3U$ be a sum of at least two disjoint $3$-blades, and let $b\in\Lambda^{p-3}W$ be a sum of at least two disjoint $(p-3)$-blades. Use arbitrarily many blocks. Then $a\wedge b$ has square zero and odd-product strength one, and its support is all of $U\oplus W$. It has no linear factor: the separate $U/W$ bidegrees of $(u+w)\wedge a\wedge b$ force $u\wedge a=0$ and $w\wedge b=0$, while disjoint-block bidegrees force both linear annihilators to vanish.

The component corollary gives an eventual result with $p$ fixed. Its proof yields no effective $n_0(p)$, so it does not show $n_0(p)\le3p$ or prove that the linear-factor locus is a component at ambient dimension $3p$. The degree-$1$ terms and the missing threshold prevent an RC conclusion from either the strength bound or the dimension theorem.
