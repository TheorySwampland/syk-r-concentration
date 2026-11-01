# The quotient plane and the retained third correction

Date: 2026-11-01. Status: the codimension bound, plane transfer, and cubic relation criterion below have complete derivations, pending independent review. They refine the all-dimension quotient-sheaf route. They do not prove that its global sections vanish or settle RC.

The unit [entry](../ENTRY.md) was reread in full. The [quotient-sheaf theorem](global-obstruction.md) and the preceding unit's first-failure and concentration results are accepted inputs. Every transfer below uses the actual coefficient and retains the complete incoming complex. No finite parameter enumeration or numerical rank calculation is used.

## First-failure setting

Fix an odd $q\ge3$ and suppose the first generic failure occurs at

$$
N=2p+q+1,\qquad p\ge q+1.
\tag{1}
$$

Thus $N$ is even, $C\in\Lambda^qV$ is full generic, and generic closed-window concentration holds in every smaller dimension. On $P=\mathbb P(V)$ let $Q$ be the universal quotient bundle. The tied quotient complex has terms

$$
\mathcal K_C^j=\Lambda^{p+jq}Q,
\qquad d=\bar C\wedge-.
$$

Write $\mathcal H_j$ for its actual cohomology sheaves and

$$
F=(\mathcal H_0/\operatorname{tors}\mathcal H_0)^{**}
$$

for the lower-endpoint reflexive sheaf. Its generic rank is the preceding odd-dimensional endpoint dimension. The actual endpoint torsion and the determinant correction from [global-obstruction.md](global-obstruction.md) remain present throughout.

## The off-endpoint locus has codimension at least $2q$

Let $Z_{\mathrm{off}}\subset P$ be the closed set where the fiber complex has nonzero cohomology in some position $j\notin\{0,1\}$.

**Theorem.** In the first-failure setting,

$$
\boxed{\operatorname{codim}_P Z_{\mathrm{off}}\ge2q,}
\tag{2}
$$

with the usual convention if the set is empty.

Choose a general $2q$-plane $L\subset V$ and a complement $W$, so

$$
\dim W=N-2q=2p-q+1.
$$

The quotient component $C_0=C\bmod L\in\Lambda^qW$ is full generic. Predecessor concentration gives

$$
\operatorname{supp}H_{C_0}\subseteq[p-q+1,p].
\tag{3}
$$

For every line $\ell\subset L$, the quotient $V/\ell$ splits as $W\oplus(L/\ell)$. Filter its actual coefficient complex by exterior degree in $L/\ell$. The degree-zero differential is multiplication by $C_0$, and all other terms increase that filtration. The first cohomology page is therefore

$$
H_{C_0}\otimes\Lambda^\bullet(L/\ell).
$$

It is supported, uniformly in $\ell$, in physical degrees

$$
[p-q+1,p+2q-1].
\tag{4}
$$

The filtration is finite. A physical degree absent from its first page is absent from its final cohomology. In residue $p\bmod q$, interval (4) contains only $p$ and $p+q$. Hence the entire projective space

$$
\mathbb P(L)\simeq\mathbb P^{2q-1}
$$

avoids $Z_{\mathrm{off}}$.

The genericity choice is simultaneous: the condition that $C\bmod L$ belongs to the predecessor concentration open is a nonempty open condition on the coefficient-space/Grassmannian product. Its projection contains a nonempty coefficient open, and for every coefficient there its good $L$-fiber is a nonempty open. Thus the argument applies to a full generic $C$, not only to a specially chosen sparse coefficient.

A closed projective subset disjoint from a projective $(2q-1)$-plane has codimension at least $2q$, by the projective dimension theorem. This proves (2). The proof does not demand vanishing of either endpoint group, and does not exclude their divisor jumps.

### What this controls sheaf-theoretically

On $P\setminus Z_{\mathrm{off}}$, the free complex can locally be shortened by splitting its fiber-exact outer terms. It becomes a two-term complex of locally free sheaves in positions zero and one. Its lower cohomology is the kernel of a map between locally free sheaves, hence is reflexive on this smooth open set. Therefore

$$
\boxed{
\operatorname{tors}\mathcal H_0
\text{ and }
F/(\mathcal H_0/\operatorname{tors}\mathcal H_0)
\text{ are supported in codimension at least }2q.
}
\tag{5}
$$

