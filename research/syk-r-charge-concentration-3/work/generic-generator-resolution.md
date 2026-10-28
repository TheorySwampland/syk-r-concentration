# Generic generator width through the principal resolution

Date: 2026-10-28. Status: the generator–Betti identity, socle sequence, and resolution limitations below are proved. The companion socle theorem gives the explicit generic second-row bound recorded here. A uniform two-degree generator theorem is not proved, and RC is not decided. Independent review remains pending.

The unit [entry](../ENTRY.md) was read in full. This branch starts from [the generator-width implication](generation-width-bound.md) and studies the actual minimal exterior resolution. It does not replace the full generic coefficient by a sparse failure and uses no finite parameter enumeration or numerical rank calculation. The Markdown style skill is applied.

## The exact second Betti row

Let $E=\Lambda V$ over a characteristic-zero field, with $\dim V=N$, and let $0\ne C\in E^q$ have odd degree. Put

$$
I=(C),\qquad Z=\operatorname{Ann}_E(C),\qquad
M=E/I,\qquad H=Z/I,\qquad\mathfrak m=E^{>0}.
\tag{1}
$$

Use $E(-d)^j=E^{j-d}$, so the basis element of $E(-d)$ has degree d. Write

$$
\mu_p(T)=\dim(T/\mathfrak mT)^p,
\qquad
\beta_{i,j}^E(M)=\dim\operatorname{Tor}_i^E(M,K)_j.
$$

The first two terms of the minimal resolution are fixed:

$$
F_1=E(-q)\xrightarrow{\;\cdot C\;}F_0=E\longrightarrow M\longrightarrow0.
\tag{2}
$$

Right multiplication is used so that the arrow is E-linear without an extra sign convention. Its kernel is $Z(-q)$. Consequently

$$
\Omega_E^2M=Z(-q),
\qquad
\beta_{2,q+p}^E(M)=\mu_p(Z).
\tag{3}
$$

The quotient $H=Z/I$ gives

$$
H/\mathfrak mH=Z/(\mathfrak mZ+I).
\tag{4}
$$

Modulo $\mathfrak mZ$, every positive-degree multiple of C is zero. The image of I is therefore either zero or the single class of C in degree q. Define

$$
\varepsilon(C)=
\begin{cases}
1,&C\notin\mathfrak mZ,\\
0,&C\in\mathfrak mZ.
\end{cases}
\tag{5}
$$

Equations (3)--(5) prove the all-parameter identity

$$
\boxed{
\mu_p(H)=\beta_{2,q+p}^E(M)-\varepsilon(C)\mathbf1_{p=q}.
}
\tag{6}
$$

No genericity assumption is needed for (6). The correction cannot be omitted in small dimension or at special coefficients: C need not be a minimal generator of its own annihilator. Under the inherited first-wall lower gap, $Z^{<q}=0$ and $Z^q=KC$, so $\varepsilon(C)=1$ there.

Thus the proposed generator theorem has an exact resolution formulation. Let

$$
R_C(t)=t^{-q}\sum_j\beta_{2,j}^E(M)t^j-\varepsilon(C)t^q.
\tag{7}
$$

Its coefficients are the minimal-generator numbers of H. If $p_0=\min\operatorname{supp}H$, then $p_0=\min\operatorname{supp}R_C$, and generation in the bottom two degrees is equivalent to

$$
\boxed{\operatorname{supp}R_C\subseteq\{p_0,p_0+1\}.}
\tag{8}
$$

The target is therefore a two-degree restriction on the second Betti row after removing one possible principal syzygy. Knowing that M has only one defining relation does not already give this restriction: its second syzygy module is the full annihilator Z.

## Equivalent socle statement

Fix a volume form. The top pairing induces a perfect pairing

$$
Z^p\times M^{N-p}\longrightarrow K.
\tag{9}
$$

Indeed $Z$ is the orthogonal complement of I in E, and the pairing therefore descends in the second factor. It identifies Z with the degree-N Frobenius dual of M. Orthogonal complementation of multiplication by $\mathfrak m$ then gives

$$
(Z/\mathfrak mZ)^p\simeq
\bigl(\operatorname{Soc}_E(M)^{N-p}\bigr)^*.
$$

Hence

$$
\boxed{
\beta_{2,q+p}^E(M)
=\dim\operatorname{Soc}_E(M)^{N-p}.
}
\tag{10}
$$

There is also a direct socle sequence explaining the single correction in (6). The natural inclusion $H=Z/I\subseteq M$ and multiplication by C give an exact sequence

$$
0\longrightarrow H\longrightarrow M
\xrightarrow{\;\cdot C\;}I(q)\longrightarrow0.
\tag{11}
$$

Every nonzero exterior ideal contains $E^N$, and the socle of E is exactly $E^N$. Thus $\operatorname{Soc}_E(I)=E^N$. Restricting (11) to socles yields

