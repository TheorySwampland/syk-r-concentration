# Row sequence for the zero-primitive forced kernel

Date: 2026-10-27. Author: Lacia research team. Status: an exact sequence on the actual coefficient family, without balancedness, awaiting independent review. The [unit entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank calculation is used.

The zero-primitive part of the full forced kernel has two sources: a lower-degree annihilator of the actual odd form, and the actual cohomological row defect of $D$. The sequence below separates these sources without discarding either one. In particular, absence of constant polynomial kernels alone does not eliminate this forced branch.

## Actual system

Let $q=2s+3\ge5$, let $W$ have dimension $3q-3$, and put

\[
R=W\oplus\mathbb Cz,\qquad
E=\Lambda W,\qquad \widehat E=\Lambda R,
\qquad D=L^s,
\qquad \gamma=\beta+z\alpha,
\]

where $\alpha\in E^{q-1}$ is nonzero and $\beta\in E^q$. No power, primitive, or balancedness hypothesis on these two coefficients is imposed in the following exact sequence.

Write a special linear source in the sign convention

\[
u_h(\tau,v)=\tau u-vw,
\qquad u\in E^{q-3},\quad w\in E^{q-4}.
\]

The zero-primitive condition means that there is an $r\in E^{q-1}$ with

\[
\alpha u-\beta w=Dr.
\tag{1}
\]

The companion is unique, since multiplication by $D$ is injective on $E^{q-1}$. Set

\[
b=M(\beta u),\qquad
M=(D:E^q\xrightarrow{\sim}E^{2q-3})^{-1}.
\]

The [full forced equations](20261027-deleted-pair-mixed-pencil.md#surviving-forced-normal-equation) reduce exactly to

\[
\boxed{
Db=\beta u,\qquad Dr=\alpha u-\beta w,
\qquad \beta b=0,\qquad \alpha b=\beta r.
}
\tag{2}
\]

Indeed, in equation (26) of that note one has $a=Dr$ and $M(va)=vr$. The middle equation becomes $v(\alpha b-\beta r)=0$ for every $v$. Its parenthesized form has degree $2q-1<\dim W$, so it is zero. The last equation vanishes because $v^2=0$. Conversely, these identities imply all three coefficients of the full pencil equation.

Define

\[
c=u+zw\in\widehat E^{q-3},\qquad
h=b+zr\in\widehat E^q.
\]

The exterior signs in (2) give the equivalent intrinsic system

\[
\boxed{\gamma c=Dh,\qquad \gamma h=0.}
\tag{3}
\]

Here multiplication by $D$ is injective on $\widehat E^q$: on its $E^q$ summand it is the central Lefschetz isomorphism, and on $zE^{q-1}$ it is injective. Thus $h$ is unique whenever it exists.

## Exact sequence

Let $\mathcal K_0(\alpha,\beta)$ be the vector space of solutions of (3), parametrized by $c$ modulo $\mathbb CD$. This is the zero-primitive full forced kernel in the reduced polynomial source. The scalar quotient is legitimate because replacing $c$ by $c+\lambda D$ replaces $h$ by $h+\lambda\gamma$.

There is no additional kernel in passing from $[c]$ to the reduced polynomial $u_h$. If every $vw$ were a scalar multiple of $D$, multiplying by $v$ and using $vD\ne0$ for $v\ne0$ would force $vw=0$ for every $v$, hence $w=0$. The remaining constant coefficient then says exactly $u\in\mathbb CD$.

Let

\[
H_\gamma^j
=\frac{\operatorname{Ann}_{\widehat E}(\gamma)^j}
{\gamma\widehat E^{j-q}}
\]

be the cohomology of multiplication by the odd form $\gamma$, with negative exterior degrees interpreted as zero.

**Theorem.** There is a natural exact sequence

\[
\boxed{
0\longrightarrow\operatorname{Ann}_{\widehat E}(\gamma)^{q-3}
\longrightarrow\mathcal K_0(\alpha,\beta)
\xrightarrow{\ [c]\mapsto[h]\ }
\ker\left[D:H_\gamma^q\longrightarrow H_\gamma^{2q-3}\right]
\longrightarrow0.
}
\tag{4}
\]

To check the left injection, observe that $D\gamma\ne0$: its $z$ component is $zD\alpha$, and $D$ is injective on $E^{q-1}$. Hence $\mathbb CD$ has zero intersection with the lower annihilator. A lower annihilator element gives (3) with $h=0$.

For every solution, $\gamma h=0$ and $Dh=\gamma c$ make $[h]$ a row-kernel class. If $[h]=0$, then $h=\lambda\gamma$, because the incoming boundary in degree $q$ is the scalar line of $\gamma$. Equation (3) now says $\gamma(c-\lambda D)=0$, giving exactly the left-hand image.

Conversely, any row-kernel class has a cycle representative $h$ and some $c\in\widehat E^{q-3}$ with $Dh=\gamma c$. This supplies a solution and proves surjectivity. No assumption about constancy of these dimensions is used.

In particular,

\[
\dim\mathcal K_0
=\dim\operatorname{Ann}_{\widehat E}(\gamma)^{q-3}
+\dim\ker\left[D:H_\gamma^q\to H_\gamma^{2q-3}\right].
\tag{5}
\]

On the balanced coefficient locus, the lower annihilator vanishes, and (4) becomes the canonical isomorphism

\[
\mathcal K_0\cong\ker\left[D:H_\gamma^q\to H_\gamma^{2q-3}\right].
\tag{6}
\]

Thus a same-family zero-primitive witness must control the actual row defect as well as lower injectivity. These are conditions on the same $\gamma=\beta+z\alpha$.

## Constant kernel and positivity

On a coefficient locus where the full reduced constant polynomial kernel is zero, the projection

\[
\mathcal K_0\longrightarrow E^{q-4},\qquad [u+zw]\longmapsto w
\tag{7}
\]

is injective: a solution with $w=0$ gives $u_h=\tau u$, hence a constant kernel vector. This supplies uniqueness of the lift $u$ for a given $w$, not vanishing of (4). The [orientation obstruction](20261027-linear-kernel-orientation-obstruction.md) supplies actual coefficients for which constant kernels vanish while positive-degree kernels remain; its ordinary lower annihilators occupy the left term of (4).

The [compact positivity theorem](compact-orbit-forced-image-positivity-20261027.md) eliminates nonzero actual primitive images on its stated coefficient families. After that elimination, its remaining full forced kernel is precisely (4). The proof does not make the central form $\operatorname{top}_W(Db\,\sigma b)$ definite on all of $E^q$: the Lefschetz decomposition has alternating signs between consecutive primitive summands. Consequently the primitive-image positivity cannot be reapplied directly to the companion $b$ to eliminate (4).

No same-family lower-injection and row-injection witness is proved here. The sequence identifies exactly what must be added to compact positivity or to the [general diagonal linear-kernel reduction](20261027-deleted-pair-mixed-pencil.md).
