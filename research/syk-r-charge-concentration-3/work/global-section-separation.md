# A rank floor for a global kernel section

Date: 2026-10-28. Status: a uniform exclusion of low-input-rank global sections on the inherited top-injection open. Four-coefficient levelness and universal RC remain unresolved.

Every nonzero global kernel section requires at least $2s+4$ independent input linear forms in every vector-Koszul representative of its shared source tensor. This is an actual restriction on a possible global section, not only on its value along one line. The proof identifies that tensor with the multiplication symbol of a penultimate potential in the symplectic quotient. The ambient symbol bound is sharp; its sharp model is not asserted to be an actual generic socle class.

## Setup

Let

$$
\dim U=M=6s+4,\qquad s\ge2,\qquad
D=L^s,\qquad F=\Lambda U/(D),\qquad t=4s+1.
$$

Let $g=(a,b,c,d)$ have degrees $(2s+1,2s+2,2s+2,2s+3)$, and put $I=(a,b,c,d)F$. Use the inherited nonempty coefficient open where the top map

$$
\mu_g:B\longrightarrow F_t,
\qquad
B=F_{2s}\oplus(\Lambda^{2s-1}U)^{\oplus2}
\oplus\Lambda^{2s-2}U,
$$

$$
\mu_g(\alpha,\beta,\gamma,\delta)
=a\alpha+b\beta+c\gamma+d\delta
\tag{1}
$$

is injective. Its image is $I_t$.

The inherited [global kernel identification](https://github.com/TheorySwampland/research-atlas-cache/blob/3849a09/problem/0039-syk-r-charge-concentration/attempt/20261027-primitive-detection/work/symplectic-kernel-bundle.md) gives

$$
H^0(\mathbb P(U),\mathcal K(1))\cong\operatorname{Soc}(F/I)_{t-1}.
$$

If $[r]\ne0$ is such a socle class, choose $r\in F_{t-1}$. Since $vr\in I_t$ for every $v\in U$, (1) determines a unique linear source map

$$
\eta_r:U\longrightarrow B,
\qquad \mu_g\eta_r(v)=vr.
\tag{2}
$$

Changing $r$ by an element of $I_{t-1}$ changes $\eta_r$ by the corresponding vector-Koszul gauge, with the fixed parity signs arising from moving $v$ past $a,b,c,d$. Conversely every gauge representative of this global source section is obtained in this way. The $D$ relation in the first source component is already included in $F_{2s}$.

## Sharp ambient multiplication rank

For $r\in F_{t-1}$ define

$$
m_r:U\longrightarrow F_t,
\qquad m_r(v)=vr.
$$

**Theorem.** Every nonzero $r\in F_{4s}$ satisfies

$$
\boxed{\operatorname{rank}m_r\ge2s+4,
\qquad \dim\ker m_r\le4s.}
\tag{3}
$$

If $r$ belongs to the lower primitive summand $L^{s-1}P_L^{2s+2}U$, the stronger bound is

$$
\boxed{\operatorname{rank}m_r\ge4s+2.}
\tag{4}
$$

This is the dimension-$6s+4$ version of the inherited [penultimate-symbol argument](../../syk-r-charge-concentration-2/work/symplectic-penultimate-symbol-rank-20261027.md), with its two primitive degrees and resulting ranks retained explicitly.

Write $n=M/2=3s+2$. The Lefschetz decomposition gives

$$
F_{4s}=L^{s-2}P_L^{2s+4}U\oplus L^{s-1}P_L^{2s+2}U,
\qquad
F_{4s+1}=L^{s-1}P_L^{2s+3}U.
\tag{5}
$$

After removing $L^{s-1}$ from the target, the first summand has symbol

$$
v\longmapsto\frac1{s-1}\iota_v h,
\qquad h\in P_L^{2s+4}U,
\tag{6}
$$

up to the fixed contraction sign. The second has symbol

$$
v\longmapsto\pi_{2s+3}(v g),
\qquad g\in P_L^{2s+2}U.
\tag{7}
$$

For completeness, in (6) the primitive part of $vh$ is killed by $L^{s-2}$; the surviving $L$ component has denominator $n-(2s+4)+1=s-1$. Thus the coefficient in (6) is nonzero throughout $s\ge2$.

The projective locus where $\operatorname{rank}m_r\le R$ is closed and symplectic-invariant. The highest-weight degeneration used in the inherited symbol theorem shows that any nonempty such locus contains a highest-weight line of one of the two distinct irreducible summands in (5). It therefore suffices to calculate those two ranks.

In a Darboux basis, the first highest vector is

$$
h=e_1\cdots e_{2s+4}.
$$

It exists since $2s+4\le3s+2$. Its contractions span the $2s+4$ independent forms obtained by deleting one factor, giving rank $2s+4$.

For the second highest vector take $g=e_1\cdots e_{2s+2}$. Its primitive wedge symbol has kernel exactly $\langle e_1,\ldots,e_{2s+2}\rangle$. The other Darboux basis vectors give nonzero outputs with distinct weights. In particular, for $v=f_i$ in the support, primitive projection subtracts $L\iota_{f_i}g/(s+1)$; the coefficient of the monomial containing the full $i$th pair is a nonzero multiple of $1-1/(s+1)$. Thus this rank is

$$
M-(2s+2)=4s+2.
$$

The smaller of these ranks is $2s+4$, proving (3); applying the same degeneration within the second irreducible summand proves (4). The displayed first highest vector proves sharpness of (3) in the ambient symplectic quotient.

## Gauge-uniform global exclusion

For every potential representative of a nonzero socle class, $r\notin I_{t-1}$ and hence $r\ne0$ in $F_{t-1}$. Since $\mu_g$ is injective, (2) gives

$$
\operatorname{rank}\eta_r=\operatorname{rank}m_r.
$$

Consequently

$$
\boxed{\operatorname{rank}\eta_r\ge2s+4
\quad\text{for every gauge representative of every nonzero global kernel section}.}
\tag{8}
$$

Equivalently, no nonzero global kernel section has a representative

$$
\eta(v)=\sum_{j=1}^{\rho}\ell_j(v)\,b_j,
\qquad b_j\in B,
\qquad \rho\le2s+3.
\tag{9}
$$

In particular, such a section cannot depend on only a bounded number of input linear forms as $s$ grows. If any representative vanishes on $4s+1$ independent input vectors, the global section is zero. If a representative potential lies entirely in the lower primitive summand in (5), its source-map rank is at least $4s+2$.

The qualification “every gauge representative” matters. The statement is about the joint map to $B$, not the rank of one coefficient slot, the rank of an arbitrary ambient lift before quotienting by $D$, or the dimension of the two source values seen on one projective line.

## Relation to the constrained jet test

The exact [source-jet classification](transverse-separation.md) and the sibling second-jet argument retain one shared global tensor. Bound (8) supplies an additional necessary condition on that tensor. It rules out any proposed surviving first- and second-jet data whose reconstructed global source map has rank at most $2s+3$.

It does not imply that all surviving data have small rank. The first correction already contains arbitrary maps $W\to P$ and $W\to Z$, so the unconstrained jet spaces can realize ranks much larger than $2s+4$. A proof of levelness must use the actual coefficient equations to restrict those large-rank maps or prove that their corrected obstruction is nonzero. The symbol floor alone does neither.

No actual global kernel section is constructed by the sharp ambient symbol model. Its shadow would still have to lie in the particular coefficient image $I_t$ in (1), a separate condition that is not automatic for generic coefficients. No finite exterior rank computation or parameter enumeration is used.