$$
0\longrightarrow\operatorname{Soc}_E(H)
\longrightarrow\operatorname{Soc}_E(M)
\xrightarrow{\;\cdot C\;}E^N(q),
\tag{12}
$$

whose last image has dimension $\varepsilon(C)$ and lies in physical degree $N-q$. To identify that image dimension, use (9): multiplication by C on a socle class is the functional paired with the class of C in $Z/\mathfrak mZ$. It is nonzero exactly in the first case of (5).

Equivalently,

$$
\boxed{
\dim\operatorname{Soc}_E(H)^r
=\dim\operatorname{Soc}_E(M)^r
-\varepsilon(C)\mathbf1_{r=N-q}.
}
\tag{13}
$$

Thus (8) is also a two-degree assertion about the socle of the actual principal quotient, after removing the possible principal socle class. This translation does not assume any splitting of (11).

## Consequence for a hypothetical defect

For the full generic coefficient, $E^{\ge q}H=0$ and top-wedge duality are established. The [generator-width inequality](generation-width-bound.md) therefore applies to (7). If the bottom cohomology lies $\delta>0$ below the closed window, the corrected second Betti row must have width at least

$$
\begin{cases}
2\delta,&N\text{ even},\\
2\delta+1,&N\text{ odd}.
\end{cases}
\tag{14}
$$

At $N=3q+3$, a hypothetical first-wall defect has bottom degree $p_0=q+1$. It forces

$$
\beta_{2,2q+1}^E(M)>0
\quad\text{and}\quad
\beta_{2,j}^E(M)>0\text{ for some }j\ge2q+3.
\tag{15}
$$

The first inequality records the defect itself; the second is the extra-generator obstruction from duality and $E^{\ge q}H=0$. It is not enough to determine the distinguished degree-$2q$ syzygy $C^2=0$.

These statements are about physical generator degrees, not polynomial degrees in the coefficients of C. A bound on the coefficient degree needed to represent a universal cycle is a different statement and does not automatically bound the support in (7).

## The generic second-row bound

The completed [generic socle theorem](generic-generator-socle.md) proves, for every odd $q\ge3$ and $N\ge3q+2$,

$$
\operatorname{Soc}(H)^r=0\quad(r\le2q-1),
\qquad
\mu_d(H)=0\quad(d>N-2q).
\tag{15a}
$$

Its proof uses the actual hyperplane module and polynomial Koszul division, together with the inherited lower gap. Translating it by (6) gives a concrete generic exterior-resolution theorem:

$$
\boxed{
\beta_{2,2q}^E(M)=1,
\qquad
\beta_{2,j}^E(M)=0
\quad\text{unless}\quad
j=2q\text{ or }2q+1\le j\le N-q.
}
\tag{15b}
$$

Equivalently, the full generic annihilator is generated by C and additional forms of degrees between $q+1$ and $N-2q$. Equation (13) also shows that the principal quotient has no socle in degrees at most $2q-1$.

At $N=3q+2$, the corrected second row is supported in $2q+1,2q+2$. Thus the odd-endpoint generic cohomology is actually generated in its bottom two degrees; this is now a theorem, not an extra assumption for that dimension.

At the first even wall $N=3q+3$, the only possible corrected second Betti degrees are

$$
2q+1,\qquad2q+2,\qquad2q+3.
\tag{15c}
$$

The first-wall defect and width inequality therefore sharpen (15) to

$$
\boxed{
H_C^{q+1}\ne0
\quad\Longrightarrow\quad
\beta_{2,2q+1}^E(M)>0
\text{ and }
\beta_{2,2q+3}^E(M)>0.
}
\tag{15d}
$$

The first inequality is equivalent to the defect, since $H_C^q=0$. The second is a necessary companion generator. Nonvanishing of the highest strand alone does not refute RC: if the actual bottom is $q+2$, generators in $q+3$ are permitted. The remaining first-wall resolution target can thus be stated as exclusion of simultaneous nonzero outer strands in (15c). Equation (15b) does not give the moving two-degree bound for arbitrary larger N.

## Why a linear-resolution shortcut fails

There is a uniform obstruction to treating the generic principal ideal as componentwise linear.

**Proposition.** The principal ideal $(C)$ has a q-linear exterior resolution if and only if C is decomposable.

**Proof.** A q-linear resolution makes its first syzygy module $Z(-q)$ generated in degree $q+1$. Thus Z is generated by its degree-one part $L=Z^1$. Write $\ell=\dim L$. Then

$$
Z=(L),\qquad E/Z\simeq\Lambda(V/L),
\qquad I\simeq(E/Z)(-q).
$$

The highest nonzero degree of the last module is $q+N-\ell$. The highest nonzero degree of the nonzero ideal I is N. Hence $\ell=q$. Every element of L annihilates C, so choosing a basis of L and decomposing the exterior algebra shows that C is divisible by its q-dimensional volume. Since C has degree q, it is a nonzero scalar multiple of that decomposable volume.

