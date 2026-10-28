# Upper torsion on determinant rays

Date: 2026-10-28. Status: the support theorem, finite fixed-type multiplicity, and eventual removal of the upper Euler term below are proved. No positive Euler family or nonzero first-wall homology is asserted. Independent review is pending.

The unit [entry](../ENTRY.md) was reread in full after resumption from the paused checkpoint. This continuation uses the accepted [four-term matching complex](matching-specht-isolation.md) and its sign convention. It does not repeat the excluded monomial constructions, enumerate physical parameter pairs, or calculate numerical ranks.

## The actual upper module

Let q be odd with $q\ge3$, let $\dim V=N>2q$, and put

$$
S=\operatorname{Sym}((\Lambda^qV)^*),\qquad
\mathcal C=\sum_{|I|=q}c_Ie_I.
$$

At physical degree $N-2$ there is no outgoing differential, so the actual universal cohomology is the finitely generated graded module

$$
\mathcal T
=\mathcal H^{N-2}
=\operatorname{coker}\left[
S(-1)\otimes\Lambda^{N-q-2}V
\xrightarrow{\ \mathcal C\wedge-\ }
S\otimes\Lambda^{N-2}V
\right].
\tag{1}
$$

Its fiber at a coefficient C is the cokernel of that displayed multiplication map. Top exterior pairing identifies the dual of the fiber map with

$$
C\wedge-:\Lambda^2V\longrightarrow\Lambda^{q+2}V.
$$

Consequently its set-theoretic support is exactly

$$
\boxed{
\operatorname{Supp}_S\mathcal T
=\{C:\text{there exists }0\ne\alpha\in\Lambda^2V
\text{ with }C\alpha=0\}.}
\tag{2}
$$

This is a support statement for the actual presentation, rather than a claim that generic vanishing eliminates every homogeneous piece. The identification follows by right exactness of specialization and Nakayama's lemma.

## Every point of this support is unstable

**Theorem.** For $N>2q$, the support (2) is contained in the $\mathrm{SL}(V)$ nullcone.

**Proof.** Let $0\ne\alpha\in\Lambda^2V$ satisfy $C\alpha=0$, and write $\operatorname{rank}\alpha=2s$. Choose

$$
V=U\oplus W,\qquad \dim U=2s,\qquad \alpha\in\Lambda^2U
$$

with $\alpha$ nondegenerate on U. Decompose C by U degree:

$$
C=\sum_i C_i,\qquad
C_i\in\Lambda^iU\otimes\Lambda^{q-i}W.
$$

Multiplication by $\alpha$ preserves the W degree, so $\alpha C_i=0$ separately for each i. Symplectic Lefschetz injectivity says that

$$
\alpha:\Lambda^iU\longrightarrow\Lambda^{i+2}U
$$

is injective for $i<s$. Therefore every nonzero component $C_i$ has $i\ge s$. In particular $s\le q$ if $C\ne0$.

Now use the actual one-parameter subgroup of $\mathrm{SL}(V)$ with weights

$$
N-2s\ \text{on }U,\qquad -2s\ \text{on }W.
\tag{3}
$$

Its determinant weight is zero. The weight of $C_i$ is

$$
i(N-2s)-2s(q-i)=iN-2sq
\ge s(N-2q)>0.
\tag{4}
$$

Hence this subgroup sends C to zero as its parameter tends to zero. Thus C is in the nullcone. The case $C=0$ is immediate. $\square$

The assertion is special to a degree-two annihilator. It does not replace the much stronger and false blanket assertion that every form with some lower-degree annihilator is unstable.

An equivalent useful consequence is that every semistable q-form on an N-space with $N>2q$ acts injectively on $\Lambda^2V$. The argument supplies the destabilizing subgroup for each failure.

## Fixed special-linear types occur only finitely often

Put

$$
G=\mathrm{SL}(V),\qquad R=S^G,\qquad R_+=\bigoplus_{d>0}R_d.
$$

Every positive-degree invariant vanishes on (2), by the preceding one-parameter subgroup. Since $\mathcal T$ is finitely generated over S, it follows that

$$
\boxed{(R_+)^a\mathcal T=0\quad\text{for some finite }a.}
\tag{5}
$$

Here no reducedness of the nullcone or support scheme is assumed. To see the nilpotent conclusion precisely, choose finitely many homogeneous algebra generators $f_1,\ldots,f_b$ of R in positive degree. The support theorem puts each $f_i$ in $\sqrt{\operatorname{Ann}_S\mathcal T}$, so $f_i^{a_i}\mathcal T=0$ for some $a_i$. Then (5) holds with $a=1+\sum_i(a_i-1)$.

For every fixed finite-dimensional irreducible G-module F, the covariant module

$$
\mathcal T[F]=\operatorname{Hom}_G(F,\mathcal T)
\cong(\mathcal T\otimes F^*)^G
$$

