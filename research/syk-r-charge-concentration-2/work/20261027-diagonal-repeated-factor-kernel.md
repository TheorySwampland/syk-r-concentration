# Critical kernel from repeated polynomial factors

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform kernel construction for critical coefficients with prescribed homogeneous-factor multiplicities, first on the paired Boolean algebra and then on the full exterior algebra. A polynomial lowering operator gives the full stated kernel dimension on a nonempty parameter open; rank semicontinuity extends the lower bound to every coefficient in the factored family. The proof is complete below and awaits independent review. Products whose distinct-factor degree is too large, including a generic sum of two full powers, are not excluded.

The [unit entry](../ENTRY.md) was read in full and the Markdown style skill was applied. No finite instance, enumeration, or numerical rank calculation is used. The argument extends the [two-power kernel operator](20261025-two-power-kernel-operator.md) to several distinct factors; it is independent of the [coordinate-block symmetry obstruction](20261027-diagonal-block-symmetry-obstruction.md).

## Statement

Let

$$
s\ge1,\qquad n=3s+3,\qquad
T_n=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad L=\sum_i z_i.
\tag{1}
$$

Choose positive integers $a_i,e_i$, $1\le i\le r$, with

$$
\sum_{i=1}^r a_i e_i=s+1,
\qquad R:=\sum_{i=1}^r e_i\le\left\lfloor\frac{s+1}{2}\right\rfloor,
\tag{2}
$$

and arbitrary homogeneous Boolean forms $F_i\in(T_n)_{e_i}$. Put

$$
\alpha=\prod_{i=1}^r F_i^{a_i},
\qquad d=s+1-2R\ge0.
\tag{3}
$$

Then the critical paired map has the uniform lower bound

$$
\boxed{
\dim\ker\left[
\alpha:(T_n)_s/\mathbb CL^s
\longrightarrow (T_n)_{2s+1}/L^s(T_n)_{s+1}
\right]
\ge\binom{3s+3}{s+1-2R}.
}
\tag{4}
$$

The forms need not be distinct, irreducible, or nondegenerate. In particular, every coefficient in (3) fails critical paired injection. On a nonempty parameter open, an explicit linear map from $(T_n)_d$ embeds into this reduced kernel. If the same coefficient has several factorizations, each one satisfying (2) gives its own valid lower bound.

When all $e_i=1$, this gives the linear-factor bound $\binom{3s+3}{s+1-2r}$. Its $r=1$ case recovers the known power-family kernel lower bound. For $r=2$, every product $A^aB^b$ with $a+b=s+1$ has reduced kernel dimension at least $\binom{3s+3}{s-3}$ whenever $s\ge3$. These assertions allow arbitrary distinct weight configurations and have no coordinate-block symmetry assumption.

## Boolean lowering

Let $\Lambda=\sum_j\partial_j$ be Boolean lowering, where $\partial_j$ removes $z_j$ from a squarefree monomial containing it and gives zero otherwise. Multiplication by a form is denoted by that same form. Define

$$
H_F=[\Lambda,F],
\qquad
\mathcal B(F,G)=[[\Lambda,F],G].
\tag{5}
$$

The second commutator is multiplication by an actual form:

$$
\boxed{\mathcal B(F,G)=-2\sum_j z_j(\partial_j F)(\partial_j G).}
\tag{6}
$$

To check (6), split $F=F_0+z_jF_1$ and $G=G_0+z_jG_1$ with all four coefficients independent of $z_j$. On the one-variable factor, $[\partial_j,z_j]=1-2z_j\partial_j$, whose commutator with $z_j$ is $-2z_j$. Thus the contribution of this variable to the double commutator is multiplication by $-2z_jF_1G_1$. Summing proves (6). Every triple commutator with multiplication is consequently zero. Lowering is therefore second-order on the entire Boolean algebra, including the nonlinear factors used in (3).

Set

$$
p_i=a_i+2,\qquad
P=\prod_i F_i^{p_i},\qquad
Q=\prod_i F_i^2.
\tag{7}
$$

Define a degree-$(2R-1)$ operator by

$$
\begin{aligned}
U_{\mathbf F,\mathbf a}(w)
={}&Q\Lambda w
+\sum_i p_i\frac{Q}{F_i}H_{F_i}w\\
&+\sum_i\binom{p_i}{2}\frac{Q}{F_i^2}\mathcal B(F_i,F_i)w\\
&+\sum_{i<j}p_ip_j\frac{Q}{F_iF_j}\mathcal B(F_i,F_j)w.
\end{aligned}
\tag{8}
$$

All displayed quotients mean deletion of the indicated formal factors from $Q$. They are polynomial expressions in the $F_i$, even when factors coincide or vanish; no division takes place in $T_n$.

Commuting $\Lambda$ through the factors of $P$, using (6), gives the exact identity

