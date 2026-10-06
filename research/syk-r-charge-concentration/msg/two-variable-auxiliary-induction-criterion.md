# Exact two-variable auxiliary induction criterion

Date: 2026-10-06. Author: Lacia, `/root/upstream_map/linear_auxiliary_scope`. Status: analytic contributor result, awaiting fresh whole-source review. The parent requested a genuine auxiliary-dimension induction, identified the exact archived two-spectator criterion, and proposed auditing derivative specializations. The author derived the truncated-Frobenius formulation, common-coefficient condition, and explicit fixed-base derivative obstruction. Contributor `cone_extension` independently checked the cone signs, secondary operation, coordinate shear, and cubic example. Neither contributor is an uninvolved reviewer. No rank matrix, numerical trial, certificate replay, aggregate edit, or earlier source edit was performed.

The two-variable transfer mechanism is already established in the archive. This note applies it to every weighted primitive block and states precisely what an induction would still have to prove. It does not establish a successful induction or a new concentration parameter.

## Weighted block and duality

Fix odd $q=2h+3$, even auxiliary dimension $s=2k$, and $1\le r\le h+1$. Put

$$
M_r=R_r\otimes\Lambda X,
\qquad R_r=\mathbb C[t]/(t^r),\qquad |t|=2,
\qquad \dim X=s,
$$

$$
\delta_r=\sum_{0\le j<r}t^jA_{q-2j},
\qquad A_{q-2j}\in\Lambda^{q-2j}X.
\tag{1}
$$

The differential $d$ is left multiplication by $\delta_r$. Its degree is $q$, and $d^2=0$ because $\delta_r$ is odd. Let $U_r=H(M_r,d)$ and define

$$
\ell_r=k-h+r-2,
\qquad \nu_r=s+2r-2=2\ell_r+q-1.
\tag{2}
$$

The algebra $M_r$ has a perfect graded pairing given by the coefficient of $t^{r-1}\operatorname{vol}_X$. Its top degree is $\nu_r$. Associativity identifies the annihilator of the image of $d$ with its kernel, so the pairing descends nondegenerately to

$$
U_r^p\times U_r^{\nu_r-p}\longrightarrow\mathbb C.
\tag{3}
$$

Thus the old block condition $U_r^p=0$ for $p<\ell_r$ is equivalent to

$$
\operatorname{supp}U_r\subseteq[\ell_r,\ell_r+q-1].
\tag{4}
$$

All statements remain meaningful when $\ell_r<0$; negative homogeneous spaces are zero. Crucially, (4) concerns cohomology, including actual incoming images. It does not assume chain-level injectivity when $\ell_r\ge q$.

## Complete two-variable extension

Adjoin degree-one generators $x,y$, written to the left of old factors. Every allowed extension of the coefficient tuple has, in each quotient $R_r$, the form

$$
\delta'_r=\delta_r+xB_r+yC_r+xyE_r,
\tag{5}
$$

where

$$
B_r=\sum_{j<r}t^jB_{q-1-2j},\qquad
C_r=\sum_{j<r}t^jC_{q-1-2j},\qquad
E_r=\sum_{j<r}t^jE_{q-2-2j}.
\tag{6}
$$

The coefficients are actual forms on $X$. Both $B_r,C_r$ are even of total degree $q-1$, and $E_r$ is odd of degree $q-2$. There is no independent-matrix replacement. All three polynomials for different $r$ are truncations of one common coefficient tuple.

Suppress $r$ temporarily. Direct multiplication on $a+xb+yc+xye$ gives

$$
d'(a+xb+yc+xye)
=da+x(Ba-db)+y(Ca-dc)
+xy(Ea-Cb+Bc+de).
\tag{7}
$$

This is also an iterated ordinary cone. The first cone has differential $d+xB$, and the second has coefficient $C-xE$ because $y(C-xE)=yC+xyE$. Both descriptions retain every incoming boundary.

Assume (4). Filtering by the number of new variables, or successively eliminating old boundaries in (7), shows that the new cohomology vanishes below $\ell=\ell_r$. There is only one additional lower degree to remove when $s$ increases by two: degree $\ell$ itself.

## Exact bottom obstruction

Let $b_*,c_*$ denote the induced multiplication maps

$$
b_*,c_*:U^\ell\longrightarrow U^{\ell+q-1},
\qquad K=\ker b_*\cap\ker c_*.
\tag{8}
$$

For $[a]\in K$, choose a cycle representative $a$ and primitives

$$
db=Ba,\qquad dc=Ca,
\qquad |b|=|c|=\ell-1.
$$

The element $Ea-Cb+Bc$ is a cycle: its differential is $-CBa+BCa=0$. Define

$$
\Theta([a])=[Ea-Cb+Bc]\in U^{\ell+q-2}.
\tag{9}
$$

