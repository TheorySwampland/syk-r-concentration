# The actual normal on the first-depth label-four channel

Date: 2026-11-01. Status: complete exact stable and boundary normal calculations, pending independent review. Every physical matched kernel representation of the full $M_{1,4}$ channel has highest multiplicity one and a nonzero reduced relative spin-two self-normal in the full compound cokernel. The [separate gap theorem](first-depth-four-gap.md) controls the cross terms used in [the channel theorem](first-depth-four-injection.md).

The [entry](../ENTRY.md) was reread in full after resumption. The completed [body quotient](first-depth-four-body.md), [matched spectrum](first-depth-four-spectrum.md), and their saved matrices are used without changing their source, target, row order, or normalization. No physical parameter instance or numerical exterior rank is sampled.

## The complete actual derivative

Put $n=2h\ge8$, $H=h(h+1)$, and $B=T(T+1)$. The remaining stable candidates have odd $3\le T\le n-3$ and satisfy

$$
F(H,B)=B^3-(7H+12)B^2+(14H^2+54H+36)B
-6H^3-72H^2-72H=0.
\tag{1}
$$

The actual axial family is

$$
\Omega_a=xF-a yH-zE,
$$

with ordinary-compound derivative

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{2}
$$

Let $M(n,T)$ be the saved eleven-dimensional matched highest Frobenius matrix. Its source retains the body spins $3,2,2,1,0$, including both spin-two copies; the target pairing is the complete inverse potential $Q\operatorname{Sym}^4\operatorname{adj}$ with $Q=XZ-Y^2/4$. Define $M'_{\rm ax}(n,T)$ by pairing the full derivative (2) with the same Weyl-translated highest test vectors. Each row is divided only by its same auxiliary highest norm $N_J$.

The axial derivative need not preserve the highest subspace or the total-spin summand. This matrix is its actual Frobenius pairing against the matched test representation. It neither projects out body relations nor replaces the target by an abstract matrix space.

The actual scalar cofactor is

