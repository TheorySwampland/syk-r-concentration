# The actual current-principal collision recursion

Date: 2026-10-28. Status: the weighted companion symbol and the balanced-current restricted Schur factorization below are proved. They concern associated-graded maps; the subprincipal actual recursion remains open. Independent review pending.

This note continues the frozen [actual source-support law](collision-state-support.md). Its principal result is a literal factorization on the complete five-column primary-height-two source: after balancing D current degree against C primitive index, the full principal Schur family is exactly its second-normal map. Consequently the actual coupled graph has a polynomial principal source lift of degree at most four. No exact kernel of the original family is inferred.

## The weighted companion symbol

Use the actual affine family $A(t)=A_0+\sum_{m=1}^{D}t^mA_m$, $D=q+1$, the fixed scalar-string old-image inverse U, and $Q=I-A_0U$. The frozen filtration satisfies $A_mS_r\subset T_{r+\min(m,2)}$. Let u and $q_0$ denote the degree-zero associated-graded maps of U and Q, and let

$$
a_1=\operatorname{gr}_1A_1,\qquad
a_2=\operatorname{gr}_2A_2.
$$

For the companion shifts $\sigma_j=\min(j,2)$, the exact transition is

$$
\mathcal R(x_0,\ldots,x_{D-1})
=\left(-U\sum_{m=1}^{D}A_mx_{m-1},x_0,\ldots,x_{D-2}\right).
$$

Its degree-one symbol is therefore

$$
\boxed{
\rho(x_0,x_1,x_2,\ldots)
=(-ua_1x_0-ua_2x_1,\ x_0,\ x_1,\ 0,\ldots).}
\tag{1}
$$

The principal output is $q_0(a_1x_0+a_2x_1)$. Terms $A_mx_{m-1}$ with $m\ge3$ have degree at most zero in the weighted companion filtration, because both their input shift and coefficient bound equal two. Companion shifts after the second have the same property. This proves that the largest current growth in that filtration is determined by the genuine first two coefficient matrices, with their actual source constraints and U correction retained.

Equivalently, the degree-n part of the nth old-image Schur coefficient comes from the actual quadratic principal family $a_0+s a_1+s^2a_2$. If $e_0=I$, $e_{-1}=0$, its canonical source coefficients obey

$$
e_n=-ua_1e_{n-1}-ua_2e_{n-2},
\qquad
s_n=q_0(a_1e_{n-1}+a_2e_{n-2}).
\tag{2}
$$

This is an exact associated-graded recurrence, not yet a factorization through the complete second normal. In the original filtration the three graph components have grades zero, one and two. Their common second-normal target has grade two: its D², CD and C² contractions therefore have respective current increments two, one and zero. The complete graph cancellation is inhomogeneous in this filtration. Identifying $s_2$ with the whole $\Phi_q$ would discard two of its three coupled terms.

## Balanced current degree

Keep the actual local-current filtration $\mathcal J_r(Z)$ for $Z\subset K_3(w)$, as defined in the source-support note. On each fixed C primitive index i, introduce the balanced filtration

$$
\boxed{
\mathcal F_r=\{\text{D field in }\mathcal J_{r+i}(Z)
\text{ on C primitive index }i\}.}
\tag{3}
$$

The direct sum over the actual source or target indices is understood, and negative current levels are zero. Thus the balanced degree is D current degree minus C primitive index. The old map, U and Q preserve (3), including all scalar string copies. Their split kernel/image decomposition remains split on associated gradeds.

For every actual Taylor coefficient,

$$
A_m\mathcal F_rS\subset\mathcal F_{r+m}T.
\tag{4}
$$

Define $b_m=\operatorname{gr}^{\mathcal F}_mA_m$, including $b_0$, and retain the full principal family

$$
\mathcal A_\delta(t)=\sum_{m=0}^{D}t^mb_m.
\tag{5}
$$

Higher $b_m$ are not set to zero. The three actual graph components $c_\ell F_w^\ell z$, $\ell=0,1,2$, now all have balanced degree zero. Their complete C²/CD/D² second symbol has degree two.

## Identification of the actual principal coefficient

The following assertion identifies (4) at equality, rather than treating it as a generic filtered matrix.

