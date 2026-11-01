# Complete stable matched spectrum of the depth-zero label-six body

Date: 2026-11-01. Status: the full stable odd and even highest-block matrices and determinants are computed over $\mathbb Q(n,T)$. Crossed-root necessity and one complete formal boundary matrix give the full matched-kernel classification. The sole boundary resonance has a nonzero actual axial self-normal. The stable self-normal coefficients are completed separately in [depth-zero-six-normal.md](depth-zero-six-normal.md). No finite physical-instance enumeration or numerical exterior-rank certificate is used.

The [entry](../ENTRY.md) was reread in full. This note uses the accepted first-factor injection in the physical range $h\ge5$, the complete [depth-zero body model](depth-zero-body-model.md), and the actual [crossed polynomial and embedding](depth-zero-crossed-racah.md). It records the completed spectrum and its relation to the separate actual-normal argument; whole-channel generic injection requires that additional argument.

## Full body realization

Put $n=2h\ge10$ and $U=\operatorname{Sym}^{n}\mathbb C^2$. The full depth-zero label-six source and target are

$$
B_-=\operatorname{Sym}^{4}\langle e,f\rangle\otimes\operatorname{Sym}^{2}\langle u,v\rangle,
\qquad
B_+=\operatorname{Sym}^{2}\langle e,f\rangle\otimes\operatorname{Sym}^{4}\langle u,v\rangle.
$$

Each has dimension fifteen. The actual commuting body multipliers are

$$
x=u\partial_f,\qquad y=\frac{v\partial_f-u\partial_e}{2},\qquad z=-v\partial_e.
\tag{1}
$$

The complete source decomposition and compatible highest vectors are

$$
B_-=R_3\oplus R_2\oplus R_1,
\qquad
\gamma_L=(ev-fu)^{3-L}e^{L+1}u^{L-1},\quad L=1,2,3.
\tag{2}
$$

The target is identified with the source by the full old/new factor exchange. The contravariant source monomial norm is $\binom4f^{-1}\binom2v^{-1}$, divided by three as a common normalization; the unnormalized $y^2$ moment of $\gamma_3=e^4u^2$ equals three. No body-spin output is dropped.

For the actual net $\Omega=xF-yH-zE$, its compound is the same literal product

$$
K=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2.
\tag{3}
$$

Use $\Lambda^2U=\bigoplus_{J=1,3,\ldots,n-1}R_J$, and the coupled highest basis $v_{J,L,c}$ with $c=J+L-T$, as normalized in [depth-zero-four-spectrum.md](depth-zero-four-spectrum.md). The auxiliary highest norm $N_J$ is removed from each Gram row. All these factors are nonzero on the actual summands, so the resulting matrix has the full compound kernel.

For odd $T$, the ordered complete stable basis is

$$
(T-2,3,1),(T,3,3),(T+2,3,5),
(T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),
\tag{4}
$$

valid for $3\le T\le n-3$. For even $T$, it is

$$
(T-3,3,0),(T-1,3,2),(T+1,3,4),(T+3,3,6),
(T-1,2,1),(T+1,2,3),(T-1,1,0),(T+1,1,2),
\tag{5}
$$

valid for $4\le T\le n-4$. Thus the multiplicity matrices have sizes seven and eight, respectively.

## Exact stable determinant

The script [depth_zero_six_spectrum.py](depth_zero_six_spectrum.py) applies (1) to all fifteen body coordinates and reuses the bounded auxiliary-offset calculation. The full matrices, their row bases, normalizations, and exact determinants are saved in [depth-zero-six-odd.json](depth-zero-six-odd.json) and [depth-zero-six-even.json](depth-zero-six-even.json).

Write

$$
H=h(h+1)=\frac{n(n+2)}4,\qquad t=T(T+1),
$$

$$
A_n=n^3(n-4)(n-2)^2(n+2)^3(n+4)^2(n+6),
$$

$$
L(H,t)=t-2H-6,
\qquad
Q(H,t)=t^2-(4H+14)t+2H^2+44H+24.
\tag{6}
$$

The determinants are

$$
\det M_T^{\mathrm{odd}}=
\frac{302330880000\,A_n(T+1)^4(T+2)(T+3)(2T+3)^2(2T+5)^2}
{T^4(T-2)(T-1)(2T-1)^2(2T+1)^2}\,L(H,t),
\tag{7}
$$

$$
\det M_T^{\mathrm{even}}=
\frac{53747712000000\,A_n(T+1)^2(T+2)^2(2T+3)^4(2T+5)(2T+7)}
{T^2(T-1)^2(2T-3)(2T-1)(2T+1)^4}\,Q(H,t).
\tag{8}
$$

