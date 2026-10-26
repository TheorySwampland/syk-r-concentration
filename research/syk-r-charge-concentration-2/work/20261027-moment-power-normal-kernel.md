# First normal kernel for independent moment powers

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform kernel subspace is proved for the first normal map of the critical power pencil whenever its second power belongs to the moment plane $\langle A,A^{[2]}\rangle$. In particular, the genuinely independent choice $B=A^{[2]}$ cannot give injection through its first normal map. Higher-order injection of the actual pencil is not decided. The argument is complete below and awaits independent review.

The [unit entry](../ENTRY.md) was reread in full. No finite instance, enumeration, or numerical rank calculation is used. The proof retains the simultaneous annihilator conditions in the [independent-power normal map](20261027-binary-lefschetz-pencil-kernel.md#independent-power-normal-map).

## Statement

Let

$$
p=s+1\ge2,\qquad n=3p,\qquad
T=\mathbb C[z_1,\ldots,z_n]/(z_i^2),\qquad
L=\sum_i z_i,
$$

and choose

$$
A=\sum_i a_i z_i,\qquad
A^{[2]}=\sum_i a_i^2z_i,
\tag{1}
$$

with pairwise-distinct nonzero weights. Let $R_A:T_{p-2}\to T_{p-1}$ be the [explicit power-kernel operator](20261025-two-power-kernel-operator.md), and put

$$
\mathcal Q=
\frac{T_{2p-1}}
{L^{p-1}T_p+A^pT_{p-1}}.
$$

For any $D\in\langle A,A^{[2]}\rangle$, the actual first normal map is

$$
N_D:T_{p-2}\longrightarrow\mathcal Q,
\qquad N_D(w)=[D^pR_Aw].
\tag{2}
$$

Set

$$
d=\left\lfloor\frac{p-2}{2}\right\rfloor,
\qquad r=p-2-d.
$$

Then

$$
\boxed{
A^rT_d\subseteq\ker N_D
\quad\text{for every }D\in\langle A,A^{[2]}\rangle,
\qquad
\dim\ker N_D\ge\binom{3p}{d}.
}
\tag{3}
$$

The same subspace is killed by the normal map for every coefficient in $\operatorname{Sym}^p\langle A,A^{[2]}\rangle$, because powers $D^p$ span that binary coefficient space and the normal map depends linearly on its coefficient.

For distinct weights, $L,A,A^{[2]}$ are linearly independent by the Vandermonde determinant. Thus (3) applies to a genuinely independent three-form configuration. In the original parameter $s$, its lower bound is $\binom{3s+3}{\lfloor(s-1)/2\rfloor}$.

## Moment normalization

Use the invertible change of Boolean variables $x_i=a_i z_i$. In these coordinates write

$$
E=\sum_i x_i=A,\qquad
C=\sum_i a_i x_i=A^{[2]},\qquad
F=\sum_i\partial_{x_i},\qquad
C^*=\sum_i a_i\partial_{x_i}.
\tag{4}
$$

The original lowering operator $\Lambda=\sum_i\partial_{z_i}$ is exactly $C^*$. The star denotes transpose for the bilinear coefficient pairing in which squarefree monomials in the $x_i$ are orthonormal. For real weights this is also the usual real inner product. In particular $E^*=F$.

Let

$$
K=[C^*,E],\qquad c=(p+1)(p+2).
$$

The original kernel parametrization becomes

$$
\boxed{
R_A=C-\frac{EK}{p+1}-\frac{E^2C^*}{c}.
}
\tag{5}
$$

Thus this parametrization is linear in the weighted raising and lowering operators $C,C^*$ after normalization.

The dual of the actual quotient in (2), using Boolean top pairing, is

$$
\boxed{
\mathcal H
=\ker(C^*:T_{p+1}\to T_p)
\cap\ker(E^p:T_{p+1}\to T_{2p+1}).
}
\tag{6}
$$

For standard Lefschetz $E$, the second kernel is precisely the sum of the two highest primitive components. Equivalently,

$$
\mathcal H=(CT_p+E^2T_{p-1})^\perp\subset T_{p+1}.
\tag{7}
$$

This also identifies the normal dual with the coefficient-pairing dual of the concrete quadratic quotient $(T/(C,E^2))_{p+1}$. Both conditions in (6) remain in force throughout the proof.

## Dual-vector structure

Put $\mathcal P_j=\ker(F:T_j\to T_{j-1})$. Every $v\in\mathcal H$ has a unique decomposition

$$
v=v_0+Ev_1,
\qquad v_0\in\mathcal P_{p+1},\qquad v_1\in\mathcal P_p.
\tag{8}
$$

Indeed, on degree $p+1$ a standard Lefschetz component $E^j\mathcal P_{p+1-j}$ is killed by $E^p$ exactly for $j=0,1$.

Since $FC^*=C^*F$ and $Fv=pv_1$, applying $F$ to $C^*v=0$ gives $C^*v_1=0$. Substitution back into that equation yields

$$
C^*v_1=0,\qquad C^*v_0=-Kv_1.
\tag{9}
$$

Now let $D=\eta E+\theta C$ and write

$$
\delta=D^*=\eta F+\theta C^*,\qquad
G_D=\sum_i(\eta+\theta a_i)^2\partial_{x_i}.
$$

The commutators are

$$
\operatorname{ad}_{\delta}(E)=[\delta,E],\qquad
\operatorname{ad}_{\delta}^{,2}(E)=-2G_D,\qquad
\operatorname{ad}_{\delta}^{,3}(E)=0.
\tag{10}
$$

Equations (8)--(9), together with $[F,K]=-2C^*$, give

$$
\boxed{
\delta v_1=0,\qquad
\delta^2v_0=2G_Dv_1,\qquad
\delta^3v_0=0.
}
\tag{11}
$$

For the middle identity, $\delta v_0=-\theta Kv_1$, and hence $\delta^2v_0=2\theta^2(\sum_i a_i^2\partial_{x_i})v_1$. This equals $2G_Dv_1$ because both $F$ and $C^*$ kill $v_1$. All the lowering operators occurring here commute.

## Source filtration

For any $h\in T_d$, formula (5) gives

$$
R_A(E^rh)=E^rq,
$$

where

$$
\boxed{
cq=(p+1+r)(p+2+r)Ch
-(p+2+r)EKh-E^2C^*h.
}
\tag{12}
$$

This follows by commuting $K$ and $C^*$ through $E^r$ using $[K,E]=-2C$. In particular,

$$
q\equiv\frac{(p+1+r)(p+2+r)}c\,Ch\pmod{ET_d}.
\tag{13}
$$

Let $S$ complement a squarefree monomial in all $n$ variables. Standard Lefschetz duality gives, for $a\le n-2j$ and $w\in\mathcal P_j$,

$$
SE^aw=(-1)^j\frac{a!}{(n-2j-a)!}E^{n-2j-a}w.
\tag{14}
$$

For (8), with $r=p-2-d$, this becomes

$$
SE^rv
=(-1)^{p+1}\frac{r!}{d!}E^dv_0
+(-1)^p\frac{(r+1)!}{(d+1)!}E^{d+1}v_1.
\tag{15}
$$

The actual normal pairing is consequently

$$
\operatorname{top}\bigl(D^pR_A(E^rh)v\bigr)
=\left\langle q,\delta^pSE^rv\right\rangle.
\tag{16}
$$

It suffices to prove that (16) vanishes for every $h$ and every $v\in\mathcal H$.

## Strict range

From (10), the derivation rule for commutators implies

$$
\operatorname{ad}_{\delta}^{,k}(E^a)=0\qquad(k>2a).
$$

Expand $\delta^pE^a$ by commuting all remaining powers of $\delta$ to the right. If $2d<p-2$, equations (11) give

$$
\delta^pE^dv_0=0,\qquad
\delta^pE^{d+1}v_1=0.
\tag{17}
$$

For the first term, a potentially nonzero summand would require at most two powers of $\delta$ on $v_0$, and hence at least $p-2>2d$ commutators. For the second, all $p>2d+2$ lowering operators would have to become commutators. Both are impossible. Equations (15)--(17) prove the required vanishing in this range.

## Even boundary

The remaining case is $p=2d+2$, for which $r=d$. The constants in (15) reduce to

$$
SE^dv=-E^dv_0+E^{d+1}v_1.
$$

The top commutator is

$$
\operatorname{ad}_{\delta}^{,2a}(E^a)
=(2a)!(-1)^aG_D^a.
$$

Together with (11), it gives the exact value

$$
\boxed{
\delta^pSE^dv=-2(-1)^dp!\,G_D^{d+1}v_1.
}
\tag{18}
$$

The two contributions to (18) add; their cancellation is not being assumed. Instead put $k=G_D^{d+1}v_1$. Since $F$ and $C^*$ commute with $G_D$ and both kill $v_1$, one has

$$
Fk=C^*k=0.
$$

Equation (13) therefore yields

$$
\langle q,k\rangle
=\frac{(p+1+d)(p+2+d)}c\langle Ch,k\rangle
=\frac{(p+1+d)(p+2+d)}c\langle h,C^*k\rangle=0.
\tag{19}
$$

The terms in $ET_d$ vanish against $k$ because $Fk=0$. Thus (16) vanishes also at the boundary, including $p=2$.

Equations (17)--(19) prove the common kernel inclusion in (3). Multiplication by $A^r=E^r$ is injective on $T_d$ by ordinary Lefschetz, since $2d+r=p-2+d\le3p$. Its image has dimension $\binom{3p}{d}$, proving the stated bound.

## Conjugated operator

There is a useful additional exact normalization of (5). For $j=p-2,p-1$, define

$$
J_j=E^{-2}SE^{3p-2j-2}:T_j\longrightarrow T_j.
\tag{20}
$$

Here $E^{-2}$ is used only on $E^2T_j$, and the preceding expression lands in that image by (14). On $E^a\mathcal P_{j-a}$, the eigenvalue of $J_j$ is

$$
(-1)^{j-a}\frac{(3p-2j-2+a)!}{(a+2)!}.
$$

Every eigenvalue is nonzero. Applying $S$ to the power-kernel identity $E^pR_A=-C^*E^{p+2}/c$, using $SC^*=CS$, and cancelling the injective multiplication by $E^2$ gives

$$
\boxed{R_A=-\frac1cJ_{p-1}^{-1}CJ_{p-2}.}
\tag{21}
$$

Under $S$, the normal target becomes $T_{p+1}/(CT_p+E^2T_{p-1})$. Thus, after removing the invertible source factor $J_{p-2}$, the normal map is the actual operator

$$
-\frac1c\left[SD^pJ_{p-1}^{-1}C\right]:
T_{p-2}\longrightarrow T_{p+1}/(CT_p+E^2T_{p-1}).
\tag{22}
$$

For real weights this quotient can be represented by orthogonal projection onto $\mathcal H$. The alternating primitive signs in (20) prevent an immediate positive-definite interpretation. Equations (20)--(22) retain the same source and coefficient and introduce no independent matrix entries.

## Scope

The theorem rules out first-normal injection for every second power in the moment plane, including $A^{[2]p}$ with $L,A,A^{[2]}$ linearly independent. It also gives a common first-normal kernel for arbitrary binary coefficients in that moment plane.

A nonzero kernel of the first normal map does not by itself give a kernel of $C_{A^p}+tC_{D^p}$ over $\mathbb C(t)$. Higher Schur-complement terms may remove the directions in (3); no such removal or persistence is proved here. A generic independent second form outside the moment plane is also not covered. Critical paired injection and RC remain open.