**Principal coefficient lemma.** Consider a contribution to $b_m$ with C direction degree a and D direction degree b, where $a+b=m$. It lowers the C primitive index by exactly a, with primitive field contraction $F_C^a$. On the D field it is a homogeneous word of degree b in the three same-weight currents

$$
e=Z_w,\qquad h=H_w,\qquad f=F_w,
\tag{6}
$$

together with global D string operators and primitive projections, which preserve current degree. All scalar string factors are those of the actual shared H,G map.

**Proof.** A direction monomial of D degree b names at most b D sites. Its coefficient is symmetric on the unnamed sites, so, as a Boolean multiplier, it is a polynomial in Y and the named coordinate multipliers. If fewer than b sites occur, its local-current degree is below b. At degree b, every named weight occurs once and all b named coordinate multipliers must occur. Permutation equivariance makes their coefficient uniform over the named subsets. The resulting top multiplier is therefore a scalar multiple of $Z_w^b$, with global Y factors. Global lowering and raising operations turn its factors into the three currents (6), without increasing their number. The coefficient primitive projector and the common $\mathscr R$ construction are permutation equivariant, so this argument applies to every actual coefficient $H,fH,f^2H,G$.

The corresponding C operator has at most a local factors and can drop the C primitive index by at most a. Equality in (4) requires both the full D current increase b and the full C drop a. The maximal C primitive-lowering component of the degree-a weighted tensor is the ordinary primary contraction $F_C^a$, with its exact scalar string factor. This can be seen by moving global C lowerings through the highest weighted tensor $Z_v^a$: its extremal spin-a component has lowest component proportional to $F_C^a$. Components of smaller spin cannot drop the primitive index by a. Repeated-site moments and scalar direction traces use fewer local factors and are strictly subprincipal in (4).

Finally U acts only on the scalar string factor and preserves both primitive indices. Its primitive projections and raising/lowering operators preserve the same-weight word degree. Thus the lemma also holds along every true principal old-image correction. $\square$

In particular, a path beginning in $c_\ell F_w^\ell z$, of total Taylor order m and total C drop a, ends with

$$
\boxed{
i=\ell-a\ge0,\qquad
\text{same-weight D word degree}=\ell+(m-a)=m+i.}
\tag{7}
$$

Here $F_C^ac_\ell=c_i$ by the fixed normalized C chain. No new C primitive field is introduced at principal balanced degree. Formula (7) retains actual coefficient correlations; only its support, not its scalar values, is being simplified.

## Why cubic nilpotence is insufficient

Same-weight words need not reduce to global raising strings of $F_w^rz$ modulo lower current degree. A concrete trace survives. Put

$$
T_w=\pi_q^D Z_wF_w|_{P_q(T_D)},\qquad
M=F_{w^2},\qquad N=F_{w^3}.
$$

For $z\in K_3(w)$, write $d_1=F_wz$ and $d_0=F_w^2z$. The exact identities from the [source gauge](collision-source-gauge.md) are $Md_0=0$ and $H_wd_0=2Md_1$. The ordinary middle-degree projector gives

$$
T_wz=Z_wd_1-\frac Y2H_wd_1-\frac{Y^2}{6}d_0.
$$

The three terms have respective third F lowerings $-6Nd_0$, zero and $-2Nd_0$. Indeed $[F_w,Z_w]=H_{w^2}$, $[F_w,H_{w^2}]=-2N$, and $F_w^3Y^2d_0=12Nd_0$. Therefore

$$
\boxed{F_w^3T_wz=-8F_{w^3}F_w^2z.}
\tag{8}
$$

The right side is nonzero on the established rank-$2^{q-1}-q$ first-moment quotient of the graph bottom. Hence $T_w$ does not preserve $K_3(w)$. The spin-zero part of $\mathcal J_1(K_3)$ is exactly $K_3$, whereas $T_wz\in\mathcal J_2$. Thus (8) gives genuine degree-two spin-zero current classes. The actual odd-source block carrying this trace is proved in [the split-current source calculation](collision-current-gauge.md). No claim is made that its coefficient survives every coupled Schur cancellation.

## The harmonic principal module

The corrected finite statement is supplied by [the harmonic-current lemma](collision-current-harmonic.md). In the associated graded, the same-weight currents e,h,f commute. Since global D $\mathfrak{sl}_2$ preserves $\mathcal J_r$ and $F_w^3z=0$, the full harmonic-cubic orbit annihilates z. The resulting universal symbol quotient has the following degree/spin profile:

| D word degree | Possible D spin |
| --- | --- |
| 0 | 0 |
| 1 | 1 |
| 2 | $2\oplus0$ |
| 3 | 1 |
| 4 | 0 |
| At least 5 | Zero |

The actual associated-graded module on Z is a quotient of this module and may have additional relations. The profile is therefore a valid upper bound with the actual field relations retained. It includes the trace in (8), rather than suppressing it.

## Restricted Schur factorization

Assume $q\ge5$. Let $\mathcal H_2(Z)$ be the actual primary-height-two old-source space with the five available columns:

$$
\text{middle }c_0z;\qquad
\text{middle/highest }c_1F_wz;\qquad
\text{middle/highest }c_2F_w^2z,
\qquad z\in Z.
\tag{9}
$$

Independent allowed fields from Z may be used in these columns, subject to their actual field relations. This is an embedded source space, not five free independent symbolic copies. Every column satisfies the actual first-normal condition. At the only possible odd endpoint $q=5$, the C-degree-two field is at its D string bottom and is killed by $F_w$.

Let $u=\operatorname{gr}^{\mathcal F}U$ and $q_0=\operatorname{gr}^{\mathcal F}Q$. The complete principal Schur family is

$$
\mathcal S_\delta(t)
=q_0\Delta_\delta(t)
(I+u\Delta_\delta(t))^{-1}|_{\ker b_0},
\qquad
\Delta_\delta(t)=\sum_{m\ge1}t^mb_m.
\tag{10}
$$

**Theorem.** On (9),

$$
\boxed{
\mathcal S_\delta(t)|_{\mathcal H_2(Z)}
=t^2\Phi_{q,0}^{\mathrm{pr}},}
\tag{11}
$$

where $\Phi_{q,0}^{\mathrm{pr}}$ is the actual complete C²/CD/D² second-normal block at target C index zero, passed to balanced principal fields. All higher principal Schur coefficients vanish on this space.

**Proof.** For any $x_0\in\mathcal H_2(Z)$ form the canonical principal lift coefficients

$$
x_n=-u\sum_{m=1}^{\min(D,n)}b_mx_{n-m},
\qquad n\ge1,
\tag{12}
$$

with negative-index coefficients zero. This recursion is defined whether or not a cokernel output vanishes. It retains the actual old-image inverse and introduces no free old-kernel coordinate.

By the principal coefficient lemma, every order-n field with final C index i has same-weight D word degree $n+i$. The harmonic profile therefore gives the following possible nonzero target primitive pairs, after removing pairs whose total primitive degree is too large for any target row:

| Total order n | Possible $(\text{C index},\text{D spin})$ in the target | Old-cokernel status |
| --- | --- | --- |
| 1 | $(0,1),(1,2)$ | Filled by the old image |
| 2 | $(0,2),(0,0),(1,1)$ | Only $(0,2)$ can have old cokernel |
| 3 | $(0,1)$ | Filled by the old image |
| 4 | $(0,0)$ | Filled by the old image |
| At least 5 | None | Zero |

To justify the clipping, a pair of total primitive index at least $q+1$ has maximum total degree at most $2q-1$, while every target row has degree at least $2q$. It is absent. The surviving pairs of total primitive index $q-1$ in the table have four source and four target scalar coordinates and no base kernel, by the saved complete base classification; hence their old blocks are onto. The pairs $(0,0)$ and $(1,1)$ in C-index/D-spin notation have total primitive index q. Their target consists of one bottom-row string coordinate, and their old maps fill it. This also follows from the same base classification: their respective source/kernel dimensions are $2/1$ and $3/2$.

At order two, the sole possible old cokernel is $(i_C,j_D)=(0,q-2)$, with capacities $(q,4)$. Its complete actual source-corrected value is exactly the saved C²/CD/D² block $\Phi_{q,0}$. The maximal contractions in its five columns are $F_w^2$, $F_CF_w$ and $F_C^2$, respectively. They all have balanced degree two. Repeated-site moments and changes from reciprocal to affine C coordinates are lower balanced degree, so they do not alter this principal block. No first-normal parity image is present in this target.

Thus the cokernel output of (12) is zero at order one, equal to $\Phi_{q,0}^{\mathrm{pr}}x_0$ at order two, and zero at every order at least three. For orders three and four it lies in the filled old blocks listed above. At order at least five every path has D word degree at least five, so its symbol is zero. This proves (11). $\square$