$$
\boxed{\alpha\,U_{\mathbf F,\mathbf a}(w)=\Lambda(Pw).}
\tag{9}
$$

For detail, commuting once through an $F_i$ factor gives $H_{F_i}$, and moving that operator to the right through another factor gives $\mathcal B(F_i,F_j)$. The same-factor terms have coefficient $\binom{p_i}{2}$, and the distinct-factor terms have coefficient $p_ip_j$. There are no higher commutators. This proves (8)--(9) with the actual same coefficient $\alpha$ in every term.

## Kernel property

For $w\in(T_n)_d$, the product $Pw$ has degree

$$
(s+1+2R)+(s+1-2R)=2s+2.
$$

Boolean Lefschetz theory gives the central isomorphism

$$
L^{s+1}:(T_n)_{s+1}\xrightarrow{\sim}(T_n)_{2s+2}.
\tag{10}
$$

For $v\in(T_n)_{s+1}$, its lowering relation is

$$
\Lambda L^{s+1}v
=L^s\bigl(L\Lambda+(s+1)\operatorname{id}\bigr)v.
\tag{11}
$$

Consequently $\Lambda(T_n)_{2s+2}\subset L^s(T_n)_{s+1}$. Combining this with (9) proves

$$
\alpha U_{\mathbf F,\mathbf a}(w)\in L^s(T_n)_{s+1}.
\tag{12}
$$

The output of $U_{\mathbf F,\mathbf a}$ has degree $d+2R-1=s$, as required. Thus (8) always maps $(T_n)_d$ into the unreduced paired kernel.

## Injection at a coalesced tuple

To establish the dimension of this construction, specialize $F_i=A^{e_i}$ for one form

$$
A=\sum_{j=1}^n\lambda_j z_j
\quad\text{with pairwise distinct nonzero weights},
\qquad e=s+1+2R.
$$

Then $P=A^e$, $\alpha=A^{s+1}$, and collecting powers in (8) gives

$$
\boxed{
U(w)=A^{2R}\Lambda w
+eA^{2R-1}H_Aw
-e(e-1)A^{2R-2}(A\odot A)w,
\qquad A\odot A=\sum_j\lambda_j^2z_j.
}
\tag{13}
$$

Multiplication by $A^e$ on $(T_n)_d$ is injective: $A$ is a Lefschetz form, and

$$
2d+e=3s+3-2R\le n.
$$

Lowering $\Lambda$ is injective in degree $2s+2>n/2$. Hence $\Lambda A^e$ is injective. The identity $A^{s+1}U(w)=\Lambda A^e w$ shows that $U$ itself is injective.

It remains to separate its image from the scalar source. Equation (13) gives

$$
\operatorname{im}U\subset A(T_n)_{s-1}+(A\odot A)(T_n)_{s-1}.
\tag{14}
$$

