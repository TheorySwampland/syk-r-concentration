# The actual axial cofactor at second body depth

Date: 2026-11-01. Status: the complete even-block Frobenius derivative, its exact determinant jet, and the resultant certificates prove a nonzero actual reduced spin-two self-normal at every physical stable resonance. Every such highest multiplicity block has corank exactly one. These derivations await independent review. The separate kernel-gap and whole-channel integration are linked below.

The [entry](../ENTRY.md) was reread in full after Owner resumed the exploration. The completed [matched spectrum](second-depth-spectrum.md) and its saved even matrix were used directly; neither that spectrum nor its boundary calculations was rerun. The physical stable range is $n=2h\ge8$, even $4\le T\le n-4$.

## Actual normal matrix

For the actual family

$$
\Omega_a=xF-a yH-zE,
$$

the literal derivative of the ordinary second compound is

$$
K'_{\rm ax}=-xyFH+2y^2HH+yzHE.
\tag{1}
$$

Let $M(n,T)$ be the saved matched ten-dimensional highest Frobenius matrix. The new matrix $M'_{\rm ax}(n,T)$ pairs the full operator (1) with the same Weyl-translated highest test vectors and the same actual body potential $(Y^2-4XZ)^2\operatorname{Sym}^2\operatorname{adj}$. It uses exactly the row normalization of $M$: the auxiliary highest norm and the common body moment $128$.

This is a full Frobenius pairing followed by selection of the matched test representation. It does not assume that the axial derivative preserves the highest space or the total-spin summand. All body relations, both repeated body spin-one copies, and all actual compound coefficients are retained.

Define

