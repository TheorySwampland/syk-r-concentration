# A smooth section with degree-one vertex torsion

Date: 2026-10-27. Author: Lacia research team.

Status: a uniform exact Grassmannian linear-section example, awaiting independent review. Its projective section is a smooth reduced projective space, while its unsaturated homogeneous coordinate quotient has a nonzero degree-one module supported at the vertex. Thus good projective scheme structure alone does not imply the vertex vanishing required by actual primitive alignment. The example has exponentially large codimension in the research parameters and does not obstruct a vanishing theorem in the current quadratic codimension range.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. The Markdown style skill was applied.

## Uniform linear subspace

Let $2\le t\le n-3$, let $R$ have dimension $n$, and choose a decomposition

$$
R=H\oplus\mathbb Ce_0\oplus W,
\qquad \dim H=t-2,
\qquad \dim W=m=n-t+1\ge4.
$$

Fix a volume $v_H$ and a two-form $\omega\in\Lambda^2W$ of rank at least four. Set

$$
J=v_H\wedge\bigl(e_0\wedge W\oplus\mathbb C\omega\bigr)
\subset\Lambda^tR.
\tag{1}
$$

This has dimension $m+1=n-t+2$, so its codimension is exactly

$$
\boxed{r=\binom nt-(n-t+2).}
\tag{2}
$$

Write a universal member of $J$ as

$$
F=v_H\wedge\left(e_0\wedge\sum_{i=1}^m x_i e_i+z\omega\right).
$$

The restriction of the Plücker ideal to the linear space $v_H\wedge\Lambda^2(\mathbb Ce_0\oplus W)$ is exactly the two-plane Plücker ideal. This is the usual closed embedding of the Grassmannian of two-planes in $R/H$ as the $t$-planes containing $H$; equivalently it follows by restricting the Plücker relations in coordinates containing the fixed set $H$.

Put $w=\sum_i x_ie_i$. The two-plane equations are the coefficients of

$$
(e_0w+z\omega)^2
=2z\,e_0w\omega+z^2\omega^2.
\tag{3}
$$

The two displayed summands have different $e_0$-degrees. Since $\operatorname{rank}\omega\ge4$, one has $\omega^2\ne0$. Also

$$
W\longrightarrow\Lambda^3W,\qquad w\longmapsto w\omega
$$

is injective. Otherwise a nonzero $w$ with $w\omega=0$ would make $\omega$ divisible by $w$, forcing its rank to be at most two. Hence the coefficients of the first term in (3) span all the quadratic forms $zx_i$, and the second gives $z^2$.

Consequently the full homogeneous coordinate quotient of this linear section is

$$
\boxed{
B=\frac{\mathbb C[x_1,\ldots,x_m,z]}
{(z^2,zx_1,\ldots,zx_m)}.
}
\tag{4}
$$

This is a presentation of the unsaturated quotient itself, rather than only a description of its closed projective points.

## Exact vertex defect

Let $\mathfrak m=B_{>0}$. Equation (4) gives

$$
\mathfrak m z=0,\qquad z\ne0,
$$

and every homogeneous element not in $\mathbb Cz$ has a nonzero polynomial image in $\mathbb C[x_1,\ldots,x_m]$. No power of the irrelevant ideal kills such an image. Therefore

$$
\boxed{
H^0_{\mathfrak m}(B)=\mathbb Cz,
\qquad
\dim H^0_{\mathfrak m}(B)_1=1.
}
\tag{5}
$$

The saturation of the ideal in (4) is $(z)$, so

$$
\boxed{\operatorname{Proj}(B)\cong\mathbb P^{m-1}.}
\tag{6}
$$

Thus the entire projective scheme is smooth and reduced. There is no projective nilpotent direction or embedded projective component carrying (5); its support is only the affine-cone vertex. The projective span is the hyperplane $z=0$ in $\mathbb P(J)$, and the unique missing linear direction is exactly the vertex defect.

## Scope in the actual problem

For $t=q-3$ and $n=3q-2$, one has $m=2q+2$ and

$$
\boxed{
r=\binom{3q-2}{q-3}-(2q+3).
}
\tag{7}
$$

This grows exponentially with $q$, whereas the actual scheme-alignment interval is $r\le q^2-9$. The example is therefore outside that interval. No balanced coefficient or actual nonzero column realizing (1) is constructed or asserted.

The useful warning is precise: smoothness, reducedness, positive dimension, and even the fact that the projective section is a projective space do not, by themselves, eliminate the degree-one vertex module of the unsaturated linear-section quotient. A theorem for the actual obstruction must control the homogeneous quotient or use its small codimension and principal origin. By contrast, the [specific augmented Wronskian quotient](20261027-wronskian-augmentation-vertex-vanishing.md) is proved Cohen–Macaulay as a homogeneous ring and has no vertex torsion.
