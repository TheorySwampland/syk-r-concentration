# Exact cubic contraction on the nonzero volume chart

Date: 2026-11-01. Status: the coefficient normalization, six-copy complex, and explicit cycle and boundary equivalence below have complete algebraic derivations; independent review is pending. They do not prove the remaining concentration rank. No finite physical instance or numerical rank is used.

The unit [entry](../ENTRY.md) was reread in full. This is a complementary order of elimination to [the actual quotient-plane transfer](all-dimension-plane.md): the three-dimensional volume pair is contracted before the body complex. The resulting model retains the entire body exterior algebra and every incoming boundary.

## A dense coefficient chart has a normal form

Let $V=L\oplus W$, with an ordered basis $x_1,x_2,x_3$ of $L$, and place the $L$ factors before the $W$ factors. Write $\nu=x_1x_2x_3$ and

$$
C=C_0+\sum_{i=1}^3x_iB_i
 +x_2x_3D_1-x_1x_3D_2+x_1x_2D_3+f\nu,
\tag{1}
$$

where $C_0\in\Lambda^3W$, $B_i\in\Lambda^2W$, $D_i\in W$, and $f\ne0$.

Set

$$
x_i'=x_i+f^{-1}D_i.
\tag{2}
$$

This is an invertible linear shear fixing $W$. With cyclic triples $(i,j,k)=(1,2,3),(2,3,1),(3,1,2)$, define

$$
\widehat B_i=B_i-f^{-1}D_jD_k,
\qquad
\widehat C_0=C_0-f^{-1}\sum_iD_iB_i
 +2f^{-2}D_1D_2D_3.
\tag{3}
$$

Direct expansion with exterior signs gives the exact identity

$$
\boxed{C=f x_1'x_2'x_3'+\sum_i x_i'\widehat B_i+\widehat C_0.}
\tag{4}
$$

For example, the coefficient of $x_1$ in $f\nu'$ is $f^{-1}D_2D_3$, while its body component is $f^{-2}D_1D_2D_3$. Substituting $x_i=x_i'-f^{-1}D_i$ in the remaining three linear terms supplies three further copies of the latter body product with the opposite bookkeeping sign, giving the coefficient two in (3).

For fixed $(f,D_1,D_2,D_3)$, formula (3) is a triangular affine isomorphism of the coefficient spaces $(C_0,B_1,B_2,B_3)$. Consequently the normalized coefficients $\widehat C_0,\widehat B_i$ remain independent full generic coefficients. The condition $D_i=0$ in the normalized coordinates is therefore a normal form on a dense coefficient chart, rather than a restriction to a lower-dimensional family of cubic forms. The shear also transports the exterior multiplication complex exactly.

Drop the hats and primes from now on, so

$$
C=c+\sum_i x_iB_i+f\nu,
\qquad c\in\Lambda^3W.
\tag{5}
$$

## The volume contraction terminates after one correction

Let $E=\Lambda W$. The complex $(\Lambda L,f\nu\wedge-)$ has one contractible pair, from exterior degree zero to degree three. Its cohomology is

$$
H_L=L\oplus\Lambda^2L.
$$

Use the contraction that includes and projects these two summands and has $h(\nu)=f^{-1}$. Extend it over $E$ with the displayed $L$-first order. The remaining perturbation is multiplication by $c+\sum_i x_iB_i$.

The only possible path through $h$ starts in $\Lambda^2L$, uses one $x_iB_i$ to reach $\Lambda^3L$, resets to $\Lambda^0L$, and uses one more $x_jB_j$ to reach $L$. Every path through two copies of $h$ is zero. A body $c$ term cannot supply the missing $L$ degree. Thus the homological perturbation series terminates with exactly its quadratic correction.

Put

$$
y_1=x_2x_3,\qquad y_2=-x_1x_3,\qquad y_3=x_1x_2,
\qquad x_i y_j=\delta_{ij}\nu.
$$

An element of the retained space is represented by two column triples $a,b$ as $\sum_i x_i a_i+\sum_i y_i b_i$. Define

$$
B=\begin{pmatrix}B_1\\B_2\\B_3\end{pmatrix},
\qquad
K(B)=\begin{pmatrix}
0&-B_3&B_2\\
B_3&0&-B_1\\
-B_2&B_1&0
\end{pmatrix}.
\tag{6}
$$

The entries $B_i$ have even degree and commute with each other and with $c$. The exact transferred differential is

$$
\boxed{
\mathcal D=
\begin{pmatrix}
-cI_3&-f^{-1}BB^{\mathsf T}\\
K(B)&cI_3
\end{pmatrix}.}
\tag{7}
$$

Here $K(B)a=B\times a$. The minus sign on the first diagonal block comes from moving the odd body form $c$ past one $x_i$. The upper-right sign is the minus sign of the first contraction correction.

The physical degree-$k$ retained space is