Every prefactor is nonzero in its stated physical stable range. Since $H\ge30$, the quadratic discriminant is positive, and all three roots of $LQ$ are distinct. Each admissible stable zero consequently has highest multiplicity exactly one, by the simple determinant zero. Formula (7) assigns the linear root to the odd stable sector, and (8) assigns the quadratic roots to the even stable sector. This parity assignment alone makes no statement about representation boundaries.

## Crossed necessity at every representation boundary

The degree-three specialization of the actual crossed polynomial is

$$
\mathcal P_3^{(h)}(t)
=(x-6)\bigl(x^2-14x-2H^2+16H+24\bigr)
=L(H,t)Q(H,t),\qquad x=t-2H.
\tag{9}
$$

The accepted first factor is injective for $h\ge5$. Applying it to a nonzero actual compound kernel vector gives a nonzero vector in the crossed radical, as in the [actual critical-lift construction](depth-zero-crossed-normal.md). The map preserves total spin. Therefore every actual kernel requires $0\le T\le n$ and $L(H,T(T+1))Q(H,T(T+1))=0$, including representation boundaries. This is a necessary condition, not a converse or an antisymmetric-lift assertion.

For reference the complete boundary index sets, counted from zero in (4) and (5), are

| Total spin | Basis parity | Retained index | Dimension |
| --- | --- | --- | ---: |
| $0$ | even | $3,7$ | $2$ |
| $1$ | odd | $2,4,5,6$ | $4$ |
| $2$ | even | $1,2,3,4,5,6,7$ | $7$ |
| $n-2$ | even | $0,1,2,4,5,6,7$ | $7$ |
| $n-1$ | odd | $0,1,3,4,6$ | $5$ |
| $n$ | even | $0,1,4,6$ | $4$ |
| $n+1$ | odd | $0,3$ | $2$ |
| $n+2$ | even | $0$ | $1$ |

These lists identify complete representation spaces. Only the possible resonant boundary $T=n-2$ needs a minor calculation below; crossed necessity excludes all the others.

The linear crossed root is above every lower boundary and strictly below the upper odd boundary, since

$$
n(n-1)-(2H+6)=\frac{(n-6)(n+2)}2>0.
\tag{10}
$$

It is also below the even boundary $T=n-2$, because

$$
(n-2)(n-1)-(2H+6)=\frac{n^2-8n-8}{2}>0\qquad(n\ge10).
\tag{11}
$$

For the quadratic, $Q(H,20)=2(H-6)(H-12)>0$, and its vertex $t=2H+7$ lies above twenty. Its lower root is consequently larger than twenty, excluding all spins $T\le4$. At the upper even boundary,

$$
8Q(H,n(n+1))=(n-6)(n-4)(n+2)(n+4)>0.
\tag{12}
$$

This argument lies right of the vertex, so the upper root has spin less than $n$. It excludes $T=n,n+1,n+2$.

At the odd boundary $T=n-1$, the full quadratic condition must still be checked. It is

$$
8Q(H,n(n-1))=16f(h),
\qquad f(h)=h^4-10h^3+h^2+36h+12.
\tag{13}
$$

There is no integral zero for $h\ge5$. On $5\le h\le7$, $f(h)\le-3h^3+h^2+36h+12<0$: the upper bound is negative at five and strictly decreasing thereafter. On $7\le h\le9$, $f(h)\le-h^3+h^2+36h+12<0$, with the same argument starting at seven. For $h\ge10$, $f(h)=h^3(h-10)+h^2+36h+12>0$. These interval inequalities exhaust the integral physical range without physical-instance enumeration.

Finally,

$$
8Q\bigl(H,(n-2)(n-1)\bigr)=n(n-32)(n-6)(n+2).
\tag{14}
$$

Therefore the only possible actual representation-boundary kernel is

$$
\boxed{n=32,\quad h=16,\quad T=30.}
\tag{15}
$$

## Actual boundary and its normal

The script [depth_zero_six_boundary.py](depth_zero_six_boundary.py) keeps $n$ formal, substitutes $T=n-2$, and drops exactly index three of (5). It computes the full retained seven-dimensional matrix, followed by the actual axial derivative for $\Omega_\varepsilon=xF-(1+\varepsilon)yH-zE$. The calculation ran only after the coordinated computation slot was released. The complete matrix and derivative are saved in [depth-zero-six-boundary.json](depth-zero-six-boundary.json).

Its determinant is

