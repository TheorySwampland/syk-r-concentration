# Higher transverse coefficient and a raw kernel cap

Date: 2026-10-23. Author: Lacia research team. Status: an actual analytic coefficient family and raw-kernel bound; no three-dimensional zero-product cycle space or counterexample to the main criterion is constructed. The unit entry was reread in full. No finite instance, enumeration, or numerical rank calculation was used.

The third transverse coefficient can enforce the numerical raw-kernel cap even when all first and second transverse coefficients vanish. The following family makes this separation explicit within the [balanced lift](balanced-transverse-lift.md). It does not prove that the required cycle triple exists in that family.

## Construction

Let $q\ge5$ be odd, $\dim R=3q-2$, and choose an actual balanced coefficient $b\in\Lambda^qR$:
$$
b:\Lambda^{q-1}R\longrightarrow\Lambda^{2q-1}R
\quad\text{is an isomorphism}.
\tag{1}
$$
Such coefficients are supplied by the accepted adjacent injection seed used in the [restriction-core theorem](restriction-core-quotient-cap.md#uniform-quotient-cap). In particular, $b$ injects in every smaller coefficient degree.

Write $R=S\oplus\mathbb Cz$, where $S$ has dimension $3q-3$, and choose a symplectic two-form $\omega$ on $S$. Put
$$
s=\frac{q-3}{2},\qquad f=\omega^s\in\Lambda^{q-3}R.
$$
Let $A=\langle x_1,x_2,x_3\rangle$, set $T=R\oplus A$, and define the same actual coefficient throughout by
$$
\boxed{\qquad
\beta=b+x_1x_2x_3f\in\Lambda^qT.
\qquad}
\tag{2}
$$
Its first and second transverse coefficients relative to this $A$ vanish identically.

Linear symplectic Hard Lefschetz gives injection
$$
f:\Lambda^qR\longrightarrow\Lambda^{2q-3}R.
\tag{3}
$$
Indeed, on $S$ the relevant condition is $q+s=(3q-3)/2$, so multiplication by $\omega^s$ is an isomorphism in degree $q$. On the $z$ sector the source degree is $q-1$, where the same multiplication is injective. This is the usual exterior Lefschetz decomposition also used in the [symplectic row theorem](symplectic-row-injectivity.md).

## Exact cycle form

Expand a degree-$q$ cycle by $A$-degree. The zero-order coefficient lies in $\operatorname{Ann}(b)^q$. The equations of $A$-degrees one and two, together with (1), force both corresponding coefficient layers to vanish. Every actual cycle therefore has exactly the form
$$
h=v+x_1x_2x_3p,
\qquad
v\in\operatorname{Ann}(b)^q,\quad
p\in\Lambda^{q-3}R,\quad
bp=fv.
\tag{4}
$$
The sign follows by placing the three $x_j$ factors to the left: $b$ has odd degree, so $b(x_1x_2x_3p)=-x_1x_2x_3bp$.

Projection of (4) to $p$ is injective by (3). Consequently, with $M=\binom{3q+1}{q}$,
$$
\boxed{\qquad
\dim\operatorname{Ann}(\beta)^q
\le\binom{3q-2}{q-3}
<\frac M{27}.
\qquad}
\tag{5}
$$
The strict inequality is uniform and exact:
$$
\frac{\binom{3q-2}{q-3}}M
=\frac{(q-1)(q-2)}{3(3q+1)(3q-1)},
\qquad
\frac1{27}
-\frac{\binom{3q-2}{q-3}}M
=\frac{27q-19}{27(9q^2-1)}>0.
\tag{6}
$$
The incoming coefficient itself is retained: $\beta$ corresponds to $(v,p)=(b,f)$. Formula (5) is a raw-kernel bound, not a cohomology bound with that line removed.

The coefficient $\beta$ also injects in every degree through $q-1$. A putative nonzero low-degree annihilator has a least nonzero $A$-degree component, and its coefficients would be killed by $b$ in a degree covered by (1). Likewise, every two-plane $L\subset A$ gives $\beta\bmod L=b$ on $R\oplus(A/L)$, which injects in degree $q-1$.

## Consequence and limit

Projection of (4) to $v$ is also injective, since $b$ injects in degree $q-3$. Thus any actual three-space $W\subset\operatorname{Ann}(\beta)^q$ remains three-dimensional on $R$. Every generator has zero first transverse coefficients, so, if such a $W$ additionally satisfies $W^2=0$, its actual [surface maps](fixed-syzygy-schubert-surface.md) at this specified $A$ obey
$$
P_1=P_2=P_3=0,
\qquad g_A=\dim Z_{q-2}(R,W_R).
\tag{7}
$$
This conditional observation retains both potential cycle lifts through (4); it does not assert their existence. Neither a three-dimensional zero-product $W$ nor a lower bound on the last dimension in (7) is established here.

Accordingly, the proved conclusion is that the numerical raw cap (5), and even the lower gap for $\beta$ itself, can arise entirely from the third transverse coefficient. Those two facts do not force any nonzero first transverse coefficient of $\beta$ at the specified $A$. The stronger hypothesis on every two-plane of $T$ is not proved for (2), and the distinguished $A$ is not proved to lie in the general constant-rank open needed by the main surface criterion. The construction therefore does not refute the requirement to find one suitable general $A$ for each actual cycle triple.
