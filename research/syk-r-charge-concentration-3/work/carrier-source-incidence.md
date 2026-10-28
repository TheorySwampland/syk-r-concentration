# Source incidence after the full carrier quotient

Date: 2026-10-28. Status: the ordered whole-source estimate and generic injection after every single decomposable carrier are proved. The remaining two-carrier near-containment strata are not excluded.

The actual base tensor gives two simultaneous bounds on each source stratum: one before carrier division and one after division. They remove every source whose evaluation image has insufficient overlap with the carrier sum. Any generic surviving kernel must have more than $3/8$ of its coefficient-evaluation image inside that carrier sum, and its projected evaluation rank must be smaller than the carrier dimension. This conclusion retains the full primitive carrier image and needs no replacement by an unprojected occupancy space.

The ordered refinement below sharpens the slope to $65/144$ and, together with the exact base evaluation minimum, proves that one actual base open has zero intersection with **every** single decomposable carrier image in all four coefficient slots. The all-degree universal-response criterion still requires two carriers.

## Setup

Use the actual base tensor from [zero-free-rank.md](zero-free-rank.md), with $s\ge2$,

$$
C:\mathcal B\otimes Z\longrightarrow T,
\qquad T=(\Lambda W/(L^s))_{4s},\qquad \dim W=6s+2.
$$

Its inherited invariant metrics satisfy

$$
G_Z=I,\qquad G_{\mathcal B}\le\alpha_s I,
\qquad G_T=\beta_s I,
$$

$$
\alpha_s<\frac14,\qquad
\beta_s=\frac{\dim Z}{\dim T}<\frac38,
\qquad \vartheta_s=\alpha_s+\beta_s<\frac58.
\tag{1}
$$

Fix the complete actual carrier sum

$$
V=\theta P_i+\eta P_j\subset T,
\qquad v=\dim V,
\tag{2}
$$

for two decomposable monomial coefficients as in [coupled-carrier-response.md](coupled-carrier-response.md). The theorem below in fact holds for any fixed subspace $V\subset T$; the carrier structure is needed for the still-missing refinement.

For $0\ne z\in Z$, let

$$
I_z=\{C_\gamma z:\gamma\in\mathcal B\},\qquad
r(z)=\dim I_z,\qquad
k(z)=\dim(I_z\cap V),\qquad
\rho(z)=r(z)-k(z).
\tag{3}
$$

Thus $\rho(z)$ is the exact evaluation rank of the actual quotient map $\gamma\mapsto C_\gamma z\bmod V$. No rank of a raw coordinate carrier is substituted for it.

## Two tangent estimates on the same stratum

Let $Y\subset Z\setminus\{0\}$ be a smooth piece of an affine rank stratum on which $r$ and $\rho$ are constant, and put $t=\dim Y$. The ordinary actual-tensor rank-stratum argument gives

$$
t\le\vartheta_s r.
\tag{4}
$$

The quotient rank yields an additional inequality:

$$
\boxed{t\le\vartheta_s\rho+\beta_s v.}
\tag{5}
$$

To prove (5), let

$$
K_z=\ker[\mathcal B\to T/V],
\qquad \operatorname{codim}_{\mathcal B}K_z=\rho.
$$

Since the quotient rank is constant along $Y$, coefficient-kernel vectors extend locally. Differentiation shows

$$
C(K_z,T_zY)\subseteq I_z+V.
\tag{6}
$$

The target space on the right has the exact dimension

$$
\dim(I_z+V)=r+v-k=\rho+v.
$$

The tensor component on coefficient kernel, source tangent, and target complement vanishes. Taking the corresponding projection trace with the actual Gram bounds (1) gives

$$
t\le\alpha_s\rho+\beta_s(\rho+v),
$$

which is (5). In particular, no source or coefficient normalization is changed after the carrier projection. A finite smooth algebraic stratification gives the same bound for every affine component.

Combining the two estimates,

$$
\boxed{
\dim Y\le\min\{\vartheta_s r,
\vartheta_s\rho+\beta_s v\}.}
\tag{7}
$$

This is stronger than applying either the unquotiented source estimate or the projected estimate alone.

## Incidence and the surviving rank profile

On the projectivization of such a conic source stratum, the equation

$$
C_\gamma z\in V
$$

imposes exactly $\rho$ linear conditions on the actual base coefficient $\gamma$. Equation (7) therefore gives the projected bad-locus codimension bound

$$
\boxed{
\operatorname{codim}\overline{\mathrm{Bad}_{r,\rho}}
\ge
\max\{\rho-\vartheta_s r+1,
(1-\vartheta_s)\rho-\beta_s v+1\}.}
\tag{8}
$$

Ranks have only finitely many possible values. Remove the proper closures certified by positive right sides in (8), and intersect with the inherited base-injection open. For every base in the resulting nonempty open, any nonzero kernel of $C_\gamma:Z\to T/V$ must lie in a source stratum satisfying

$$
\boxed{
k\ge(1-\vartheta_s)r+1,\qquad
\rho\le\frac{\beta_s v-1}{1-\vartheta_s}.}
\tag{9}
$$

