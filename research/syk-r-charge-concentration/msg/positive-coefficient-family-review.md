# Positive coefficient family review

Date: 2026-10-07. Reviewer: Lacia, `/root/positive_family_whole_review`. Status: **PASS for the complete mathematical contribution, with the precise special-family scope below. No mathematical correction is required.** This is an independent whole-source review; the reviewer did not develop the source argument. The Markdown style skill is applied.

## Frozen source

Reviewed source: [positive-coefficient-family.md](positive-coefficient-family.md).

```text
SHA-256: d7b50495e920908459ada510d3ca5a309c40af4a3732440c5c70e9e91bc1349c
```

The source was read in full, and its hash was checked before and after the analytic review. The unit [ENTRY.md](../ENTRY.md), [input/README.md](../input/README.md), and [fixed baseline](../input/conjectures.baseline.tex) were read in full. The archived [one-variable cone sequence](quotient-monotonicity-and-fi-obstruction.md), equation (1), was also checked directly at the chain and boundary levels. The unrelated results in the linked archives are not dependencies of this review and are not re-certified here.

No coefficient scan, numerical rank test, source edit, input edit, aggregate edit, or commit was performed.

## Accepted result

For odd $q\ge3$, every real or complex $q\times N$ matrix $A$ gives the scalar exterior form

$$
C(A)=\sum_{|I|=q}\det(A_I)^2e_I.
$$

Its actual exterior cohomology satisfies

$$
b(C(A))\le r_A
=\dim_{\mathbb C}\operatorname{span}\{a_i a_i^{\mathsf T}\}
\le\frac{q(q+1)}2.
$$

For real $A$, real and complex feature ranks agree. Thus this family violates the pointwise GCW vanishing condition whenever $N>2r_A+q$, in particular whenever $N>q(q+2)$. For every even $N$ in this range, it also violates the pointwise cohomology condition in the exact fixed RC statement. For moment-curve columns at distinct nodes, the sharper feature rank is $\min(N,2q-1)$, giving the stated GCW exclusion when $N>5q-2$ and the same pointwise RC exclusion at even $N$.

The general symmetric-feature lemma, the bound for symmetric polynomials of bounded degree in each variable, and the real-stability statement are also accepted. These are special-family exclusions. They neither prove nor refute the generic assertion `conj:RC` on the full coefficient space.

## Quotient and incoming boundary

The source's one-variable decomposition is correct. Write $V=W\oplus\mathbb Cx$, $C=D+xB$, and a degree-$p$ element as $u+xv$. Since $q$ is odd and $B$ has even degree,

$$
C(u+xv)=Du+x(Bu-Dv).
$$

Multiplication by $B$ acts on $H_D$: it takes cycles to cycles and boundaries to boundaries because $BD=DB$. Projection to the $u$ component therefore maps $H_C^p$ to the kernel of

$$
B:H_D^p\longrightarrow H_D^{p+q-1}.
$$

Every class in this kernel lifts: if $Du=0$ and $Bu=Dv$, then $u+xv$ is a $C$-cycle. A class in the kernel of the induced projection has $u=Dw$; subtracting $Cw$ leaves a class represented by $x(v-Bw)$. Its ambiguity is exactly the image of $B:H_D^{p-q}\to H_D^{p-1}$. This proves the source's short exact sequence (6), with all stated degrees and the incoming quotient included.

Let $b=b(D)$. For $p<b$, both the cokernel target $H_D^{p-1}$ and the kernel source $H_D^p$ vanish. Hence $H_C^p=0$. At $p=b+1$, the cokernel source is $H_D^{b+1-q}=0$, because $q>1$, so the sequence gives the injection

$$
H_D^b\hookrightarrow H_C^{b+1},\qquad [\alpha]\mapsto[x\alpha].
$$

The source's direct boundary check is valid and is the crucial point. If

$$
x\alpha=C(u+xv),
$$

then $Du=0$ and $\alpha=Bu-Dv$. Since $u$ has degree $b+1-q<b$, its class is zero, so $u=Dw$. Consequently

$$
\alpha=D(Bw-v),
$$

