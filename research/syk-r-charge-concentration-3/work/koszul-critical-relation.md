# Current relation and the first-coefficient image

Date: 2026-10-28. Status: the complete linear relation layer, the dual-number reduction, and the explicit secondary differential below are proved uniformly. No class in the requested critical saturation quotient is yet proved nonzero, and the quotient is not proved zero. All boundaries are ordinary Koszul boundaries.

The unit [entry](../ENTRY.md) was reread in full. The notation and the exact saturation target are those of [koszul-quadratic-saturation.md](koszul-quadratic-saturation.md). The finite BGK syzygy theorem is a reused input, as recorded in [koszul-primary-structure.md](koszul-primary-structure.md). No finite-length enumeration or numerical rank calculation is used.

## The current identity

Let

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
A(z)=\sum_{i=0}^n a_i z^i,\qquad
b_i=[z^i]A(z)^2,
$$

and let K be the ordinary Koszul complex with $d e_i=b_i$. Write $E(z)=\sum_{i=0}^n e_i z^i$ and $\Theta=z\partial_z$. For this section use the positive current

$$
\nu(z)=2(\Theta A)E-A\Theta E.
\tag{1}
$$

For $1\le k\le n$, its coefficient $\nu_k$ is the negative of the BGK generator

$$
\mu_k=\sum_{j=0}^k(3j-2k)a_{k-j}e_j.
\tag{2}
$$

In a formal complex with $dE=A^2$, the Leibniz rule gives

$$
A\nu=-d(E\Theta E),
\tag{3}
$$

$$
A\Theta^2\nu+3(\Theta A)(\Theta\nu)
=-d\left(E\Theta^3E+\frac32(\Theta E)(\Theta^2E)\right).
\tag{4}
$$

For example, expanding the left side of (4) gives

$$
\bigl(2A\Theta^3A+6(\Theta A)(\Theta^2A)\bigr)E
+3\bigl(A\Theta^2A+(\Theta A)^2\bigr)\Theta E
-3A(\Theta A)\Theta^2E-A^2\Theta^3E,
$$

which is exactly its displayed boundary. These identities retain the exterior signs.

Let $B=A^2$ and let $B_{\le n}=\sum_{i=0}^n b_i z^i=dE$ be the actual truncated differential. Equations (3)--(4) therefore hold coefficientwise without correction through weight n. At weight $w=n+1$, their respective corrections are

$$
wB_w e_0,\qquad w^3 B_w e_0.
\tag{5}
$$

Indeed only the omitted coefficient $B_w$ can contribute, and every positive power of $\Theta$ kills the constant coefficient of E. Thus the correction cancels in (4) minus $w^2$ times (3). Its coefficient of $a_0\nu_w$ also cancels. This produces an actual relation involving only the retained cycles $\nu_1,\ldots,\nu_n$.

Consequently the following are actual ordinary relations among the classes of (2):

$$
P_w=\sum_{i+j=w}a_i\mu_j=0,
\qquad1\le w\le n,
\tag{6}
$$

$$
Q_w=\sum_{i+j=w} i(w-2i)a_i\mu_j=0,
\qquad3\le w\le n+1.
\tag{7}
$$

Here $1\le j\le n$ and $0\le i\le n$. Formula (7) uses
$j^2+3ij-w^2=i(w-2i)$. For every indicated w, an explicit boundary is supplied by the coefficient of

$$
E\Theta^3E+\frac32(\Theta E)(\Theta^2E)-w^2E\Theta E,
\tag{8}
$$

with the common sign determined by $\mu=-\nu$. The last relation has coefficient

$$
-n(n-1)a_n\mu_1.
\tag{9}
$$

All the other relations in (6)--(7) avoid $a_n$.

## Completeness of the linear relation layer

Equations (6)--(7) form a basis of all relations among the $\mu_j$ having linear polynomial coefficients.

First, there are $2n-1$ displayed vectors. At weights 1 and 2 only (6) occurs. At each weight $3\le w\le n$, the coefficient of $a_0\mu_w$ is 1 in $P_w$ and 0 in $Q_w$, while $Q_w$ is nonzero. At weight $n+1$, (9) is nonzero. Thus the vectors are independent weight by weight.

