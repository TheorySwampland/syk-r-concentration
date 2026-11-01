# Separation of first-depth label-four resonance spins

Date: 2026-11-01. Status: complete exact separation of the matched kernel candidates, including the exceptional representation boundary and the spin-three exclusion. This argument makes no assumption about the multiplicity or actual normal coefficient at a surviving single-spin resonance. Those separate inputs are now proved in [the actual normal theorem](first-depth-four-normal.md) and integrated in [the complete channel theorem](first-depth-four-injection.md).

The [entry](../ENTRY.md) was reread in full. The complete actual source and target are established in [the body pairing](first-depth-four-body.md), and the matched candidate spectrum and representation boundaries are those of [the spectrum theorem](first-depth-four-spectrum.md). No physical parameter rank is sampled.

## Candidate equation and range

Put $H=h(h+1)$ with $h\ge4$, so $H\ge20$ is an even integer. The only stable matched-kernel candidates have odd total spin $3\le T\le n-3$, $n=2h$, and satisfy

$$
\boxed{
F(H,B)=B^3-(7H+12)B^2+(14H^2+54H+36)B
-6H^3-72H^2-72H=0,
\qquad B=T(T+1).}
\tag{1}
$$

All even-spin blocks are already proved injective. The sole additional physical boundary candidate is $n=24,T=23$.

**Theorem.** In this physical range, any two distinct matched-kernel candidate spins have distance greater than two, and every candidate spin is at least five.

## Exact adjacent-spin elimination

Set

$$
z=T(T+3)+3,\qquad d=2T+3,
\qquad d^2=4z-3.
$$

The adjacent Casimirs are $B=z-d$ and $B'=z+d$. Modulo the displayed quadratic relation,

$$
F(H,z+d)=E(H,z)+d\,O(H,z),
$$

where

$$
\begin{aligned}
E(H,z)={}&-6H^3+(14z-72)H^2
+(-7z^2+26z-51)H+z^3-21z+36,\\
O(H,z)={}&14H^2+(54-14z)H+3z^2-20z+33.
\end{aligned}
\tag{2}
$$

The centered resultant is exactly

$$
\boxed{
\operatorname{Res}_H(E,O)
=-8(z-3)^2(z-21)
(z^3-343z^2+8591z-20633).}
\tag{3}
$$

For example, Euclidean reduction gives the short intermediate identity

$$
\begin{aligned}
49E\equiv{}&
(112z^2-3052z+7428)H\\
&-35z^3+1073z^2-5373z+7407
\pmod O.
\end{aligned}
$$

The leading $H$ coefficient of each original cubic is $-6$. Hence subtracting the two cubics gives the exact relation
$\operatorname{Res}_H(E-dO,E+dO)=-6(2d)^3\operatorname{Res}_H(E,O)$.
Substituting the center therefore yields

$$
\boxed{
\begin{aligned}
&\operatorname{Res}_H
\bigl(F(H,T(T+1)),F(H,(T+2)(T+3))\bigr)\\
&\qquad=
384T^2(T-3)(T+3)^2(T+6)(2T+3)^3\,P(T),
\end{aligned}}
\tag{4}
$$

where

$$
P(T)=T^6+9T^5-307T^4-1977T^3+3554T^2+19680T+2080.
\tag{5}
$$

No possible common root has been removed by an unrecorded division.

## The remaining factor has no integer root

Modulo nineteen, write

$$
p(T)=T^6+9T^5-3T^4-T^3+T^2-4T+9.
$$

The Frobenius remainder is

$$
T^{19}-T\pmod p
=r(T):=T^5-2T^4+9T^3-8T^2-1.
$$

The following exact Bézout identity holds in $\mathbb F_{19}[T]$:

$$
\boxed{a(T)p(T)+b(T)r(T)=1,}
\tag{6}
$$

with

$$
\begin{aligned}
a(T)&=T^4+6T^3+5T^2+7T+4,\\
b(T)&=-T^5+2T^4-5T^3+7T^2+9T-3.
\end{aligned}
$$

Thus $p$ has no root in $\mathbb F_{19}$, and $P$ has no integer root. This is a fixed finite-field polynomial certificate, not a physical-parameter test.

For positive odd $T\ge3$, the only remaining zero of an explicit factor in (4) is $T=3$. Its exact common-Casimir polynomial is

$$
\boxed{
\gcd_H\bigl(F(H,12),F(H,30)\bigr)=6(H-6).}
\tag{7}
$$

The forced value $H=6$ is outside $H\ge20$. Consequently no two physical stable candidates are at distance two. This argument retains and resolves the algebraic overlap rather than assuming separation.

## The quadrupole exception is absent

The separate spin-three test factors as

$$
\boxed{
F(H,12)=-6(H-6)(H^2-10H+12).}
\tag{8}
$$

Both factors are positive for $H\ge20$. Equivalently, on writing $H=20+u$, the cubic divided by $-6$ is

$$
u^3+44u^2+632u+2968>0\qquad(u\ge0).
$$

Thus spin three is not a physical stable candidate. The actual low-spin boundary excludes spin one. Every remaining odd candidate is therefore at least five, so the spin-three exception in the [quadrupole repair theorem](quadrupole-repair.md) is unavailable.

## The actual boundary is also separated

The only retained boundary is $n=24,T=n-1=23$. It comes from the actual boundary determinant, not from retaining an absent auxiliary summand in the stable matrix. For comparison with the candidate equation, there is the exact identity

$$
F\!\left(\frac{n(n+2)}4,n(n-1)\right)
=\frac{n(n-4)(n-6)(n-24)(n+2)^2}{32}.
\tag{9}
$$

The only stable odd neighbor at distance two would be $T=n-3$. Its polynomial is

$$
F\!\left(\frac{n(n+2)}4,(n-3)(n-2)\right)
=\frac{n^2}{32}
(n^4-78n^3+1612n^2-8488n+7296).
$$

Reduction modulo the forced boundary factor gives

$$
\boxed{
F\!\left(\frac{n(n+2)}4,(n-3)(n-2)\right)
\equiv-259200\pmod{n-24}.}
\tag{10}
$$

Therefore that lower neighbor is not a kernel candidate. The upper odd boundary $T=n+1$ is already injective. Every other stable odd candidate is at most $n-5$, hence has distance at least four from the boundary kernel.

Combining (4)--(10) with the complete representation-boundary theorem proves the stated separation for **all** matched kernel candidates.

## Consequence and normal input

An actual relative spin-two normal has no cross term between distinct kernel candidate spins in this channel, by Clebsch–Gordan. Every candidate spin is greater than three, so once its reduced self-coupling is proved nonzero in the full compound cokernel, a generic quadrupole can repair that representation. The same direction can then be chosen outside the finite union of the resulting determinant-zero sets.

The separate [actual normal theorem](first-depth-four-normal.md) now proves highest multiplicity one and nonzero self-normal at every physical cubic resonance and at the actual boundary $n=24,T=23$. Combining those calculations with the gap proved here gives [full generic $M_{1,4}$ injection](first-depth-four-injection.md).

The reproducible symbolic elimination is [first_depth_four_gap.py](first_depth_four_gap.py), with the complete [resultant and certificate artifact](first-depth-four-gap.json). Both $H$ and $T$ remain symbolic throughout. The computation was run after release of the shared symbolic slot and is now terminal.