The same conclusion holds for the support of every $\mathcal H_j$ with $j\notin\{0,1\}$. Formula (5) does not remove torsion in $\mathcal H_1$, nor codimension-two corrections between its torsionfree quotient and its reflexive hull. Those endpoint corrections remain possible.

In particular, a general projective plane avoids all the supports in (5). Generality can also ensure ordinary cohomology base change for the finite complex: choose its successive defining hyperplanes to be nonzerodivisors on the finitely many cohomology sheaves and their successive restrictions. The corresponding Tor groups vanish. A general plane also avoids the codimension-at-least-three singular locus of $F$. Hence on such a plane the actual lower kernel agrees with the vector bundle $F|_{\mathbb P^2}$; no codimension-two hull correction is dropped in making this identification.

## Exact transfer to a quotient plane

Now choose a general three-plane $L\subset V$ and a complement $W$, so

$$
\dim W=N-3=2p+q-2.
$$

On $P_L=\mathbb P(L)$, let $Q_L$ be its rank-two universal quotient. Then

$$
Q|_{P_L}=W\otimes\mathcal O\oplus Q_L,
\qquad \det Q_L=\det L\otimes\mathcal O(1).
$$

Fix the constant determinant lines when writing matrices. Decompose the actual coefficient by its $L$-degree:

$$
C=C_0+C_1+C_2+C_3,
\qquad C_i\in\Lambda^iL\otimes\Lambda^{q-i}W.
\tag{6}
$$

Put $H=H_{C_0}(\Lambda W)$. Predecessor concentration gives

$$
\operatorname{supp}H\subseteq[p-1,p+q-1].
\tag{7}
$$

Choose a vector-space contraction $(I,P,h)$ of the actual $C_0$-complex onto $H$, with

$$
d_0h+hd_0=1-IP,\qquad h^2=hI=Ph=0.
$$

Extend the operators with the usual exterior signs. Let $T_i$ denote actual multiplication by $C_i$. The transferred differential is

$$
D=P T(1+hT)^{-1}I,
\qquad T=T_1+T_2+T_3.
\tag{8}
$$

The finite expansion is organized by $L$-degree. In the quotient plane $Q_L$ has rank two, so every term of exterior degree at least three vanishes. The exact surviving terms are

$$
\boxed{
D_1=PT_1I,\qquad
D_2=PT_2I-PT_1hT_1I.
}
\tag{9}
$$

In particular, the quadratic exterior component retains both the original $C_2$ and its actual primitive correction. It is not an independently chosen bundle map.

Set

$$
A=H^{p-1},\qquad U=H^p.
$$

Top-wedge duality on $W$ identifies

$$
H^{p+q-1}\simeq A^*,\qquad H^{p+q-2}\simeq U^*
$$

up to the fixed determinant line. By (7), the entire tied-residue quotient complex on $P_L$ transfers to the two-term complex

$$
\boxed{
\mathcal E_0=(U\otimes\mathcal O)\oplus(A\otimes Q_L)
\xrightarrow{\ M\ }
\mathcal E_1=(A^*\otimes Q_L)\oplus(U^*\otimes\mathcal O(1)).
}
\tag{10}
$$

Its block form is

$$
M=
\begin{pmatrix}
\beta&0\\
\gamma&\beta'
\end{pmatrix},
\qquad
\beta=D_1|_U,\quad
\beta'=D_1|_{A\otimes Q_L},\quad
\gamma=D_2|_U.
\tag{11}
$$

Here $\beta'$ is the actual exterior/duality transpose of $\beta$, with the corresponding fixed sign. None of the three blocks is replaced by an arbitrary matrix. The preceding general-plane choices give

$$
F|_{P_L}\simeq\ker M.
\tag{12}
$$

## The global section condition on the plane

The universal sequence for $Q_L$ gives

$$
H^0(Q_L)=L,\qquad H^0(\det Q_L)=\Lambda^2L.
$$

Thus, taking global sections of the kernel in (10),

$$
\boxed{
H^0(P_L,F|_{P_L})\simeq K_L,
}
\tag{13}
$$

where the actual finite-dimensional relation space is

$$
\boxed{
K_L=
\left\{(u,v)\in U\oplus(A\otimes L):
D_1u=0,\quad D_2u+D_1v=0\right\}.
}
\tag{14}
$$

