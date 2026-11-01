# Full generic injection on the depth-zero label-four channel

Date: 2026-11-01. Status: the whole-channel generic injection theorem below has a complete symbolic derivation and awaits independent review. It removes the complete $M_{0,4}$ body channel for every physical auxiliary spin $h\ge3$, with all source and target relations and all symplectic multiplicities retained. It is not a low-coefficient-rank statement and does not by itself prove eta injection or RC.

The [entry](../ENTRY.md) was reread in full. The complete matched calculation is recorded in [depth-zero-four-spectrum.md](depth-zero-four-spectrum.md). The actual normal calculation below uses its fixed full body pairing and highest basis. Both auxiliary size and total spin remain symbolic; no finite physical-parameter rank calculation is used.

## Exact body and actual matrix

Let $q=2h+1$, $n=2h\ge6$, and $U=\operatorname{Sym}^n\mathbb C^2$ with its invariant symmetric form. The actual matched alternating net is

$$
\Omega_*=xF-yH-zE.
\tag{1}
$$

The complete body module $M_{0,4}$ is the fourth symmetric power of two spinor copies, with variables $(e,f)$ and $(u,v)$. Its critical source and quadratic target are

$$
B_- =\operatorname{Sym}^3\langle e,f\rangle
\otimes\langle u,v\rangle,
\qquad
B_+=\langle e,f\rangle
\otimes\operatorname{Sym}^3\langle u,v\rangle.
\tag{2}
$$

Both have dimension eight. The three actual commuting body operators are

$$
x=u\partial_f,\qquad
y=\tfrac12(v\partial_f-u\partial_e),\qquad
z=-v\partial_e.
\tag{3}
$$

They give the full quotient presentation

$$
M_{0,4}=\operatorname{coker}[S(-1)\otimes V_6\to S\otimes V_4],
\qquad S=\mathbb C[x,y,z].
$$

In particular the source is $(S_1\otimes V_4)/V_6$, not the free fifteen-dimensional tensor product. The target likewise retains every degree-three multiple of the Cartan relation. Model (2) realizes both quotients exactly.

Writing $D=u\partial_e+v\partial_f$, one has

$$
\Delta=xz-y^2=-\tfrac14D^2.
\tag{4}
$$

Transfer $\operatorname{SL}_2$ makes $D^2$ an isomorphism from old/new bidegree $(3,1)$ to $(1,3)$. The diagonal body decomposition is $B_-=R_2\oplus R_1$, with highest vectors $e^3u$ and $e^2fu-e^3v$. Thus the full body, including its relations, has only these two diagonal spins.

The ordinary second compound is the literal operator

$$
K_\Omega=FFx^2-FHxy-FExz+HHy^2+HEyz+EEz^2.
\tag{5}
$$

The same three auxiliary alternating matrices occur in all six coefficients. A fixed old/new target flip, followed by the source contravariant pairing, gives a nondegenerate full source-target pairing. Its common normalization is chosen in the spectrum note so that the $y^2$ moment of $e^3u$ is one. No quotient is changed by that normalization.

## Complete matched kernel, including every boundary

The auxiliary exterior square is $\bigoplus_{J=1,3,\ldots,n-1}R_J$. In an interior total-spin block, retain the highest basis

$$
\begin{aligned}
T\text{ odd}:\quad
&(J,L,c)=(T-2,2,0),(T,2,2),(T+2,2,4),(T,1,1),\\
T\text{ even}:\quad
&(J,L,c)=(T-1,2,1),(T+1,2,3),(T-1,1,0),(T+1,1,2),
\end{aligned}
\tag{6}
$$

where $c=J+L-T$ is the Clebsch--Gordan lowering index. The complete row-normalized matrices in the spectrum note have determinants

$$
\begin{aligned}
\det M_T^{\rm odd}
={}&\frac{4096n^2(T+1)^2(2T+3)(2T+5)(n-2)(n+2)^2(n+4)}
{T^2(2T-1)(2T+1)}\\
&\qquad\cdot[n(n+2)+24-4T(T+1)],
\end{aligned}
\tag{7}
$$

$$
\begin{aligned}
\det M_T^{\rm even}
={}&-\frac{4096n^2(T+1)(T+2)(2T+3)^2(n-2)(n+2)^2(n+4)}
{9T(T-1)(2T+1)^2}\\
&\qquad\cdot[3n(n+2)+8-4T(T+1)].
\end{aligned}
\tag{8}
$$

The ranges are $3\le T\le n-3$ for (7) and $2\le T\le n-2$ for (8). The five representation boundaries are taken after deleting absent auxiliary summands. Their exact nonzero determinants are

| Total spin | Multiplicity | Determinant |
| --- | ---: | --- |
| $1$ | $3$ | $-\frac{573440}{3}n(n-2)(n+2)(n+4)(n^2+2n+16)$ |
| $n-1$ | $3$ | $-\frac{64n^4(n-4)(n-2)(n+2)(n+4)(2n+1)}{3(n-1)^2(2n-3)}$ |
| $n+1$ | $1$ | $n(n-2)$ |
| $0$ | $1$ | $-\frac{16}{3}(3n^2+6n+8)$ |
| $n$ | $2$ | $-\frac{16n^2(n-4)(n-2)(n+1)}{9(n-1)}$ |

Every displayed boundary factor is nonzero for $n\ge6$.

The possible odd factor would give

$$
(T-h)(T+h+1)=6.
$$

