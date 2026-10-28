# Exclusion of the critical second-compound coefficient degree

Date: 2026-10-28. Status: the literal auxiliary coefficient construction and exclusion of coefficient degree $h=(q-1)/2$ below are proved for every odd $q\ge7$. Combined with the preceding jet gap, this excludes all polynomial second-compound kernels of coefficient degree at most $h$. Higher coefficient degrees and full second-compound injection remain open.

The unit [entry](../ENTRY.md) was reread in full. The exact auxiliary multiplicity theorem in [the critical coefficient type note](pfaffian-critical-coefficient-type.md) is used as an input, without repeating its representation derivation. The [jet gap](pfaffian-compound-coefficient-jet.md) and [first-matrix quotient note](pfaffian-second-variation.md) remain unchanged. Every product below is the actual two-form action on eta cohomology; no eta primitive is silently set to zero.

## Input and coefficient scope

Write $q=2h+1\ge7$, $\dim U=q$, $\dim W=2q+3$, $T=\Lambda^2W$, and $M=H_\eta(W)$ for full generic eta. Let $P$ be the polynomial ring in every independent coefficient of the alternating two-form matrix $\Omega$. Put

$$
\mathcal K_h=
\ker\left[
\Lambda^2\Omega:
P_h\otimes\Lambda^2U\otimes M^{q-1}
\longrightarrow
P_{h+2}\otimes\Lambda^2U^*\otimes M^{q+3}
\right].
\tag{1}
$$

The preceding faithful restriction theorem implies that the only auxiliary $\mathrm{GL}(U)$ type in $\mathcal K_h$ is

$$
L_U=\det(U)\otimes U.
$$

Its exact multiplicity in the source of (1) is

$$
T^*\otimes\operatorname{Sym}^{h-1}T^*\otimes M^{q-1}.
\tag{2}
$$

We also use three proved actual-module properties:

* Every maximal-rank $\beta\in T$ has $\beta^2:M^{q-1}\hookrightarrow M^{q+3}$ on one full-generic eta open, by [simultaneous square injection](pfaffian-independent-incidence.md).
* The full independent matrix $\Omega$ has no polynomial kernel on $P\otimes U\otimes M^{q-1}$, by [lower-range first-compound injection](pfaffian-matrix-lower-range.md).
* The full two-form multiplier family jointly separates $M^{q+1}$:

$$
\bigcap_{\xi\in T}\ker(\xi:M^{q+1}\to M^{q+3})=0.
\tag{3}
$$

For clarity, the needed extended socle range follows directly from the accepted eta closed window and a short Koszul argument. The bottom eta degree is at least $h+2$. Since these lower source degrees are less than $q$, there are no incoming boundaries, and eta multiplication is literally injective on every $\Lambda^jW$ with $j\le h+1$.

Let a degree-$d$ cycle $x$ represent a socle class, with $d\le3h$, and introduce the universal vector $\kappa=\sum_i t_iw_i$. The socle condition gives a coefficient-linear primitive

$$
\kappa x=\eta y,
\qquad
y\in W^*\otimes\Lambda^{d-q+1}W.
$$

If the displayed exterior degree is negative, $\kappa x=0$ already forces $x=0$. Otherwise $\eta\kappa y=0$, and $\kappa y$ has exterior degree $d-q+2\le h+1$. The literal low-degree injectivity just proved forces $\kappa y=0$. Degree-one Koszul division writes $y=\kappa a$ for a coefficient-constant $a\in\Lambda^{d-q}W$. Since eta is odd, $\kappa(x+\eta a)=0$. A form of degree $d<\dim W$ annihilated by every vector is zero, so $x=-\eta a$. Thus

$$
\operatorname{Soc}(M)^d=0\qquad(d\le3h).
$$

This is the needed specialization of the [general socle lemma](odd-matrix-module-interface.md), with the literal injectivity hypothesis and the primitive degree made explicit. Since $q+2=2h+3\le3h$ for $h\ge3$, a class in degree $q+1$ killed by every two-form has every vector descendant in the zero socle degree $q+2$, and is then itself a zero socle class. This proves (3) throughout the required range without assuming a generator theorem.

