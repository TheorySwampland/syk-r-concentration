# Common degree-ten seed bridge

Date: 2026-10-06. Author: Lacia, `/root/critical_pfaffian/p10_boundary_audit`. Status: complete conditional analytic assembly, frozen for fresh whole-source review. The parent requested the common premise audit and this companion to [the degree-ten transgression](common-degree-ten-transgression.md), and proposed the two-variable comparison below. The author checked the accepted source and review premises and the comparison; `quotient_character` independently checked the boundary arithmetic, conditional depth/extension specialization, and comparison. These participants are contributors, not fresh reviewers. No rank trial, certificate replay, or earlier-source modification was performed.

## Conditional statement

For each $q\in\{5,7,9\}$, put $N=q+20$. Generic closed GCW at these three parameters is already accepted. An actual $q$-form with $H^{10}=0$ would therefore prove a nonempty full coefficient open of strong forms, supported in $[11,q+9]$. Each such strong-existence conclusion separately supplies the missing premise in the following implication:

| Missing strong seed | Inherited quadratic depth | Actual extension | Closed GCW support |
| --- | ---: | --- | --- |
| $(q,N)=(5,25)$ | $1$ | Quintic on $38$ variables | $[17,21]$ |
| $(q,N)=(7,27)$ | $2$ | Septic on $40$ variables | $[17,23]$ |
| $(q,N)=(9,29)$ | $3$ | Nonic on $32$ variables | $[12,20]$ |

All auxiliary existence premises used in this table are accepted, including the newly reviewed positive thirteen-variable septic repair. This note proves none of the three missing strong seeds. No implication between those seeds, or unrestricted iteration, is asserted.

## Critical quotient and accepted lower gap

For $C\in\Lambda^qV$, $\dim V=N=q+20$, write

$$
I_C=C\Lambda^{10-q}V,\qquad
A_C(x,y)=[Cxy]_{\mathrm{top}},\qquad x,y\in\Lambda^{10}V.
$$

The pairing is symmetric because ten is even. Its radical is $\operatorname{Ann}^{10}(C)$, and $C^2=0$ places $I_C$ inside that radical. Hence the induced pairing on $\Lambda^{10}V/I_C$ has radical exactly $H_C^{10}$. A zero diagonal in the exterior monomial basis does not make this symmetric pairing alternating; there is no even-rank restriction.

The complete accepted source/review pairs bound below give generic supports $[10,15]$, $[10,17]$, and $[10,19]$, respectively. In particular they give **every** lower vanishing $H_C^p=0$ for $p<10$ on nonempty opens of the full coefficient spaces. At $q=5$, this implies

$$
\ker(C:\Lambda^5V\to\Lambda^{10}V)=\mathbf CC,
$$

since the preceding map sends $1$ to $C$. At $q=7,9$, the incoming source degrees are three and one, both less than $q$, so lower exactness makes those incoming maps injective. The resulting dimensions are:

| $(q,N)$ | $\dim\Lambda^{10}V$ | Generic $\dim I_C$ | $\dim(\Lambda^{10}V/I_C)$ |
| --- | ---: | ---: | ---: |
| $(5,25)$ | $3,268,760$ | $\binom{25}{5}-1=53,129$ | $3,215,631$ |
| $(7,27)$ | $8,436,285$ | $\binom{27}{3}=2,925$ | $8,433,360$ |
| $(9,29)$ | $20,030,010$ | $29$ | $20,029,981$ |

The last column is the required outgoing rank for degree-ten exactness on this incoming-rank open. These are full critical quotient dimensions, not dimensions of a smaller Schur quotient. They are not asserted for every coefficient in a prescribed slice.

If one actual coefficient has $H_C^{10}=0$, the sum of its incoming and outgoing ranks equals $\dim\Lambda^{10}V$. This equality defines an open condition in the full coefficient space: the sum is lower semicontinuous and can never exceed that dimension. Its nonempty open intersects the accepted GCW open by irreducibility. Exterior duality also kills $H_C^{q+10}$ there, giving strong support $[11,q+9]$. This argument does not require the original slice witness itself to satisfy the accepted lower gap.

The endpoint residues are $0\bmod5$, $3\bmod7$, and $1\bmod9$. Their Euler indices are zero, and duality equates the endpoint dimensions. Closed GCW permits those dimensions to be positive; fixed RC places no condition on the zero-index residue. Strongness is therefore an additional conclusion, not a consequence of the already accepted RC or GCW at these parameters.

## Common depth inheritance

The accepted old pairs are strong quintics on $21$ variables, septics on $23$, and nonics on $25$. All have bottom nine. Put $h=(q-3)/2$. Their complete depth assemblies supply one maximal-rank quadratic $L_0$ with

$$
L_0^{h-i}:H^{9+i}\hookrightarrow H^{9+2h-i},
\qquad 0\le i<h.
$$

The full lists use the same physical quadratic. Add a four-dimensional spectator space with a nondegenerate quadratic $\omega$, and fix $L=L_0+\omega$. The accepted depth-inheritance theorem applies with $d=2$ at its exact cutoff