contradicting $[\alpha]\ne0$. Negative degrees cause no exception: the relevant exterior spaces are zero. The map is also well defined on representatives, since $xD\beta=-C(x\beta)$.

Starting at dimension zero establishes the existence of a nonzero cohomology group in every finite dimension by induction. Iterating over a flag in an arbitrary quotient kernel proves

$$
b(\overline C)\le b(C)\le b(\overline C)+r.
$$

If $C\in(U)$, the quotient coefficient is zero, whose bottom degree is zero, and hence $b(C)\le\dim U$. This does not assume that the volume of $U$ survives. The source correctly warns that this particular cycle can be an incoming boundary when $\dim U\ge q$.

## Symmetric feature identity

For a fixed ordered $q$-subset $I=\{i_1<\cdots<i_q\}$, the contribution to $\mathcal E_1\mathcal E_{q-1}$ obtained by taking $i_j$ from the first factor has exterior sign $(-1)^{j-1}$. Every contribution has the same commuting symmetric product $X_{i_1}\cdots X_{i_q}$. Terms with repeated indices vanish in the exterior factor. Therefore

$$
\mathcal E_1\mathcal E_{q-1}
=\left(\sum_{j=1}^q(-1)^{j-1}\right)\mathcal E_q
=\mathcal E_q
$$

for odd $q$. There is no missing binomial or factorial coefficient in this identity.

After writing $\mathcal E_1=\sum_\alpha\ell_\alpha\otimes f_\alpha$, application of $\operatorname{id}\otimes\lambda$ to its product with $\mathcal E_{q-1}$ gives an actual scalar expression $C_\lambda=\sum_\alpha\ell_\alpha A_\alpha$. Thus $C_\lambda\in(U)$, with no matrix-valued differential substituted for exterior multiplication. The rank of $F^*\to V$, $f\mapsto\sum_i f(X_i)e_i$, equals the dimension of the span of the $X_i$. The stated bound (9) follows from the quotient lemma.

The global assumption $q\ge3$ matters: the bottom-cohomology argument requires $q>1$. The source retains that assumption throughout; its references to oddness do not extend the theorem to $q=1$.

## Determinant normalization

The functional defined by $\lambda(X^q)=q!\det X$ has exactly the normalization required for ordinary squared minors. Substituting $X=\sum_j s_jX_j$ gives

$$
[s_1\cdots s_q]\lambda\left(\left(\sum_j s_jX_j\right)^q\right)
=q!\lambda(X_1\cdots X_q).
$$

The same coefficient on the right of its defining identity is $q![s_1\cdots s_q]\det(\sum_j s_jX_j)$. Cancelling $q!$ proves the first equality in (12). For rank-one features $X_j=a_j a_j^{\mathsf T}$,

$$
\det\left(\sum_j s_j a_j a_j^{\mathsf T}\right)
=\det(A_I)^2\prod_j s_j,
$$

including singular $A_I$. Hence (12) is exact, without an omitted factorial.

Symmetric matrix entries give the generating linear forms $\ell_{ab}$ in (13), whose span has dimension $r_A$. The identification with $\operatorname{Sym}^2\mathbb C^q$ introduces no rank or normalization problem. The argument is valid over $\mathbb C$ with transpose and ordinary squares, and includes rank-deficient $A$ and $C(A)=0$.

## Positivity and real stability

Cauchy–Binet gives (14) with precisely the coefficients of $C(A)$. When $A$ is real and has full row rank, set $M=A\operatorname{diag}(z)A^{\mathsf T}$. Its Hermitian imaginary part is

$$
\frac{M-M^*}{2i}=A\operatorname{diag}(\operatorname{Im}z_i)A^{\mathsf T}.
$$

If every $\operatorname{Im}z_i>0$, its quadratic form on nonzero $v\in\mathbb C^q$ equals $\sum_i\operatorname{Im}(z_i)|a_i^{\mathsf T}v|^2>0$, since $A^{\mathsf T}$ is injective. A singular $M$ would give a nonzero vector in its kernel and contradict this positivity. Thus $f_A$ is real stable. This argument uses full row rank exactly where needed; the source does not incorrectly assert nonzero stability for rank-deficient $A$.

