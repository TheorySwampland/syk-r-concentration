# The matched spectrum at second body depth

Date: 2026-11-01. Status: the exact matched matrices, stable determinant factors, and all representation-boundary determinants below are complete. The even stable resonance quartic remains, and its actual normal has not been computed. Work stopped at Owner's quota instruction; no generic $M_{2,2}$ injection or RC conclusion is claimed.

The [entry](../ENTRY.md) was reread in full. The physical range here is $h\ge4$, $n=2h\ge8$, and $q=2h+1$. The lower case $h=3$ is excluded because it contains the retained primitive contribution. All computations kept $n$ and total spin $T$ symbolic; no physical parameter instance or numerical exterior rank certificate was used.

## Actual channel and exact computation

The complete critical source is

$$
(M_{2,2})_2=S_2\otimes V_2=R_3\oplus R_2\oplus R_1\oplus R_1,
\qquad\dim(M_{2,2})_2=18.
$$

The target is the complete eighteen-dimensional quotient $(M_{2,2})_4$. The four source highest vectors, labelled $A,B,C,D$, are

$$
x^2e^2,\qquad x^2ef-xye^2,\qquad
x^2f^2-2xyef+xze^2,\qquad(xz-y^2)e^2.
$$

The actual body pairing is the matrix potential from [the first-depth calculation](first-depth-spectrum.md), with its scalar factor changed from $Y^2-4XZ$ to $(Y^2-4XZ)^2$. Its common normalization is

$$
\langle W(x^2e^2),y^2x^2e^2\rangle=128.
$$

The source relations and target quotient are retained through this pairing. Auxiliary highest vectors and Clebsch–Gordan coefficients are those of the first-depth calculation. The same bounded $\tau,\delta$ calculus gives the literal quadratic action of

$$
\Omega=xF-yH-zE.
$$

The [exact implementation](second_depth_spectrum.py) and its [odd matrix](second-depth-odd.json), [even matrix](second-depth-even.json), and [boundary matrix](second-depth-boundary.json) preserve every actual coefficient. Each matrix is the Frobenius matrix divided rowwise by the nonzero auxiliary highest norm and by the common body moment $128$.

An initial rational-function determinant attempt ended with a symbolic heuristic-GCD error after saving the exact odd matrix. The completed determinant calculation clears row denominators, uses polynomial Bareiss elimination, and disables heuristic GCD. All reported outputs are exact rational functions; no floating-point result is used.

## Stable determinant factor

Set

$$
H=h(h+1)=\frac{n(n+2)}4,\qquad B=T(T+1).
$$

For odd $T$, the stable eight-dimensional block has $3\le T\le n-3$. Its ordered basis $(J,\text{body label},c)$ is

$$
(T-2,A,1),(T-2,B,0),(T,A,3),(T,B,2),
(T,C,1),(T,D,1),(T+2,A,5),(T+2,B,4).
$$

Apart from explicitly factored nonzero prefactors in the saved determinant, its only possible zero is

$$
\boxed{P(H,B)=3B^2-(9H+18)B+6H^2+28H.}
\tag{1}
$$

For even $T$, the stable ten-dimensional block has $4\le T\le n-4$. Its ordered basis is

$$
\begin{aligned}
&(T-3,A,0),(T-1,A,2),(T-1,B,1),(T-1,C,0),(T-1,D,0),\\
&(T+1,A,4),(T+1,B,3),(T+1,C,2),(T+1,D,2),(T+3,A,6).
\end{aligned}
$$

Its only possible zero, after the saved nonzero prefactors, is the irreducible quartic

$$
\boxed{\begin{aligned}
R(H,B)={}&3B^4-(27H+48)B^3+(84H^2+250H+156)B^2\\
&-(102H^3+420H^2+280H+144)B\\
&+36H^4+240H^3+288H^2-224H.
\end{aligned}}
\tag{2}
$$

The full determinant formulas, including all prefactors and denominators, are in the two matrix artifacts. Their matrix sizes are fixed multiplicity sizes, not growing physical exterior matrices.

## The odd factor has no physical zero

