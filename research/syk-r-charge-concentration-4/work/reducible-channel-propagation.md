# A finite-block propagation criterion and its unavoidable kernel

Date: 2026-11-01. Status: the decomposition and explicit obstructions below have complete derivations, pending independent review. This checkpoint was saved at Owner's quota stop. No further seed-injection calculation was started.

The unit [entry](../ENTRY.md) was reread in full. The question is full injection on one complete body channel, not another coefficient-rank floor. The result preserves every cross block and every external multiplicity.

## Exact propagation at fixed body channel

Fix the full module \(M=M_{s,2c}\), \(s\ge0,c\ge1\), at critical degree \(d=s+c-1\). Let \(R_j=\operatorname{Sym}^{2j}\mathbb C^2\), \(j\ge1\), \(T=\operatorname{Sym}^1\mathbb C^2\), and take

\[
U=R_j\oplus(T\otimes L),\qquad
\Omega=xF-yH-zE,
\]

where \(L\) is symplectic of even dimension. The product of the alternating forms on \(T,L\) is symmetric, so this is an actual alternating net. Its full auxiliary exterior square is

\[
\Lambda^2U=
\Lambda^2R_j
\oplus(R_j\otimes T\otimes L)
\oplus(\operatorname{Sym}^2T\otimes\Lambda^2L)
\oplus(\Lambda^2T\otimes\operatorname{Sym}^2L).
\tag{1}
\]

The compound preserves these summands and is the identity on the displayed multiplicity factors. Hence, when \(\dim L\ge2\), full channel injection is equivalent to injection of the following three fixed operators, plus the automatically invertible fourth one:

\[
\Lambda^2\Omega_j,\qquad
\Omega_j\otimes\Omega_{1/2},\qquad
\operatorname{Sym}^2\Omega_{1/2}
\quad\text{on their complete tensor products with }M_d.
\tag{2}
\]

The fourth operator is \(\Lambda^2\Omega_{1/2}=\det\Omega_{1/2}=-\Delta\), where \(\Delta=xz-y^2\). Its critical body map is the accepted isomorphism \(M_d\to M_{d+2}\).

Thus a successful fixed \((j,s,c)\) seed in (2) propagates to every larger even \(\dim L\), without additional rank calculations. In physical notation \(\dim U=2h+1\), it propagates through \(h=j+\dim L\), hence one parity class of \(h\). A second seed of the other parity would cover that class. No injection of the three unresolved operators in (2) is assumed here.

## A full ternary polynomial obstruction when j is at most s

The spin-\(j\) kernel vector is the literal degree-\(j\) polynomial

\[
P_j(x,y,z)=(zu^2-2yuv+xv^2)^j,
\qquad \Omega_jP_j=0.
\tag{3}
\]

Suppose \(j\le s\). In the complete source of the odd auxiliary block, take

\[
a=x^{s-j}y^{c-1}(P_j\wedge u^{2j})\otimes e^{2c}.
\tag{4}
\]

Its body degree is \(s+c-1=d\), and its second-compound image is zero as a polynomial identity before imposing body relations. It is nonzero in the actual body quotient: its \(u^{2j}\wedge v^{2j}\) coefficient is, up to a nonzero sign,

\[
x^s y^{c-1}e^{2c}.
\]

This is a nonzero element of the complete null window

\[
\operatorname{Ann}_x(M)_{s+t}
\cong\mathbb C[y,z]_t^{s+1},
\qquad 0\le t\le2c,
\tag{5}
\]

at \(t=c-1\). Consequently the first operator in (2) is not injective whenever \(j\le s\), irrespective of the size of \(L\).

## A binary null-window obstruction when j is at most c

Restrict the same actual net to \(x=0\). Its kernel vector is

\[
P_j^{\rm bin}(y,z)=u^j(2yv-zu)^j.
\]

At \(y=0\), this is proportional to \(u^{2j}\). Therefore

\[
A_j(y,z)=\frac{P_j^{\rm bin}(y,z)\wedge u^{2j}}{y}
\tag{6}
\]

is a nonzero polynomial bivector of degree \(j-1\). The division in (6) is exact polynomial division. It satisfies the literal binary second-compound kernel equation.

If \(j\le c\), multiply (6) by \(y^{c-j}\gamma_0\), where \(\gamma_0=x^se^{2c}\). This is a nonzero critical source by (5), since its total binary degree is \(c-1\). Every term of the full compound containing \(x\) kills \(\gamma_0\), and the remaining binary equation is zero. Hence it is an actual full-net raw kernel.

The two constructions prove the necessary condition

\[
\boxed{\text{Full channel injection at this reducible witness requires }
j>\max\{s,c\}.}
\tag{7}
\]

They are actual module elements, not Euler-count obstructions. They survive with every allowed external multiplicity because they already lie in the \(\Lambda^2R_j\) summand.

## Checkpoint and precise gap

The propagation criterion (1)–(2) does reduce a fixed body channel to three operators independent of the growing physical multiplicity. However, no fixed bounded auxiliary spin can cover all body depths and labels: the explicit kernels (4), (6) appear once either parameter reaches that spin. A useful uniform construction would have to choose \(j\) growing at least as \(\max(s,c)+1\), establish the odd-square, mixed, and symmetric-half injections, and supply both auxiliary parities.

No such seed theorem was obtained in this batch. A relative or transverse normal can in principle remove these special-net kernels, but pointwise polynomial kernels cannot simply be omitted when asserting full injection. The distinction between full and rank-constrained normal obstructions is explicitly recorded in [scalar-polynomial-normal.md](scalar-polynomial-normal.md), after equation (13).

This checkpoint supplies a valid propagation mechanism and a uniform limitation of its simplest implementation. It gives no new full-channel injection, eta exactness, first-wall result, or RC conclusion.