$$
\mathcal D(n,T)
=\operatorname{tr}\left(\operatorname{adj}(M(n,T))M'_{\rm ax}(n,T)\right).
\tag{2}
$$

At a matched determinant zero, $\mathcal D\ne0$ simultaneously proves that the highest multiplicity block has corank one and that its actual reduced axial first normal in the full cokernel is nonzero. No multiplicity-one hypothesis is assumed in obtaining (2).

## Exact determinant jet

The [implementation](second_depth_axial.py) saves the complete new matrix before elimination. It clears common row denominators of both $M$ and $M'_{\rm ax}$, then performs polynomial Bareiss elimination over dual numbers. For an exact division by a dual pivot,

$$
\frac{a_0+\epsilon a_1}{b_0+\epsilon b_1}
=q_0+\epsilon q_1,
\qquad q_0=a_0/b_0,\quad q_1=(a_1-q_0b_1)/b_0,
$$

both quotients are checked as exact polynomial divisions. The resulting constant determinant is compared exactly with the previously saved matched determinant. Thus the new coefficient is precisely (2), rather than a separately normalized matrix invariant.

Put $N=n(n+2)$. The exact result has the form

$$
\boxed{\mathcal D(n,T)=c(n,T)\,P(N,T),}
\tag{3}
$$

where

$$
\begin{aligned}
c(n,T)={}&18431251395379200000000\\
&\times\frac{n^2(n+2)^2(n-2)(n+4)(T+1)(T+2)^2(2T+3)^4(2T+5)(2T+7)}
{T^2(T-1)^2(2T-3)(2T-1)(2T+1)^5}.
\end{aligned}
\tag{4}
$$

This prefactor is nonzero throughout the physical stable range. The polynomial $P$ has degree seven in $N$ and degree twelve in $T$. Its complete coefficients are stored under `normal_core_N_T` in [the exact normal artifact](second-depth-axial.json), alongside the full matrix and determinant derivative.

The normalization in (3)--(4) is fixed by the actual saved matrices. It is not a parameter-dependent rescaling of an individual kernel representation.

## Resonance reduction

The matched stable resonance polynomial is

$$
\begin{aligned}
R(H,B)={}&3B^4-(27H+48)B^3+(84H^2+250H+156)B^2\\
&-(102H^3+420H^2+280H+144)B\\
&+36H^4+240H^3+288H^2-224H,
\end{aligned}
$$

with $H=N/4$ and $B=T(T+1)$. Dividing $P(N,T)$ by this quartic in $N$ gives a nonzero remainder

$$
S(N,T)=P(N,T)\bmod R(N/4,T(T+1)),
\qquad \deg_N S=3,\quad\deg_T S=16.
\tag{5}
$$

The full remainder is saved under `normal_core_remainder_N_T`; the exact quartic is saved under `resonance_N_T`. The unreduced determinant derivative and its raw remainder are also retained. In particular the actual self-normal does not vanish identically on the resonance locus.

The pointwise normal test is to exclude physical simultaneous zeros

$$
R(N/4,T(T+1))=S(N,T)=0,
\qquad N=n(n+2),\quad n\ge8\text{ even},\quad4\le T\le n-4\text{ even}.
\tag{6}
$$

The nonzero polynomial (5) alone would not exclude such points. The exact resultant certificate below does exclude every point in (6). Simultaneous resonant total spins $T,T+2$ require a separate gap argument because their actual relative spin-two normals could otherwise mix.

The known boundary resonance $n=16,T=16$ remains governed by the actual boundary normal already proved in [the top-resonance pairing](top-resonance-pairing.md). It is not tested using the larger stable ten-dimensional matrix.

## Exact normal resultant

Remove the nonzero rational contents of the two polynomials $R(N/4,T(T+1))$ and $S(N,T)$, and call the resulting primitive integer polynomials $R_0,S_0$. The exact elimination is

$$
\boxed{\begin{aligned}
\operatorname{Res}_N(R_0,S_0)
={}&495338913792\,T^4(T-4)^5(T-3)(T-1)^9\\
&\quad\cdot(T+1)^4(T+2)^9(T+4)(T+5)^5
F_4(T)F_{22}(T),
\end{aligned}}
\tag{7}
$$

where

$$
F_4(T)=T^4+2T^3-41T^2-42T+224.
$$

The complete degree-twenty-two factor, both primitive inputs and their removed contents, and the certificates below are retained in [second-depth-normal-resultant.json](second-depth-normal-resultant.json). They are generated from the saved normal artifact by [second_depth_normal_resultant.py](second_depth_normal_resultant.py); no matched matrix or determinant jet is recomputed.

The quartic has no integer root. Over $\mathbb F_5$, put

$$
\overline F_4=T^4+2T^3-T^2-2T-1,
$$

$$
U=2T^4-T^3-2T^2+T-1,
\qquad V=-2T^3+2T^2+T+1.
$$

The exact polynomial identity is

$$
U\overline F_4+V(T^5-T)=1\quad\text{in }\mathbb F_5[T].
\tag{8}
$$

Thus $\overline F_4$ has no root in $\mathbb F_5$, which excludes every integer root of $F_4$.

For the other factor, every coefficient of $F_{22}(u+4)$ is strictly positive. Its leading coefficient is $729$, its constant coefficient is $20081531034206208000$, and the complete twenty-three-coefficient positive expansion is saved in the artifact. Therefore

$$
F_{22}(T)>0\qquad(T\ge4).
\tag{9}
$$

Among the linear factors in (7), the only root compatible with even $T\ge4$ is $T=4$. It is not discarded: the actual specialized gcd is

$$
\boxed{\gcd_N(R_0(N,4),S_0(N,4))
=9(N-48)(N-24)(N-8),}
\tag{10}
$$

up to the conventional nonzero gcd normalization. Its roots all lie below the physical lower bound $N=n(n+2)\ge80$. Equations (7)--(10) therefore exclude every simultaneous zero in (6).

## Nonzero full-cokernel self-normal

Combining the physical nonzero prefactor (4) with the resultant exclusion proves

$$
\boxed{
R(N/4,T(T+1))=0\quad\Longrightarrow\quad
\mathcal D(n,T)\ne0
}
\tag{11}
$$

for every even $n\ge8$ and even stable $4\le T\le n-4$. Since the matched determinant vanishes there, (11) forces corank exactly one in the actual highest multiplicity block. Its adjugate selects the actual right and left kernel lines; the Frobenius identification makes the nonzero derivative their self-pairing in the full compound cokernel.

Consequently every physical stable kernel representation has a nonzero reduced spin-two normal coupling. This conclusion uses the full actual derivative and does not replace the cokernel by a scalar or selected body quotient. The scalar part of relative coefficient recombination only rescales the old operator and vanishes from its kernel to cokernel, so the nonzero normal in (11) is genuinely the spin-two part.

The [separate gap certificate](second-depth-gap.json) excludes simultaneous stable spins $T,T+2$. Together with the already handled boundary and the [quadrupole theorem](quadrupole-repair.md), it supplies the remaining ingredients used in the [whole-channel integration](second-depth-injection.md). The normal-resultant proof here does not delete cross terms without that separate gap.

## Handoff

The resumed expensive process, session `26417`, completed successfully. It saved `second-depth-axial.json` first at matrix completion, then at jet completion, and finally with the exact remainder. The subsequent Casimir reduction and the normal-resultant certificate also completed successfully. An initial resultant run reached all mathematical certificates but stopped at JSON serialization of a symbolic integer; converting that metadata to ordinary integers fixed the output, and the completed rerun exited successfully. No live process remains in this branch.

The new files are `second_depth_axial.py`, `second-depth-axial.json`, `second_depth_normal_resultant.py`, `second-depth-normal-resultant.json`, and this note. Only one expensive symbolic process ran at a time. All calculations used exact rational functions in $n,T$ or fixed polynomial certificates; no finite physical instance or numerical rank certificate was produced.
