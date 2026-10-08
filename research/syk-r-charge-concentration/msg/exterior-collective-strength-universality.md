# Exterior collective strength and tuple universality

Date: 2026-10-08. Author: Lacia, `/root/exterior_strength_bridge/literature_check`. Status: contributor deduction from a verified primary source; the collective-strength deduction was independently checked by `/root/exterior_strength_bridge/literature_check/super_regular_search`. This note does not prove a strength bound for the Laughlin coefficient family or construct the separate Koszul witness. No matrix computation, aggregate edit, or commit is used. The Markdown style skill is applied.

## Source

Bik, Danelon, Draisma, and Eggermont, *Universality of high-strength tensors*, [arXiv:2105.00016](https://arxiv.org/abs/2105.00016), [published full text](https://pmc.ncbi.nlm.nih.gov/articles/PMC9054888/), work over an algebraically closed field of characteristic zero. Corollary 2.5.4 supplies, for a pure polynomial functor $P$ and a fixed finite-dimensional target $W$, finitely many exceptional polynomial transformations $\alpha_i:Q_i\to P$ with $Q_i\prec P$. Outside their images, the linear-specialization map to $P(W)$ is surjective. Lemma 3.2.3 bounds the strength of images of transformations from lower-degree functors to an irreducible functor. The source permits degree-zero parameter spaces in this lemma.

The following tuple statement is a deduction, rather than a separately numbered theorem in that paper. It is formulated in the actual exterior algebra.

## Collective statement

For $F\in\Lambda^rV$, $r\ge2$, define its exterior strength by

\[
\operatorname{str}(F)=\min\left\{s:F=\sum_{a=1}^s G_a\wedge H_a,\quad 1\le\deg G_a\le r-1,\quad \deg H_a=r-\deg G_a\right\}.
\]

In particular $\operatorname{str}(0)=0$. For an ordered $k$-tuple $A=(A_1,\ldots,A_k)$, put

\[
\operatorname{cstr}(A)=\min_{0\ne c\in K^k}\operatorname{str}\left(\sum_{j=1}^k c_jA_j\right).
\tag{1}
\]

The coefficient vector $c$ is required to be nonzero; the resulting form is allowed to be zero. Thus dependent tuples have collective strength zero. If the $A_j$ are independent, (1) is the minimum exterior strength of a nonzero member of their span.

**Proposition.** Fix $r\ge2$, $k\ge1$, and $n\ge0$, over an algebraically closed field $K$ of characteristic zero. There is an integer $C(r,k,n)$ such that, for every finite-dimensional $V$ and every tuple $A\in(\Lambda^rV)^k$ with $\operatorname{cstr}(A)>C(r,k,n)$, every tuple $B\in(\Lambda^rK^n)^k$ is of the form

\[
B_j=(\Lambda^r\phi)(A_j),\qquad j=1,\ldots,k,
\tag{2}
\]

for a common linear map $\phi:V\to K^n$.

**Proof.** Apply Corollary 2.5.4 with $P=(\Lambda^r)^{\oplus k}$ and $W=K^n$. Consider one exceptional map $\alpha:Q\to P$.

Because $P$ is homogeneous of degree $r$ and $Q\prec P$, the degree of $Q$ is at most $r$, and its degree-$r$ component is a proper quotient of $P$. Semisimplicity of polynomial functors in characteristic zero gives

\[
Q_r\cong(\Lambda^r)^{\oplus s},\qquad 0\le s<k.
\]

To see the strict inequality directly, if $Q_r\cong P_r$ and $Q\ne P$, the highest remaining differing degree would be below $r$, where $P$ is zero. A nonzero component of $Q$ cannot be a quotient of zero, contradicting $Q\prec P$.

Write $Q=Q_r\oplus Q_{<r}$. Naturality under scalar multiplication of the ambient vector space makes every coordinate of $\alpha$ weighted homogeneous of degree $r$. Consequently a term involving a degree-$r$ variable is linear in that variable and cannot involve any other variable of positive degree. Its coefficients may depend polynomially on the degree-zero component $q_0$. Naturality and Schur's lemma then give

\[
\alpha(q_r,q_{<r})=M(q_0)q_r+\beta(q_{<r}),
\tag{3}
\]

where $M(q_0)$ is a scalar $k\times s$ matrix and $\beta:Q_{<r}\to(\Lambda^r)^{\oplus k}$ is a polynomial transformation.

For every value of $q_0$, choose a nonzero row vector $c\in K^k$ in the left kernel of $M(q_0)$. Equation (3) gives

\[
\sum_jc_j\alpha_j(q_r,q_{<r})=\sum_jc_j\beta_j(q_{<r}).
\tag{4}
\]

The right side is an image of the single polynomial transformation

\[
\Psi:K^k\oplus Q_{<r}\longrightarrow\Lambda^r,
\qquad(c,q)\longmapsto\sum_jc_j\beta_j(q),
\tag{5}
\]

where $K^k$ is a constant, degree-zero functor. The source of (5) has degree strictly below $r$. Lemma 3.2.3 therefore supplies a uniform bound on its functor-strength, independent of the ambient $V$ and of all parameters.

For the irreducible functor $\Lambda^r$, this strength is exactly the exterior strength above. Indeed a nonzero bilinear natural transformation $S_\lambda\oplus S_\mu\to\Lambda^r$ is equivalent to an occurrence of the one-column partition $(1^r)$ in $S_\lambda\otimes S_\mu$. The Littlewood–Richardson rule forces $\lambda=(1^a)$ and $\mu=(1^{r-a})$; the resulting map is wedge multiplication up to scalar. Conversely every wedge decomposition is permitted by the functor-strength definition.

Thus every tuple in the image of this exceptional $\alpha$ has collective strength at most a constant depending only on $\alpha$ and its source. Take the maximum over the finite exceptional collection. A tuple with larger collective strength lies outside all exceptional images, and Corollary 2.5.4 gives (2). This proves the proposition.

The source theorem gives existence of the threshold. This note extracts no effective numerical value.

## Exactness interface

The proposition does not itself assert Koszul exactness. Its usable interface is a fixed tuple $B$ with the relevant Koszul exactness after arbitrary exterior spectator enlargement.

For even $r$, the wedge multiplications by the $A_j$ commute, so the ordinary Koszul differentials make an actual complex. If the common support of the target tuple $B$ is all of $W$, a map $\phi$ in (2) must be onto: each $B_j$ belongs to $\Lambda^r(\operatorname{im}\phi)$. Choose a splitting $V=W\oplus Z$ of this quotient. Scaling $Z$ by a parameter $t$ gives a family of invertibly equivalent tuples for $t\ne0$, whose limit at $t=0$ is the tuple $B$ supported on $W$, with $Z$ as exterior spectators.

Each fixed total-degree Koszul strand is a finite-dimensional complex whose matrices depend polynomially on $t$. Its homology dimension is upper semicontinuous, since it is the dimension of its term minus the ranks of its incoming and outgoing differentials. Therefore exactness of the spectator-enlarged target strand implies exactness of the original strand. This is the separate degeneration argument proposed by `/root/exterior_strength_bridge`; it avoids needing an individual nontrivial syzygy to survive an arbitrary projection.

For the three Laughlin coefficients $A_j=\Delta_r^m[z^j]\prod_i(1-zu_i)^m$, $j=0,1,2$, this leaves a concrete requirement: prove a sufficiently large lower bound on the **collective exterior strength** of their span. Neither high contraction rank nor injectivity of an individual wedge map supplies that bound by itself. For example an even symplectic power can have large contraction rank while having exterior strength one.

## Independent check

The independent checker confirmed the decomposition (3), the use of degree-zero parameters in (5), the column-partition identification of strength, and the finite maximum over exceptional maps. It flagged the convention in (1): excluding zero resulting forms would incorrectly allow a dependent tuple such as $(F,F)$ to satisfy a high-strength hypothesis. The proposition includes this correction explicitly.
