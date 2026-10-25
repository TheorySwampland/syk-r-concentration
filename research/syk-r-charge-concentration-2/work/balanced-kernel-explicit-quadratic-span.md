# Quartic bound for the quadratic span

Date: 2026-10-25. Author: Lacia research team.

Status: an explicit polynomial bound and improved conditional endpoint criteria, awaiting independent review. A generic ambient projection followed by Macaulay's Hilbert-function theorem bounds the quadratic span by a quartic polynomial in its generic rank. Rank three permits at most 35 independent quadratic vectors, improving to 16 in determinant degree two. Thus generic endpoint nullity at most three closes the actual quadratic secondary obstruction for odd degree at least 35. The endpoint-nullity bound itself remains unproved. The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Polynomial statement

Let $S$ be a standard polynomial ring over $\mathbb C$, let $A$ be a finite-dimensional vector space, and suppose

$$
K\subseteq S\otimes A,
\qquad (S\otimes A)/K\text{ is torsion-free},
\qquad K_0=K_1=0.
\tag{1}
$$

Let $T\subseteq K_2$ have generic rank $\rho\ge1$. Define

$$
\boxed{
Q(\rho)=\frac{\rho(\rho+1)(\rho+2)(3\rho+5)}{24}.
}
\tag{2}
$$

**Theorem.** Under (1),

$$
\boxed{\dim T\le Q(\rho).}
\tag{3}
$$