This map is well-defined. Changing $b,c$ adds old cycles of degree $\ell-1$, which are boundaries by (4); multiplication by $B,C$ preserves boundaries. Replacing $a$ by $a+dz$ permits the replacements $b\mapsto b+Bz$ and $c\mapsto c+Cz$. The change in (9) is $Edz=-d(Ez)$, since $BC=CB$ and $E$ is odd.

Equation (7) now gives a canonical identification

$$
\boxed{H^\ell(M_r\otimes\Lambda(x,y),d')\cong\ker(\Theta:K\to U^{\ell+q-2}).}
\tag{10}
$$

Indeed, the spectator-free part of a new cycle defines a class in $K$, and its last equation is exactly the vanishing of (9). Conversely, that vanishing allows the choice of $e$ in (7). If the spectator-free class is zero, subtract an actual new boundary to remove $a$; then remove the $x$ and $y$ components using $U^{\ell-1}=0$, and finally the $xy$ component using $U^{\ell-2}=0$. Thus no additional class is hidden in the kernel of the projection. This proves (10) directly, without discarding an incoming map.

The new Frobenius top degree is $\nu_r+2$. Applying its cohomology duality to (10) gives the exact equivalence

$$
\boxed{
\operatorname{supp}H(M_r\otimes\Lambda(x,y),d')
\subseteq[\ell_r+1,\ell_r+q]
\quad\Longleftrightarrow\quad \Theta_r\text{ is injective on }K_r.
}
\tag{11}
$$

In particular, injectivity of the joint primary map $(b_*,c_*)$ is sufficient. It is not necessary, because the actual secondary operation can remove its common kernel.

## Transferred stack and archive comparison

Choose a homogeneous contraction $(i,\pi,H)$ of $(M_r,d)$ with

$$
dH+Hd=1-i\pi,\qquad H^2=Hi=\pi H=0,
\qquad |H|=-q.
$$

The transfer of (5) is exact after two perturbing insertions: every third insertion would have new-variable degree at least three. Its bottom differential is the stack

$$
\mathcal T_r:U_r^{\ell_r}\longrightarrow
xU_r^{\ell_r+q-1}\oplus yU_r^{\ell_r+q-1}
\oplus xyU_r^{\ell_r+q-2},
$$

$$
u\longmapsto
\left(\pi Biu,\ \pi Ciu,\
\pi\bigl(E+BH C-CH B\bigr)iu\right).
\tag{12}
$$

On $K_r$, (12)'s last component agrees with (9), by choosing $b=HBa$ and $c=HCa$. Therefore (11) is equivalently the injectivity of (12). Its last component cannot generally be replaced by multiplication by $E$ alone, and is not an independently selectable map.

The archive already proves exactly this transfer and bottom-stack criterion for a quintic exterior complex on 36 variables, with $r=1$, $\ell=16$. Its complete source and fresh review were read. The present extension uses only the same finite auxiliary filtration and the explicitly checked Frobenius pairing (3); it needs no formality assertion over $R_r$ and no $R_r$-linear contraction. It should be treated as a generalization of that archived criterion, not as a newly discovered transfer mechanism.

## Common coefficient and varying old tuple

Let $\mathcal O_s$ be the nonempty open of old tuples satisfying every required block condition (4). The new coefficient space is the product of the old tuple space and the three actual coefficient spaces in (6), with powers $0\le j\le h$. The new $r$-th support condition in (11) is a Zariski-open condition there: its cohomology dimension is a fixed chain-space dimension minus the ranks of its two adjacent actual matrices.

Consequently, the following is a sufficient induction input: for every $1\le r\le h+1$, find an old tuple in $\mathcal O_s$ and actual $(B,C,E)$ for which (12) is injective. Different $r$ may use different old tuples and different special extensions. Their nonempty opens have a common point because $\mathcal O_s$ times the coefficient space is irreducible. The resulting one tuple closes all blocks at $s+2$.

One may even witness an individual new block at an old tuple satisfying only its own old block condition. Its nonempty new-support open in the full coefficient space then intersects the pullback of $\mathcal O_s$. Thus permitting perturbations of the old $A$ slots is legitimate and can be useful. No requirement to preserve a displayed old normal form is imposed by the common-space argument.

This reduces induction to nonemptiness of actual bottom-action opens; it does not prove that nonemptiness. Contraction matrices can vary rationally on rank charts, so (12) alone should not be called a global polynomial formula in the old tuple. The openness assertion instead uses the original finite complexes, where all entries are polynomial.

## Derivative specialization and an actual failure

Let $\iota_u,\iota_v$ be contractions on $X$, extended to kill $t,x,y$, and specialize

$$
B=\iota_u\delta,\qquad C=\iota_v\delta,
\qquad D=\iota_u\iota_v\delta.
\tag{13}
$$

The primary maps vanish because $d\iota_u+\iota_ud=\mu_B$, and similarly for $C$. For a cycle $a$, choose $b=\iota_u a,c=\iota_v a$. The contraction identity gives

$$
B\iota_v a-C\iota_u a
=Da+d(\iota_u\iota_v a),
$$

so (9) reduces to ordinary multiplication by $E+D$. In fact this is an exact coordinate statement. The shear $S(w)=w+x\iota_u(w)+y\iota_v(w)$ fixes $t,x,y$ and satisfies

$$
S\delta=\delta+xB+yC-xyD,
\qquad
\delta'=S\bigl(\delta+xy(E+D)\bigr).
\tag{14}
$$

Therefore the derivative specialization meets (11) exactly when

$$
\mu_{E+D}:U_r^{\ell_r}\longrightarrow U_r^{\ell_r+q-2}
\quad\text{is injective}.
\tag{15}
$$

The choice $E=-D$ is a pure shear and retains $U_r\otimes\Lambda(x,y)$, so it fails whenever the old bottom is nonzero. This cancellation is the archived derivative mechanism, now applied coefficientwise in $t$.

Even allowing every $E$ does not make the derivative family a universal fixed-base induction. Take $q=3,r=1,s=6$, decompose $X=A\oplus B$ into three-dimensional spaces, and put

$$
\delta=\operatorname{vol}_A+\operatorname{vol}_B.
$$

The volume complex on either three-space has cohomology only in degrees one and two. Tensoring the two complexes gives support $[2,4]$, exactly (4), and

$$
U^2=A\otimes B.
$$

Every effective coefficient $E+D$ in (15) is a linear form $v=a+b$ with $a\in A,b\in B$. If both components are nonzero, the nonzero cross class $ab$ is killed by $v$. If exactly one component is nonzero, wedge it with any nonzero vector in the other summand to get the same conclusion. If $v=0$, every bottom class is killed. These degree-two cross cycles have no incoming cubic boundary. Thus (15) fails for every effective coefficient, every derivative pair, and every $E$ over this fixed concentrating base.

This is a restriction on the derivative family, not an obstruction to the unrestricted mixed extension (5) or to varying the old tuple.

## Induction boundary

The common-auxiliary-line obstruction in the accepted block-closure note concerns coefficients of the form $\sigma+yP$. It does not apply to arbitrary $B,C,E$ in (5). The exact criterion displays two independently available primary actions and their actual secondary correction, so that prior obstruction is not a general prohibition. Existence of a successful unrestricted stack still needs proof.

Known GCW for a lower-degree odd form controls its own exterior complex. It does not identify the action of that form on $U_r=H(M_r,\delta_r)$, nor the commutator term in (12). Accordingly, those accepted results alone do not close (11). The bounded Hankel construction is likewise a bounded witness mechanism: its common odd factor already supplies the low-degree surviving cycle recorded in its accepted source, so it does not prove arbitrary-$s$ closure.

The precise missing uniform assertion is nonemptiness of the actual mixed-action open (12), for every required block as the even auxiliary dimension grows. The counterexample above rules out one natural derivative-only strategy. No claim that all other strategies fail is made.

## Source binding

Paths are relative to the research unit. The first two source/review pairs were read completely and their hashes recomputed. The other two sources were read for the explicitly stated scope comparisons; their accepted proofs are not used in the direct derivation (7)--(15).

| Source or review | SHA-256 |
| --- | --- |
| `input/upstream/work/quintic36-two-spectator-criterion-and-linear-factor-obstruction-oct4.md` | `498081d14fbc5bb5cb50d8af5e1c0033a05762b08e3cd879f76b49bf28ad5e70` |
| `input/upstream/work/quintic36-two-spectator-and-linear-factor-full-fresh-review-20261004.md` | `75d9bcb84ab09e261dfa90e0f4093189f071c0213f2b4e1cf1510f4051cc7699` |
| `msg/derivative-auxiliary-family.md` | `7e5e6e82b0c7fbd4cbd6b4302ed19d26a8fdb8ecb1d47f57b6d4f0e13ac193ce` |
| `msg/derivative-auxiliary-family-review.md` | `9321fc44d2c31352ca07addca2d54b6b77a68eb643b35ce072f1d4ca7113db7b` |
| `msg/one-quadratic-block-closure.md` | `94dd658abacb344757b5e60fed7117e0562cfb506b1c6fb3f8220c94c38c54ec` |
| `msg/bounded-primitive-block-injection.md` | `34a1901f58435e17dec06c052c5ab2f9ac1d789686c83ae33232bf1c68831226` |

The new statements have contributor checks only. An uninvolved whole-source review remains required before promoting them as accepted results.