For completeness, the matrix with columns $\mu_1,\ldots,\mu_n$ is injective over R: its rows $1,\ldots,n$ are triangular over $a_0\ne0$, with diagonal $j a_0$. Hence there are no polynomial relations among the cycles themselves before dividing by Koszul boundaries.

The actual minimal first-syzygy presentation in [BGK, proof of Theorem 5.1](https://math.aalto.fi/~kivineo3/groebner.pdf) has the n linear generators $\mu_j$ and the quadratic generators $b_i e_j-b_j e_i$ with $2\le i<j\le n$. The constant Koszul boundaries $b_i e_j-b_j e_i$ are independent: the $b_i$ are independent quadrics, so a constant skew matrix annihilating their column is zero. The intersection of their span with $\sum R_1\mu_j$ therefore has dimension

$$
\binom{n+1}{2}-\binom{n-1}{2}=2n-1.
\tag{10}
$$

This equals the number of independent vectors already constructed. The argument proves completeness only for linear coefficients. It does not give a complete presentation of $H_1$ in higher coefficient degree.

## Every last-variable torsion class lies in the first-coefficient image

Put $H_i=H_i(K)$ and $t=a_n$. The coefficient $t$ disappears from every differential after setting $a_0=0$. Therefore $H_i(K/a_0K)$ is a polynomial extension in t and is t-torsion-free. The homology sequence of multiplication by $a_0$ injects

$$
H_1/a_0H_1\hookrightarrow H_1(K/a_0K).
\tag{11}
$$

It follows that

$$
\boxed{(0:_{H_1}t^\infty)
=(0:_{a_0H_1}t^\infty).}
\tag{12}
$$

The accepted [unit-orbit theorem](koszul-unit-orbit.md) identifies these modules with the source-origin torsion. Equation (12) is stronger than the observation that $t$ is regular on $H_0$: it identifies a particular actual submodule containing all the possible $H_1$ torsion.

## The dual-number calculation

Set $x=a_0$, $S=\mathbb C[a_1,\ldots,a_n]$, and

$$
c_r=\sum_{\substack{i+j=r\\i,j\ge1}}a_i a_j,
\qquad c_1=0.
$$

Since $b_0=x^2$ is regular in R, eliminating its Koszul generator gives a quasi-isomorphism

$$
K\simeq
\left(S[x]/(x^2)\otimes\Lambda(e_1,\ldots,e_n),\ d_0+x d_1\right),
\tag{13}
$$

where

$$
d_0e_r=c_r,\qquad d_1e_r=2a_r.
\tag{14}
$$

Both operators are odd derivations, square to zero, and anticommute. Let

$$
\mathcal B=H\left(S\otimes\Lambda(e_1,\ldots,e_n),d_0\right),
\qquad\delta=H(d_1).
$$

Thus

$$
\mathcal B\simeq
\Lambda(e_1)\otimes
H\left(K(c_2,\ldots,c_n;\mathbb C[a_1,\ldots,a_{n-1}])\right)[a_n],
\tag{15}
$$

and $\delta^2=0$ is an actual induced differential.

The two-layer exact sequence underlying (13) has connecting map $\delta$. In homological degree i it gives

$$
0\longrightarrow\operatorname{coker}(\delta:\mathcal B_{i+1}\to\mathcal B_i)
\longrightarrow H_i(K)
\longrightarrow\ker(\delta:\mathcal B_i\to\mathcal B_{i-1})
\longrightarrow0,
\tag{16}
$$

with the x shift on the left. Multiplication by x is the composite of the right-hand projection and the left-hand inclusion. Since $\operatorname{im}\delta\subseteq\ker\delta$, its image is

$$
\boxed{a_0H_i(K)\simeq H_i(\mathcal B,\delta),}
\tag{17}
$$

with internal degree increased by one on the left. More explicitly, a class $[u]\in\ker\delta$ lifts to a cycle $u+xv$; its multiple by x is $xu$. Two such classes have the same image precisely when they differ by a $\delta$ boundary.

Here $d_1$ lowers ordinary internal degree by one. Consequently the requested torsion is exactly

$$
\boxed{
(0:_{H_1}a_n^\infty)_{n+2}
\simeq
(0:_{H_1(\mathcal B,\delta)}a_n^\infty)_{n+1}.}
\tag{18}
$$

This is a calculation with the actual ordinary boundary quotient, rather than an arbitrary replacement module.

## The explicit secondary current

The shifted finite BGK cycles in (15) are

$$
\mu'_k=\sum_{j=0}^k(3j-2k)a_{k-j+1}e_{j+2},
\qquad1\le k\le n-2.
$$

Symmetrizing the two indices in the product gives

$$
\boxed{\delta\mu'_k
=-(k+3)c_{k+3}+2(2k+3)a_1a_{k+2}.}
\tag{19}
$$

For $k\le n-3$, the first term is a $d_0$ boundary. Only $k=n-2$ contains the omitted coefficient $c_{n+1}$. Since $\delta e_1=2a_1$, (19) and finite BGK generation determine the degree-zero secondary homology:

$$
\boxed{
\mathcal Q:=H_0(\mathcal B,\delta)
\simeq
\frac{\mathbb C[a_2,\ldots,a_n]}
{\left(\sum_{i,j\ge2,\ i+j=r}a_i a_j:4\le r\le n+1\right)}.}
\tag{20}
$$

For $n=2$, the displayed ideal is empty. In general none of its generators involves $a_n$. The ring in (20) is the shifted square-jet quotient in $a_2,\ldots,a_{n-1}$, with the free variable $a_n$ adjoined.

At the last generator, (19) reads

$$
\delta\mu'_{n-2}
=2(n-2)a_1a_n-(n+1)\sum_{i=2}^{n-1}a_i a_{n+1-i}.
\tag{21}
$$

Replacing the symbol $\mu'_{n-2}$ by $\mu'_{n-2}-(n-2)a_ne_1$ cancels the displayed $a_n$ term at the level of these generator formulas. This does not define an automorphism of $\mathcal B_1$. In fact the ordinary relation

$$
\sum_{k=1}^{n-2}a_{n-1-k}\mu'_k=0
$$

would acquire the nonzero term $-(n-2)a_1a_ne_1$. Its nonzero character follows from the direct summand $\mathcal B_0e_1$ in (15): the ideal $(c_2,\ldots,c_n)$ is independent of $a_n$ and contains no linear polynomial $a_1$. Thus the naive generator change fails uniformly for $n\ge3$. This is a failure of that flattening argument, not a torsion class.

## The next explicit differential

The ordinary degree filtration on $d_0+d_1$ has first homology $\mathcal B$, next differential $\delta$, and a further differential $d_2$ on $H(\mathcal B,\delta)$. Its convention is fixed as follows: if $d_0u=0$ and $d_1u=-d_0v$, set $d_2[u]=[d_1v]$. Changing the common convention changes all the following scalars by one common sign.

For $2\le j\le n$, put

$$
\eta_j=\sum_{r=1}^{j-1}(3r-2j)a_{j-r}e_r.
$$

These satisfy

$$
d_0\eta_j=0,\qquad d_1\eta_j=-j c_j,
\qquad \mu_j\bmod e_0=\eta_j+jx e_j.
\tag{22}
$$

Let $\gamma_j=[\eta_j]\in H_1(\mathcal B,\delta)$. Under (17), $\gamma_j$ corresponds to $h_j=a_0\mu_j$. Finite BGK generation shows that these $\gamma_j$ generate $H_1(\mathcal B,\delta)$ over $\mathcal Q$. The omitted $j=1$ gives zero, since $a_0\mu_1$ is already a boundary. Equations (22) give the exact scalar

$$
\boxed{d_2\gamma_j=2j a_j.}
\tag{23}
$$

Therefore $d_2$ surjects onto the positive-degree ideal of $\mathcal Q$.

The kernel in (23) is not automatically zero. Even though $a_n$ is regular on $\mathcal Q$, the source can have a nonzero submodule mapping to zero. Any proposed identification of $a_0H_1$ with this ideal must prove that all actual relations among the $a_j$ lift with the normalization $h_j/(2j)$, and must retain the image of the higher secondary differential. A generating-set calculation alone does not justify that identification.

For reference, at the first potentially misleading symbolic weight, the normalized Koszul lift does vanish by actual identities: (6)--(7) give $h_2=-a_1\mu_1$, $h_3=-3a_2\mu_1$, and $a_1\mu_3=3a_3\mu_1$. Multiplying the last relation by $a_1$ and using $b_2\mu_3=0$ gives $a_1a_3\mu_1=2a_2^2\mu_1$. When the indicated indices are present, $b_4\mu_1=0$ then gives $5a_2^2\mu_1=0$. This is a uniform coefficient identity, not a finite-rank check. It does not supply the general relation-lifting theorem.

## The last quadratic lift and the remaining product image

There is one more actual boundary needed to identify the kernel in (23). Put $w=n+1$ and form the full polynomial coefficient $\nu_w=[z^w]\nu(z)$ using the finite A and E, although this coefficient is not a cycle. Directly,

$$
d\nu_w=w a_0B_w.
$$

The correction in (5) consequently gives

$$
\boxed{
a_0\sum_{j=1}^{n}a_{w-j}\nu_j
=-d\left(a_0[E\Theta E]_w+e_0\nu_w\right).}
\tag{24}
$$

Indeed the $w a_0B_we_0$ terms cancel against $d(e_0\nu_w)$, and the remaining $a_0^2\nu_w$ term cancels the omitted $j=w$ summand. Thus, in addition to (6),

$$
\sum_{i+j=n+1}a_i h_j=0.
\tag{25}
$$

Since $a_1H_1(\mathcal B,\delta)=0$, equations (6), (17), and (25) give

$$
\sum_{\substack{i+j=r\\i,j\ge2}}a_i\gamma_j=0,
\qquad4\le r\le n+1.
\tag{26}
$$

These are precisely the differentials of the defining quadrics of $\mathcal Q$, up to the constant factor 2. In particular there is an actual surjection

$$
\boxed{\Omega_{\mathcal Q/\mathbb C}\twoheadrightarrow
H_1(\mathcal B,\delta),\qquad da_j\longmapsto\gamma_j,}
\tag{27}
$$

with internal degrees increased by two on the target. The induced map (23) is twice contraction by the weighted Euler derivation $a_j\mapsto j a_j$.

**Proposition.** The kernel in (23) is generated over $\mathcal Q$ by

$$
\kappa_{ij}=i a_i\gamma_j-j a_j\gamma_i,
\qquad2\le i<j\le n.
\tag{28}
$$

It is exactly the image under $d_2$ of the $\mathcal Q$-span of the products $\gamma_i\gamma_j$. Therefore the homological-degree-one row is zero on the next page of this explicit spectral sequence.

**Proof.** Start with the free module on symbols $\gamma_j$ and the map $\gamma_j\mapsto2j a_j$ over the polynomial ring $\mathbb C[a_2,\ldots,a_n]$. Its kernel is generated by the Koszul differences (28). After passing to $\mathcal Q$, the only additional generators for the kernel are lifts of its defining quadrics. For the quadric of weight r, the vector

$$
\frac1r\sum_{i+j=r}a_i\gamma_j
$$

is such a lift, because $2\sum j a_i a_j=r\sum a_i a_j$. Its image in $H_1(\mathcal B,\delta)$ is zero by (26). This proves the asserted generation of the kernel. The multiplicative spectral sequence has

$$
d_2(\gamma_i\gamma_j)
=2i a_i\gamma_j-2j a_j\gamma_i=2\kappa_{ij}.
$$

Thus its incoming image already equals the full kernel. $\square$

This is a vanishing statement on the next spectral-sequence page, not a vanishing statement for the actual module in (18). In particular a nonzero $\kappa_{ij}$ can be a genuine element of $H_1(\mathcal B,\delta)$ even though it becomes a boundary on that next page.

Since $a_n$ is regular on $\mathcal Q$, every $a_n$-torsion class of $H_1(\mathcal B,\delta)$ lies in the submodule (28). Returning to ordinary Koszul homology gives the concrete containment

$$
\boxed{
H^0_{\mathfrak m}(H_1)_{n+2}
\subseteq
\sum_{2\le i<j\le n}
R_{n-3}\,a_0\bigl(i a_i\mu_j-j a_j\mu_i\bigr).}
\tag{29}
$$

The expression on the right denotes its actual image in ordinary $H_1$; it is not asserted to be torsion. Its generators have internal degree five. Equation (29) is therefore a uniform reduction to explicit product-transgression classes, with the full boundary quotient retained.

## A uniform obstruction to the naive differential inverse

The surjection (27) is not an isomorphism for any $n\ge4$. Multiply the actual current relation $Q_5$ by $a_0$ and use $a_1H_1(\mathcal B,\delta)=0$. This gives

$$
2a_2\gamma_3-3a_3\gamma_2=0.
\tag{30}
$$

By contrast,

$$
2a_2\,da_3-3a_3\,da_2\ne0
\quad\text{in }\Omega_{\mathcal Q/\mathbb C}.
\tag{31}
$$

To prove (31) uniformly, take coefficient degree one and jet weight five. The free module of differentials has precisely the two monomials $a_2da_3$ and $a_3da_2$ in that component. The only defining relation of $\mathcal Q$ contributing there is

$$
d(2a_2a_3)=2a_2da_3+2a_3da_2.
$$

Relations from other quadrics have a different weight, and multiplying a quadratic ring relation by a differential has coefficient degree two. The coefficient vectors $(2,-3)$ and $(2,2)$ are independent in characteristic zero, proving (31). This is a symbolic graded argument valid for all $n\ge4$, not an enumeration of finite lengths.

There is an even more direct obstruction to extracting an inverse from the $e_0$ coefficient of a representative. The relation (26) at weight five is

$$
a_2\gamma_3+a_3\gamma_2=0.
$$

The proposed assignments $h_j\mapsto-2j\,da_j$ would send it to $-6a_2da_3-4a_3da_2$, which is nonzero by the same component calculation. More generally, no diagonal assignment $h_j\mapsto c_j da_j$ with $c_2,c_3\ne0$ respects both (26) and (30): the first forces $c_2=c_3$, while the second forces $2c_3=-3c_2$.

Thus the ambiguity is already an actual ordinary boundary relation among representatives. It cannot be removed by choosing a different primitive for a single boundary. Equations (30)--(31) do not exhibit origin torsion; they rule out the proposed faithful Kähler presentation.

The explicit linear layer instead factors (27) through

$$
\mathcal D=
\Omega_{\mathcal Q/\mathbb C}\Big/
\left\langle
\sum_{i+j=r}i(r-2i)a_i\,da_j:
4\le r\le n+1,\ i,j\ge2
\right\rangle.
\tag{32}
$$

Every coefficient and differential appearing in these extra relations uses only $a_2,\ldots,a_{n-1}$. Therefore $\mathcal D$ itself is a polynomial extension in $a_n$, together with its free summand $\mathcal Q\,da_n$, and $a_n$ is regular on it. There is an actual surjection $\mathcal D\twoheadrightarrow H_1(\mathcal B,\delta)$. Its injectivity is not established: higher ordinary boundary relations can impose further relations, and a quotient of this $a_n$-regular module need not remain $a_n$-regular.

## The remaining critical boundary test

The initial saturation target is still the bidegree $(n-2,2)$ source-origin piece of the actual ideal generated by $L_k$ and $b_iT_j-b_jT_i$. Equations (12), (17), and (18) confine it to the explicit secondary current complex (14)--(15). Equations (19)--(23) identify its first generator map and its free-last-variable target; (24)--(29) reduce the possible torsion to the actual product image. The remaining obligation is to control $a_n$ saturation inside the module generated by (28), including boundaries from the actual smaller ordinary $H_2$. Deleting that boundary source, declaring the linear layer a full presentation, or using the invalid generator change after (21) would alter the problem.