The established sharp estimates in ranks one and two, namely one and five, remain stronger than (3). The exact cubic lower family in [the preceding higher-rank note](balanced-kernel-higher-rank-constraint.md#exact-cubic-lower-family) gives

$$
\binom{\rho+2}{3}
\le \sup\dim T
\le \frac{\rho(\rho+1)(\rho+2)(3\rho+5)}{24}.
\tag{4}
$$

In particular, the best general rank-three bound now lies between ten and 35. The upper bound uses no form of the Stillman theorem.

The [constant-rank orthogonal family](constant-rank-orthogonal-cubic-defect.md) also realizes the cubic lower value as its complete first-jet defect while retaining the orthogonal twist and complete quadratic generation. Its base dimension grows with the defect rank, so this limitation does not rule out a stronger result using the actual large base dimension or the exterior origin.

## Reduction to an equidegree relation

Put

$$
F=(\operatorname{Frac}(S)T)\cap(S\otimes A),
\qquad
\det F=S(-c).
$$

The [generic ambient projection theorem](balanced-kernel-higher-rank-constraint.md#uniform-bound-through-ambient-projection) gives an exact sequence

$$
0\longrightarrow F\longrightarrow S^m
\xrightarrow{(f_1,\ldots,f_m)}I(c)
\longrightarrow0,
\qquad
m=\rho+1,
\qquad
f_i\in S_c,
\tag{5}
$$

where $I=(f_1,\ldots,f_m)$ and $2\le c\le2\rho$. The inclusion is saturated. Since $F_0=F_1=0$, the forms $f_i$ are linearly independent and have no relation whose coefficients are linear forms.

The bound below does not use the upper bound on $c$. It applies to any $m\ge2$ equidegree forms of degree $c\ge2$ with no constant or linear relation.

## Hilbert-function bound

Set

$$
M=\binom{m+1}{2}.
$$

Adjoin independent variables until the number $N$ of variables satisfies $N\ge M+1$. This does not change the dimension of the quadratic relation space: for the polynomial extension $S\subseteq S'$, its kernel becomes $F\otimes_S S'$, and every contribution to degree two involving a new variable would require an element of $F_0$ or $F_1$. We may therefore assume $N\ge M+1$ from the start.

Write $h_j=\dim(S/I)_j$. The absence of linear relations gives

$$
h_{c+1}=\binom{N+c}{c+1}-mN.
\tag{6}
$$

Use [Macaulay's Hilbert-function theorem](https://doi.org/10.1112/plms/s2-26.1.531), also proved in the lex-ideal form in [Mermin--Peeva, *Hilbert functions and lex ideals*, Theorem 2.18](https://math.okstate.edu/people/mermin/papers/Hilbert_functions_and_lex_ideals.pdf). If the $d$-binomial expansion of an integer $h$ is

$$
h=\binom{a_d}{d}+\binom{a_{d-1}}{d-1}+\cdots+\binom{a_j}{j},
\qquad a_d>a_{d-1}>\cdots>a_j\ge j,
$$

then the theorem gives

$$
h_{d+1}\le h_d^{\langle d\rangle},
\qquad
h^{\langle d\rangle}
=\binom{a_d+1}{d+1}+\cdots+\binom{a_j+1}{j+1}.
\tag{7}
$$

The $(c+1)$-binomial expansion of (6) is explicitly

$$
\boxed{
h_{c+1}
=\sum_{j=3}^{c+1}\binom{N+j-2}{j}
+\binom{N-m}{2}
+\binom{N-M}{1}.
}
\tag{8}
$$

To verify the value, the sum telescopes to $\binom{N+c}{c+1}-\binom{N+1}{2}$, and

$$
\binom{N-m}{2}+N-M
=\binom{N+1}{2}-mN.
$$

The upper indices in (8) strictly decrease, because $m\ge2$ gives $M>m$, and $N-M\ge1$. Thus (8) is indeed the required binomial expansion, not only a numerical identity.

Applying (7), then telescoping the first sum, yields

$$
h_{c+2}\le
\binom{N+c+1}{c+2}-\binom{N+2}{3}
+\binom{N-m+1}{3}
+\binom{N-M+1}{2}.
\tag{9}
$$

The quadratic relation space has dimension

$$
\dim F_2
=m\binom{N+1}{2}-\binom{N+c+1}{c+2}+h_{c+2}.
\tag{10}
$$

Combining (9) and (10), all dependence on $N$ and $c$ cancels:

$$
\begin{aligned}
\dim F_2
&\le m\binom{N+1}{2}
-\binom{N+2}{3}
+\binom{N-m+1}{3}
+\binom{N-M+1}{2}\\
&=\binom M2-\frac{m(m^2-1)}6\\
&=\frac{m(m^2-1)(3m+2)}{24}.
\end{aligned}
\tag{11}
$$

Substituting $m=\rho+1$ proves (3).

The mechanism is the fixed growth in degree $c+1$: the missing linear relations force exactly $mN$ independent products. Macaulay's theorem then prevents sufficiently many new relations in the next degree, with a bound independent of the ambient number of variables and of $c$.

## Rank-three refinement

When $\rho=3$ and $c=2$, the ideal in (5) is generated by four quadrics. [Huneke--Mantero--McCullough--Seceleanu, *A tight bound on the projective dimension of four quadrics*, Theorem 1.3](https://arxiv.org/pdf/1403.6334), gives $\operatorname{pd}(S/I)\le6$. Quotient by a maximal regular sequence of linear forms on $S/I$, preserving the minimal graded resolution, then adjoin variables if necessary to obtain a polynomial ring with six variables. These operations preserve $F_2$ and the absence of linear relations.

In six variables,

$$
h_3=\binom83-4\cdot6=32
=\binom63+\binom52+\binom21.
$$

Hence Macaulay's theorem gives

$$
h_4\le\binom74+\binom63+\binom32=58,
$$

and therefore

$$
\boxed{
\rho=3,\ c=2
\quad\Longrightarrow\quad
\dim T\le\dim F_2
\le4\binom72-\binom94+58=16.
}
\tag{12}
$$

Together with [the determinant-end bounds](balanced-kernel-higher-rank-constraint.md#determinant-end-upper-bound), the rank-three conclusions are

$$
\dim T\le
\begin{cases}
16,&c=2,\\
35,&c=3\text{ or }4,\\
4,&c=5,\\
3,&c=6.
\end{cases}
\tag{13}
$$

The values in (12)--(13) are upper bounds, not sharpness claims.

## Actual endpoint consequence

For the actual balanced coefficient kernel, retain the first-generator defect $G_\eta$ and the generic endpoint nullity $d_x$ from [the orthogonal line theorem](balanced-kernel-orthogonal-line-geometry.md#first-generator-defect). Its injected quadratic images have generic rank at most $d_x$. Since $Q$ is increasing, (3) gives

$$
\dim G_\eta\le Q(d_x)\qquad(d_x\ge1).
\tag{14}
$$

The [small-defect closure](secondary-small-defect-closure.md) now gives

$$
\boxed{
d_x\le r,\qquad
q\ge\max\{7,Q(r)\},\qquad q\text{ odd}
\quad\Longrightarrow\quad R^{q+3}=0.
}
\tag{15}
$$

In particular, $d_x\le3$ suffices for every odd $q\ge35$, and $d_x\le4$ suffices for every odd $q\ge85$. For $d_x\le2$, the existing sharp bound five already gives closure throughout the permitted odd range $q\ge7$.

The sufficient endpoint range now grows on the order of $q^{1/4}$, since $Q(r)=r^4/8+O(r^3)$. This result does not show that the actual endpoint nullity lies in that range. It addresses the quadratic secondary obstruction; no vanishing of all higher secondary prolongations or unconditional new RC range is asserted.
