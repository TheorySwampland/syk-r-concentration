# Paired symmetry and the actual suspension quotient

Date: 2026-10-08. Author: Lacia, `/root`. The dihedral calculation was supplied by `/root/global_exterior_mechanism_reset` and its contributor; `/root/linear_u_koszul_construction` supplied the suspension quotient and normal-form arguments. Root checked the complete derivations below. Status: a bounded continuation, not a concentration theorem. The Markdown style skill was applied.

## Archive identification

The local matrix in the [preceding occupancy note](paired-higher-occupancy-gap.md) is, at its square boundary, multiplication by $L^d$ and a degree-$d$ coefficient $G$ from two copies of $R_{d-1}$ to $R_{2d-1}$, where

$$
R=\mathbb C[z_1,\ldots,z_{3d-1}]/(z_i^2),\qquad L=\sum_i z_i.
$$

The [archived Gaudin and Gröbner source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/gaudin-mixed-pencil.md) already reduces this exact question to a sufficient determinant in a ballot monomial quotient. Its Section 3 and [coefficient record](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/ballot-product-certificates.json) report integer witnesses, certified there modulo $32003$, for $d=2,3,4$, of sizes $5,28,165$. The source's flat-degeneration argument gives the corresponding joint ranks $10,56,330$ in the original pair algebra. Thus the first higher-occupancy cases $r=d-1=2,3$ already have source-reported nonpower constructions. They should not be presented as newly untested cases.

Root and the contributor read that source; these old certificates were not replayed or subjected to a new complete acceptance review. The [ballot applicability audit](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/ballot-mixed-lefschetz-audit.md) also already identifies the full polar term in the final-coloop recursion and the failure of the repeated-power perturbation shortcut. The uniform arbitrary-coefficient determinant remains the missing statement. The [new arbitrary-multiplier continuation](ballot-arbitrary-multiplier.md) treats that distinction explicitly.

## Dihedral symmetry forces a higher-block defect

For eight pair variables, every cubic $G$ invariant under the dihedral group of order sixteen satisfies

$$
\operatorname{rank}\bigl[\mu_{L^3},\mu_G\bigr]:R_2\oplus R_2\longrightarrow R_5
\ \le49<56.
\tag{1}
$$

This is a statement about the entire invariant coefficient family. Let $\rho(i)=i+1$ and $\sigma(i)=-i$ on $\mathbb Z/8\mathbb Z$. Both multiplication operators commute with $\rho,\sigma$. There is no exterior sign in this representation: the pair variables commute.

The two-subsets have three rotation orbits of length eight, from distances one, two, and three, and one orbit of length four, from the diameters. Hence the $\zeta^k$ eigenspace of $R_2$, with $\zeta=e^{2\pi i/8}$, has dimension four for even $k$ and three for odd $k$. Complementation identifies $R_5$ with the three-subset representation. Every three-subset has a full orbit of length eight, so each rotation eigenspace of $R_5$ has dimension seven. Rotation alone therefore bounds the joint rank by $52$.

Reflection improves the bound on the real rotation characters. The permutation $\sigma\rho^j$ has two fixed sites and three transpositions for even $j$, and four transpositions for odd $j$. It fixes four two-subsets in either case. It fixes six five-subsets for even $j$, and none for odd $j$. For $\epsilon=\pm1$, the projector formula is

$$
\operatorname{tr}(\sigma|V_\epsilon)
=\frac18\sum_{j=0}^7\epsilon^{-j}\operatorname{tr}(\sigma\rho^j|V).
$$

It gives reflection traces $4,0$ on the two real eigenspaces of $R_2$, and trace $3$ on each real eigenspace of $R_5$. Their reflection multiplicities and the resulting bounds are

| Rotation eigenvalue | $R_2$ reflection multiplicity $(+,-)$ | $R_5$ reflection multiplicity $(+,-)$ | Joint rank bound |
| --- | --- | --- | --- |
| $+1$ | $(4,0)$ | $(5,2)$ | $5$ |
| $-1$ | $(2,2)$ | $(5,2)$ | $6$ |

For the three nonreal conjugate pairs $k=1,2,3$, reflection exchanges the two eigenspaces. Their joint rank bounds are respectively $12,14,12$. Adding gives $5+6+12+14+12=49$, proving (1).

In particular, the cyclic-interval cubic $G=\sum_i z_i z_{i+1}z_{i+2}$ cannot generalize the five-cycle construction. This exclusion does not apply to arbitrary cubics; the archived nonpower witnesses are compatible with it.

## The quotient needed beyond raw injection

Let $W$ have dimension $2n$, let $q=2d+1$ with $d\ge1$ and $n\ge d+1$, and put $p=n-d$. Fix a nondegenerate $\omega\in\Lambda^2W$, set $A=\omega^d$, and consider the actual form

$$
C=D+tH+fA,
\qquad D\in E^q,\quad H\in E^{q-1},\quad E^j=\Lambda^jW.
\tag{2}
$$

Exterior powers outside their range are zero. Write all auxiliary factors on the left. For $x=a+tb+fc+tfe$ in degree $p$, literal multiplication gives

$$
Cx=Da+t(Ha-Db)+f(Aa-Dc)+tf(Hc-Ab+De).
\tag{3}
$$

