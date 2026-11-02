# The Pfaffian ideal of a one-sided Kronecker extension

Date: 2026-11-01. Status: the exact symmetric parameterization, Pfaffian vector, and saturation below have complete elementary derivations, pending independent review. They describe a special actual-net family. They do not by themselves prove a body-compound kernel or rule out a more general third coefficient.

The [entry](../ENTRY.md) was reread in full. The family extends the actual [cycle pairing](cycle-pairing-reduction.md) by allowing every alternating top block. No physical parameter enumeration or numerical rank is used.

## A symmetric parameter for every top block

Let $h\ge1$, let $X=\mathbb C^{h+1}$ and $Y=\mathbb C^h$, and set

$$
A=\begin{pmatrix}I_h\\0\end{pmatrix},\qquad
B=\begin{pmatrix}0\\I_h\end{pmatrix},\qquad
L=xA+zB.
\tag{1}
$$

Indices in $X$ run from $0$ to $h$, and indices in $Y$ run from $0$ to $h-1$. Every alternating matrix $\Xi$ on $X$ has a unique presentation

$$
\boxed{\Xi=BSA^{\mathsf T}-ASB^{\mathsf T},\qquad S=S^{\mathsf T}\in\operatorname{Mat}_{h}(\mathbb C).}
\tag{2}
$$

Indeed, the right side is alternating. Its entries are

$$
\Xi_{ij}=S_{i-1,j}-S_{i,j-1},
\tag{3}
$$

where an index outside $0,\ldots,h-1$ gives zero. If (3) is identically zero, its row $i=0$ first makes the whole first row of $S$ vanish. The remaining rows successively give $S_{i,j-1}=S_{i-1,j}=0$, so $S=0$. Both spaces have dimension $h(h+1)/2$, proving the isomorphism.

This is the elementary Bezoutian identification between alternating binary forms of bidegree $(h,h)$ and symmetric forms of bidegree $(h-1,h-1)$: divide the alternating polynomial by the binary determinant. Formula (2) fixes the signs and avoids requiring that interpretation as an input.

## The complete Pfaffian vector

Define the binary Veronese columns

$$
p_j=(-x)^jz^{h-j}\quad(0\le j\le h),\qquad
w_j=(-x)^jz^{h-1-j}\quad(0\le j<h).
\tag{4}
$$

Then

$$
L^{\mathsf T}p=0,\qquad
A^{\mathsf T}p=zw,\qquad B^{\mathsf T}p=-xw.
$$

Consequently (2) gives the polynomial identity

$$
\boxed{\Xi p=L S w.}
\tag{5}
$$

Consider the actual ternary alternating net

$$
\Omega_S=
\begin{pmatrix}y\Xi&L\\-L^{\mathsf T}&0\end{pmatrix}.
\tag{6}
$$

Equations (4)–(5) give its polynomial kernel vector

$$
\boxed{P_S=\begin{pmatrix}p\\-ySw\end{pmatrix}.}
\tag{7}
$$

Up to one fixed overall sign, (7) is exactly the signed vector of maximal Pfaffians, not merely a rational multiple of that vector. To see this, delete any one $X$ coordinate in (6). The remaining $h$ coordinates of $Y$ must all pair with the remaining $h$ coordinates of $X$, since the $Y,Y$ block is zero. Thus the Pfaffian is the corresponding determinant minor of $L$, giving precisely the monomials in $p$, with the standard signed convention. The remaining Pfaffians have exactly one top-block pair and hence are linear in $y$. Since $L$ has rank $h$ over $\mathbb C(x,z,y)$, the full skew matrix has rank $2h$ there: its kernel vector has top part proportional to $p$, and the top equation determines its lower part uniquely. Therefore its signed Pfaffian vector equals (7) once the top components are fixed.

The top-only extension is consequently far from a general constant-rank net on $\mathbb P^2$. At $[x:y:z]=[0:1:0]$ its matrix has only the block $\Xi$.

## The generic ideal and its retained origin term

Write $R=\mathbb C[x,y,z]$, $I=(x,z)$, and $\mathfrak m=(x,y,z)$. The symmetric matrix $S$ is invertible on a nonempty open, since $S=I_h$ is available in (2). For every invertible $S$, the entries of $Sw$ span all binary forms of degree $h-1$. Thus the maximal-Pfaffian ideal is exactly

$$
\boxed{J_S=I^h+yI^{h-1}=\mathfrak m I^{h-1}.}
\tag{8}
$$

For $h\ge2$, its projective saturation is

$$
\boxed{J_S^{\mathrm{sat}}=I^{h-1}.}
\tag{9}
$$

The inclusion $I^{h-1}\subseteq J_S:\mathfrak m$ follows from (8). Conversely $I^{h-1}$ is saturated: multiplication by $y$ is injective on $R/I^{h-1}$, so any class killed by a power of $\mathfrak m$ must already be zero. This proves (9), including all origin-supported information rather than discarding it silently.

More precisely, the complete saturation quotient is

$$
\boxed{
H^0_{\mathfrak m}(R/J_S)
=I^{h-1}/\mathfrak m I^{h-1}
\cong\mathbb C^{h}(-(h-1)).}
\tag{10}
$$

Here $\mathbb C(-(h-1))$ denotes one copy supported in degree $h-1$. The projective base scheme is the point $[0:1:0]$ thickened to order $h-1$, of length

$$
\boxed{\sum_{d=0}^{h-2}(d+1)=\frac{h(h-1)}2.}
\tag{11}
$$

For example its length is counted symbolically by the local monomials $x^iz^j$ with $i+j<h-1$ in the chart $y=1$. This is a formula for every $h$, not a parameter sample.

The Hilbert series retains the extra origin term:

$$
\boxed{
\operatorname{Hilb}(R/J_S;t)
=\frac{\sum_{d=0}^{h-2}(d+1)t^d}{1-t}
+h t^{h-1}.}
\tag{12}
$$

When $h=1$, (8) gives $J_S=\mathfrak m$ on the same invertible open; its saturation is the unit ideal, its projective base scheme is empty, and its entire quotient is the one-dimensional origin term. Thus (10)–(12) also hold with an empty sum.

## Scope for the compound construction

The ideal in (8) is independent of the invertible symmetric parameter $S$, although the actual matrix and its compound pairing still depend on $S$. For $h\ge2$ it has height two. Accordingly the height-three Pfaffian resolution and constant-rank bundle assumptions used for a full generic net cannot be imported into this family.

This geometric defect does not alone establish a critical body kernel: that requires the actual mixed map and the complete body quotient, as retained in the [cross-kernel classification](body-cross-kernel.md). The value of (7)–(12) is to identify precisely the special coefficient locus and its origin term. Adding a bottom block $y\Psi$ or an independent off-diagonal third coefficient changes this structure; their actual compound effects must be computed before asserting a transverse repair.