$$
\boxed{
\det M_{n-2}=
\frac{12960000\,n^6(n-32)(n-6)(n-4)(n-1)^2(n+2)^2(n+4)^2(n+6)(2n-1)^4(2n+1)}
{(n-3)^2(2n-7)(2n-5)(2n-3)^3}.}
\tag{16}
$$

Thus (15) is an actual simple boundary resonance, with highest multiplicity exactly one. The determinant variation $V_{n-2}=\operatorname{tr}(\operatorname{adj}(M_{n-2})\dot M_{n-2})$ is

$$
V_{n-2}=
\frac{25920000\,n^5(n-6)(n-4)(n-1)(n+2)(n+4)^2(n+6)(2n-1)^3(2n+1)C(n)}
{(n-3)^2(2n-7)(2n-5)(2n-3)^3},
\tag{17}
$$

where

$$
C(n)=14n^5-453n^4+2071n^3-6318n^2+3072n-1920.
$$

Its exact numerator and denominator remainders modulo the boundary relation $n-32$ are, respectively,

$$
30045207879095443953663794353274880000000,
\qquad641966503623.
\tag{18}
$$

They are both nonzero. Since (16) has a simple zero, this proves that the actual boundary kernel-to-cokernel self-normal is nonzero. The scalar part of the axial coefficient recombination only rescales the old compound and vanishes on its normal; hence the nonzero value comes from the actual spin-two component. The complete boundary kernel is one copy of $R_{30}$, whose spin-two tensor-operator space contains an invertible member by the [quadrupole repair theorem](quadrupole-repair.md). Thus an actual relative coefficient deformation removes this boundary constituent. This does not evaluate the stable normal coefficients.

## Complete matched kernel

Every stable or boundary highest kernel has multiplicity exactly one. Combining (7), (8), (9), and (16), the complete matched kernel is the direct sum of precisely those $R_T$ satisfying either

$$
\boxed{T\text{ odd},\quad3\le T\le n-3,\quad T(T+1)=2H+6,}
\tag{19}
$$

or

$$
\boxed{T\text{ even},\quad4\le T\le n-2,\quad Q(H,T(T+1))=0.}
\tag{20}
$$

The endpoint $T=n-2$ in (20) occurs precisely at (15). There is no other representation-boundary kernel. At each fixed $h$, there are at most three kernel constituents. This is an exact equation-based classification; an arithmetic parametrization of its integral solutions is not needed for it.

## Uniform separation of possible root spin

The three real crossed-root Casimirs are

$$
t_0=2H+6,\qquad t_\pm=2H+7\pm\sqrt D,
\qquad D=2H^2-16H+25.
$$

Let $T_0,T_\pm$ be the corresponding nonnegative real spins. Their pairwise gaps exceed two throughout the physical range. Indeed, with $K=8H+25$,

$$
D-(H+6)^2=(H-30)(H+2)+49>0,
$$

$$
(H+3)^2-4K=(H-30)(H+4)+29>0.
$$

Since $H\ge30$, these imply

$$
\sqrt D>H+6>2\sqrt K+3=4T_0+5.
$$

Consequently $t_+>(T_0+2)(T_0+3)$ and $t_-<(T_0-2)(T_0-1)$, which give

$$
\boxed{T_+-T_0>2,\qquad T_0-T_->2.}
\tag{21}
$$

Thus an actual relative spin-two normal cannot couple two distinct crossed-root sectors. This holds before imposing integral spin or the antisymmetric lift, and includes the possible boundary (15).

## Whole-channel scope

The complete matched-kernel classification (19)–(20) is established, including its sole boundary. The separate [actual-normal calculation](depth-zero-six-normal.md) now proves that every surviving stable root sector has a nonzero kernel-to-cokernel spin-two self-normal. It evaluates the full actual derivative, as required by the [normal-lift identity](depth-zero-crossed-normal.md), rather than differentiating only the matched polynomial (9). The root separation (21) removes all possible inter-root spin-two couplings. The root bound $T>4$ also avoids the exceptional spin three of the [quadrupole repair theorem](quadrupole-repair.md). These results and the completed boundary normal (18) repair every matched kernel representation on one common open set of actual coefficient directions.

The resulting [whole-channel generic injection theorem](depth-zero-six-injection.md) holds for every $h\ge5$, with complete quotient, antisymmetry, and symplectic multiplicity retained. All costly symbolic processes are terminal.

This note concerns the complete $M_{0,6}$ raw second-compound channel. Full eta, its correction term, incoming image, and the remaining body channels stay outside this result.
