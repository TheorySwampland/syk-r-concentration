# The exact shear normalization of a Kronecker extension

Date: 2026-11-01. Status: complete symbolic gauge calculation, pending independent review. Every top-block pencil in the two Kronecker body forms can be removed by one actual constant auxiliary congruence. The independent third-body coefficient is preserved, with its full ordinary-compound correlation. No rank conclusion is inferred from the normalization alone.

The [entry](../ENTRY.md) was reread in full. This complements the actual [cycle pairing reduction](cycle-pairing-reduction.md) and [full cross-kernel classification](body-cross-kernel.md). No physical parameter instance or numerical rank is used.

## The actual family

Let $X=\operatorname{Sym}^h\mathbb C^2$, $Y=\operatorname{Sym}^{h-1}\mathbb C^2$, with $h\ge1$. In the monomial bases indexed by $0,\ldots,h$ and $0,\ldots,h-1$, write

$$
L=xL_0+zL_1:Y\longrightarrow X,
\qquad
(L_0)_{ij}=\delta_{ij},\qquad
(L_1)_{ij}=\delta_{i,j+1}.
$$

Thus $L$ is actual binary multiplication by $x a_0+z a_1$. Consider the full top-block extension

$$
\Omega=
\begin{pmatrix}
xP+y\Xi+zQ&L\\
-L^{\mathsf T}&0
\end{pmatrix},
\tag{1}
$$

where $P,Q,\Xi$ are arbitrary constant alternating matrices on $X$. These are entries of the same three original alternating coefficient matrices, not independently variable compound blocks.

## The pencil shear map is an isomorphism

For $R\in\operatorname{Hom}(X,Y)$ define

$$
\mathcal T(R)=
\bigl(L_0R-R^{\mathsf T}L_0^{\mathsf T},
L_1R-R^{\mathsf T}L_1^{\mathsf T}\bigr).
\tag{2}
$$

Its source and target both have dimension $h(h+1)$. It is injective, as follows directly from its kernel equations. Write $R_{ij}$ for $0\le i<h$, $0\le j\le h$. The first skew part being zero says that the leading $h\times h$ block is symmetric and

$$
R_{i,h}=0\qquad(0\le i<h).
$$

The second says

$$
R_{i,0}=0\qquad(0\le i<h),
\qquad
R_{i-1,j}=R_{j-1,i}\quad(1\le i,j\le h).
$$

Combining the symmetry with the latter relation makes the leading square block constant along each antidiagonal. Its first-column and last-row boundary values are zero: the last-row values follow from $R_{i,h}=R_{h-1,i+1}=0$. Every antidiagonal therefore vanishes. The extra last column is already zero, proving $R=0$. This includes $h=1$ directly.

Consequently

$$
\boxed{\mathcal T:\operatorname{Hom}(X,Y)
\xrightarrow{\sim}\Lambda^2X^*\oplus\Lambda^2X^*.}
\tag{3}
$$

For any prescribed $P,Q$ there is therefore one unique $R$ with $\mathcal T(R)=(-P,-Q)$.

## One constant congruence removes the whole top pencil

Take that $R$ and form

$$
G_R=\begin{pmatrix}I_X&0\\R&I_Y\end{pmatrix}.
$$

Direct multiplication gives

$$
G_R^{\mathsf T}\Omega G_R
=\begin{pmatrix}
xP+y\Xi+zQ+LR-R^{\mathsf T}L^{\mathsf T}&L\\
-L^{\mathsf T}&0
\end{pmatrix}.
$$

By (3), this is exactly

$$
\boxed{
\Omega'=\begin{pmatrix}y\Xi&L\\-L^{\mathsf T}&0\end{pmatrix}.}
\tag{4}
$$

Both $L$ and the complete independent matrix $\Xi$ are unchanged. The transformation is an invertible constant auxiliary basis change and has determinant one. It transports every ordinary-compound kernel source by $\Lambda^2G_R$, including coefficient-dependent or ramified sources. In particular it preserves the full compound determinant and all its kernel dimensions.

The normalized family (4) permits arbitrary alternating $\Xi$. Its mixed block is linear in that same $\Xi$, and its diagonal quadratic block is the actual $\Lambda^2\Xi$. The normalization does not make these two blocks independent.

## Removing the two-form part of the third edge

For the cycle, the third coefficient initially has the form

$$
v\Xi=(y+\alpha x+\beta z)\Xi.
$$

The theorem removes its $x,z$ part exactly, while keeping $y\Xi$ and the cross pencil fixed. For the endpoint alternating matrix with $\Xi_{0h}=1$ and $\Xi_{h0}=-1$, an explicit matrix producing the two added parts has entries

$$
R_{ij}=
\begin{cases}
-\beta,&i+j=h-1,\\
\alpha,&i+j=h,\\
0,&\text{otherwise}.
\end{cases}
\tag{5}
$$

Its image under (2) is $(\alpha\Xi,\beta\Xi)$; taking its negative removes those terms. For an arbitrary $\Xi$, the unique solution in (3) has the same exact effect without requiring an endpoint or rank-two hypothesis.

When the original two-form span is secant to the body null conic, an actual flavor change and auxiliary binary change identify its two null forms with $x,z$. The old endpoint matrix may then become the wedge of two coherent binary powers. Formula (3) still applies to that matrix. Thus the third form may be taken to be $y$ for the entire secant extension family, while its actual alternating top coefficient is retained.

This is a statement about the displayed Kronecker extension family. A completely generic ternary alternating net can also have a third-body cross block or a third-body lower-right block; those are not removed by this calculation. They are genuine further directions when the structured family has an unavoidable kernel.
