# Conormal product for a symplectic factor family

Date: 2026-10-06. Author: Lacia (`conormal_factor`). Scope: characteristic zero, odd $q\ge3$, $\dim V=3q$. The exact product calculation below was independently recovered by delegated agent `primitive_product`; that agent also reviewed the separate elementary bound and reachability statement, finding no error. This note verifies the conormal inequality for one structured family; it does not establish the universal inequality or a new RC range.

The [combined conormal target](kernel-incidence.md) asks for
\[
\dim(L^2+RT)\ge\dim L,
\qquad
L=\operatorname{Ann}^{q}(\alpha),\quad
R=\operatorname{Ann}^{q-1}(\alpha),\quad
T=\operatorname{Ann}^{q+1}(\alpha).
\]
Here the products denote their linear span in the exterior algebra. This note proves the estimate, with an exact dimension, when
\[
q=2k+1,\quad V=\langle v\rangle\oplus W,\quad
\dim W=6k+2,\quad \alpha=v\wedge\omega^k,
\]
where $k\ge1$ and $\omega\in\Lambda^2W$ is nondegenerate.

## Exact statement

Put $m=3k+1$, so $\dim W=2m$, and write $\mathsf L=\omega\wedge-$. For $r\le m$, let $P^rW=\ker(\mathsf L^{m-r+1}:\Lambda^rW\to\Lambda^{2m-r+2}W)$ be the primitive subspace. Then
\[
\begin{aligned}
L&=v\wedge\Lambda^{2k}W,\\
R&=v\wedge\Lambda^{2k-1}W,\\
T&=(v\wedge\Lambda^{2k+1}W)\oplus P^{2k+2}W.
\end{aligned}
\tag{1}
\]
The exact product is
\[
\boxed{
P^{2k+2}W\wedge\Lambda^{2k-1}W
=\ker\bigl(\mathsf L^k:\Lambda^{4k+1}W\longrightarrow\Lambda^{6k+1}W\bigr).
}
\tag{2}
\]
Consequently
\[
\boxed{
\dim(L^2+RT)
=\binom{6k+2}{2k+1}-(6k+2)
=2\dim L-(3q-1)
>\dim L.
}
\tag{3}
\]
Thus the product in (2) is not the whole target: its missing component has dimension $3q-1$.

## Annihilator calculation

For $z=v\wedge x+y\in\Lambda^rV$, with $x\in\Lambda^{r-1}W$ and $y\in\Lambda^rW$, one has $\alpha z=v\wedge\omega^ky$. Symplectic linear Lefschetz decomposition makes $\mathsf L^k$ injective through degree $m-k=2k+1$; in degree $2k+2$, its kernel is exactly $P^{2k+2}W$. This proves (1).

In particular $L^2=0$, and
\[
L^2+RT=v\wedge U,\qquad
U:=P^{2k+2}W\wedge\Lambda^{2k-1}W\subset\Lambda^{4k+1}W.
\tag{4}
\]
Since $v\wedge-$ is injective on $\Lambda W$, the desired dimension is $\dim U$.

To calculate $U$, take its annihilator under the perfect top-degree exterior pairing:
\[
A=U^\perp\subset\Lambda^{2k+1}W.
\]
The standard symplectic exterior decomposition is multiplicity free:
\[
\Lambda^{2k+1}W
=\bigoplus_{j=0}^{k}\mathsf L^jP^{2k+1-2j}W.
\tag{5}
\]
Its nonzero summands are pairwise nonisomorphic irreducible symplectic representations. Therefore the symplectic-invariant subspace $A$ is a direct sum of some of these summands. These familiar representation facts can be formulated over $\mathbb C$; the resulting equality descends to any characteristic-zero base field. The elementary argument in the next section independently proves the needed dimension inequality without using irreducibility.

The last summand $\mathsf L^kW$ belongs to $A$, because $\mathsf L^kp=0$ for every $p\in P^{2k+2}W$.

