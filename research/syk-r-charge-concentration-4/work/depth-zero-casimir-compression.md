# The crossed polynomial is a Casimir compression determinant

Date: 2026-11-01. Status: the all-$c$ determinant identity below has a complete elementary fusion derivation, pending independent review. It proves that the exact crossed polynomial has only simple real roots and identifies a concrete symmetric tridiagonal matrix for it. The matrix's reflection parity is retained separately from the still-needed actual antisymmetric-lift identification.

The [entry](../ENTRY.md) was reread in full. The completed [kernel embedding](depth-zero-next-embedding.md), [quantization and crossing identity](depth-zero-fused-spectrum.md), and [Racah polynomial](depth-zero-crossed-racah.md) are accepted inputs. The proof uses no fixed-label enumeration or numerical rank certificates. It does not use the disproved fixed-$h$ across-$c$ recurrence in [depth-zero-recurrence-obstruction.md](depth-zero-recurrence-obstruction.md).

## The actual compression

Let $c\ge2$, $h\ge2c-1$ be integers, and put $H=h(h+1)$. In the total-weight-$c+1$ space of $R_h\otimes R_h$, take the $c$ orthonormal magnetic vectors

$$
|h,j\rangle\otimes|h,c+1-j\rangle,
\qquad1\le j\le c.
\tag{1}
$$

Let $J_c$ be the orthogonal compression of the actual total Casimir
$(\mathbf J_1+\mathbf J_2)^2$ to their span. Its entries are

$$
(J_c)_{jj}=2H+2j(c+1-j),
\tag{2}
$$

$$
(J_c)_{j,j+1}=(J_c)_{j+1,j}
=
\sqrt{
[H-j(j+1)]
[H-(c-j)(c+1-j)]
}.
\tag{3}
$$

Both factors in (3) are strictly positive in the physical range.

**Compression theorem.** The complete crossed polynomial is exactly

$$
\boxed{
\mathcal P_c^{(h)}(t)=\det(tI-J_c).
}
\tag{4}
$$

Thus this is an identity of polynomials, not only agreement at a few coefficients or at selected physical parameter pairs. The matrix changes with $c$; its principal minors do not constitute the fixed-parameter three-term sequence previously ruled out.

## A fundamental spinor identity

Let $V=\mathbb C^2$ be a fusion spinor, and let $\sigma_r$ act in its copy numbered $r$. On a fixed physical spin-$h$ representation define

$$
L_r(z)=zI+\ell_r,\qquad
\ell_r=\boldsymbol\sigma_r\cdot\mathbf J.
\tag{5}
$$

If $P_{rs}$ exchanges two fusion spinors, the actual Lie commutators and the Pauli identities give

$$
[\ell_r,\ell_s]=(\ell_s-\ell_r)P_{rs}.
\tag{6}
$$

Expanding both sides using (6) gives the exact RLL identity

$$
\bigl((z-w)I+P_{rs}\bigr)L_r(z)L_s(w)
=
L_s(w)L_r(z)\bigl((z-w)I+P_{rs}\bigr).
\tag{7}
$$

At $w=z+1$, it follows that

$$
P^-_{rs}L_r(z)L_s(z+1)P^+_{rs}=0.
\tag{8}
$$

This is a statement about the same spin generators in both factors.

Let $\varepsilon_{rs}:V_r\otimes V_s\to\mathbb C$ be the alternating contraction. The stronger left identity is

$$
\boxed{
\varepsilon_{rs}L_r(z)L_s(z+1)
=
[z(z+1)-H]\,\varepsilon_{rs}.
}
\tag{9}
$$

For an explicit check, $\varepsilon(\sigma_r+\sigma_s)=0$, while

$$
\varepsilon\,\ell_r\ell_s
=-H\varepsilon-\varepsilon\ell_r.
$$

The last linear term cancels the unequal spectral coefficients in the product. This proves (9) on the whole two-spinor space, not just after compression to its alternating line.

## Two physical sites and consecutive fusion

Use the two actual auxiliary spins $\mathbf J_1,\mathbf J_2$, and introduce a formal parameter $M$. Define the two-site spinor monodromy

$$
\mathbb L_r(z;M)
=
L_{1r}(z-M)L_{2r}(z).
\tag{10}
$$

Different physical sites commute. Equations (7)–(9) therefore imply the corresponding RLL identity for (10), and the exact alternating contraction

$$
\boxed{
\varepsilon_{12}\mathbb L_1(z;M)\mathbb L_2(z+1;M)
=
\delta_M(z)\,\varepsilon_{12},
}
\tag{11}
$$

