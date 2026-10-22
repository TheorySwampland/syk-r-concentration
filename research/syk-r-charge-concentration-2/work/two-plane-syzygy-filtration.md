# Two-plane syzygy filtration

Date: 2026-10-22. Author: Lacia research team. Status: exact support and filtration deductions from the uniform four-plane gap; an adjacent-degree syzygy bound remains missing. No finite instance, enumeration, numerical rank, or new RC vanishing is claimed.

The [uniform four-plane quotient theorem](exterior-rank-stratum-fkn-gap.md#uniform-four-plane-quotient-injection) strengthens the hypotheses on every moving exceptional two-plane quotient for all sufficiently large odd $q$. The resulting condition rules out linear coefficient syzygies. It also gives a useful route to bounding the full degree-$(q-1)$ syzygy space: restriction to one additional two-plane quotient works if its degree-$(q-2)$ syzygies are sufficiently small. The present note identifies that missing statement quantitatively; it does not infer it from restriction injectivity of the generators.

## Hypothesis

Put $n=3q+1$, with $q\ge5$ odd. Let $T$ have dimension $n$, and suppose $\beta\in\Lambda^qT$ has
\[
\beta\bmod L:\Lambda^{q-1}(T/L)\longrightarrow\Lambda^{2q-1}(T/L)
\quad\text{injective for every }L\in\operatorname{Gr}(2,T).
\tag{1}
\]
The cited four-plane theorem supplies (1) for $\beta=C\bmod U$ simultaneously for every moving two-plane $U$ of a generic full coefficient on dimension $3q+3$, for all sufficiently large odd $q$.

Let
\[
W=\langle\beta,h,u\rangle\subset\operatorname{Ann}(\beta)^q,
\qquad \dim W=3,\qquad W W=0.
\tag{2}
\]
The same theorem gives
\[
W\cap(L)=0\qquad\text{for every two-plane }L\subset T.
\tag{3}
\]
In particular, $W\to\Lambda^q(T/L)$ is injective. For a space $R$ carrying an injective image $W_R$ of $W$, write
\[
S_r(R,W_R)
=\ker\left(W_R\otimes\Lambda^rR\longrightarrow\Lambda^{q+r}R\right),
\qquad s_r(R,W_R)=\dim S_r(R,W_R).
\tag{4}
\]
The space previously denoted $S_W$ is $S_{q-1}(T,W)$.

## Coefficient support

Condition (1) has the following strengthening of the obvious low-degree annihilator restriction:
\[
\boxed{\qquad
\beta\notin(A)\quad\text{whenever }\dim A\le q+1.
\qquad}
\tag{5}
\]
If $\dim A\ge2$, choose $L\subset A$ of dimension two. Were $\beta\in(A)$, then $\beta\bmod L$ would be annihilated by the nonzero top wedge of $A/L$, whose degree is at most $q-1$. A nonzero exterior multiple raises this annihilator to degree $q-1$, contradicting (1). If $\dim A<2$, choose a two-plane containing $A$; the quotient coefficient would be zero, again contradicting (1).

Suppose an actual syzygy has the form
\[
w_1a_1+\cdots+w_ra_r=0,
\qquad
a_i\in\Lambda^s A,
\tag{6}
\]
where both the $w_i$ and the $a_i$ are linearly independent. Taking the component of $A$-degree $s$ shows that every $w_i$ vanishes modulo $A$: after a splitting $T=A\oplus B$, that component is the tensor $\sum_i a_i\otimes(w_i\bmod A)$, and independence of the $a_i$ makes every coefficient zero.

Thus, if the generator span $\langle w_1,\ldots,w_r\rangle$ contains a form satisfying (1), necessarily
\[
\dim A\ge q+2.
\tag{7}
\]
This applies in particular to every tensor-rank-three syzygy of $W$, since its generator span is all of $W$ and contains $\beta$.

The forms satisfying (1) constitute a Zariski-open subset of $\Lambda^qT$: its complement is the projection of a closed determinantal incidence over the projective two-plane Grassmannian. Hence a nonempty open subset of $W$ has the same property. Formula (7) also applies to any generator pencil meeting that open subset. It is not asserted that every pencil meets it.

An unconditional consequence for all generator pencils is
\[
\boxed{S_1(T,W)=0.}
\tag{8}
\]
Indeed, put a nonzero linear-coefficient syzygy in tensor-rank form (6). Its independent coefficient vectors span an $r$-plane $A$, with $1\le r\le3$. If $r\le2$, the conclusion $w_i\in(A)$ contradicts (3), enlarging $A$ to a two-plane when necessary. If $r=3$, it contradicts (5). This argument uses the actual common coefficient vectors in the relation.

The same linear-syzygy conclusion and its consequence for carrier rigidity are proved in [the two-plane carrier note](two-plane-carrier-rigidity.md#absence-of-a-linear-coefficient-relation). The support bound does not control general degree-$(q-2)$ coefficient forms: three such forms may have joint support all of $T$. In particular, (8) is not a proof of vanishing in every coefficient degree below $q-1$.

## Two-plane coefficient filtration

Fix any two-plane $L\subset T$ and set $Q=T/L$, so $\dim Q=3q-1$. The injection (3) identifies $W$ with a three-space $W_Q$. Filter the coefficient factor $\Lambda^rT$ by the number of factors in $L$.

Restriction gives a map
\[
S_r(T,W)\longrightarrow S_r(Q,W_Q).
\]
For a syzygy in its kernel, the coefficient terms of least $L$-degree one satisfy the syzygy equation for $W_Q$ in coefficient degree $r-1$. Terms of higher $L$-degree in the generators cannot enter this leading equation. If that degree-one coefficient vanishes, the remaining coefficient is in $\Lambda^2L\otimes\Lambda^{r-2}Q$ and satisfies the quotient syzygy equation in degree $r-2$. Consequently,
\[
\boxed{\quad
s_r(T,W)
\le s_r(Q,W_Q)+2s_{r-1}(Q,W_Q)+s_{r-2}(Q,W_Q).
\quad}
\tag{9}
\]
This is an associated-graded injection on each successive kernel quotient, not a claim that every quotient syzygy lifts.

Put
\[
e=\binom{3q+1}{q-1},\qquad
K_q=\binom{3q-1}{q-1}.
\]
Because $\beta_Q$ is injective in degree $q-1$, the multiplication map on $W_Q\otimes\Lambda^{q-1}Q$ has rank at least $K_q$. Its source has dimension $3K_q$. Therefore (9) gives
\[
\boxed{\quad
\dim S_W\le
2K_q+2s_{q-2}(Q,W_Q)+s_{q-3}(Q,W_Q).
\quad}
\tag{10}
\]

The quotient relation space itself is necessarily large. Top-wedge duality identifies $\Lambda^{2q-1}Q$ with $(\Lambda^qQ)^*\otimes\det Q$, of dimension $2K_q$. Since $W_QW_Q=0$, every product in the image of $W_Q\otimes\Lambda^{q-1}Q$ pairs to zero with all three generators of $W_Q$. Its rank is at most $2K_q-3$, giving
\[
K_q+3\le s_{q-1}(Q,W_Q)\le2K_q.
\]
Thus a quotient fiber has exponentially many syzygies even under the strong gap. The useful statement below is injectivity of restriction for syzygies that lift from the same three actual generators; a small quotient fiber or Cartan generation on that fiber cannot be assumed.

In particular, if $S_{q-2}(Q,W_Q)=0$ for even one two-plane quotient, then $S_{q-3}(Q,W_Q)=0$ as well and
\[
\dim S_W\le2K_q.
\tag{11}
\]
The downward vanishing implication follows because any nonzero vector-valued coefficient form has a nonzero exterior multiple in the next degree, and multiplying a syzygy by a vector preserves the syzygy equation.

There is also a quantitative version. The syzygies in (4) form a graded submodule of $W_Q\otimes\Lambda Q$. The elementary upper-shadow inequality, applied to initial monomials separately in the three coefficient components, gives
\[
s_{r+1}(Q,W_Q)\ge
\frac{\dim Q-r}{r+1}s_r(Q,W_Q).
\tag{12}
\]
To justify this inequality without a generic-initial assumption, take leading monomials of a basis for the degree-$r$ subspace in a module term order. Every nonzero multiplication of one such leading monomial by a new coordinate is the leading monomial of an element in the next syzygy degree. For each component, the bipartite inclusion graph between $r$-subsets and $(r+1)$-subsets has degrees $\dim Q-r$ and $r+1$. Counting its edges gives (12).

At $r=q-3$, (12) yields
\[
s_{q-3}(Q,W_Q)
\le\frac{q-2}{2q+2}s_{q-2}(Q,W_Q),
\]
so (10) implies
\[
\boxed{\quad
\dim S_W\le2K_q+
\left(2+\frac{q-2}{2q+2}\right)s_{q-2}(Q,W_Q).
\quad}
\tag{13}
\]

## Required adjacent-degree bound

The [uniform quotient cap and collective incidence](restriction-core-quotient-cap.md#complete-exclusion-of-the-contraction-generated-branch) show that every remaining generic independent obstruction must have
\[
t_W:=\dim(S_W/D_W)
\ge 2e-2K_q-5n+4,
\tag{14}
\]
where $D_W$ is the Cartan contraction span. Since $t_W\le\dim S_W$, equations (10) and (14) are incompatible whenever
\[
2s_{q-2}(Q,W_Q)+s_{q-3}(Q,W_Q)
<2e-4K_q-5n+4.
\tag{15}
\]
It is therefore sufficient to find, for each relevant $W$, one quotient satisfying
\[
\left(2+\frac{q-2}{2q+2}\right)s_{q-2}(Q,W_Q)
<2e-4K_q-5n+4.
\tag{16}
\]
The right side is positive for every $q\ge11$. Indeed, $e\ge\binom n4$ and
\[
2e-4K_q
=2e\frac{q^2-9q-4}{3q(3q+1)}
\ge\frac{(3q-1)(3q-2)(q^2-9q-4)}{12}
\ge\frac{q^3}{3}>15q+1=5n-4.
\]
The penultimate inequality uses $q^2-9q-4\ge q$ and $3q-2\ge2q$ for $q\ge11$. The exact asymptotic ratio
\[
\frac{K_q}{e}=\frac{(2q+2)(2q+1)}{3q(3q+1)}
\longrightarrow\frac49
\]
gives $2e-4K_q\sim2e/9$, while $n$ is linear. Thus vanishing of the degree-$(q-2)$ quotient syzygies would be more than sufficient; a small fixed fraction of $K_q$ would also suffice asymptotically.

Neither (15) nor (16) is proved here. The existing quotient gap controls multiplication by the single coefficient $\beta_Q$ and ensures that the generators remain independent. It does not state injectivity of multiplication by the whole three-space $W_Q$ on coefficient degree $q-2$. Contracting a general relation differentiates the generators as well as its coefficients, so it does not reduce that relation to one of the linear syzygies excluded by (8). Ignoring those derivative terms would be an invalid step.

The new conclusions are the actual support restriction (5)–(7), linear-syzygy vanishing (8), and the reduction (10)–(16). The remaining gap is a collective adjacent-degree statement about the same three generators, not an individual action-rank estimate or a count of formal presentation types.

The subsequent [odd coefficient Koszul analysis](odd-coefficient-koszul-obstruction.md) excludes reversed Koszul boundaries uniformly on all four-plane quotients, using an actual strength bound for the same quotient coefficient. Reversed first homology is nevertheless necessarily large, and varies with the coefficient triple, so that result supplies no upper bound in (16).