The first equation takes values in $A^*\otimes L$, and the second in $U^*\otimes\Lambda^2L$. The zero-$U$ part is particularly explicit:

$$
K_L^0:=\ker(K_L\to U)
=\ker\left[D_1:A\otimes L\longrightarrow U^*\otimes\Lambda^2L\right].
\tag{15}
$$

This condition can remain nonzero even if each line restriction has only nonpositive splitting. It records a plane compatibility requirement, rather than assuming those zero line summands disappear.

## The ambient class must satisfy the third equation

Return to the full three-dimensional $L$, before taking its line quotients. The next transferred operator is

$$
\boxed{
D_3=PT_3I-PT_1hT_2I-PT_2hT_1I
+PT_1hT_1hT_1I.
}
\tag{16}
$$

This is the precise term erased by every quotient plane fiber: it has exterior degree three in $L$. Let

$$
J=H^{p+q-3}.
$$

At total physical degree $p$, the full transferred source consists exactly of $U\oplus(A\otimes L)$, by (7). There is no incoming transferred source in total degree $p-q$, again by (7). Its target has the three pieces

$$
(A^*\otimes L)\oplus(U^*\otimes\Lambda^2L)
\oplus(J\otimes\Lambda^3L).
$$

The first two equations are precisely (14). The third is retained by the map

$$
\Theta_L:K_L\longrightarrow J\otimes\Lambda^3L,
\qquad \Theta_L(u,v)=D_3u+D_2v.
$$

Consequently the full actual ambient cohomology is

$$
\boxed{H_C^p\simeq\ker\Theta_L.}
\tag{17}
$$

This equality retains every primitive term and incoming boundary through the contraction of the full $C_0$-complex. Different contraction choices conjugate the transferred complex and its obstruction description; they do not change the kernel dimension or the ambient cohomology.

The $C_3$ coefficient is independent of $C_0,C_1,C_2$ in the full coefficient space. It changes $D_3$ through its literal degree-$(q-3)$ action on $U$ while leaving $K_L$ fixed. Its effect cannot be read from the quotient-plane kernel alone.

## A necessary three-direction relation for a cubic failure

When $q=3$, the free coefficient $C_3$ is a scalar $f$ times a volume of $L$, and $J=U$. Fixing that volume, (17) becomes

$$
\Theta_f=f\,\pi_U+\Theta_0,
\qquad \pi_U:K_L\longrightarrow U.
\tag{18}
$$

If $K_L^0=0$, then $\pi_U$ is injective. A maximal nonzero minor of $\pi_U$ is the leading coefficient of the corresponding minor of $\Theta_f$. Hence $\Theta_f$ is injective for generic $f$, without any rank assumption on $\Theta_0$.

**Cubic plane criterion.** At a possible cubic first failure, vanishing of the actual relation space (15) for a full generic predecessor coefficient and three full generic even multiplier directions would force $H_C^p=0$ in dimension $N$. Thus a genuine generic cubic first failure necessarily has

$$
\boxed{K_L^0\ne0.}
\tag{19}
$$

In a basis $x_1,x_2,x_3$ of $L$, write $D_1=\sum_i x_i\overline B_i$. Here $\overline B_i$ is the actual degree-two multiplication map on the same predecessor cohomology. Equation (15) is exactly

$$
\boxed{
K_L^0=
\{(a_1,a_2,a_3)\in A^3:
\overline B_i a_j=\overline B_j a_i\text{ for every }i<j\}.
}
\tag{20}
$$

The equality is a relation among three shared exterior multipliers, not three unrelated maps. In particular $A=0$ makes this space zero and supplies a cubic witness through the free scalar in (18). For larger odd $q$, the free $C_3$ term is an actual degree-$(q-3)$ multiplier rather than a scalar, so the same leading-minor argument needs an additional injection theorem for that multiplier and is not asserted here.

## What remains

The new high-codimension result (2) makes the general plane a legitimate place to inspect the actual lower endpoint kernel; it does not remove endpoint torsion or impose stability. The exact block matrix (11) and the third equation (17) then separate plane sections from ambient cohomology without discarding the coefficient component invisible on the plane.

No argument here proves $K_L=0$, injectivity of $\Theta_L$, or the cubic relation vanishing in (20). Those are concrete remaining mechanisms. In particular, the nonpositive line splitting and the stronger support codimension do not by themselves eliminate zero line summands, and no generic RC conclusion follows yet.