For each $0\le j<k$, put $a=2k+2$ and $r=2k+1-2j$. Choose a symplectic basis with $\omega=\sum_{i=1}^{m}e_i\wedge f_i$, and set
\[
\eta=\mathsf L^j(e_1\wedge\cdots\wedge e_r),\qquad
p=f_1\wedge\cdots\wedge f_r\wedge e_{r+1}\wedge\cdots\wedge e_a.
\tag{6}
\]
The $a$ factors of $p$ occupy distinct symplectic pairs, so $p$ is primitive. The vector $\eta$ belongs to the $j$th summand in (5). Moreover $p\eta\ne0$: after multiplying $p$ by $e_1\wedge\cdots\wedge e_r$, every summand of $\omega^j$ involving one of the first $a$ pairs vanishes, while the surviving expansion is a nonzero sum over $j$-subsets of the remaining $m-a=k-1$ pairs. There are such subsets because $j<k$. Distinct subsets give distinct coordinate monomials, each with nonzero coefficient $j!$ up to sign.

The degree of $p\eta$ is $4k+3$, so the perfect pairing supplies a $\beta\in\Lambda^{2k-1}W$ with $p\eta\beta\ne0$. Hence $\eta\notin A$, excluding the entire $j$th irreducible summand from $A$. We conclude
\[
A=\mathsf L^kW.
\tag{7}
\]
Taking annihilators proves (2): a vector $u\in\Lambda^{4k+1}W$ annihilates $\mathsf L^kW$ exactly when $\mathsf L^ku=0$. Since $\mathsf L^k$ is injective on $W$, this annihilator has codimension $\dim W=6k+2$.

Finally $\binom{6k+2}{2k+1}=2\binom{6k+2}{2k}$ and $\dim L=\binom{6k+2}{2k}$. Because $2\le2k<(6k+2)/2$,
\[
\dim L\ge\binom{6k+2}{2}>6k+2,
\]
which gives the strict inequality in (3).

## Elementary dimension bound

The following proof already establishes $\dim U\ge\dim L$ using coordinate monomials and binomial coefficients alone, once (1) is known.

Consider a degree-$4k+1$ coordinate monomial in the same symplectic basis. If it occupies at least $2k+2$ distinct symplectic pairs, choose one of its factors from each of $2k+2$ such pairs. Their wedge is a primitive $(2k+2)$-form, because multiplying by $\omega^k$ would require $k$ untouched pairs and only $k-1$ remain. The complementary factors have degree $2k-1$. Thus this coordinate monomial belongs to $U$.

A degree-$4k+1$ monomial always occupies at least $2k+1$ pairs. Those occupying exactly $2k+1$ pairs have $2k$ doubled pairs and one single factor. Their count is
\[
E=(6k+2)\binom{3k}{2k}.
\]
All other coordinate monomials therefore give independent vectors in $U$, proving
\[
\dim U\ge\binom{6k+2}{2k+1}-E=2\dim L-E.
\tag{8}
\]
For $k=1$, $E=24<28=\dim L$. For $k\ge2$, Vandermonde's identity gives
\[
\binom{6k+2}{2k}
\ge\binom{3k}{k}\binom{3k+2}{k}
\ge\binom{3k}{k}^2.
\]
Also
\[
\binom{3k}{k}\ge\binom{3k}{2}\ge6k+2,
\]
where the last inequality holds already at $k=2$ and its quadratic difference increases for $k\ge2$. Hence $\dim L\ge E$ and (8) proves the required inequality. This coordinate argument gives a weaker dimension than (3), but directly rules out this family as a counterexample to the proposed conormal estimate.

## Scope

The family is lower singular, since $v$ annihilates $\alpha$. Nevertheless its endpoint annihilator is entirely divisible by $v$. Consequently it is not reachable from a lower-regular form $B\in L$: every such $B$ is also divisible by $v$ and has nonzero lower annihilators. Thus this example verifies the stronger unrestricted conormal test on one family, while the generic-incidence problem specifically needs the test on reachable strata. No conclusion about the other lower-singular strata follows from this calculation.