## A concrete realization of the auxiliary multiplicity

Choose a volume $\omega_U=e_1\wedge\cdots\wedge e_q$. First regard each entry of $\Omega$ as a formal $T$ label, retaining its independent polynomial coefficients. Define the label-valued contraction

$$
\mathcal B=\sum_{i<j}\Omega_{ij}\,\iota_j\iota_i.
$$

Let

$$
F:T\otimes\operatorname{Sym}^{h-1}T\longrightarrow M^{q-1}
$$

be multilinear, symmetric in its last $h-1$ arguments. For $u\in U$ define

$$
\boxed{
a_F(u)=\frac1{(h-1)!}
F\left(\iota_{\Omega u}\mathcal B^{h-1}\omega_U\right).
}
\tag{4}
$$

The label of $\Omega u$ is the distinguished first argument of $F$; the labels of the other contractions supply its symmetric arguments. Formula (4) is a polynomial section of coefficient degree $h$, with exterior source degree $q-1$. It is equivariant in the determinant-twisted parameter $u$, and realizes the multiplicity (2).

Here is an explicit coefficient test that also verifies this realization. Set $u=e_1$. Use two path edges $(1,2)$ and $(1,3)$ with labels $t,s\in T$, and $h-2$ disjoint spectator edges

$$
(4,5),(6,7),\ldots,(2h-2,2h-1)
$$

with labels $R=(r_1,\ldots,r_{h-2})$. The two unused vertices are $x=2h$ and $y=2h+1$. Give every displayed edge its own scalar polynomial parameter. In the coefficient of the product of these $h$ parameters, the $e_x\wedge e_y$ component of (4) is exactly

$$
\boxed{F(t;s,R)-F(s;t,R).}
\tag{5}
$$

Indeed, the distinguished contraction can use only one of the two edges incident to $e_1$. The other path edge and all spectators enter $\mathcal B^{h-1}$; its factorial cancels the normalization in (4). The two distinguished choices have opposite signs. With the displayed order and volume they give the difference in (5).

If every section (4) is zero, (5) makes $F$ symmetric also in its first two slots, hence fully symmetric. In that case the commutator identity

$$
[\mathcal B,\varepsilon_u]=-\iota_{\Omega u}
$$

and $u\wedge\omega_U=0$ give

$$
a_F(u)=u\wedge x_F,
\qquad
x_F=\frac1{h!}F(\mathcal B^h\omega_U).
\tag{6}
$$

The coefficients of $x_F$ are the signed near-perfect matchings, with coefficient $F$ applied to their $h$ labels. Thus $a_F(u)=0$ for all $u$ forces $F=0$. The map (4) is therefore injective on the multiplicity space. The exact dimension (2) makes it an isomorphism onto the full auxiliary $L_U$ isotypic source.

Since (1) is $\mathrm{GL}(U)$ equivariant and $L_U$ is irreducible, a nonzero critical kernel would therefore provide a nonzero $F$ for which

$$
(\Lambda^2\Omega)a_F(u)=0\text{ in cohomology for every }u\in U.
\tag{7}
$$

The quantifier over all $u$ follows from the auxiliary isotypic statement. It is not an assumption about an arbitrary single kernel tensor.

## An isolated square kills the distinguished-slot correction

Use the path-and-spectator coefficient from (5), and add the edge $(x,y)$ with an independent scalar parameter $z$ and any fixed maximal-rank actual label $\beta\in T$. Inspect the target component $e_x^*\wedge e_y^*$ of (7), at the monomial consisting of the original $h$ edge parameters times $z^2$.

The only available edge incident to either target vertex $x$ or $y$ is $(x,y)$. Both matrix factors of $\Lambda^2\Omega$ must therefore use that edge. No term with one such factor can be completed by a path or spectator edge. The coefficient in question is exactly

$$
\beta^2\bigl(F(t;s,R)-F(s;t,R)\bigr)=0
\quad\text{in }M^{q+3}.
\tag{8}
$$

Square injection on $M^{q-1}$ forces

$$
F(t;s,R)=F(s;t,R)
\quad\text{in }M^{q-1}
$$