is finitely generated over R. The finite generation of polynomial covariants for reductive groups is stated in [Kraft–Schwarz, Section 3](https://arxiv.org/pdf/1112.3634#page=7). Its extension to this module is direct: choose a finite-dimensional G-stable generating space E and a surjection $S\otimes E\twoheadrightarrow\mathcal T$. Exactness of G-invariants in characteristic zero gives a surjection from the finite polynomial-covariant module $(S\otimes E\otimes F^*)^G$.

The quotient $R/(R_+)^a$ is finite-dimensional. Combining finite generation with (5) proves

$$
\boxed{
\dim_{\mathbb C}\operatorname{Hom}_G(F,\mathcal H^{N-2})<\infty.}
\tag{6}
$$

In particular, for every fixed F,

$$
\operatorname{Hom}_G(F,\mathcal H_j^{N-2})=0
\quad\text{for all sufficiently large coefficient degrees }j.
\tag{7}
$$

The cutoff can depend on F, q, and N. No effective cutoff is obtained here. Equation (7) is stronger than generic rank zero for this specified fixed-type question, while still allowing infinitely many distinct G-types across the entire torsion module.

## Determinant translation in the matching strand

Return to the first wall

$$
N=3q+3,\qquad r=2q+2.
$$

Choose a polynomial partition $\nu_0$ of size $qm_0+r$ and length at most N. Put

$$
g=\gcd(N,q),\qquad d_0=N/g,\qquad a_0=q/g,
$$

and define the determinant ray

$$
m_k=m_0+kd_0,\qquad
\nu_k=\nu_0+ka_0(1^N),\qquad
\lambda_k=\nu_k'.
\tag{8}
$$

The size relation $|\nu_k|=qm_k+r$ is retained exactly. Restriction to $\mathrm{SL}(V)$ removes the determinant shift, so all $\mathbb S_{\nu_k}V$ have the same special-linear type.

For the four chain multiplicities of [matching-specht-isolation.md](matching-specht-isolation.md), write

$$
A_t(k)=[s_{\lambda_k}]\,e_{m_k+t}[h_q]h_{2q+2-qt},
\qquad t=-1,0,1,2,
$$

and denote the corresponding homology dimensions by $B_t(k)$. Thus $B_0(k)=h_{m_k,\lambda_k}$ and $B_{-1}(k)=0$. The top term $B_2(k)$ is the multiplicity of the fixed special-linear type in

$$
\mathcal H_{m_k+2}^{N-2},
$$

after the fixed dual and determinant conventions. Equation (7) consequently gives the actual all-degree consequence

$$
\boxed{B_2(k)=0\quad\text{for every sufficiently large }k.}
\tag{9}
$$

This is a statement about the homology of the full matching differential. It is not obtained by deleting a chain summand or replacing a generic rank with a coefficient-degree rank.

The exact Euler identity therefore becomes, on this eventual part of the ray,

$$
\boxed{
h_{m_k,\lambda_k}
=\chi_k+B_1(k)\ge\chi_k,\qquad
\chi_k=A_0(k)-A_{-1}(k)-A_1(k)+A_2(k).}
\tag{10}
$$

Hence positivity of $\chi_k$ at some k beyond the cutoff in (9) would prove genuine nonzero first-wall homology. Positivity for arbitrarily large k on a fixed ray would be a cutoff-free sufficient certificate. Neither positivity assertion follows from (9).

The current numerical representation restrictions do not obstruct taking such a ray: for k large, $\lambda_{k,1}=N$ and

$$
\begin{aligned}
\ell(\lambda_k)&=\nu_{0,1}+ka_0,\\
m_k+1-\ell(\lambda_k)&=m_0+1-\nu_{0,1}
+k(N-q)/g,\\
\tau_q(\lambda_k)&=\sum_{i=q+1}^N\nu_{0,i}
+kq(N-q)/g.
\end{aligned}
\tag{11}
$$

Thus both the tail and the deficit grow. This observation does not prove occurrence of these partitions in a chain or in homology.

## Remaining spectral obligation

The upper torsion term is now controlled along every fixed special-linear type. The remaining terms in (10), especially the actual central homology $B_1(k)$, cannot be omitted. A negative Euler coefficient is compatible with zero or nonzero $B_0(k)$, while a positive one beyond (9) would force nonzero $B_0(k)$.

The companion [determinant-ray theorem](matching-superposed-isolation.md) now proves that $\chi_k$ is strictly negative for all sufficiently large k on every fixed ray. Thus the asymptotic positive-Euler criterion just made legitimate by (9) cannot itself produce a counterexample. The sign conclusion retains all four chain multiplicities and their exact invariant-ring grading period.

That companion also proves that every hypothetical first-wall defect is detected on the single hook ray $\lambda_k=(N^{kq/g},N-1)$, $m_k=1+kN/g$, with an exact normalized generic-rank limit. The actual middle differential on that family is still unknown. Neither the upper-support theorem nor the negative Euler sign decides its homology; exceptional coefficient degrees, moving-type Euler families, and direct differential arguments remain separate possibilities.
