# The complete scalar-depth-three representation boundary

Date: 2026-11-01. Status: complete symbolic boundary derivation, pending independent review. Every boundary block is injective for auxiliary spin $h\ge5$. The only boundary resonance at integer $h\ge4$ occurs at $h=4$. This note identifies its whole kernel representation using the supplied stable determinants; it does not replace the joint actual normal calculation needed at that exception.

The [entry](../ENTRY.md) was reread in full. The actual scalar body is $M_{3,0}$, whose critical source is $S_2=R_2\oplus R_0$ and whose actual quotient target has degree four. Here $R_J$ denotes spin $J$. The calculation uses the supplied complete [odd](scalar-depth-three-odd.json) and [even](scalar-depth-three-even.json) Frobenius matrices, with scalar inverse potential $(Y^2-4XZ)^3$. All boundary identities retain symbolic $n=2h$; no finite physical parameter enumeration or exterior rank certificate is used.

## The complete boundary range

For the irreducible auxiliary spin $h$, write $U=\operatorname{Sym}^{n}\mathbb C^2$, so

$$
\Lambda^2U=\bigoplus_{J=1,3,\ldots,n-1}R_J.
$$

Coupling $R_J$ to the two body summands $R_2$ and $R_0$ gives the stable odd-total-spin source order

$$
(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,0,0),
\qquad 3\le T\le n-3,
$$

and the stable even order

$$
(J,L,c)=(T-1,2,1),(T+1,2,3),
\qquad 2\le T\le n-2.
$$

The integer $c=J+L-T$ must satisfy $0\le c\le2\min(J,L)$. Enforcing this condition and $1\le J\le n-1$ before substitution leaves precisely the following boundary blocks. Indices are zero based in the two orders above.

| Total spin | Parity matrix | Retained index | Dimension |
| --- | --- | --- | ---: |
| $T=1$ | odd | $1,2,3$ | $3$ |
| $T=n-1$ | odd | $0,1,3$ | $3$ |
| $T=n+1$ | odd | $0$ | $1$ |
| $T=n$ | even | $0$ | $1$ |

There is no $T=0$ source: a singlet in $R_J\otimes R_2$ would require the absent even auxiliary spin $J=2$, and a singlet in $R_J\otimes R_0$ would require the absent $J=0$. There are no source spins outside the stable ranges and this table.

The target carries the same complete representation character by the actual scalar body Frobenius pairing. Therefore these are square boundary blocks in the full actual source and target, not selected minors of a larger boundary block.

## Exact boundary determinant

Let $M_T$ denote the supplied Frobenius matrix after its nonzero auxiliary norm is divided from each row. Extracting the retained rows and columns first gives

$$
\boxed{
\begin{aligned}
\det M_1={}&-2540160(n-2)(n+4)
\bigl(3n^4+12n^3-44n^2-112n+64\bigr),\\
\det M_{n-1}={}&
\frac{189n^3(n-8)(n-2)(2n+1)(n^2-28n+12)}{(n-1)(2n-3)},\\
\det M_{n+1}={}&n(n-8),\\
\det M_n={}&\frac{12n(n-2)(n+1)}{n-1}.
\end{aligned}}
\tag{1}
$$

The complete matrices and their actual axial derivatives are saved in [scalar-depth-three-boundary.json](scalar-depth-three-boundary.json). The [boundary implementation](scalar_depth_three_boundary.py) performs these exact identities using the rational functions of $n,T$ already supplied by the full stable calculation. In particular no floating-point Clebsch--Gordan coefficient is introduced by substituting $T=1$.

For $n\ge8$, all displayed denominators are nonzero. Put $A=n(n+2)\ge80$. The quartic in the first row is

$$
3A^2-56A+64=A(3A-56)+64>0.
$$

The extra quadratic in the second row has roots

$$
14\pm2\sqrt{46},
$$

neither of which is an integer. Thus (1) proves

$$
\boxed{\text{For every integer }h\ge5,\text{ every representation-boundary block is injective.}}
\tag{2}
$$

For integer $h\ge4$, the only vanishing boundary factor is $n-8$, so the sole exceptional auxiliary spin is $h=4$. This is a structural conclusion from the uniform rational determinant, rather than a search through physical parameters.

## The exact exceptional representation

At the algebraic exceptional branch $n=8$, the upper odd boundary $T=n-1$ has corank exactly one. Indeed its determinant in (1) has a simple zero in $n$, with every other factor nonzero; a square matrix of corank at least two would have zero derivative of its determinant in every direction. The $T=n+1$ block is one dimensional and zero. Hence the boundary contributes precisely

$$
R_7\oplus R_9.
\tag{3}
$$

To combine this with the stable source, write $B=T(T+1)$ and $A=n(n+2)$. The supplied stable odd determinant, after removal of its nonzero prefactor, is

$$
\begin{aligned}
F(A,B)={}&3A^4-34A^3B-12A^3+112A^2B^2+80A^2B-96A^2\\
&{}-144AB^3+256AB^2-192AB+64B^4-512B^3+768B^2.
\end{aligned}
$$

On the exceptional branch its exact factorization is

$$
F(80,B)=64(B-12)(B-30)(B-56)(B-90).
\tag{4}
$$

Only $T=3,5$ lie in the actual stable odd range $3\le T\le n-3=5$. Both factors are simple, so each corresponding stable square block has corank exactly one. The other two factors belong to the separate boundary blocks (3); they must not be interpreted as additional rows of the stable four-dimensional source.

The supplied stable even determinant has, after nonzero factors are removed,

$$
(n-2T)(n+2T+2)\bigl(n(n+2)+4-2T(T+1)\bigr).
$$

At the exceptional branch its actual stable roots are $T=4$ and $T=6$. They are distinct simple roots, each giving one kernel copy. The even boundary in (1) remains invertible. The complete matched kernel is consequently

$$
\boxed{
\ker K_0\big|_{h=4,M_{3,0}}
\cong R_3\oplus R_4\oplus R_5\oplus R_6\oplus R_7\oplus R_9,
}
\tag{5}
$$

with one copy of each representation and the full physical symplectic multiplicity restored separately. The representation dimension before that multiplicity is $74$.

## The actual axial data retained

For the literal axial net $\Omega_\lambda=xF-\lambda yH-zE$, write $D_T=\partial_\lambda M_T|_{\lambda=1}$. The same boundary extraction gives

$$
\boxed{
\begin{aligned}
\operatorname{tr}(\operatorname{adj}M_1D_1)
={}&-4064256(n-2)(n+4)
\bigl(3n^4+12n^3-54n^2-132n+80\bigr),\\
\operatorname{tr}(\operatorname{adj}M_{n-1}D_{n-1})
={}&\frac{378n^2(n-2)}{(n-1)(2n-3)}
\bigl(6n^5-157n^4+668n^3+184n^2-584n-192\bigr),\\
D_{n+1}={}&2n(n-2),\\
D_n={}&\frac{24n(n-2)(n+1)}{n-1}.
\end{aligned}}
\tag{6}
$$

These are actual full-cokernel diagonal tests at a corank-one boundary. They do not discard couplings to the other kernel representations in (5). A spin-two normal can connect neighboring spins at distance at most two; several such pairs occur in (5), and spin three has the genuine diagonal quadrupole exception. Accordingly the whole exceptional kernel and its mixed normal must be retained. Formula (2) removes this boundary issue for every $h\ge5$; the stable spacing and normal conditions are treated by the companion route.