for every choice of labels. Together with symmetry of the last slots, this makes $F$ fully symmetric. In particular, the hook-label component invisible on the factorable restriction is forced to vanish by an actual coefficient of the full independent-entry equation.

Write the resulting symmetric map as $\Phi:\operatorname{Sym}^hT\to M^{q-1}$. Equation (6) now applies:

$$
a_F(u)=u\wedge x_\Phi,
\qquad
x_\Phi=\frac1{h!}\Phi(\mathcal B^h\omega_U).
\tag{9}
$$

This step used injectivity in eta cohomology. It did not require the eta primitive of the target equation to vanish literally.

## A missing edge produces a first-compound kernel

Let

$$
z=\Omega x_\Phi\in P_{h+1}\otimes U^*\otimes M^{q+1}.
$$

Substituting (9) into (7) gives

$$
\Omega u\wedge z=0\qquad\text{for every }u\in U.
\tag{10}
$$

Taking $u=e_s$ and the target pair $(r,s)$, where $r\ne s$, uses $\Omega_{ss}=0$ and yields

$$
\Omega_{rs}z_s=0
\quad\text{in }P_{h+2}\otimes M^{q+3}.
\tag{11}
$$

Every monomial that can occur in $z_s$ has a simple carrier description. A near-perfect matching in $x_\Phi$ leaves one vertex unmatched; multiplying by row $s$ joins that vertex to $s$. Since the diagonal entry is zero, this produces a path of length two centered at $s$, together with $h-1$ disjoint spectator edges. All $q$ vertices occur. The coefficient of a path with two labels $t_1,t_2$ and spectator labels $R'$ is, up to the common orientation sign,

$$
t_1\Phi(t_2R')-t_2\Phi(t_1R')
\quad\text{in }M^{q+1}.
\tag{12}
$$

Choose $r$ in a spectator edge. Such a vertex exists because $h-1\ge1$. The edge $(r,s)$ is absent from this path-and-matching monomial. In (11), inspect the coefficient obtained by adjoining this absent edge once with an arbitrary actual label $\xi\in T$. The multiplier entry is fixed to that edge, so no other source monomial contributes to this coefficient. It gives

$$
\xi\bigl(t_1\Phi(t_2R')-t_2\Phi(t_1R')\bigr)=0
\quad\text{for every }\xi\in T.
\tag{13}
$$

Joint separation (3) forces every coefficient (12) to vanish. Hence

$$
\boxed{\Omega x_\Phi=0
\quad\text{in }P\otimes U^*\otimes M^{q+1}.}
\tag{14}
$$

This is now exactly a first-compound polynomial kernel whose source has physical degree $q-1$. The established universal first-compound injection forces $x_\Phi=0$. Every symmetric label choice occurs in a near-perfect matching coefficient of $x_\Phi$, so $\Phi=0$, contradicting the nonzero $F$ required by (7).

Equation (14) is a cohomological equality. Its literal eta one-form primitives can be nonzero; first-compound injectivity is invoked precisely in the form that retains them. Thus no incoming eta quotient is lost in converting the second-compound coefficient equation into the forbidden first-compound section.

## Completed coefficient range and remaining goal

The contradiction proves

$$
\boxed{\mathcal K_h=0\qquad(q=2h+1\ge7).}
\tag{15}
$$

Together with the preceding coefficient-jet gap,

$$
\boxed{
\ker\left[\Lambda^2\Omega\text{ on }
P\otimes\Lambda^2U\otimes M^{q-1}\right]_m=0
\qquad(0\le m\le h).}
\tag{16}
$$

The result also retains arbitrary polynomial dependence on the eta coefficients. Apply the proof over their generic fraction field; the universal source in physical degree $q-1<q$ is torsion-free, so a section that vanishes after that localization was already zero. This is not an assertion that the kernel in all coefficient degrees is generated in degree $h$.

The first possible unresolved coefficient degree is now $h+1$. Its auxiliary representation types and transverse data need not be those in (2), and the argument above does not classify them. Full generic second-compound injection, the higher compound range, and first-wall RC therefore remain unresolved.