$$
\mathcal D(n,T)
=\operatorname{tr}\!\left(\operatorname{adj}M(n,T)\,M'_{\rm ax}(n,T)\right).
\tag{3}
$$

At a determinant zero, nonvanishing of (3) proves both corank one and a nonzero pairing between the actual kernel and cokernel. No corank hypothesis is assumed in the calculation.

## Exact determinant jet

The [implementation](first_depth_four_axial.py) first saves the complete derivative matrix. It then clears the common row denominators of $M$ and $M'_{\rm ax}$ and uses polynomial Bareiss elimination over dual numbers. Both coefficient divisions are exact polynomial divisions. After restoring the row factors, the constant coefficient is checked identically against the previously saved matched determinant.

Write $N=n(n+2)$. The exact result is

$$
\boxed{\mathcal D(n,T)=c(n,T)P(N,T),}
\tag{4}
$$

where

$$
\begin{aligned}
c(n,T)={}&8919453217155198499160064000000\\
&\times\frac{n^3(n-4)(n-2)^2(n+2)^3(n+4)^2(n+6)
(T+1)^4(T+2)(T+3)(2T+3)^2(2T+5)^3}
{T^5(T-2)(T-1)(2T-1)^3(2T+1)^3}.
\end{aligned}
\tag{5}
$$

This factor is nonzero throughout the stable physical range. The complete polynomial $P$ has degree five in $N$ and degree ten in $T$ and is stored under `normal_core_N_T` in [the exact artifact](first-depth-four-axial.json). The same artifact contains the full matrix, all row factors, and the unreduced determinant derivative, fixing the normalization in (4).

Let

$$
R(N,T)=F(N/4,T(T+1)),\qquad
S(N,T)=P(N,T)\bmod R(N,T),
\tag{6}
$$

where division is in $N$. The remainder has degree two in $N$ and degree twelve in $T$. It is saved under `normal_core_remainder_N_T`. Its nonzero value as a polynomial alone would not exclude isolated physical simultaneous zeros; the following resultant does.

## Uniform stable nonvanishing

Remove the rational contents of the two polynomials in (6). With the exact conventions of the artifact,

$$
R=\frac1{32}R_0,\qquad S=\frac{128}{9}S_0,
$$

where $R_0,S_0$ are primitive integer polynomials. The exact elimination is

$$
\boxed{\begin{aligned}
\operatorname{Res}_N(R_0,S_0)
={}&648\,T^3(T-5)^2(T-3)(T-2)^5(T+1)^3\\
&\qquad\times(T+3)^5(T+4)(T+6)^2G_{14}(T),
\end{aligned}}
\tag{7}
$$

with

$$
\begin{aligned}
G_{14}(T)={}&T^{14}+7T^{13}+671T^{12}+3935T^{11}-15251T^{10}
-112159T^9\\
&+88173T^8+1068645T^7+21054T^6-4191148T^5-803064T^4\\
&+6871680T^3+2140992T^2-2208384T-3732480.
\end{aligned}
\tag{8}
$$

Every coefficient of $G_{14}(u+5)$ is strictly positive. In descending degree order they are

$$
\begin{gathered}
1,77,3401,103345,2184199,32372791,341708643,2603018715,\\
14399984604,57685209472,164974394736,326883308400,\\
424180046592,322417345536,108167270400.
\end{gathered}
\tag{9}
$$

Consequently $G_{14}(T)>0$ for every real $T\ge5$.

The spin-three case is absent independently: $F(H,12)=-6(H-6)(H^2-10H+12)\ne0$ for $H\ge20$. Among the explicit linear factors of (7), the only remaining physical odd root is $T=5$. It is retained in the calculation, giving

$$
\boxed{\gcd_N(R_0(N,5),S_0(N,5))=3(N-48)(N-24).}
\tag{10}
$$

Both roots lie below the physical lower bound $N=n(n+2)\ge80$. Equations (7)--(10) exclude every stable simultaneous zero of $R$ and $S$.

The [resultant implementation](first_depth_four_normal_resultant.py) reads only the saved exact normal and resonance, without recomputing a body or matched matrix. The complete primitive inputs, their contents, (7), (9), and (10) are in [the resultant artifact](first-depth-four-normal-resultant.json). All calculations are polynomial identities in arbitrary representation parameters.

Combining this exclusion with the nonzero factor (5) proves

$$
\boxed{
F(N/4,T(T+1))=0\quad\Longrightarrow\quad\mathcal D(n,T)\ne0
}
\tag{11}
$$

for every even $n\ge8$ and stable odd $3\le T\le n-3$.

## The actual upper boundary normal

The sole physical boundary root is $n=24,T=n-1=23$. Its complete source multiplicity block is eight-dimensional, obtained by retaining indices $0,1,2,3,4,5,6,7$ in the saved odd order. The missing $J=T+2$ summands are removed before computing its determinant or normal. The derivative entries are the exact limits at $T=n-1$ of those retained actual pairings.

The same dual-number elimination, with its constant term checked against the saved boundary determinant, gives

$$
\boxed{\begin{aligned}
\mathcal D_{\partial}(n)
={}&-940761789972480000\\
&\times\frac{n^9(n-6)(n-4)^2(n-2)^2(n+1)(n+4)(n+6)(2n+1)^2}
{(n-3)(n-1)^4(2n-3)^3}\,L_5(n),
\end{aligned}}
\tag{12}
$$

where

$$
L_5(n)=4n^5-70n^4-281n^3-1019n^2-1370n-1104.
$$

At its forced algebraic root,

$$
\boxed{
\mathcal D_{\partial}(24)
=-\frac{940339633593442353385690697148470919168000000}{279841}
\ne0.}
\tag{13}
$$

This is specialization of a uniform boundary identity at the sole root dictated by the representation-boundary determinant, not an instance search. The full retained matrix, uniform jet, and value (13) are saved under `boundary` in the normal artifact.

## Interpretation in the full cokernel

At every stable kernel spin, (11) forces corank exactly one: the entire adjugate would vanish at corank at least two. The same conclusion holds at the boundary by (13). The actual Frobenius pairing identifies the left cokernel with the appropriate dual kernel. Hence the nonzero cofactor is the self-projection of the actual normal on the complete kernel representation, with all body copies retained.

Relative coefficient recombination splits into scalar, spin-one, and spin-two tangent directions. The scalar part only rescales the old operator, and the spin-one part is a coordinate-change tangent; both vanish from kernel to cokernel. Thus (11) and (13) detect a nonzero reduced spin-two self-coupling.

Every actual kernel spin is odd and at least five. The [gap proof](first-depth-four-gap.md) shows that distinct such spins differ by more than two, including the boundary spin 23. These are precisely the inputs needed by [quadrupole repair](quadrupole-repair.md). The resulting full-channel argument is recorded separately in [first-depth-four-injection.md](first-depth-four-injection.md).

## Computation record

The stable dual Bareiss process and uniform boundary process both terminated successfully. The normal resultant then completed successfully; its first launch lacked the optional SymPy environment, and the completed command used `uv run --with sympy python research/syk-r-charge-concentration-4/work/first_depth_four_normal_resultant.py`. No mathematical calculation was lost or replaced.

Only one costly symbolic process ran at a time in the coordinated $M_{1,4}$ and $M_{0,6}$ branches. The shared slot was handed back to $M_{0,6}$ after these identities were saved. No process remains live in this branch.