For $h\ge3$, $T\le h$ makes the left side nonpositive, whereas $T\ge h+1$ makes it at least $2h+2>6$. Thus all odd blocks are invertible.

The only possible matched kernel is therefore one copy of $R_T$, with $T$ even and

$$
\boxed{T(T+1)=3h(h+1)+2,
\qquad2\le T\le n-2.}
\tag{9}
$$

For fixed $h$, there is at most one such $T$. At an admissible root, the factor in (8) has a simple zero and every prefactor is nonzero, so the highest multiplicity matrix has corank exactly one. The full matched kernel and cokernel are consequently one copy of the same $R_T$. All other blocks are invertible. No omitted representation boundary supplies a second kernel.

## An actual axial normal is nonzero on every matched kernel

Vary the original matrix coefficients through the actual family

$$
\Omega_\epsilon=xF-(1+\epsilon)yH-zE.
\tag{10}
$$

Its compound derivative is exactly

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{11}
$$

Keep the full matched highest basis (6), source-target pairing, and nonzero auxiliary row normalization fixed. Let $A_T$ be the matrix of (11) in that pairing. It is the actual first variation, paired with the full matched kernel and cokernel; it is not obtained by pretending that the deformed operator preserves highest vectors.

The exact implementation [depth_zero_four_axial.py](depth_zero_four_axial.py) computes $A_T$ and

$$
V(n,T)=\left.\frac{d}{d\epsilon}
\det(M_T^{\rm even}+\epsilon A_T)\right|_{\epsilon=0}
$$

over $\mathbb Q(n,T)$. The complete matrix and rational expression are saved in [depth-zero-four-axial.json](depth-zero-four-axial.json). With

$$
R(n,T)=3n^2+6n+8-4T(T+1),
$$

the denominator is $9T(T-1)(2T+1)^2$, and the numerator has the following exact remainder modulo $R$, with polynomial division in $n$:

$$
\boxed{
\frac{1048576}{27}
T(T-4)(T-1)^2(T+1)(T+2)^3(T+5)(2T+3)
(T^2+T-8).
}
\tag{12}
$$

At any physical root (9), $T$ is a positive even integer. The value $T=2$ is incompatible with $h\ge3$, and $T=4$ would force $h=2$. Hence every factor in (12) and its denominator is nonzero. Therefore

$$
\boxed{V(n,T)\ne0\quad\text{at every admissible matched resonance}.}
\tag{13}
$$

For a corank-one highest multiplicity matrix, its nonzero adjugate has rank one. Thus $\operatorname{tr}(\operatorname{adj}(M_T)A_T)\ne0$ is precisely nonvanishing of the actual self-normal coupling between the kernel and cokernel highest multiplicity lines. This retains the full cokernel; no primitive target is dropped.

## A genuine quadrupole removes the full kernel representation

Relative recombination of the three original coefficients has a scalar part, an infinitesimal rotation part, and a symmetric traceless spin-two part. The scalar part of the axial direction (10) is an overall rescaling of $K_{\Omega_*}$, so its induced map on the kernel-to-cokernel normal is zero. The axial self-normal in (13) is therefore a nonzero component of the actual spin-two normal.

The matched kernel representation has multiplicity one. Equivariance identifies this reduced normal with a nonzero multiple of the spin-two tensor-operator space on $R_T$. The [quadrupole theorem](quadrupole-repair.md) proves that this space contains an invertible operator at every integer spin except $T=3$. The present $T$ is even, so that exception cannot occur.

Choose one corresponding symmetric traceless recombination of the actual three alternating matrices. It gives an actual first-order deformation $\Omega_t$ whose normal from $\ker K_{\Omega_*}$ to $\operatorname{coker}K_{\Omega_*}$ is invertible. There is only one matched kernel representation at each $h$, so no cross-kernel normal has been omitted.

After choosing a complementary invertible matched block, the Schur complement on the whole kernel begins with $t$ times that invertible normal. Its determinant has a nonzero leading coefficient. Hence $\det K_{\Omega_t}$ is a nonzero polynomial in $t$, and some actual net on this line is a full-channel witness. If there was no matched kernel in the first place, the matched net itself was already such a witness.

## Whole-channel theorem and full multiplicity

**Theorem.** For every integer $h\ge3$, a nonempty Zariski-open subset of the actual ternary alternating-net parameter space satisfies

$$
\boxed{
\Lambda^2\Omega:
\Lambda^2U\otimes(M_{0,4})_1
\xrightarrow{\ \sim\ }
\Lambda^2U^*\otimes(M_{0,4})_3.}
\tag{14}
$$

The maps are square because both full body pieces have dimension eight. Nonemptiness follows from the actual witness just constructed, and openness follows from its nonzero determinant.

In the physical body $Z=E_{2r}\otimes H_2$, with $r=h+1$, this module is the entire symplectic type $(a,b,s)=(h-3,4,0)$. Its source and target physical exterior degrees are $q-1=2h$ and $q+3=2h+4$. The compound commutes with the symplectic factor, so (14) tensored with that complete factor is still an isomorphism. It removes the projection of an arbitrary full raw source to this entire isotypic component, regardless of its coefficient rank or mixing with other components.

The theorem concerns one whole body channel of the literal raw second compound. Full eta can mix body components, and its primitive reduction, incoming images, spectator contribution, and later corrected terms remain necessary. The next consequence for the complete raw kernel is the common-open ideal-square containment, recorded separately.
