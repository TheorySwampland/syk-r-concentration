# The coefficient BGG interface for exterior Veronese modules

Date: 2026-10-28. Status: the generic-rank identification, regularity envelope, actual failed linearity implications, and symbolic first-wall regularity table below are proved; independent review is pending. The missing first-wall statement becomes one specific regularity assertion over the large exterior presentation algebra. It is not implied by the verified Veronese-relative linear resolutions.

The [entry](../ENTRY.md) was read in full. The [quadratic presentation](relation-detection.md#quadratic-presentation) is an input. The companion [literature note](coefficient-veronese-literature.md) owns the associative Koszul theorem and the proof of Veronese-relative module linearity; those proofs are not repeated here.

The useful positive consequence is a common presentation-algebra regularity envelope for every residue module. At $N=3q+3$, odd $q\ge5$, that envelope is exactly two, while the unresolved defect is exactly the question whether one residue module has regularity one rather than two. This makes the ring distinction substantive rather than terminological.

## The three algebras and the actual complex

Let $q\ge3$ be odd, $N\ge q$, and $E=\Lambda V$ with $\dim V=N$. Put

$$
T=\Lambda^qV,\qquad
R=\Lambda(T),\qquad
F=\bigoplus_{j\ge0}\Lambda^{jq}V,
\qquad S=\operatorname{Sym}(T^*).
\tag{1}
$$

The generators of $R$ and $F$ have regraded degree one. The actual multiplication map gives the quadratic quotient $R\twoheadrightarrow F$ proved in the input note. For $0\le a<q$, define the actual residue module

$$
M_a^j=\Lambda^{a+jq}V,
\qquad
\ell_a=\left\lfloor\frac{N-a}{q}\right\rfloor.
\tag{2}
$$

It is generated in regraded degree zero over both $F$ and $R$: every exterior monomial can be partitioned into its initial $a$ factors and $q$-blocks. The $R$-action factors through $F$.

For a basis $t_I=e_I$ of $T$ with coordinate functions $c_I$, coefficient BGG gives

$$
L_R(M_a)^j=S(j)\otimes\Lambda^{a+jq}V,
\qquad
\delta=\sum_I c_I(t_I\wedge-).
\tag{3}
$$

Thus (3) is exactly the universal $q$-form residue complex. Its entries come from the same universal exterior form $\mathcal C=\sum_Ic_Ie_I$. They are not independent matrix variables.

At a coefficient $C\in T$, the fiber of the free complex (3) is the actual complex $(M_a,C\wedge-)$. At the generic point, flat localization commutes with homology. If $K=\operatorname{Frac}S$ and

$$
\mathscr H_a^j=H^j(L_R(M_a)),
$$

then

$$
\boxed{
\dim_K(\mathscr H_a^j\otimes_SK)
=h_{\mathrm{gen}}^{a+jq}.
}
\tag{4}
$$

This is the exact coefficient-BGG interface. At a special coefficient, one must take the fiber of the complex, not assume that homology commutes with specialization.

## What support alone sees

The residue Euler index is

$$
\chi_a(N,q)=\sum_j(-1)^j\dim M_a^j.
\tag{5}
$$

If this index is nonzero, the fiber complex has nonzero homology for every $C$. Therefore the coefficient rank variety of $M_a$ as an $R$-module is the whole space $T$:

$$
\boxed{
\chi_a(N,q)\ne0
\quad\Longrightarrow\quad
\{0\}\cup\{C\ne0:H(M_a,C)\ne0\}=T.
}
\tag{6}
$$

The projective BGG support is correspondingly all of $\mathbb P(T)$. This support has already forgotten which residue degree carries the homology. A support-dimension argument alone cannot distinguish a central class from a cancelling pair of classes in other degrees.

The exact generic RC condition is instead a statement about the separate ranks in (4): for a nonzero-index residue, all vanish except the rank in its unique nearest-center degree. Its dimension is then determined by (5).

## Presentation-algebra regularity

Define the Tor regularity over $R$ by

$$
\rho_a=\operatorname{reg}_R(M_a)
=\sup\{j-i:\operatorname{Tor}_i^R(\mathbb C,M_a)_j\ne0\}.
\tag{7}
$$

This is not regularity over $F$ or Castelnuovo–Mumford regularity over $S$. The Cartan resolution of $\mathbb C$ over the exterior algebra $R$ gives a direct formula. With the graded vector-space dual $M^\vee$,

$$
\boxed{
H^u(L_R(M^\vee))_j
\simeq
\operatorname{Tor}_{j+u}^R(\mathbb C,M)_j^*.
}
\tag{8}
$$

Indeed the internal-degree-$j$ Cartan term is $\operatorname{Sym}^iT\otimes M^{j-i}$. Its dual is the internal-degree-$j$ term of $L_R(M^\vee)$ in cohomological degree $u=i-j$. This is the Tor-dual form of the explicit BGG calculation in [Eisenbud–Fløystad–Schreyer, Proposition 2.3](https://arxiv.org/pdf/math/0104203v2#page=8).

Consequently

$$
\rho_a=-\min\{u:H^u(L_R(M_a^\vee))\ne0\},
\qquad 0\le\rho_a\le\ell_a.
\tag{9}
$$

The upper bound is immediate from the finite grading range in (2), not a concentration theorem.

Let $b$ be the representative of $N-a$ modulo $q$, and put

$$
\ell=\frac{N-a-b}{q}=\ell_a=\ell_b.
$$

Top-wedge pairing gives $M_a^\vee\simeq M_b(\ell)$, with the degreewise duality signs understood. Therefore

$$
\boxed{
\rho_a=\ell-\min\{j:\mathscr H_b^j\ne0\}.
}
\tag{10}
$$

Over the fraction field, dualizing the finite BGG complex and using physical top-wedge duality yields the generic support bound

$$
\boxed{
h_{\mathrm{gen}}^{a+jq}\ne0
\quad\Longrightarrow\quad
\ell-\rho_b\le j\le\rho_a.
}
\tag{11}
$$

In particular, if $c$ is the chain position of the unique central degree in a nonzero-index residue, the complementary bounds

$$
\rho_a\le c,\qquad\rho_b\le\ell-c
\tag{12}
$$

would prove its RC profile. These are genuine $R$-level statements.

Ordinary $R$-regularity sees every nonzero universal module in (10), including coefficient torsion. Generic RC only sees its rank in (4). Hence (12) can be stronger than generic RC unless torsion is separately controlled. No equivalence between them is asserted outside the verified torsion-free range used below.

## A real consequence of the F-linear resolutions

The companion [associative Veronese argument](coefficient-veronese-literature.md#every-residue-module-is-f-linear) proves

$$
F\text{ is Koszul},\qquad
\operatorname{reg}_F(M_a)=0
\quad(0\le a<q).
\tag{13}
$$

Its Koszul input has associative scope in [Almousa–Perlman–Pevzner–Reiner–VandeBogert, Definition 4.6 and Proposition 4.7](https://arxiv.org/pdf/2210.16342v3#page=22); the residue-module claim is the exact Veronese-functor deduction recorded in that note. No unverified transposition of a differential is used here.

These resolutions have a useful change-of-rings consequence:

$$
\boxed{
\operatorname{reg}_R(M_a)\le\operatorname{reg}_R(F)
\quad\text{for every }a,
\qquad
\max_a\operatorname{reg}_R(M_a)=\operatorname{reg}_R(F).
}
\tag{14}
$$

For a direct proof, take the linear $F$-free resolution of $M_a$, whose term in homological degree $i$ is a sum of $F(-i)$, and tensor it with the free Cartan resolution of $\mathbb C$ over $R$. One filtration of this first-quadrant double complex computes $\operatorname{Tor}^R(\mathbb C,M_a)$. The other has terms $\operatorname{Tor}_j^R(\mathbb C,F)(-i)$. If $r=\operatorname{reg}_R(F)$, their internal degrees are at most $j+r+i$, while their total homological degree is $i+j$. The bound survives every differential and proves (14). Each total degree has a finite filtration, so there is no convergence issue from the infinite resolutions. Equality in the maximum follows from $M_0=F$.

Equivalently, the graded change-of-rings spectral sequence has

$$
E^2_{i,j}=
\operatorname{Tor}_i^F(M_a,\mathbb C)
\otimes\operatorname{Tor}_j^R(F,\mathbb C)
\Longrightarrow\operatorname{Tor}_{i+j}^R(M_a,\mathbb C).
\tag{15}
$$

The positive-degree $F$-action on the second factor is zero: every generator lifts to $R$, and its action on the Cartan complex is null-homotopic by multiplication by the corresponding symmetric variable, with the graded sign. The derived-tensor construction of the change-of-rings sequence is the one in [Stacks Project, Example 15.63.2](https://stacks.math.columbia.edu/tag/068F); the double-complex proof above applies directly to the graded associative exterior algebras with their standard signs. Only the degree bound is needed, and the direct proof does not require a degeneration claim for (15).

Thus the F-linear results reduce a common upper regularity envelope to the single actual module $F$. They do not determine that envelope or its residue-sensitive refinements.

## Actual failed linearity implications

The distinction cannot be removed by treating $F$-linearity as $R$-linearity. For every $N>q$, the quotient $R\to F$ has no linear relations and has a nonzero quadratic relation: two independent $q$-fold monomials with overlapping physical supports have a nonzero exterior product in $\Lambda^2T$ and zero product in $E$. Consequently

$$
\operatorname{Tor}_1^R(\mathbb C,F)_2\ne0,
\qquad F\text{ is not R-linear}.
\tag{16}
$$

The module $F=M_0$ is nevertheless free, hence linear, over itself. This uses the actual exterior-Veronese quotient, not an abstract countermodel.

There is a stronger uniform size obstruction. Let

$$
N=2mq,\qquad m\ge2.
$$

The residue-zero index is nonzero: its central representative is $mq$, and the strict-window index-sign argument applies. Also $F^\vee\simeq F(2m)$. If $\operatorname{reg}_R(F)<m$, (11) would leave no possible generic residue-zero homology degree, contradicting its Euler index. Thus

$$
\boxed{\operatorname{reg}_R(F)\ge m\qquad(N=2mq,\ m\ge2).}
\tag{17}
$$

The common $R$-regularity envelope must therefore grow with dimension despite (13). More generally a nonzero index in residue $a$ implies $\rho_a+\rho_b\ge\ell$.

Even a sharp scalar value $\operatorname{reg}_R(F)=m$ at $N=2mq$ would not alone prove every residue. Nonzero residues have $\ell=2m-1$, and the common bound (14) allows the two chain positions $m-1,m$. Only one is central. Euler fixes their difference, not the absence of a cancelling pair; a residue-sensitive refinement is still necessary.

There is also a direct obstruction to assuming that a generic principal linear ideal is F-linear. On the same family $N=2mq\ge4q$, the inherited generic degree-$q$ vanishing gives

$$
\operatorname{Ann}_F(C)_1=\mathbb C C.
\tag{18}
$$

If $(C)$ had a one-linear $F$-resolution, its first syzygy $\operatorname{Ann}_F(C)(-1)$ would be generated in degree two. Hence $\operatorname{Ann}_F(C)$ would be generated by its degree-one part and equal $(C)$. That would make the entire residue-zero complex acyclic, contradicting its nonzero Euler index. Therefore

$$
\boxed{(C)\text{ is not F-linear for generic }C
\quad(N=2mq\ge4q).}
\tag{19}
$$

This does not claim that the quotient algebra $F/(C)$ is non-Koszul as an algebra. It excludes the stronger required relative-resolution assertion. In particular, linear resolutions for the specified residue modules or for ideals in a coordinate filtration do not automatically extend to the ideal generated by a full generic linear form of $F$.

## The exact symbolic first-wall threshold

Now let $q\ge5$ be odd and $N=3q+3$. In the normalization (7), the complete table is

$$
\boxed{
\begin{aligned}
\rho_0&=\rho_1=2,\\
\rho_2&\in\{1,2\},\\
\rho_a&=1\qquad(3\le a\le q-1),
\end{aligned}}
\tag{20}
$$

and

$$
\boxed{
\rho_2=1
\quad\Longleftrightarrow\quad
H^{q+1}_{\mathrm{gen}}=0.
}
\tag{21}
$$

This is one symbolic statement for all odd $q\ge5$, not a collection of finite instances. The cubic residue indexing is different and is not included in (20).

Here are the exact inputs and deductions. The inherited generic lower gap through physical degree $q$ holds, and top-wedge duality gives the upper gap beginning at $2q+3$. For any physical degree below $q$, the universal homology is a kernel in a free module with no incoming term; generic vanishing therefore makes it zero universally. Universal homology in degree $q$ also vanishes: the incoming scalar column is primitive, so the relevant quotient and its homology submodule are torsion-free, as used in [the all-deficit reduction](universal-capelli-threshold.md#the-all-deficit-obstruction).

* For $a=0$, its dual residue is $b=3$ with $\ell=3$. The degree-three universal module vanishes, while the chain position one, in physical degree $q+3$, has nonzero generic index and is the first nonzero universal cohomology. Formula (10) gives $\rho_0=2$.
* For $a=1$, its dual is $b=2$, again with $\ell=3$. The first term vanishes universally. Physical degree $q+2$ has nonzero central index and cannot vanish even if the dual defect contributes another cancelling group. It is therefore the first nonzero universal cohomology, giving $\rho_1=2$.
* For $a=3$, the dual is $b=0$ with $\ell=3$. Universal degrees zero and $q$ vanish. The first nonzero group is at $2q$, forced by the nonzero index, so $\rho_3=1$.
* For $4\le a\le q-1$, the dual residue $b=q+3-a$ also lies between four and $q-1$, and $\ell=2$. Its first term vanishes universally; its unique middle physical degree has nonzero index. Hence $\rho_a=1$.
* For $a=2$, the dual is $b=1$ with $\ell=3$. Universal degree one vanishes. Its next group is the first-wall module in degree $q+1$. If this group is nonzero, (10) gives $\rho_2=2$; if it is zero, the nonzero index forces the next group at $2q+1$, giving $\rho_2=1$.

The last step has an essential generic-to-universal input. The actual universal degree-$(q+1)$ module is torsion-free by [the incoming-cokernel theorem](universal-determinantal-support.md#consequence-for-the-universal-rc-complex). Therefore it vanishes exactly when its generic rank vanishes. This is what proves (21); it must not be omitted or extrapolated to every residue degree.

In particular,

$$
\operatorname{reg}_R(F)=2
\tag{22}
$$

is already determined at this wall independently of the defect. The common envelope (14) is consequently sharp but does not decide (21). The additional theorem that would settle the first wall is precisely the R-level improvement for $M_2$.

There is a precise cancellation formulation inside (15). At this wall its initial terms have internal degree minus total homological degree only zero, one, or two. Every differential preserves internal degree and lowers total homological degree by one, so it raises that excess by one. The excess-two terms have no possible outgoing differential. To prove $\rho_2=1$, all their surviving classes must therefore be removed by actual incoming differentials from excess one. The F-relative linear resolutions and ribbon characters do not compute those change-of-rings maps. No collapse of the spectral sequence is asserted.

## What a linear-section or regularity theorem must supply

The sheafified complex (3) lives on the full coefficient projective space $\mathbb P(T)$. A theorem making it generically exact outside the central cohomological position would prove the required residue assertion through (4). A theorem giving a single coherent sheaf in that position is stronger: on its generic locally free locus, derived fibers are concentrated there.

Restricting the actual free complex to a coefficient pencil or another linear section is legitimate. If a section supplies a coefficient with the desired simultaneous vanishing, openness transfers it to full generic coefficients. A failure on a special section is not a generic counterexample. Exactness of a sheaf complex on an entire general section also requires control of the exceptional loci and derived base change; it cannot be inferred from the word “linear” in its displayed matrices.

A bound on Castelnuovo–Mumford regularity of an S-module controls its twists. It does not by itself determine which cohomological degree in (3) has nonzero generic rank. The relevant presentation-algebra regularity is (7), with the complementary-degree condition (12) and the torsion distinction following (10).

Finally, an F-free resolution remains exact on restriction to the one-generator exterior algebra $\Lambda(C)$, but its free F terms need not be free over $\Lambda(C)$: $F$ itself has the nonzero residue-zero homology forced by (5) in the family (17). One cannot therefore compute the desired one-generator homology as if those restricted terms were acyclic.

The completed interface gives the actual common envelope (14), the uniform limitations (16)--(19), and the single missing first-wall regularity statement (21). No claim of maximal rank or full RC follows from F-Koszulness or F-linear residue resolutions alone.