If the second upper bound is negative, no such source exists and the projected base is injective. In the large carrier ranges it need not be negative.

Since $k\le v$, $\vartheta_s<5/8$, and $\alpha_s+2\beta_s<1$, equation (9) implies the simpler strict bounds

$$
\boxed{
k>\frac38r,\qquad
\rho<v,\qquad
r<\frac83v.}
\tag{10}
$$

Thus all high-evaluation-rank sources are removed, as are all source images with too little intersection with the actual carrier sum. This applies to the whole source, with no prescribed support or border-rank condition.

The surviving source cone is also small relative to the full exterior source. By (4) and (10), its affine dimension is less than

$$
\frac{\vartheta_s}{1-\vartheta_s}v<\frac53v.
\tag{11}
$$

For the two monomial carriers,

$$
v\le2\binom{4s+2}{2s},
$$

so the remaining cone has dimension below $\frac{10}{3}\binom{4s+2}{2s}$. This is exponentially smaller than the full source $Z$, whose dimension is $\binom{6s+4}{2s-1}$. It is nevertheless still exponential and cannot be replaced by a polynomial-dimensional parameter family without a further structural theorem.

For any finite spanning family of carrier pairs, the finitely many nonempty base opens just constructed can be intersected. The same actual base then obeys these profile restrictions for every chosen pair. The statement does not assert that their remaining cones are empty.

## Ordered refinement through the same quotient

Separate the first odd base channel from the other three. Write $Z=Z_1\oplus Z_2$ and $\mathcal B=\mathcal B_1\oplus\mathcal B_2$, with

$$
Z_1=E_{2s-1},\qquad Z_2=E_{2s-2}^{\oplus2}\oplus E_{2s-3}.
$$

These are independent source and coefficient blocks of the actual multiplication tensor. The inherited channel metrics give

$$
G_{Z_i}=I,\quad G_{\mathcal B_i}\le\alpha_i I,
\quad G_{T,i}=\beta_iI,
$$

$$
\alpha_1<\frac14,\qquad
\beta_1=\frac{2(s+1)}{3(4s+3)}\le\frac2{11},\qquad
\alpha_2\le\frac{11}{144},\qquad
\beta_1+\beta_2=\beta_s<\frac38.
$$

Define

$$
\Theta_s=\max\{\alpha_1+\beta_1,
\alpha_2+\beta_1+\beta_2\}.
$$

Then

$$
\boxed{\Theta_s<\max\left\{\frac{19}{44},\frac{65}{144}\right\}
=\frac{65}{144}<\frac12.}
\tag{12}
$$

The same ordering remains valid after projection by the complete carrier sum $V$. To see this, fix $z_2$ and let $\rho_2$ be its coefficient-evaluation rank in $T/V$. On a source fiber in $z_1$ with constant full projected rank $\rho$, the projection of the full coefficient kernel to $\mathcal B_1$ has exact codimension $\rho-\rho_2$. Its derivative pairs into $I_z+V$, of dimension $\rho+v$. The fiber dimension is therefore bounded by

$$
\alpha_1(\rho-\rho_2)+\beta_1(\rho+v).
$$

The projected rank-$\rho_2$ locus in $Z_2$ has dimension at most

$$
(\alpha_2+\beta_2)\rho_2+\beta_2v.
$$

Adding these expressions and using $0\le\rho_2\le\rho$ gives

$$
\boxed{\dim Y\le\Theta_s\rho+\beta_sv.}
\tag{13}
$$

Taking $V=0$ gives $\dim Y\le\Theta_s r$ on the unquotiented rank stratum. Thus (7)--(9) hold with $\Theta_s$ in place of $\vartheta_s$, without altering the base coefficient family or the carrier projection.

For a generic actual base, every surviving kernel after the fixed carrier sum satisfies the stronger bounds

$$
\boxed{
k>\frac{79}{144}r,\qquad
\rho<\frac{54}{79}v,\qquad
r<\frac{144}{79}v,\qquad
\dim(\text{remaining source cone})<\frac{65}{79}v.}
\tag{14}
$$

The two-carrier problem is therefore confined to source evaluation images with a majority of their dimension inside the actual carrier sum. The strict inequalities retain the incidence contribution of source projectivization.

## Full injection after one decomposable carrier

The companion [exact base extraction theorem](base-extraction-rank.md) proves the all-source minimum

$$
\operatorname{rank}(\gamma\mapsto C_\gamma z)\ge
R_s^{\rm ex}:=\binom{4s+3}{2s+1}-(4s+3)
\qquad(0\ne z\in Z).
\tag{15}
$$

It includes every primitive source level and every mixture, not only the decomposable highest vector. Put

$$
h_s=\binom{4s+2}{2s}.
$$

The same note proves the strict scalar inequality $R_s^{\rm ex}>2h_s$. For a single decomposable carrier $\theta\in E_{a_i}$, its image $V_\theta=\theta P_i$ has dimension at most $h_s$.

**Theorem.** For every $s\ge2$, one nonempty Zariski-open subset of actual base coefficients satisfies