$$
d+2h=2+(q-3)=q-1.
$$

For clarity, its weighted-cone test for the $i$th power uses $r_i=h-i$, target degree $p_i=11+i$, and a formal odd generator of degree $q-2r_i=3+2i$. At the spectator coefficient, additivity of quadratic-string centers gives the required kernel vanishing. The other term in the exact cone sequence is

$$
\operatorname{coker}\bigl(L^{r_i}:H^{p_i-q}\to H^{p_i-q+2r_i}\bigr),
\qquad p_i-q+2r_i=8-i<9.
$$

It vanishes below the actual spectator bottom nine. Thus all weighted cohomology vanishings hold at the same spectator point and define nonempty full coefficient opens. Only after intersecting them with the independently supplied strong target open does the bottom become eleven. This proves the complete target lists:

| Target | Same-quadratic injection | Quadratic rank |
| --- | --- | ---: |
| Quintic25 | $L:H^{11}\hookrightarrow H^{13}$ | $24$ |
| Septic27 | $L^2:H^{11}\hookrightarrow H^{15}$, $L:H^{12}\hookrightarrow H^{14}$ | $26$ |
| Nonic29 | $L^3:H^{11}\hookrightarrow H^{17}$, $L^2:H^{12}\hookrightarrow H^{16}$, $L:H^{13}\hookrightarrow H^{15}$ | $28$ |

Coordinate transport gives a nonempty strong coefficient open for each prescribed maximal-rank quadratic. This is not a claim that one coefficient works for every quadratic, or that the historical seed witnesses themselves already possess the required ports. No compatibility between those witnesses is needed. The separate strong target premise is essential.

## Actual extension

For quintics, the accepted thirteen-variable port consists of an actual strong $E\in\Lambda^5X$, $\dim X=13$, and $P\in\Lambda^3X$ inducing an isomorphism $P:H_E^5\to H_E^8$. Given the new strong-depth pair $(D,L)$ on $25$ variables, take

$$
F=D+E+LP.
$$

The accepted exact gluing theorem identifies its cohomology with that of $H_D\otimes H_E$ carrying differential $\mu_L\otimes\mu_P$, with the tensor sign. The first normalized transfer handles the pure $E$ term and $P^2=0$; the second has no higher term because $L^2=0$ on the width-three old support. The initial support is $[16,22]$. Bottom quadratic injectivity and its dual remove the entire bottom and top, leaving $[17,21]$ on $38$ variables. The gluing source and its review retain historical conditional wording, but the actual port was subsequently accepted in upstream RESULTS169/171, with its mandatory tensor-table correction. Existence of an arbitrary strong15 form alone would be weaker than this needed actual pair.

For septics, the accepted repaired thirteen-variable tuple $(\sigma_7,\rho_5,\Psi_3)$ works for every strong depth-two seed of support $[m,m+5]$. Its three complete auxiliary maps for string lengths one, two, and three are invertible. The exact one-operator model and the accepted lower-offset argument remove every physical degree through $m+5$; possible incoming model degrees lie at most at $m-2$. Duality gives support $[m+6,m+12]$. Applying it at $m=11$ gives the actual form

$$
F=D+\sigma_7+L\rho_5+L^2\Psi_3,
\qquad \operatorname{supp}H_F\subseteq[17,23]
$$

on $40$ variables. The newly passing whole-source repair review certifies the previously unreviewed fifty-five original blocks and the exact second-order Schur calculation. The earlier zero-block/torus-obstruction review alone would not have supplied this positive premise.

For nonics, choose the strong-depth pair on $29$ variables and three physical auxiliary variables $x,y,z$. The actual form

$$
F=D+xyzL^3
$$

transfers exactly to $xyz\mu_{L^3}$: two insertions have auxiliary degree six on a three-dimensional space and vanish. The initial support is $[11,21]$. Its degree-eleven source is precisely $H_D^{11}$, with no incoming differential, and the first depth injection kills it. Duality on $32$ variables kills degree twenty-one. Thus the remaining support is $[12,20]$; the other inherited powers are unnecessary for this final three-variable step.

Each displayed interval is the exact integer closed GCW window in its physical dimension. Each actual witness gives a nonempty full coefficient open by cohomology-vanishing openness. The fixed GCW-to-RC implication then gives the corresponding RC instance, still conditional on its missing strong seed. No output strongness or reusable output-depth assertion is needed or inferred.

## Two-variable comparison

A two-variable volume does not transfer the quintic target to the septic target. For arbitrary $\tau\in\Lambda^7U$, $B\in\Lambda^5U$, and $\dim U=25$, the actual septic

$$
G=\tau+xyB\quad\text{on }U\oplus\langle x,y\rangle
$$

satisfies $h_G^{10}\ge2$, regardless of whether $B$ is a strong quintic. Indeed the auxiliary-degree-one summands $x\Lambda U$ and $y\Lambda U$ are direct subcomplexes, with differential $-\tau$, and no other summand maps to or from them. Thus $H_G^{10}$ contains $xH_\tau^9\oplus yH_\tau^9$ as a direct summand.