The [scalar-separation construction](20261025-two-power-kernel-operator.md#scalar-separation) supplies a linear functional $\ell$ on $(T_n)_s$ satisfying

$$
\ell\bigl(A(T_n)_{s-1}+(A\odot A)(T_n)_{s-1}\bigr)=0,
\qquad \ell(L^s)=s!\ne0.
\tag{15}
$$

Explicitly, use $s$ disjoint triples of indices, possible because $3s\le n$. On each triple choose weights $c_j$ with $\sum c_j=1$, $\sum c_j\lambda_j=0$, and $\sum c_j\lambda_j^2=0$. Apply the product of the resulting directional derivatives to the squarefree representative and evaluate at zero. Disjointness of the triples proves (15); distinct nonzero $\lambda_j$ give the required interpolation weights.

Thus $\operatorname{im}U\cap\mathbb CL^s=0$. The map in (8), followed by the scalar quotient, is injective at this coalesced parameter tuple and has rank $\dim(T_n)_d=\binom nd$ there.

## Parameter continuation

The reduced matrix of (8) has entries polynomial in the coefficients of all the $F_i$. Its injection at the coalesced tuple therefore persists on a nonempty Zariski-open subset of the full irreducible parameter space $\prod_i(T_n)_{e_i}$. Together with (12), it proves (4) on that open. In the linear-factor case this open also meets the locus of distinct forms with nonzero weights.

For the extension to every tuple, the critical paired multiplication matrix has polynomial entries in the same parameters. The condition that its kernel dimension be at least $\binom nd$ is closed, being the vanishing of the corresponding minors. It contains the preceding dense open and consequently the whole parameter space. This proves (4) without restrictions on the individual forms.

The explicit map (8) itself can lose rank at special tuples. The all-parameter conclusion concerns the full paired kernel, whose dimension cannot decrease under that specialization.

## Consequence for perturbation of a power

The nonlinear-factor version already gives a broad obstruction. Let $1\le k\le(s-1)/2$ and let $F\in(T_n)_k$ be arbitrary. Apply (4) to the two factors $A$ and $F$, with multiplicities $s+1-k$ and $1$. Then

$$
\dim\ker C_{A^{s+1-k}F}\ge\binom{3s+3}{s-2k-1}.
$$

Thus a coefficient retaining a sufficiently large power of one linear form cannot give injection, even if its remaining factor is unrestricted.

Let $1\le k\le(s-1)/2$ and consider an arbitrary coefficient

$$
\alpha=A^{s+1}+tA^{s+1-k}B^k
=A^{s+1-k}(A^k+tB^k).
\tag{16}
$$

The preceding consequence applies to the degree-$k$ factor $A^k+tB^k$, and gives

$$
\boxed{
\dim\ker C_\alpha\ge\binom{3s+3}{s-2k-1}
\qquad\text{for every }A,B,t.
}
\tag{17}
$$

Repeated or zero factors are covered by the parameter-continuation argument. Thus perturbations of bounded order in $B$ leave an explicit nonzero kernel as $s$ grows. More generally, $A^{s-1}(A^2+tQ)$ has kernel dimension at least $\binom{3s+3}{s-5}$ for every $s\ge5$ and every quadratic Boolean form $Q$.

A generic binary form of degree $s+1$ has $s+1$ distinct factors, so it is outside (2). A generic sum $A^{s+1}+B^{s+1}$ is such a squarefree binary form. The present construction does not decide its paired injection, and it does not identify the joint images of its two summands with the image of their sum.

## Full exterior consequence

Let $W$ be symplectic of dimension $6s+6=2n$, let $L\in\Lambda^2W$ be its symplectic form, and let $D=L^s$. Take arbitrary even forms

$$
F_i\in\Lambda^{2e_i}W,
\qquad \alpha=\prod_iF_i^{a_i},
\qquad \sum_i a_i e_i=s+1,
\qquad R=\sum_i e_i\le\frac{s+1}{2}.
\tag{18}
$$

Then the actual full primitive multiplication map satisfies

$$
\boxed{
\dim\ker\left[
\Lambda^{2s}W/\mathbb CD
\xrightarrow{\ \alpha\ }
\Lambda^{4s+2}W/(D\Lambda^{2s+2}W)
\right]
\ge\binom{6s+6}{2s+2-4R}.
}
\tag{19}
$$

This target is the primitive quotient defining the actual $C_\alpha$ in the [moment-map theorem](20261025-fixed-column-primitive-moment-map.md#actual-quotient-map).

To prove (19), use symplectic contraction $\Lambda$ in place of Boolean lowering. It is a differential operator of order two on the graded-commutative exterior algebra. In particular, for the even multiplication operators in (18), every double commutator $[[\Lambda,F_i],F_j]$ is multiplication and every third commutator is zero. This can be checked termwise by writing contraction as the product of two odd contraction derivations. Thus (8)--(9), using these actual double commutators, remain valid on

$$
w\in\Lambda^{2d}W,
\qquad d=s+1-2R,
\qquad U(w)\in\Lambda^{2s}W.
\tag{20}
$$

The central Lefschetz isomorphism and its contraction identity are now $L^{s+1}:\Lambda^{2s+2}W\to\Lambda^{4s+4}W$ and the same formula (11). Hence $\alpha U(w)=\Lambda(Pw)$ belongs to $D\Lambda^{2s+2}W$.

At the coalesced specialization $F_i=A^{e_i}$, choose a symplectic form $A=\sum_j\lambda_j e_jf_j$ with distinct nonzero weights relative to $L=\sum_j e_jf_j$. Multiplication by $A^{s+1+2R}$ is injective on $\Lambda^{2d}W$, because $2d+(s+1+2R)=n-2R\le n$. Contraction is injective in degree $4s+4>n$. Formula (13) therefore gives an injective $U$ before the scalar quotient.

The scalar-separation functional from (15) extends by zero on every nonzero-singleton sector. Since multiplication by $A$ and $A\odot A$ preserves those sectors, it still annihilates the entire image of $U$ and is nonzero on $D$. Thus $U$ embeds $\Lambda^{2d}W$ into the reduced kernel at this tuple. The polynomial rank-open argument and subsequent closed-rank continuation prove (19) for every tuple in $\prod_i\Lambda^{2e_i}W$.

For a diagonal tuple, the Boolean construction is its paired restriction. The full exterior bound also counts the nonzero-singleton source sectors produced by the same operator; those directions must not be identified with the paired kernel.

## Scope

The obstruction concerns actual coefficients represented by products with the degrees and multiplicities in (2) or (18). It needs no permutation symmetry among the pair indices, and all coefficient equations use the same factored $\alpha$.

It excludes repairs of the power witness that split only a bounded number of factors. It does not prove or refute unrestricted critical diagonal paired injection, improve the current generic critical kernel cap, or remove positive-degree kernels of the full fixed-column pencil.
