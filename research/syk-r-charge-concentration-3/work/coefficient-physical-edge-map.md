# The physical edge map of the coefficient resolution

Date: 2026-10-28. Status: the actual edge formula, its degreewise image theorem, and its universal injectivity below are proved from the displayed chain map and the cited input theorems. The resulting bridge identifies all-order column-zero compatibility with the actual universal first-wall group. It does not prove that group vanishes.

The [entry](../ENTRY.md) was reread in full. The [coefficient differential note](coefficient-change-of-rings-differential.md), [generic socle theorem](generic-generator-socle.md), and [incoming-cokernel torsion-freeness](universal-determinantal-support.md#consequence-for-the-universal-rc-complex) are inputs, not subjects of a new review. No finite parameter calculation is used.

## Setup and the augmentation

For the spectral conclusion, assume that $q\ge5$ is odd and $N=3q+3$. Put

$$
E=\Lambda V,\quad T=E_q,\quad R=\Lambda(T),\quad
F=\bigoplus_a E_{aq},\quad M_2=\bigoplus_a E_{2+aq},
\quad S=\operatorname{Sym}(T^*).
\tag{1}
$$

Let $P_\bullet\to M_2$ be the actual F-linear resolution used in the differential note. Its zeroth term and augmentation are

$$
P_0=F\otimes E_2,
\qquad
\epsilon(f\otimes B)=fB.
\tag{2}
$$

The factor $E_2$ lies in regraded degree zero. Thus (2) has internal degree zero and is R-linear. No coefficient variables have been added to its entries.

Use the Cartan complex

$$
\mathcal C_j(M)=\operatorname{Sym}^jT\otimes M,
\qquad d=\sum_s\partial_{x_s}\otimes L_{t_s}.
\tag{3}
$$

The augmentation gives the actual chain map

$$
\epsilon_{\mathcal C}:\mathcal C(F)\otimes E_2\longrightarrow\mathcal C(M_2),
\qquad
s\otimes f\otimes B\longmapsto s\otimes fB.
\tag{4}
$$

The total augmentation $\operatorname{Tot}(\mathcal C(P_\bullet))\to\mathcal C(M_2)$ is (4) in column zero and zero in higher columns. It is a quasi-isomorphism: resolve horizontally first, using the free R-Cartan terms. Both resolutions are in the first quadrant, so each total homological degree has a finite filtration. The inclusion of column zero, followed by this total augmentation, is exactly (4).

## Top-wedge duality fixes the sign and the shift

Pair symmetric powers by differential evaluation at zero, and use the physical pairings

$$
F_a\otimes E_{N-aq}\to\mathbb C,
\qquad
M_2^a\otimes E_{N-2-aq}\to\mathbb C,
\qquad (z,\alpha)\longmapsto\operatorname{top}(z\alpha).
\tag{5}
$$

For the component of (4) in F-degree $a$, its adjoint is precisely

$$
\epsilon_a^*(\alpha)(B)=B\alpha.
\tag{6}
$$

Indeed

$$
\operatorname{top}((fB)\alpha)=\operatorname{top}(f(B\alpha)).
\tag{7}
$$

There is no permutation in (7), hence no extra sign. Both Cartan-dual differentials acquire the same top-wedge sign: the adjoint of multiplication from degree $a$ to degree $a+1$ is $(-1)^aC\wedge(-)$. The even physical offset of $M_2$ does not change it. Multiplying the degree-$a$ duality identification by

$$
\sigma_a=(-1)^{a(a-1)/2},
\qquad \sigma_{a+1}=(-1)^a\sigma_a,
\tag{8}
$$

turns both dual differentials into the standard universal differential $C\wedge(-)$. Since the same $\sigma_a$ occurs on the two sides, (6) remains positive.

At F-degree two, the physical complements in (5) are

$$
N-2-2q=q+1,
\qquad N-2q=q+3.
\tag{9}
$$

Write $\mathscr H^p$ for actual universal cohomology over $S$, with subscript $j$ denoting coefficient degree. The dual of (4) on the excess-two strand is therefore

$$
\boxed{
\Phi_j:\mathscr H^{q+1}_j\longrightarrow E_2^*\otimes\mathscr H^{q+3}_j,
\qquad
\Phi_j([\alpha])(B)=[B\alpha].
}
\tag{10}
$$

It preserves coefficient degree. Equivalently,

$$
\Phi_j=
\left(
E_2\otimes\operatorname{Tor}_j^R(F,\mathbb C)_{j+2}
\xrightarrow{\epsilon_*}
\operatorname{Tor}_j^R(M_2,\mathbb C)_{j+2}
\right)^*.
\tag{11}
$$

With the residue convention of the interface note, $M_2^\vee\simeq M_1(3)$ and $F^\vee\simeq M_3(3)$. These equal shifts give the same coefficient-degree preservation in (10). Formula (6) is more intrinsic and does not require a residue-index convention.

Multiplication by the even form $B$ commutes with $C$, so (10) is also visibly a well-defined S-linear cohomology map: $B(C\beta)=C(B\beta)$.

## The edge image is the degreewise stable term

Fix internal degree $m$ and total homological degree $j$. In the total Cartan-resolution complex, a component indexed by horizontal degree $i$, vertical degree $k$, and F-degree $a$ has

$$
i+k=j,\qquad i+k+a=m,
\qquad i,k,a\ge0.
\tag{12}
$$

Thus all filtrations needed for this fixed-degree statement are finite. Filter the total complex by columns $0,\ldots,i$. Column zero is a subcomplex because the horizontal differential lowers column degree. The lowest filtered homology is exactly

$$
F_0\operatorname{Tor}_j^R(M_2,\mathbb C)_m
=\operatorname{im}\left(
E_2\otimes\operatorname{Tor}_j^R(F,\mathbb C)_m
\xrightarrow{\epsilon_*}
\operatorname{Tor}_j^R(M_2,\mathbb C)_m
\right).
\tag{13}
$$

The stabilized column-zero spectral term is this lowest filtered piece:

$$
(E^\infty_{0,j})_m=F_0\operatorname{Tor}_j^R(M_2,\mathbb C)_m.
\tag{14}
$$

Equation (14) does not identify it with the whole abutment. Higher filtration pieces have not been discarded.

Now specialize to $m=j+2$. Let

$$
G_r=\bigoplus_{j\ge0}\left((E^r_{0,j})_{j+2}\right)^*
\subseteq E_2^*\otimes\mathscr H^{q+3}.
\tag{15}
$$

The absence of an excess-three row makes these successive descending submodules, as proved in the differential note. In each coefficient degree $j$ the sequence stabilizes because its filtration is finite. Dualizing (13)--(14), using finite-dimensional graded pieces, gives

$$
\boxed{
(G_\infty)_j:=\bigcap_{r\ge2}(G_r)_j
=\operatorname{im}\Phi_j.
}
\tag{16}
$$

Hence the assembled graded intersection is

$$
\boxed{G_\infty=\bigcap_{r\ge2}G_r=\operatorname{im}\Phi.}
\tag{17}
$$

This assertion is obtained degree by degree before assembling the S-module. It does not interchange localization with an unbounded spectral limit.

There is a literal representative behind one direction of (17). The dual total augmentation sends a polynomial cycle $\alpha$ to the column-zero family $B\mapsto B\alpha$. For a first syzygy $\kappa=\sum t\otimes B\in K_1$,

$$
\sum t(B\alpha)=\left(\sum tB\right)\alpha=0.
\tag{18}
$$

Thus this family satisfies the horizontal relation strictly, and the vertical cycle equation follows from $C\alpha=0$. It is already a total cocycle supported in column zero. Conversely, (16) says that every all-order compatible column-zero cohomology class is represented, modulo vertical boundaries, by a family of this form.

## Generic injectivity and its universal upgrade

The pointwise injectivity argument has a slightly broader scope than the spectral table. Let $q\ge3$ be odd, $N=3q+3$, and let an actual $C$ satisfy

$$
\operatorname{Soc}(H_C)^{q+1}
=\operatorname{Soc}(H_C)^{q+2}=0.
\tag{19}
$$

Then

$$
H_C^{q+1}\longrightarrow E_2^*\otimes H_C^{q+3},
\qquad [\alpha]\longmapsto(B\mapsto[B\alpha])
\tag{20}
$$

is injective. If every two-form kills $[\alpha]$, then, for all $v,w\in V$,

$$
w(v[\alpha])=(wv)[\alpha]=0.
$$

Thus each $v[\alpha]$ lies in the socle in degree $q+2$ and is zero by (19). It follows that $[\alpha]$ itself lies in the degree-$(q+1)$ socle, and is zero as well.

The saved [generic theorem](generic-generator-socle.md#generic-theorem) proves socle vanishing through degree $2q-1$ when $N\ge3q+2$. Since $q+2\le2q-1$ for $q\ge3$, it supplies (19) for full generic coefficients. Therefore (10) is injective after flat localization to $\operatorname{Frac}S$.

The saved [incoming-cokernel theorem](universal-determinantal-support.md#consequence-for-the-universal-rc-complex) proves that $\mathscr H^{q+1}$ is torsion-free. The kernel of $\Phi$ has zero generic localization and is a submodule of this torsion-free module. It is consequently zero:

$$
\boxed{\Phi:\mathscr H^{q+1}\hookrightarrow E_2^*\otimes\mathscr H^{q+3}
\quad\text{is universally injective}.}
\tag{21}
$$

Combining (17) and (21), in the spectral scope $q\ge5$, yields the exact identification

$$
\boxed{
G_\infty\simeq\mathscr H^{q+1},
\qquad
\operatorname{rank}_S G_\infty=h_{\mathrm{gen}}^{q+1}.
}
\tag{22}
$$

Only after this injection is proved can one conclude an additional filtration fact: (11) is surjective in every graded excess-two component, so (13) exhausts that component of the abutment. All higher filtration pieces there are zero. No such assertion is made for the other excess rows.

Universal injectivity in (21) concerns modules over the coefficient ring. It does not imply injectivity on the physical cohomology of every special coefficient: neither injectivity nor cohomology need commute with an arbitrary closed-point fiber. The pointwise statement is (20) under (19); its hypotheses hold on the generic open used above.

The same augmentation calculation has an immediate conditional general form. At a candidate first failure $N=2p+q+1$, assume the actual generic minimal generators lie in degrees $p,p+1,p+2$. Duality then puts its socle in degrees $p+q-1,p+q,p+q+1$. Set $a\equiv N-p\pmod q$, $0\le a<q$, and $\nu=(N-p-a)/q$. The augmentation $F\otimes E_a\to M_a$ gives on Cartan excess $\nu$ the actual edge $H^p\to E_a^*\otimes H^{p+a}$, again by $\alpha\mapsto(B\mapsto B\alpha)$. It is generically injective: if $E_a\alpha=0$, successively $V^{a-1}\alpha,V^{a-2}\alpha,\ldots,\alpha$ are socle classes below $p+q-1$ and vanish; $a=0$ gives the identity. The finite-degree edge-image argument also applies. This does not give a universal injection without a separate torsion-freeness input for the bottom group.

## The bridge to the active physical criterion

The saved [faithful active criterion](third-generator-koszul.md#the-active-subspace-detects-the-defect) detects the actual generic group $H_C^{q+1}$ by the active quadratic obstruction attached to its products with $E_{q-1}$. Through (22), it therefore detects precisely the generic all-order column-zero compatibility space. For a cycle section $\alpha(C)$, the relevant active representative remains

$$
-\ell\,\partial_{\ell B}\alpha
\qquad(B\in E_{q-1},\ \ell\in V),
\tag{23}
$$

in the physical quadratic quotient defined in that note. The connection is through the actual augmentation (2), the degreewise edge theorem (16), and the injectivity proof (19)--(21).

No individual $d_3$, other finite-page differential, or bare cubic coefficient operator has thereby been identified with (23). The coefficient and physical complexes have different variables and shifts. Equation (22) identifies their shared generic obstruction only after all coefficient compatibilities have been imposed.

Finally, the differential note proves that every fixed $G_r$ contains a positive-rank module $f^{r-2}(E_2^*\otimes\mathscr H^{q+3})$, while (22) identifies their intersection with the still-unknown first-wall group. These statements are consistent because multiplication by $f^{r-2}$ moves to increasing coefficient degree. The present result makes the all-order question concrete; it does not supply the missing vanishing.