$$
\mathcal M^k=(E^{k-1})^{\oplus3}\oplus(E^{k-2})^{\oplus3}.
\tag{8}
$$

Every block in (7) raises total physical degree by three. The identities

$$
K(B)B=0,\qquad B^{\mathsf T}K(B)=0,\qquad c^2=0
\tag{9}
$$

prove $\mathcal D^2=0$ directly. In particular, the outer-product block is required by the volume cancellation and is compatible with the curl block because its entries are the same actual commuting exterior multipliers.

## The cycle and boundary identification is explicit

For $(a,b)\in\mathcal M^k$, put $\tau=B^{\mathsf T}b\in E^k$ and define the actual exterior form

$$
\mathcal I(a,b)=\sum_i x_i a_i+\sum_i y_i b_i-f^{-1}\tau.
\tag{10}
$$

Multiplying by (5), its $L$-degree-three contributions cancel. Its other components are

$$
\begin{array}{c|c}
L\text{-degree}&C\mathcal I(a,b)\\ \hline
0&-f^{-1}c\tau\\
1&-ca-f^{-1}B\tau\\
2&K(B)a+cb.
\end{array}
\tag{11}
$$

Also $B^{\mathsf T}(K(B)a+cb)=c\tau$. Therefore

$$
C\mathcal I(a,b)=\mathcal I\bigl(\mathcal D(a,b)\bigr).
\tag{12}
$$

This is the corrected inclusion furnished by the contraction. It identifies the full original cohomology with the six-copy cohomology in every degree:

$$
\boxed{
H_C^k(V)\simeq
\frac{\{(a,b)\in\mathcal M^k:
 ca=-f^{-1}B(B^{\mathsf T}b),\quad cb=-K(B)a\}}
{\{(-ca'-f^{-1}B(B^{\mathsf T}b'),\ K(B)a'+cb'):
 (a',b')\in\mathcal M^{k-3}\}}.}
\tag{13}
$$

The denominator is retained even when the cohomology of the body has a lower gap. Its raw terms have degrees $k-4$ and $k-5$ and need not vanish. Formula (13) is not a quotient only by body $c$ boundaries.

The contraction proof gives the isomorphism, and (10)–(12) exhibit its cycle map without choosing a body primitive. Thus the primitive operators that occur when contracting the $c$ complex first have not been set to zero: they are encoded by the explicit $BB^{\mathsf T}$ block and the actual boundary space in (13).

## The cubic first-failure interface

At a possible cubic first failure in dimension $N=2p+4$, the body in (5) has dimension $2p+1$. Its full generic cohomology is concentrated in $[p-1,p+2]$, by the accepted predecessor setup. The unresolved ambient group is exactly (13) at $k=p$.

For a six-copy cycle, the scalar $\tau=B^{\mathsf T}b$ satisfies

$$
c\tau=0,\qquad B_i\tau=-fca_i.
\tag{14}
$$

Consequently its body class lies in the actual common quadratic kernel

$$
[\tau]\in\bigcap_i\ker\bigl(B_i:H_c^p\to H_c^{p+2}\bigr).
\tag{15}
$$

If $[\tau]=0$, choose $\rho\in E^{p-3}$ with $\tau=c\rho$ and set $\widetilde a_i=a_i+f^{-1}B_i\rho$. Then

$$
c\widetilde a_i=0,\qquad K(B)\widetilde a=K(B)a=-cb,
\tag{16}
$$

so the body classes $[\widetilde a_i]\in H_c^{p-1}$ satisfy the exact three-direction curl relation from the quotient-plane analysis. A different choice of $\rho$ differs by a body cycle in degree $p-3$, which is a body boundary under the predecessor gap; hence it does not alter those endpoint classes.

Equations (14)–(16) retain both the inner component and the endpoint curl. They do not show that either is zero. In particular, the presence of an independent nonzero $f$ does not license discarding the outer-product block or its boundary contribution.

## Relation to the ordinary quadratic Koszul sequence

If $c=0$, the two maps in (7) become

$$
E^3\xrightarrow{K(B)}E^3,
\qquad
E^3\xrightarrow{-f^{-1}BB^{\mathsf T}}E^3.
\tag{17}
$$

The second map is the literal composition of the row $B^{\mathsf T}:E^3\to E$ and the column $B:E\to E^3$. Thus (17) joins the two outer maps of the ordinary three-element quadratic Koszul complex across its two scalar terms, while retaining its middle skew map. This description is an identity of actual maps over $E$.

The $B_i$ are positive-degree elements of the finite exterior algebra, so they are zero divisors. No regular-sequence exactness is available automatically. Moreover, adding the body differential $c$ restores the coupled six-copy complex (7); its cohomology cannot be inferred from separate ranks of $K(B)$ and $BB^{\mathsf T}$.

The gain is an exact finite model on a dense chart of the full cubic coefficient space, with no unspecified primitive operator. Uniform vanishing of (13) below the allowed charge window remains the substantive rank problem.