For real $A$ with every maximal minor nonzero, every ordered coefficient of $C(A)$ is strictly positive. Strict total positivity is a sufficient example. Positivity and stability do not affect the feature-ideal proof, so their coexistence with the obstruction is established.

## Threshold and fixed quantifier

A nonzero class in degree $p\le r_A$ lies strictly below the closed GCW window if $N>2r_A+q$. Since $2r_A+q\le q(q+2)$, the uniform threshold is correct. The inequality is strict: the source does not exclude a class merely because it occurs at a permitted endpoint.

For even $N$, the baseline's exact index lemma gives $\chi_a(N,q)\ne0$ in every residue. A degree strictly below $(N-q)/2$ cannot be the unique central degree of its residue. Hence the exhibited class violates the required zero in the fixed RC cohomology formula at that coefficient.

For odd $N$, one residue has zero Euler index. A forbidden-window class could lie in that residue, on which fixed-dimensional RC imposes no condition. The source explicitly preserves this limitation. No odd-dimensional RC exclusion is accepted merely from the bottom-degree bound, and no argument through all-dimensional RC/GCW equivalence changes this pointwise distinction.

The phrases “fails RC” or “fails the exact fixed RC statement” in the source are understood as failure of the pointwise condition by this specialized coefficient. The baseline conjecture itself asserts the existence of a nonempty Zariski-open set of good coefficients in the full space. The family exclusion is compatible with that conjecture, exactly as the source states. Similarly, its exclusion of witnesses in unbounded dimension concerns GCW witnesses and any attempt to supply RC witnesses at all sufficiently large even dimensions; it does not establish the impossibility of an unbounded sequence of odd-dimensional pointwise RC witnesses. These are acceptance boundaries, not an additional theorem or a required algebraic correction.

## Moment curve and polynomial degree

For $a_i=(1,t_i,\ldots,t_i^{q-1})^{\mathsf T}$, every feature coordinate is a power $t_i^k$ with $0\le k\le2q-2$, and every such exponent occurs as a sum of two exponents between $0$ and $q-1$. The feature row space is therefore exactly the row space of the Vandermonde evaluation matrix with rows $\ell_0,\ldots,\ell_{2q-2}$. At distinct nodes its rank is $\min(N,2q-1)$. The claimed sharper bound and the threshold

$$
2(2q-1)+q=5q-2
$$

follow. For increasing real nodes, every maximal Vandermonde determinant is nonzero and its square is positive. In the admissible range $N\ge q$, the matrix has full row rank, so the preceding real-stability proof applies as well.

For the polynomial generalization, write

$$
P(z_1,\ldots,z_q)=\sum_{0\le k_1,\ldots,k_q\le D}
c_{k_1,\ldots,k_q}z_1^{k_1}\cdots z_q^{k_q}.
$$

Symmetry makes $c_{k_1,\ldots,k_q}$ invariant under permutations. Thus $\lambda(u_{k_1}\cdots u_{k_q})=c_{k_1,\ldots,k_q}$ is a well-defined functional on $\operatorname{Sym}^qF$. Expansion of the product of the evaluation vectors gives the source's identity without additional normalization. Its feature rank is at most $D+1$, proving (15), even without distinct nodes.

For a nonnegative integer $m$, the even Vandermonde power is symmetric and has degree $2m(q-1)$ in each variable. Consequently its bounded-feature obstruction is valid at fixed $q,m$. No claim that the resulting exterior form is decomposable or has one linear factor is needed or implied.

Finally, GCW implies $b(C)\ge\lceil(N-q)/2\rceil$, so (9) gives the stated necessary lower bound on feature rank. The source correctly asserts no sufficiency and leaves families with growing feature rank open.

## Verdict

**PASS.** Every displayed algebraic statement and threshold in the frozen source is supported by the supplied proof after the independent checks above. The new application is the finite symmetric-feature ideal for literal squared-minor scalar forms and the resulting bound on actual cohomology, including incoming boundaries. It is not a new generic RC result, a generic counterexample, or an acceptance of unrelated archive claims. No source correction, computational rank verification, or additional hypothesis is required for this mathematical scope.