The discriminant of (1), as a quadratic in $B$, is

$$
d^2=9H^2-12H+324=(3H-2)^2+320.
$$

If an integer $B$ were a root, $d$ would be an integer. Since $H$ is even, write $X=3H/2-1$ and $Y=d/2$. Then $Y,X$ are integers and

$$
(Y-X)(Y+X)=80.
$$

The two positive factors have the same parity and hence are both even. Their smaller factor is at least two, so their larger factor is at most forty and $X\le19$. But $h\ge4$ gives $H\ge20$ and $X\ge29$, a contradiction. Thus every odd stable block is invertible in the stated physical range.

## Complete representation boundary

Only actual auxiliary and body summands are retained before taking each boundary. The retained indices, in the orders above, are

| Boundary | Retained index |
| --- | --- |
| Odd $T=1$ | $3,4,5,6,7$ |
| Odd $T=n-1$ | $0,1,2,3,4,5$ |
| Odd $T=n+1$ | $0,1$ |
| Even $T=0$ | $7,8,9$ |
| Even $T=2$ | $1,2,3,4,5,6,7,8,9$ |
| Even $T=n-2$ | $0,1,2,3,4,5,6,7,8$ |
| Even $T=n$ | $0,1,2,3,4$ |
| Even $T=n+2$ | $0$ |

All these determinant identities remain rational functions of $n$. Their complete factorizations are in [the boundary artifact](second-depth-boundary.json). Every odd boundary is nonzero for even $n\ge8$. The even boundaries $T=0,2,n+2$ are also nonzero. For $T=2$, the only additional polynomial is

$$
9A^4-372A^3+3168A^2+20224A-110592,
\qquad A=n(n+2)\ge80,
$$

which is positive by grouping $A^3(9A-372)$ and the remaining positive-dominated terms.

At $T=n-2$, the only additional factor is

$$
Q(n)=3n^4-174n^3+2524n^2-9144n+6336.
$$

It has no integer root. The completed finite-field certificate is

$$
\overline Q=3x^4-3x^3-3x^2-5x+9\in\mathbb F_{19}[x],
$$

$$
x^{19}-x\pmod{\overline Q}=2x^3-x^2+1.
$$

The subsequent Euclidean remainders are $x^2+3x+5$, $-8x-2$, and $-4$, so $\gcd(\overline Q,x^{19}-x)=1$. This is a constant finite-field polynomial certificate, not a physical-parameter rank calculation.

Finally, the determinant at $T=n$ has exactly the physical zero $n=16$:

$$
-\frac{567000\,n^4(n-16)(n-4)(n-2)^2(n+1)^2(n+4)(n+6)(2n+3)}
{(n-1)^2(2n-3)}.
$$

That is the already constructed depth-two top-chain resonance, whose actual axial normal is covered by [the top-resonance pairing theorem](top-resonance-pairing.md).

## Precise remaining gap and stopped process

The completed matched spectrum leaves only the even stable factor (2), together with the already understood $n=16,T=16$ boundary. No multiplicity-one assertion is made for every zero of (2): exceptional intersections require an actual corank or normal calculation.

The next intended computation was the full Frobenius axial determinant jet on the even ten-dimensional block, followed, if tractable, by its coprimality with (2) and a possible simultaneous-$T,T+2$ kernel-gap calculation. **None of those computations was started.** A nonzero reduced self-coupling alone would also need the actual simultaneous-kernel analysis before applying the quadrupole repair theorem.

At the quota stop, every command had already terminated successfully except the earlier, terminal heuristic-GCD failure described above. The even determinant process, session `54841`, had returned exit code zero before the boundary work. The boundary command and the finite-field certificate also returned exit code zero. There is no live symbolic process to resume or terminate.

The frozen new-file manifest is `second_depth_spectrum.py`, `second-depth-odd.json`, `second-depth-even.json`, `second-depth-boundary.json`, and this note. The computation reuses `first_depth_spectrum.py` without changing its mathematical conventions. No generic $M_{2,2}$ injection, full second-compound theorem, first-wall theorem, or RC resolution follows from the completed spectrum alone.