$$
\boxed{
C_\gamma:Z\longrightarrow T/(\theta P_i)
\text{ injective for every nonzero decomposable }\theta\in E_{a_i},
\text{ in every slot }i.}
\tag{16}
$$

For a fixed carrier, the first ordered incidence bound gives

$$
\operatorname{codim}\mathrm{Bad}_\theta
\ge(1-\Theta_s)R_s^{\rm ex}-\dim V_\theta+1
>\frac7{72}h_s+1.
\tag{17}
$$

The projective parameter space for a decomposable coefficient of degree $a_i$ has dimension $a_i(N-a_i)\le8s^2+8s$. For every $s\ge3$,

$$
\frac7{72}h_s+1>8s^2+8s.
\tag{18}
$$

Indeed at $s=3$, $h_3=3003$ and the inequality is strict. The ratio $h_{s+1}/h_s$ is greater than three, while the ratio of the quadratic right sides is less than three. The factorial formula for $h_s$ gives this ratio immediately; for example its four factors are bounded below by $2,2,13/7,7/4$, with the first strict, already giving a ratio greater than thirteen for $s\ge2$.

At $s=2$ use the exact inherited first-channel values

$$
\alpha_1=\frac{91}{497},\qquad \beta_1=\frac2{11},
\qquad \beta_s=\frac{40}{143},\qquad
\alpha_2\le\frac{11}{144}.
$$

Both ordered thresholds are strictly below $3/8$. Since $R_2^{\rm ex}=451$ and $h_2=210$, the fixed-carrier bad locus has codimension greater than

$$
\frac58\,451-210+1=\frac{583}{8}>48,
$$

which exceeds the largest decomposable-carrier parameter dimension. These are endpoint inequalities in proved closed formulas; no exterior instance is assembled.

Incidence over the carrier Grassmannian now has dimension smaller than the actual base parameter space, uniformly in the carrier slot. Carrier-image ranks may be stratified if necessary; their bound $h_s$ is uniform. Taking the closure of the bad projection still leaves a proper closed subset. Intersect the four nonempty complements and the base-injection open. This proves (16) simultaneously for all decomposable carriers.

## Consequence for a full universal response

Let $L$ be an arbitrary coefficient-linear universal syzygy after the actual base quotient. For a decomposable coefficient $\theta$ in one slot,

$$
m(\theta,L\theta)\in C_\gamma Z\cap\theta P_i.
$$

The theorem forces

$$
\boxed{m(\theta,L\theta)=0\quad\text{in }T
\text{ for every single-slot decomposable }\theta.}
\tag{19}
$$

On each coefficient Grassmannian, the diagonal quadratic response therefore lies in its quadratic vanishing ideal. Polarization also kills a same-slot mixed response whenever the two coefficient points lie on a line contained in that Grassmannian.

Equation (19) does not kill arbitrary mixed coefficient pairs or cross-slot responses. In particular, the two-carrier criterion from the preceding note cannot be replaced by (16). A linear map may satisfy the decomposable diagonal identities while its full polarized response remains nonzero. The all-degree actual response problem is still the coupled two-carrier or equivalent relative-rigidity problem.

## Comparison with the central even argument

The successful [central-even injection](central-even-injection.md) and [central-even square](central-even-square.md) arguments have source parameter spaces of exterior degrees two and three. Their projective dimensions grow polynomially, while the exact Borel-fixed evaluation minima grow exponentially. A uniform minimum rank alone therefore dominates the whole source incidence in their stated ranges.

Here the unquotiented source has exponentially many parameters. Even after (11), the remaining near-contained cone can have dimension on the scale $16^s/\sqrt s$. The inherited minimum base evaluation bound is on the smaller scale $16^s/s^{5/2}$, and a carrier quotient can reduce that rank further. Therefore transplanting the central-even minimum-rank argument does not establish injection.

The companion exact base-extraction calculation can improve the unquotiented minimum and distinguish its primitive source levels. What is still needed here is a relation between the dimensions of those low-rank source strata and their actual intersection $I_z\cap V$. An assertion that low evaluation rank automatically implies low border rank would not supply that relation without proof.

## Role of the primitive star spectrum

The avoiding-star formulas in [primitive-star-compression.md](primitive-star-compression.md) describe the actual carrier orientation in each singleton sector. They can refine (6)--(7) if one proves how the weighted multiplication tensor distributes its coefficient energy across those spectral branches.

The present proof uses only the exact subspace $V$ and the original actual Gram operators. It remains valid even when an avoiding star projects onto an entire primitive sector, and it does not replace the carrier-range projector by a raw occupancy projector or by an averaged rank fraction. The near-contained strata in (9) are precisely where such uncontrolled replacements would matter.

No two-carrier overlap type has been shown here to force a nonzero intersection for generic base coefficients. The one-carrier theorem does not settle the two-carrier quotient. Its remaining obligation is a structural estimate on the strata in (14), preserving both carrier images and the actual primitive projection. This is the unresolved step needed to use the all-degree carrier criterion for the complete universal response.