## Polynomial principal lift of the actual coupled graph

The actual graph coefficients from [the complete second-normal construction](second-normal-kernel.md) satisfy $\Phi_{q,0}\Gamma_q(z)=0$. They retain the fixed first columns of the genuine $(\mathrm{CD}\ \mathrm C^2)^{-1}\mathrm D^2$ inverse. Consequently (11) gives

$$
\boxed{
\mathcal A_\delta(t)
\left(\gamma+t x_1+t^2x_2+t^3x_3+t^4x_4\right)=0,
\qquad \gamma=\operatorname{gr}^{\mathcal F}\Gamma_q(z),}
\tag{13}
$$

where $x_1,\ldots,x_4$ are exactly (12). All subsequent canonical principal coefficients are zero. This is an exact polynomial source field for the full balanced-current principal family, including every $b_m$. It is valid for the whole coupled graph and not just a selected vector or a fixed coefficient-independent source.

The proof uses no uncontrolled kernel coordinates: the principal first-normal output is zero, the principal second output is the actual $\Phi$ cancellation, and every later possible output is old-image or zero. The source constraints remain those of the actual $E\oplus P_q$ because each correction uses u. In the original family, arbitrary old-kernel controls are still permitted and must be retained when studying the subprincipal remainder.

## Uniform reduction for a longer short string

The same argument gives a general principal reduction without another scalar calculation. Let $k\ge2$, $q\ge2k+1$, and

$$
Z\subset K_k(w)=\ker(F_w^k|P_q(T_D)).
$$

Take the actual middle/one-step-highest source ladder $c_\ell F_w^\ell z$, $0\le\ell\le k-1$, with the middle-only copy at $\ell=0$ and both copies thereafter. The C chain is normalized by $F_Cc_\ell=c_{\ell-1}$. All these source indices lie strictly before the parity boundary under the stated q bound. Call their actual field-valued source space $\mathcal H_{k-1}(Z)$.

The principal coefficient lemma and path identity (7) apply unchanged. The general harmonic-current theorem gives maximum D spin

$$
\min(d,2k-2-d)
\quad\text{in same-weight word degree }d,
$$

and zero in degrees above $2k-2$. Therefore the canonical principal source section on $\mathcal H_{k-1}(Z)$ has polynomial degree at most $2k-2$.

For a surviving old-cokernel output with C index i and D spin s, one must have $s-i\ge2$: total primitive index q or $q-1$ is already filled at these nonboundary C indices, and a larger total primitive index has no target. At total order m, equation (7) and the harmonic spin bound imply

$$
2\le s-i\le2k-2-m-2i,
\qquad\text{hence}\qquad
m\le2k-4-2i.
$$

Thus the exact restricted principal Schur family satisfies

$$
\boxed{
\deg_t\bigl(\mathcal S_\delta(t)|_{\mathcal H_{k-1}(Z)}\bigr)
\le2k-4,\qquad
\deg_t\bigl(E_\delta(t)|_{\mathcal H_{k-1}(Z)}\bigr)
\le2k-2.}
\tag{14}
$$

Here $E_\delta=(I+u\Delta_\delta)^{-1}$ is the same actual canonical old-image lift; these are identities on its restricted associated-graded source, not arbitrary polynomial-degree bounds. For $k=2$ the restricted principal Schur family is zero. For $k=3$ its only possible coefficient is the order-two block already identified in (11), with the sharper applicability $q\ge5$ proved above.

## What remains below the principal degree

Equation (13) does not lift automatically to an exact source field of $A(t)$. Repeated-site higher moments, parameter-degree/current-degree mismatches, and the negative-current transitions in the split-current calculation all occur below the balanced principal degree. The distinct-pole obstruction likewise prevents replacing those terms by a fixed same-weight nilpotence rule.

The completed result identifies the whole leading balanced-current recursion: on the five-column primary-height-two source, its only Schur obstruction is the already computed actual second normal. Every possible new detection of the coupled graph comes from lower balanced-current terms or their interaction with free old-kernel controls. A next closure theorem must describe those actual subprincipal modules and their shared-coefficient relations, rather than repeat the principal-height argument.

No finite model instance, numerical exterior rank, RESULT edit, or commit was used.
