# Common degree-ten transgression

Date: 2026-10-06. Analytic source, awaiting fresh review. This note connects the three critical pairs $(q,N)=(5,25),(7,27),(9,29)$ through an exact symplectic quotient. It gives no new strong witness or RC range. No exterior matrix, rank trial, or accepted certificate replay was used.

## Common quotient

Write

$$
q=2a+1,\qquad a\in\{2,3,4\},\qquad
V=W\oplus\mathbb Cz,\qquad \dim W=2a+20.
$$

All exterior forms below are elements of the exterior algebra on the displayed vector space. Fix a symplectic element $L\in\Lambda^2W$, a volume functional $\int_W$, and the orientation $\int_V z\alpha=\int_W\alpha$. Put $E^j=\Lambda^jW$ and consider the actual coefficient family

$$
C=zL^a+P,\qquad P\in E^{2a+1}.
\tag{1}
$$

The symplectic Lefschetz map

$$
L^a:E^{10}\longrightarrow E^{10+2a}
\tag{2}
$$

is an isomorphism, since the half-dimension of $W$ is $10+a$. Let $T$ denote its inverse and define

$$
F_P(v)=T(Pv),\qquad
K_P(v)=P\,T(Pv),\qquad v\in E^9.
\tag{3}
$$

The symmetric form associated to this quadratic operator is

$$
S_P(v,w)=\int_W F_P(v)L^aF_P(w)
=\int_W K_P(v)w.
\tag{4}
$$

The equality follows from $L^aF_P(w)=Pw$ and the even degree ten of $F_P(v)$. Interchanging the two even factors in the first expression proves symmetry. The perfect pairing between $E^{11+2a}$ and $E^9$ gives $\operatorname{rad}S_P=\ker K_P$.

Unlike the earlier $p<q$ strong-seed problem, this radical contains an incoming boundary space. Its exact form is

$$
J_P=L^aE^{9-2a}+P E^{8-2a}\subset E^9.
\tag{5}
$$

There is a canonical isomorphism

$$
\boxed{
H_C^{10}\simeq\ker K_P/J_P
=\operatorname{rad}\overline S_P,
\qquad
\overline S_P\text{ on }E^9/J_P.
}
\tag{6}
$$

Here and below, the quotient form is induced by (4); the equality with its radical is an equality after the natural identification.

## Literal cycle and boundary

Write a degree-ten input as $u+zv$, with $u\in E^{10}$ and $v\in E^9$. Since $P$ and $z$ are odd,

$$
C(u+zv)=Pu+z(L^au-Pv).
\tag{7}
$$

Thus it is a cycle exactly when $u=F_P(v)$ and $K_P(v)=0$. Projection to $v$ is therefore an isomorphism from the cycle space to $\ker K_P$.

An incoming element has the form $\xi+z\eta$, where $\xi\in E^{9-2a}$ and $\eta\in E^{8-2a}$. Its boundary is

$$
C(\xi+z\eta)=P\xi+z(L^a\xi-P\eta).
\tag{8}
$$

The projected boundary space is exactly (5). Indeed,

$$
F_P(L^a\xi-P\eta)
=T(L^aP\xi)=P\xi,
$$

using $P^2=0$ and the fact that $P\xi$ has degree ten. Consequently $K_P$ kills every element of $J_P$, and (8) is the unique cycle lifting its projected element. This proves (6) with every incoming boundary retained. It also proves

$$
\dim J_P=\operatorname{rank}
(C\wedge-:\Lambda^{10-q}V\longrightarrow\Lambda^{10}V).
\tag{9}
$$