The degrees of $a,b,c,e$ are $p,p-1,p-1,p-2$. Symplectic Lefschetz makes $A_p:E^p\to E^{p+2d}$ an isomorphism because $2n=2p+2d$. Set $T=A_p^{-1}\mu_D:E^{p-1}\to E^p$. Eliminating $a=Tc$ identifies the raw kernel with

$$
\mathcal R_p=\{(b,c,e):DTc=0,\ HTc-Db=0,\ Hc-Ab+De=0\}.
\tag{4}
$$

The actual incoming image must still be removed. If $a_0+tb_0+fc_0+tfe_0$ has degree $p-q$, its reduced boundary is

$$
(Ha_0-Db_0,\ Aa_0-Dc_0,\ Hc_0-Ab_0+De_0).
\tag{5}
$$

Let $\mathcal B_p$ be the image of this single map. Since $D^2=0$ and $AD=DA$, one has $T(Aa_0-Dc_0)=Da_0$. Thus no component of an incoming boundary was lost, and

$$
H_C^p\cong\mathcal R_p/\mathcal B_p.
\tag{6}
$$

At $p<q$, there is no incoming map, so raw injectivity is the relevant condition. At $p\ge q$, that condition is impossible for a nonzero $C$: already $C\wedge E^{p-q}$ supplies mandatory kernel vectors. At fixed $q$, $d$ is fixed and $p$ grows with the dimension. The local direct-separation condition $d\ge r+1$ therefore eventually fails. Neither this dimension failure nor the reduction (6) decides the actual quotient. A cofinal proof must establish $\mathcal R_p=\mathcal B_p$ with the same coefficients.

Up to fixed nonzero scalars and signs, volume duality identifies (2), with paired $H$, with the inverse-form suspension $t\omega^p+f\eta+tf\gamma$ used in the [archived construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/short-complex-symplectic-constructions.md). The free old coefficient $D$ is precisely the dual of its remaining $\gamma$ coefficient.

## Cubic calibration

For $d=1$, the family (2) with $H=\sum_i\lambda_i x_i y_i$ is dense up to coordinate changes. This is a normal-form assertion, proved as follows.

Fix a nonzero covector $\alpha$ on a $(2n+2)$-dimensional $V$ and put $K=\ker\alpha$, of dimension $2n+1$. Choose $f$ with $\alpha(f)=1$. A cubic has the form $C=fA+B$, with $A=\iota_\alpha C\in\Lambda^2K$ and $B\in\Lambda^3K$. On the nonempty open where $A$ has rank $2n$, its support is a $2n$-dimensional space $W\subset K$. Choose $t$ complementing $W$, write $B=D+tH$, and normalize $A=\omega$.

For generic $H$, the degree-$n$ polynomial $\operatorname{Pf}(H-\lambda A)/\operatorname{Pf}(A)$ has distinct nonzero roots. This open is nonempty by the diagonal example. The endomorphism $HA^{-1}$ is self-adjoint for the symplectic form $A^{-1}$. Its generalized eigenspaces are orthogonal, nondegenerate, and two-dimensional. On a two-dimensional symplectic space every such self-adjoint endomorphism is scalar. Consequently the endomorphism is semisimple and a Darboux basis gives $H=\sum_i\lambda_i x_i y_i$.

Changing $t$ by a vector of $W$ changes only $D$; scaling $t$ scales $H$. Thus the distinct-root condition defines a coefficient open on rank-$A$ charts. This proves dominance of the coordinate saturation of the stated family. Intersecting with the independently accepted all-dimensional cubic GCW open then gives a GCW open in the family itself. This imports the existing cubic theorem rather than proving it again.

For example, at $n=4,p=3,N=10$, the $r=1$ local separation block has six rows and eight columns, hence at least two relations. Nevertheless the complete generic kernel in degree three is exactly the incoming line $\mathbb CC$, by cubic GCW. The remaining coefficient removes actual excess relations. Local dimension failure is therefore neither an automatic global obstruction nor an identification of all local relations with incoming boundaries.

## Why cubic dominance does not extend to higher order

For $d\ge2$ and $n\ge d+1$, even the larger family of forms with some power contraction has positive codimension. Put $m=2n+1$. For fixed $[\alpha]\in\mathbb P(V^*)$, contraction onto $\Lambda^{2d}(\ker\alpha)$ is surjective and has kernel dimension $\binom m q$. The closure of the power image $\{\omega^d:\omega\in\Lambda^2(\ker\alpha)\}$ has dimension at most $\binom m2$. This image is a cone, so its membership does not depend on the representative of $[\alpha]$.

The incidence over $\mathbb P(V^*)$, whose dimension is $m$, therefore bounds the codimension of the coordinate-saturated power-contraction family below by

$$
\binom m{2d}-\binom m2-m
\ \ge\binom m3-\binom m2-m
=\frac{m(m^2-6m-1)}6>0.
\tag{7}
$$

Here $m\ge7$ and $4\le2d\le m-3$, so binomial symmetry and unimodality justify the inequality. The estimate permits every bivector, including degenerate ones, and thus applies to (2) as well. It proves only non-dominance. A proper coefficient family can still contain GCW witnesses, so (7) is not a concentration obstruction.

The [critical-power inheritance result](pair-primary-power-inheritance.md) gives a separate actual-cohomology restriction for this architecture. Neither its bound, (1), nor (7) supplies a universal refutation or a cofinal construction. The full fixed RC target and its accepted parameter coverage remain unchanged.