Conversely, if $C$ is the volume of a q-dimensional subspace L, then $Z=(L)$ and $I\simeq(E/(L))(-q)$. The tensor product of the linear one-variable resolutions of the q killed exterior variables gives a linear resolution of $E/(L)$, hence a q-linear resolution of I. $\square$

For $N\ge2q$, the full generic C has no degree-one annihilator and is therefore nondecomposable. The required generic injectivity has an all-parameter witness: take the sum of volume forms on two disjoint q-dimensional subspaces. Multiplication of a vector by that sum has distinct block-degree components, forcing the vector to be zero. Openness transfers this to full generic coefficients.

Consequently $(C)$ is not componentwise linear in this range. At the first wall, the inherited equality $Z^q=KC$ also rules out componentwise linearity of Z: its degree-q generated ideal is $(C)$, which does not have a q-linear resolution.

This is relevant to the primary-source theorem of [Murai–Singla, Theorem 0.1 and Section 4](https://arxiv.org/pdf/math/0608628). Their exterior generic-initial-ideal rigidity theorem ties equality of Betti strands to linearity of specified degree-generated ideals; it does not assert that generic principal ideals have that property. The proved failure above prevents importing componentwise-linearity conclusions for this principal ideal or its annihilator without additional information. It does not rule out every possible useful application to other truncations.

## Quantified initial-ideal discrepancy

The discrepancy already occurs in the next degree. Suppose $C:V\to E^{q+1}$ is injective, and let $\operatorname{in}(I)$ be any monomial initial ideal. Its degree-q part is spanned by a single squarefree monomial u of degree q. The degree-$(q+1)$ multiples of u span a space of dimension $N-q$, whereas

$$
\dim I^{q+1}=N.
$$

Initial ideals preserve the dimensions of the graded pieces. Therefore

$$
\boxed{
\operatorname{in}(I)\text{ has exactly q new minimal generators in degree }q+1,
}
\tag{16}
$$

although I itself has none in that degree. This applies in particular after a generic coordinate change.

There is an analogous exact count for the first-wall annihilator. If $Z^{<q}=0$, $Z^q=KC$, and $h=\dim H^{q+1}$, then

$$
\dim Z^{q+1}=N+h.
$$

The actual minimal-generator number in that degree is h, by (6), whereas every monomial initial ideal of Z has

$$
\boxed{\mu_{q+1}(\operatorname{in}Z)=h+q.}
\tag{17}
$$

Thus an initial-ideal calculation would require genuine cancellations even before reaching the potentially late generators. Principality and an initial leading monomial do not identify the actual second Betti row. Equations (16)--(17) are symbolic dimension arguments, not finite-instance computations.

## The apolar quotient is not compressed

The alternative quotient

$$
G_C=E/Z
$$

has a perfect product pairing of degree $D=N-q$,

$$
(G_C)^i\times(G_C)^{D-i}\longrightarrow K,
\qquad
(a,b)\longmapsto\operatorname{vol}(Cab).
\tag{18}
$$

Nondegeneracy is exactly the definition of Z, so $G_C$ is an exterior Gorenstein algebra of socle degree D. This is a valid apolar reformulation of the annihilator problem.

It is not a generic compressed-algebra situation. At the first wall $N=3q+3$, the socle degree is $D=2q+3$, but the relation $C\in Z^q$ already occurs strictly below $D/2$. The maximal possible exterior compressed value in degree q would be

$$
\min\left\{\binom Nq,\binom N{D-q}\right\}=\binom Nq,
$$

whereas the actual value is at most $\binom Nq-1$. Under the inherited lower gap it is exactly $\binom Nq-1$. Thus a resolution theorem requiring a compressed Gorenstein algebra cannot be applied unchanged; the odd self-relation is present even at the full generic point.

## What the resolution still needs

Let $B_i(t)=\sum_j\beta_{i,j}^E(M)t^j$. The Hilbert-series identity of the minimal resolution is

$$
\frac{\operatorname{Hilb}(M,t)}{(1+t)^N}
=\sum_{i\ge0}(-1)^iB_i(t),
\qquad B_0=1,\quad B_1=t^q.
\tag{19}
$$

This is a well-defined formal series: minimality raises the smallest internal shift by at least one at each subsequent step. Equation (19) records the alternating contribution of every higher syzygy. By itself it does not isolate the second row (7). Repeating the principal column C also does not supply a resolution: the rank-one square-zero complex with every arrow C has the actual H as its homology.

The exact missing theorem is therefore specific: at the full generic point, after subtracting the one possible class $C\in Z/\mathfrak mZ$, the minimal generators of Z must occupy at most two consecutive degrees. Equivalently, the nonprincipal socle of $E/(C)$ must occupy at most two consecutive degrees. The companion theorem proves this at $N=3q+2$ and restricts the first wall to the three strands (15c). The present note supplies the precise second-Betti and socle dictionary and excludes two automatic shortcuts, but does not eliminate the simultaneous outer strands or prove the uniform width restriction.
