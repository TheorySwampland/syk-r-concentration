# Tensor projection and the actual Cartan boundary

Date: 2026-10-28. Status: the tensor realization, exact highest-space sequence, boundary formula, and small-weight leading-coefficient theorem below are proved. They do not yet prove full rectangle injectivity. No finite parameter enumeration or numerical rank certificate is used.

## Actual map

Put $n\ge2$, $D=n(n+1)$, and

$$
V_n=\operatorname{Sym}^{n+1}(\operatorname{Sym}^n\mathbb C^2),
\qquad
W_n=\operatorname{Sym}^{n}(\operatorname{Sym}^{n+2}\mathbb C^2).
$$

Use the symmetric polynomial models with $n+1$ source variables of separate degree at most $n$, and $n$ target variables of separate degree at most $n+2$. The [actual covariant family](dirichlet-structure.md) is

$$
\Phi(P,R)(Y)=\sum_{r=0}^{2n}
\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}
[x^r]\bigl(P(Y,x)R(x)\bigr),
\qquad \deg R\le n.
\tag{1}
$$

The fixed map is $\Psi_pP=\Phi(P,1)$, with $p=n+1$. It intertwines total differentiation $\mathsf e$, so its injectivity is equivalent to injectivity on every source highest space. A source highest vector in degree $d$ has weight $\ell=D-2d\ge0$; its fixed output is highest of weight $\ell+n$.

## Exact symmetrizer realization

Let $U=\mathbb C a\oplus\mathbb C b$, give $U$ its standard positive Hermitian form, and embed $\operatorname{Sym}^mU$ in $U^{\otimes m}$ by normalized symmetrization. Thus $a^{m-r}b^r$ is represented by the average of the $\binom mr$ binary words with $r$ copies of $b$.

The map (1) is the following specific composition.

1. View $P$ as a symmetric tensor of $n+1$ factors in $\operatorname{Sym}^nU$, and choose the last factor as the distinguished one.
2. Append the factor $R\in\operatorname{Sym}^nU$ and project the distinguished factor together with $R$ onto $\operatorname{Sym}^{2n}U$.
3. Split those $2n$ binary slots into $n$ pairs. Attach one pair to each of the remaining $n$ source factors, and project each resulting group of $n+2$ slots onto $\operatorname{Sym}^{n+2}U$.
4. Regard the result as symmetric in the $n$ target groups. Their symmetry is already inherited from the first $n$ source factors and the complete symmetry of the middle $2n$ slots.

To prove equality with the actual tensor, evaluate the $i$th target group at $(a,b)=(1,Y_i)$. A middle monomial $a^{2n-r}b^r$ contributes the average of all choices of $r$ slots from the doubled alphabet, namely

$$
\frac{e_r(Y\sqcup Y)}{\binom{2n}{r}}.
$$

The distinguished source factor and $R$ multiply before this evaluation. The resulting coefficient sum is exactly (1), including its normalization.

For the fixed map, the appended factor is $a^n$. The middle projection is injective on the entire source with this fixed factor. More quantitatively,

$$
\boxed{\|\Pi_M(P\otimes a^n)\|^2
\ge\binom{2n}{n}^{-1}\|P\|^2.}
\tag{2}
$$

Indeed, on the distinguished monomial $a^{n-r}b^r$ the squared norm ratio is

$$
\frac{\binom nr}{\binom{2n}{r}},\qquad 0\le r\le n.
$$

The ratio decreases with $r$, with minimum $1/\binom{2n}{n}$ at $r=n$. Orthogonality of the distinguished weight spaces proves (2). The unresolved loss is therefore in the final target projection, rather than in adjoining the pure factor or symmetrizing its middle block.

On a source highest space of weight $\ell$, appending $a^n$ selects the Cartan two-row partition

$$
\lambda=\left(\frac{D+\ell}{2}+n,\frac{D-\ell}{2}\right)
\tag{3}
$$

of the $n(n+2)$ binary slots. Let $S_d$ be that embedded source highest space, let $\Pi_M$ be the middle symmetrizer, and let $\Pi_T$ be the target Young-subgroup symmetrizer, with the fixed reshuffling of slots absorbed into its definition. The exact remaining condition is

$$
S_d\cap\ker(\Pi_T\Pi_M)=0.
\tag{4}
$$

Equivalently, the positive semidefinite operator

$$
\Pi_{S_d}\Pi_M\Pi_T\Pi_M\Pi_{S_d}
\tag{5}
$$

must be positive definite on $S_d$. Equation (2) does not imply this: a subsequent orthogonal projection can annihilate a nonzero vector. No identification of (5) with a positive definite Hecke element is claimed.

## Exact Cartan multiplicity sequence

For a symmetric polynomial space with $a$ variables and separate degree at most $b$, write

$$
\mathcal H_{a,b}(d)=
\ker\!\left(\sum_{i=1}^{a}\partial_{X_i}:
\operatorname{Sym}^{a}(\operatorname{Sym}^{b}\mathbb C^2)_d
\longrightarrow
\operatorname{Sym}^{a}(\operatorname{Sym}^{b}\mathbb C^2)_{d-1}\right).
$$

Set

$$
B_n=\operatorname{Sym}^{n}(\operatorname{Sym}^{n+1}\mathbb C^2),
\qquad
C_n=\operatorname{Sym}^{n-1}(\operatorname{Sym}^{n+2}\mathbb C^2).
$$

Extraction of the highest power of the first target variable gives an exact sequence of graded spaces commuting with total differentiation:

$$
0\longrightarrow B_n\longrightarrow W_n
\xrightarrow{\ L=[Y_1^{n+2}]\ } C_n[n+2]\longrightarrow0.
\tag{6}
$$