where

$$
\delta_M(z)
=
[(z-M)(z-M+1)-H]\,[z(z+1)-H].
\tag{12}
$$

For (11), commute the second site's first-slot factor past the first site's second-slot factor, then apply (9) to each site. This keeps the quantum determinant as the displayed scalar, with no unresolved operator factor.

Let

$$
F_c(z;M)=
\mathbb L_1(z;M)\mathbb L_2(z+1;M)
\cdots\mathbb L_c(z+c-1;M).
$$

Equation (8), applied to every adjacent pair, shows that this consecutive product preserves $\operatorname{Sym}^cV$. Define its fused trace

$$
\mathbb T_c(z;M)
=
\operatorname{Tr}_{\operatorname{Sym}^cV}F_c(z;M),
\qquad
\mathbb T_0=I.
\tag{13}
$$

The first trace is exactly

$$
\mathbb T_1(z;M)
=
\mathcal T-2H+2z(z-M),
\qquad
\mathcal T=(\mathbf J_1+\mathbf J_2)^2.
\tag{14}
$$

### The exact trace recurrence

Consider the invariant short exact sequence of fusion-spinor spaces

$$
0\longrightarrow\operatorname{Sym}^cV
\longrightarrow V_1\otimes\operatorname{Sym}^{c-1}(V_2,\ldots,V_c)
\xrightarrow{\ \varepsilon_{12}\ }
\operatorname{Sym}^{c-2}(V_3,\ldots,V_c)
\longrightarrow0.
\tag{15}
$$

The alternating determinant line has been identified with $\mathbb C$. The kernel is precisely the fully symmetric tensors: symmetry in slots $2,\ldots,c$, together with symmetry in slots $1,2$, generates full symmetry. Dimensions establish surjectivity.

The consecutive monodromy preserves the middle space and its symmetric subspace. Equation (11) identifies its induced quotient action as
$\delta_M(z)F_{c-2}(z+2;M)$.
Taking the trace in (15) therefore gives

$$
\boxed{
\mathbb T_c(z;M)
=
\mathbb T_1(z;M)\mathbb T_{c-1}(z+1;M)
-\delta_M(z)\mathbb T_{c-2}(z+2;M).
}
\tag{16}
$$

There is no dimension ratio in (16). The first product is the ordered trace on
$V_1\otimes\operatorname{Sym}^{c-1}V$,
and the quotient identification is an actual intertwiner. Equations (14)–(16) show directly that $\mathbb T_c$ is a monic degree-$c$ polynomial in the total Casimir.

## Why this fused trace is the actual crossed operator

Introduce formal scalar shifts $a,b$ and use the completed polynomial notation

$$
Y_c^{(a)}=\prod_{r=1}^{c}(\mathsf Q-(a+r)I),
\qquad R_c^{(a)}=\operatorname{Op}_c(Y_c^{(a)}).
\tag{17}
$$

Only $a=b=0$ is the actual next-kernel embedding; the shifts are an algebraic device for the proof.

A one-site consecutive product
$L_1(a+1)\cdots L_c(a+c)$,
restricted to $\operatorname{Sym}^cV$, has coherent matrix symbol

$$
\prod_{r=1}^{c}p^{\mathsf T}(L_{\rm aux}+a+r)q
=(-1)^cY_c^{(a)}.
$$

Normalized quantization sends $I^c$ to the identity, so

$$
R_c^{(a)}
=(-1)^c
\left.L_1(a+1)\cdots L_c(a+c)\right|_{\operatorname{Sym}^cV}.
\tag{18}
$$

Invariant transpose in the first physical auxiliary space sends its Lie generators to their negatives. The coherent symbol of $(R_c^{(a)})^{t_1}$ is consequently the consecutive one-site product with spectral parameters
$-a-c,\ldots,-a-1$,
with no additional sign. The product factors in each coherent symbol commute because they are polynomials in the same $\mathsf Q$ and scalar $I$.

Both one-site consecutive products preserve $\operatorname{Sym}^cV$ by (8), so the intermediate symmetric projector can be removed in their composition. Factors at different physical sites and different fusion slots commute. Pair them slot by slot and put

$$
z=b+1,\qquad M=a+b+c+1.
$$

The exact trace identity is

$$
\boxed{
\operatorname{Tr}_{W}
\bigl((R_{c,1}^{(a)})^{t_1}R_{c,2}^{(b)}\bigr)
=(-1)^c\,\mathbb T_c(b+1;a+b+c+1).
}
\tag{19}
$$