For comparison with a usual Schur matrix, the middle pairing $\int_V Cxy$ has leading block $(u,u')\mapsto\int_WL^auu'$ and cross term $-\int_WuPv'$. Its Schur complement is $-S_P$. The sign has no effect on the radical; (7) fixes it without relying on a matrix convention.

## Transgression and primitive module

Let

$$
R_a=\Lambda W/(L^a).
$$

Multiplication by the odd element $P$ makes $R_a$ a complex with differential of degree $q$. By (2), $R_a^{9+q}=R_a^{10+2a}=0$. Consequently

$$
\boxed{
H_P^9(R_a)
=\frac{E^9}{L^aE^{9-2a}+PE^{8-2a}}
=E^9/J_P.
}
\tag{10}
$$

The operator $K_P$ is the corresponding quadratic transgression: lift the product $Pv$ through the inverse in (2), then multiply that lift by $P$ again. Formula (6) says that critical exactness is precisely nondegeneracy of its symmetric pairing on the cohomology (10). This uses the actual coefficient $P$ twice, and does not replace the transgression by an arbitrary symmetric map.

Write $\mathcal P_L^r$ for the symplectic primitive space in degree $r$. Lefschetz decomposition gives

$$
R_a^9\simeq\bigoplus_{j=0}^{a-1}L^j\mathcal P_L^{9-2j}.
\tag{11}
$$

Thus the primitive orders in the three pre-boundary spaces are respectively

| $q$ | Primitive order in $R_a^9$ | Actual remaining boundary map |
| --- | --- | --- |
| $5$ | $9,7$ | $P:R_2^4\to R_2^9$ |
| $7$ | $9,7,5$ | $P:R_3^2\to R_3^9$ |
| $9$ | $9,7,5,3$ | $P:R_4^0\to R_4^9$ |

In the nonic row, the last image is the span of the actual class $[P]$; it is one-dimensional when $[P]\ne0$ and zero otherwise. This additional incoming term cannot be discarded. The dimension of each quotient (10) varies with this boundary map. No expected generic dimension is asserted for every member of the slice.

The primitive spaces here belong to different ambient dimensions; the table does not assert a canonical isomorphism or a rank-preserving map between rows. It identifies exactly what a comparison must handle: each increase of $q$ adds a primitive layer to the degree-nine source and changes its incoming map.

The coefficient decomposition is

$$
P=\sum_{h=0}^a L^{a-h}\rho_{2h+1},
\qquad \rho_{2h+1}\in\mathcal P_L^{2h+1}.
\tag{12}
$$

The linear primitive term is an exact shear freedom. Replacing $P$ by $P+L^a\ell$, with $\ell\in W$, leaves both $J_P$ and $K_P$ unchanged. To check the latter directly, $F_{P+L^a\ell}(v)=F_P(v)+\ell v$, and the additional terms in $K$ are

$$
P\ell v+L^a\ell F_P(v)+L^a\ell^2v
=P\ell v+\ell Pv=0.
\tag{13}
$$

Thus the effective coefficient freedom consists of primitive orders $3,5,\ldots,q$.

## Necessary top primitive component

If $\rho_q=0$ in (12), then

$$
C=L\kappa_{q-2},\qquad
\kappa_{q-2}=zL^{a-1}
+\sum_{h=0}^{a-1}L^{a-h-1}\rho_{2h+1}\ne0.
\tag{14}
$$

The nonzero $z$-component proves the last assertion. Since $q-2$ is odd, $\kappa_{q-2}^2=0$, so

$$
\kappa_{q-2}\Lambda^{12-q}V
\subseteq\ker(C:\Lambda^{10}V\to\Lambda^{10+q}V).
\tag{15}
$$

For any nonzero $d$-form $\kappa$ and $d\le10$, its degree-ten product space has dimension at least $\binom{N-d}{10-d}$. Fix a nonzero coefficient with support $I$ of size $d$; choose input columns $J\subset V\setminus I$ of size $10-d$ and output rows $I\cup J$. If another column $J'$ contributes to that row, $J'\subseteq I\cup J$ and $J'\cap I=\varnothing$ force $J'=J$. This is a diagonal minor with nonzero diagonal, proving the bound.

Here $N-(q-2)=22$ in all three cases. Subtracting an upper bound for the entire incoming boundary space therefore gives the following unconditional bounds within (14):

| $(q,N)$ | Cycle lower bound | Incoming rank upper bound | $\dim H_C^{10}$ lower bound |
| --- | --- | --- | --- |
| $(5,25)$ | $\binom{22}{7}=170544$ | $\binom{25}{5}-1=53129$ | $117415$ |
| $(7,27)$ | $\binom{22}{5}=26334$ | $\binom{27}{3}=2925$ | $23409$ |
| $(9,29)$ | $\binom{22}{3}=1540$ | $29$ | $1511$ |

For $q=5$, the improvement by one uses the nonzero incoming kernel vector $C\in\Lambda^5V$, since $C^2=0$. No row assumes that its incoming upper bound is attained. Hence a nonzero highest primitive component $\rho_q$ is necessary for degree-ten exactness in this fixed symplectic slice. It is not asserted sufficient.

This gives a concrete obstruction to a degree-raising construction based only on multiplication by another symplectic factor: it stays within the factored family (14), and its excess cycles survive after all incoming boundaries are removed.

## Power specialization

The reviewed four-form-power question concerned a range with $p<q$. At the present parameters $p=10>q$, the full middle pairing of an inverse twenty-form necessarily has incoming radical, and its quotient rank is the relevant target.

Even that quotient fails for the special covariant family

$$
\Theta=\omega^2+z\tau_3,\qquad
\Theta^5=\omega^{10}+5z\omega^8\tau_3,
\tag{16}
$$

where $\omega$ is symplectic on the $2a+20$ dimensional old space. Here $z$ denotes the extra covector, and symplectic identification converts the volume dual back to the exterior algebra used above. To see the factor explicitly, write $\tau_3=\rho_3+\omega\ell$ and use $\mathrm{vol}_W=\omega^{10+a}/(10+a)!$. The symplectic star formula on a primitive $\rho_r$ is

$$
\mathcal F(\omega^b\rho_r)
=(-1)^{r(r-1)/2}
\frac{b!}{(10+a-r-b)!}\,
\omega^{10+a-r-b}\rho_r.
$$

With the volume-dual sign convention from the reviewed source, the odd dual of (16) is

$$
\widetilde C
=\omega^{a-1}\left(
\frac{10!}{a!}z\omega
+\frac{5\cdot8!}{(a-1)!}\rho_3
-\frac{5\cdot9!}{a!}\omega\ell
\right).
\tag{17}
$$

All factorials are defined for $a=2,3,4$. Its cubic factor is nonzero. The same diagonal-minor argument, now with $d=3$, and the same incoming upper bounds give

$$
\dim H_{\widetilde C}^{10}\ge
117415,\quad343179,\quad657771
$$

at the three respective pairs. This is an obstruction to the symplectic-horizontal family (16), not to unrestricted four-form powers or unrestricted odd coefficients.

## Archive relation and scope

The accepted [strong-odd Schur source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md) and [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) already establish the Lefschetz-Gram mechanism and a low-primitive factor obstruction in their $p<q$ setting. The accepted [primary Lefschetz compression](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-primary-lefschetz-compression.md) and [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-primary-lefschetz-compression-independent-review.md) already emphasize that actual principal boundary subspaces must be divided out. The current [odd symplectic calculation](odd-symplectic-seed-schur.md) and [review](odd-symplectic-seed-review.md) extend the earlier contraction calculation in another $p<q$ range. All six sources were read; their reductions are not claimed as new here.

The added result is the common $p=10$, $q<p$ formulation (6)–(11), including the full incoming space, its exact shear invariance, and the explicit cohomology obstruction after subtracting incoming rank. The power calculation (17) applies the same reviewed star identity at the present parameters; it does not import a full-rank statement from the earlier parameter range.

For source binding, the three analytic sources above have respective SHA-256 hashes `0ab8f9d036e145a560d6daaf408a2ab3c9ade005a072712e5408c135ff780e13`, `1484a12ca882ca94726cdd6e67c02af8b0bbca5733dc92603a32c7fd47bdd2cf`, and `b1be3a6cd78a469707ebdca472e7cece4b37b600cf96b78753fd5bd380b1213c`. Their cited reviews have respective hashes `aaa30c186ffe43f790db9d85f7839b75c86c5647022d524c30485e3322967bcf`, `2ec241ae583d39466725b2de4bbed56bd5d227624c040234814430756b644808`, and `ec5f7fd0cc57ffb1d61340fc5368cd29267ff710a6c86fdf68e7bc24fefcf7c0`.

The note proves no nondegenerate transgression and no comparison theorem transferring a witness between the three rows. Degree-ten exactness is only the endpoint part of a strong-bottom-eleven assertion unless the other lower-degree vanishing premises are separately supplied. Degree ten is a permitted closed GCW endpoint here, so the displayed special-family cohomology does not refute RC or GCW.

## Conditional strong implication

Those other vanishing premises are available generically in the full coefficient spaces at the three present pairs. The separate analytic premise audit by `p10_boundary_audit` read each complete source/review pair and supplied the following accepted GCW bindings; their hashes were also checked for this note.

| Pair | Accepted generic support | Complete source and review |
| --- | --- | --- |
| $(5,25)$ | $[10,15]$ | [Quintic inheritance](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) |
| $(7,27)$ | $[10,17]$ | [Septic second boundary](septic-second-boundary-concentration.md), [review](septic-second-boundary-review.md) |
| $(9,29)$ | $[10,19]$ | [Nonic first boundary](q9-first-boundary.md), [review](q9-first-boundary-review.md) |

The source/review SHA-256 pairs in table order are:

* Quintic: `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` and `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8`.
* Septic: `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026` and `7a451d491d450e913c0f292a4e1ce1f896a6005e58a296078d3dd7c1f2a343f8`.
* Nonic: `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` and `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4`.

Therefore an actual witness for nondegeneracy of $\overline S_P$ at any row would prove a nonempty full-space open with $H_C^{10}=0$: the sum of the incoming and outgoing ranks is lower semicontinuous and is always at most $\dim\Lambda^{10}V$. Intersecting this vanishing open with the independently nonempty accepted GCW open is valid in the full irreducible coefficient space. Exterior duality removes degree $q+10$ as well, giving strong support $[11,q+9]$. This does not presume that the prescribed symplectic slice itself meets the GCW open. The necessary endpoint witness remains unproved.