The kernel is $B_n$: symmetry lowers every separate degree to at most $n+1$ when the indicated coefficient vanishes. Surjectivity follows on monomial symmetric bases by adjoining one part $n+2$ to a partition indexing $C_n$.

For $0\le d\le D/2$, differentiation $B_{n,d}\to B_{n,d-1}$ is surjective by its finite-dimensional $\mathfrak{sl}_2$ decomposition, because the maximum degree of $B_n$ is $D$. A highest vector of $C_n$ therefore lifts to a highest vector of $W_n$: first lift it arbitrarily through (6), then subtract an element of $B_{n,d}$ with the same derivative. Consequently,

$$
\boxed{
0\longrightarrow\mathcal H_{n,n+1}(d)
\longrightarrow\mathcal H_{n,n+2}(d)
\xrightarrow{\ L\ }
\mathcal H_{n-1,n+2}(d-n-2)
\longrightarrow0.}
\tag{7}
$$

Hermite reciprocity identifies the first term with the source highest space $\mathcal H_{n+1,n}(d)$. At the dimension level this is the symmetry of the rectangle Gaussian binomial. If $m_V(\ell)$, $m_W(\ell+n)$, and $m_C(\ell+2n+2)$ denote the corresponding irreducible multiplicities, (7) says exactly

$$
\boxed{m_W(\ell+n)=m_V(\ell)+m_C(\ell+2n+2).}
\tag{8}
$$

Thus every source Cartan multiplicity has enough target multiplicity. The surplus is an actual highest-space quotient, with the explicit extraction map $L$, rather than merely an inequality between total dimensions. Equation (8) does not determine the rank of the actual map into that target.

## Actual boundary detector

Let $P\in\mathcal H_{n+1,n}(d)$, write the target variables as $(y,Z)$ with $|Z|=n-1$, and put

$$
Q(Z,x)=[X_1^n]P(X_1,Z,x).
\tag{9}
$$

Then $Q$ is symmetric in its $n$ variables, has separate degree at most $n$, and is highest of weight $\ell+n$ for $\operatorname{Sym}^{n}(\operatorname{Sym}^n\mathbb C^2)$. The actual surplus component in (7) is

$$
\boxed{
[y^{n+2}]\Psi_pP(y,Z)
=\frac{1}{(2n)(2n-1)}
\sum_{s=0}^{n-2}
\frac{e_s(Z\sqcup Z)}{\binom{2n-2}{s}}
[x^s]\partial_x^2Q(Z,x).}
\tag{10}
$$

Indeed,

$$
e_r((y,Z)\sqcup(y,Z))
=e_r(Z\sqcup Z)+2y\,e_{r-1}(Z\sqcup Z)
+y^2e_{r-2}(Z\sqcup Z).
$$

Only the last term times the leading coefficient (9) can reach $y^{n+2}$. Reindexing $r=s+2$ and using

$$
\binom{2n}{s+2}^{-1}
=\frac{(s+2)(s+1)}{(2n)(2n-1)}
\binom{2n-2}{s}^{-1}
$$

proves (10).

The functional in (10) has the same normalized doubled-alphabet moments as the smaller rectangle operator. However, $\partial_x^2Q$ is generally not symmetric in all of its variables, and the other variables retain separate degree $n$. Therefore an injectivity theorem for the smaller symmetric rectangle cannot be applied to it without a further argument.

## Leading coefficient at small source weight

**Theorem.** For $0\le\ell\le n$, the map

$$
\mathcal H_{n+1,n}\!\left(\frac{D-\ell}{2}\right)
\longrightarrow
\mathcal H_{n,n}\!\left(\frac{D-\ell}{2}-n\right),
\qquad P\longmapsto[X_1^n]P,
\tag{11}
$$

is injective. Only weights of the correct parity occur.

**Proof.** If the leading coefficient vanishes, symmetry makes $P$ a polynomial of separate degree at most $n-1$ in all $n+1$ variables. That smaller polynomial representation has maximum degree

$$
D'=(n+1)(n-1)=D-(n+1).
$$

But $\deg P=(D-\ell)/2>D'/2$ when $\ell<n+1$. Total differentiation has zero kernel strictly above the middle degree of any finite-dimensional $\mathfrak{sl}_2$ polynomial representation. Since $P$ is highest, $P=0$. $\square$

A slightly more general width constraint follows from the same proof: a nonzero highest source vector of weight $\ell$ must have separate degree at least

$$
n-\left\lfloor\frac{\ell}{n+1}\right\rfloor.
\tag{12}
$$

In particular, a hypothetical nonzero fixed-map kernel of weight $0\le\ell\le n$ has a nonzero leading coefficient $Q$ in (9), and this $Q$ must satisfy the explicit second-derivative moment equation (10). The invariant case $\ell=0$ has already been excluded by apolar reconstruction. Equation (11) does not itself exclude the remaining weights, because (10) may have a nonzero kernel on the actual image of (11).

## Remaining rank obligation

The new descriptions isolate two complementary parts of each actual Cartan map: its component in the Hermite-sized subspace in (7), and the explicit boundary detector (10). To close full injectivity one must show that no source highest vector is annihilated by both components. The tensor form (4)–(5) gives the same question as an angle between explicit symmetrizer subspaces in a two-row Specht module.

Neither target multiplicity (8), common faithfulness of the full covariant family, nor positivity of the semidefinite Gram operator (5) supplies the missing strict inequality. The finished results here retain the actual tensor, identify its surplus channel, and force a nonzero leading coefficient for every surviving small-weight candidate. A nondegeneracy theorem for their joint Cartan map remains open.