The complete middle Frobenius factor is $(-1)^c(c!)^2$, and the actual crossing adds the exchange $P_{12}$. Hence the crossed operator is

$$
\boxed{
\mathcal C_c(a,b)
=(c!)^2P_{12}\,
\mathbb T_c(b+1;a+b+c+1).
}
\tag{20}
$$

This is the same invariant partial-transpose placement as in the frozen crossed-spectrum note. It is not an ordinary transfer trace substituted for a different Gram form.

At $a=b=0$, comparison with the established scalar
$(-1)^T(c!)^2\mathcal P_c^{(h)}(T(T+1))$
shows that $\mathcal P_c^{(h)}$ equals the monic polynomial represented by
$\mathbb T_c(1;c+1)$.
Both polynomials have degree $c$, and the total Casimir has the $2h+1>c$ distinct spectral values $T(T+1)$, so the equality is an identity in $t$.

## The continuant and the compressed matrix

Define a formal tridiagonal matrix $J_c(a,b)$ with diagonal

$$
d_j=2H+2(a+j)(b+c+1-j)
$$

and neighboring upper/lower entries whose product is

$$
u_jv_j=
[H-(a+j)(a+j+1)]
[H-(b+c-j)(b+c+1-j)].
\tag{21}
$$

Its determinant depends only on these products. Expanding its last row gives

$$
\begin{aligned}
D_c(a,b;t)
={}&[t-2H-2(a+c)(b+1)]D_{c-1}(a,b+1;t)\\
&-[H-(a+c-1)(a+c)]
[H-(b+1)(b+2)]D_{c-2}(a,b+2;t),
\end{aligned}
\tag{22}
$$

with $D_0=1$ and
$D_1=t-2H-2(a+1)(b+1)$.

Under $z=b+1$, $M=a+b+c+1$, equations (14), (12), and (16) are exactly (22), with the same initial conditions. Therefore

$$
\mathbb T_c(b+1;a+b+c+1)
=D_c(a,b;\mathcal T).
\tag{23}
$$

At $a=b=0$, choosing positive square roots for the products (21) gives precisely the actual Casimir compression (2)–(3). Equations (20)–(23) prove (4).

## Root and reflection consequence

The matrix $J_c$ is real symmetric and has strictly positive neighboring entries. It is therefore an irreducible Jacobi matrix. Its $c$ eigenvalues, and hence all roots of the crossed polynomial, are real and simple:

$$
\boxed{
\lambda_1<\cdots<\lambda_c,
\qquad
\mathcal P_c^{(h)\prime}(\lambda_j)\ne0.
}
\tag{24}
$$

The full total-weight-$c+1$ Casimir has spectrum
$T(T+1)$ for $c+1\le T\le2h$.
The positive-weight block is a proper interior compression. Its boundary links to the omitted magnetic states are nonzero. Equality in either extremal Rayleigh bound would make a full Casimir eigenvector supported entirely on that proper block, which the tridiagonal boundary equation forbids. Thus

$$
\boxed{
(c+1)(c+2)<\lambda_j<2h(2h+1).
}
\tag{25}
$$

In particular an allowed crossed-root spin satisfies $c+2\le T\le2h-1$.

The matrix is also centrosymmetric under $j\mapsto c+1-j$. A normalized eigenvector at $\lambda_j$ has a definite reflection parity. Let the positive neighboring entries be $b_1,\ldots,b_{c-1}$. The endpoint adjugate identity gives

$$
\mathcal P_c'(\lambda_j)\,
\frac{v_1v_c}{\|v\|^2}
=b_1\cdots b_{c-1}>0.
$$

Since $\operatorname{sgn}\mathcal P_c'(\lambda_j)=(-1)^{c-j}$,

$$
\boxed{\text{reflection parity at }\lambda_j=(-1)^{c-j}.}
\tag{26}
$$

This is the parity of the concrete compression eigenvector. Its relation to the physical auxiliary exchange sign of the unique preceding first-factor lift requires the separate actual coordinate identification; it is not silently asserted here.

The compression theorem proves simplicity of every crossed root. It does not identify an actual spin-two net normal with $\mathcal P_c'$: the moving-kernel and lift terms in [depth-zero-crossed-normal.md](depth-zero-crossed-normal.md) still have to be evaluated. Integer-spin roots, their antisymmetric lifts, and their generic deformation remain the remaining all-$c$ compound tasks.