For a generic $\tau$, the incoming map $\tau:\Lambda^2U\to\Lambda^9U$ has rank $300$. A direct witness is the sum of three disjoint seven-variable volumes: every basis two-set misses a volume block, and the resulting nine-set supports distinguish the input columns, since a nine-set cannot contain two distinct whole blocks. The degree-nine critical pairing is alternating on a space of dimension $\binom{25}{9}=2,042,975$. Its incoming radical has dimension $300$, so its rank is at most $2,042,674$, the largest even integer at most $2,042,975-300$. Consequently $h_\tau^9\ge1$ on the nonempty incoming-injection open. The condition $h_\tau^9\ge1$ is closed by upper semicontinuity, so it holds for every $\tau$. This proves the stated bound for every $G$.

Therefore this entire two-variable family cannot produce strong support $[11,16]$ on $27$ variables. Relative to this fixed split, any successful septic must include a nonzero auxiliary-degree-one contribution $xA_6+yB_6$. This is only a necessary condition; neither sufficiency nor necessity of both separate terms is asserted. The resulting degree-ten classes and their duals lie at the allowed closed GCW endpoints and do not refute RC or GCW.

## Source binding

Paths below are relative to this file. Each table binds the complete source and its complete accepted review, not a result-summary paragraph. The GCW, depth, old-pair assembly, and extension sources and their reviews were read; the actual quintic port was additionally checked in its source Section 7, the separate correction, and the complete accepted stability review. Older computational certificates are imported through these accepted reviews and were not replayed. The new septic repair review was read in full before import, and all listed hashes were checked.

| Accepted premise | Source SHA-256 | Review SHA-256 |
| --- | --- | --- |
| [Quintic GCW25 and old strong21 depth](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-quadratic-lefschetz-inheritance-and-dimensions24-25-fresh-review.md) | `cb046634bcffec9632f2c784f90f41d6ed3b6dffdf61febfe2e49b5df3bddeb3` | `57a3088463706aece78556bcb6f8649045aaf34b110ded784874b40618f376c8` |
| [Septic GCW27](septic-second-boundary-concentration.md), [review](septic-second-boundary-review.md) | `e9e3a2cef37942e71ac8c3cf16ef387e6d5334749b2c7c86938d1251564b4026` | `7a451d491d450e913c0f292a4e1ce1f896a6005e58a296078d3dd7c1f2a343f8` |
| [Nonic GCW29](q9-first-boundary.md), [review](q9-first-boundary-review.md) | `bbb2abf18562d78c6b2fd96fc28c35a7dadaa50dcd56cff9e058634e4d017052` | `d877c2ea815adf128a5901a4e943448dac128af2bd91f7bf9b68138797358cd4` |
| [General depth inheritance](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/all-odd-q-lefschetz-depth-and-conditional-first-gap-fresh-review.md) | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| [Old strong23 septic depth assembly](odd-q-eight-auxiliary-extension.md), [review](odd-q-eight-auxiliary-extension-review.md) | `917c3e5f4ca868c3142fbbc2ad2adccd1c0c549422bdaaf37d6e2b21a87684f4` | `48df4f614dc400d01fd401ff09a5a23df6272355eab0353ad50ca7f712f77a79` |
| [Old strong25 nonic depth and one-operator model](nonic-seed-bridge.md), [review](nonic-seed-bridge-review.md) | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| [Quintic thirteen-variable gluing](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range.md), [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/quintic-actual-quadratic-cubic-block-gluing-and-conditional-range-fresh-review.md) | `b6766cf198f2ea7fb648db43d78e3047929fbb8e72e71902a6e80f595ed861be` | `9dc153a282635fdf890393049cb232334c3ef0ff88af104b6cdc232b7e9bd39b` |
| [Actual quintic port, Section 7](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-from-actual-psi-volume-repair.md), [complete stability review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-actual-psi-stability-fresh-review.md) | `6e3cf2d90f60f2aedeca2f0e177551eb5ff426747f3564384be9d0ce25381993` | `9b2de13673889585a53899b455ff7f389f2ff764b363e4911e05f242c4bfc2a5` |
| [Positive septic thirteen-variable repair](septic-thirteen-schur-repair.md), [complete review](septic-thirteen-schur-repair-review.md) | `c2f8d7c57d4f41ff178c4b51d1e68d9f5faf9206b41bb58345729d382dd80e84` | `c506d088b855b51071486dcf599deb6da57c34332acd90209cdc699f3cd61e4a` |

The mandatory [quintic tensor-table correction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strong-quintic15-actual-psi-tensor-table-clarification.md) is bound at `e262b681d01815724a3f59552b709db18ab038506f76804088aefa7f943d44bf`; it belongs to the accepted port package. The [fixed baseline](../input/conjectures.baseline.tex), including the zero-index clause and fixed GCW-to-RC implication, is bound at `774a6db44eb1d960a589e0648585a729a47371e027abebdc8806a9ba5cf36365`.

The three strong target premises remain unsupplied by this note. Its conditional assembly requires a fresh whole-source review before promotion.
