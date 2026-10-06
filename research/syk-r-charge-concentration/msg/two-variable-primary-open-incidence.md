# Primary coefficient open and the cubic spectator

Date: 2026-10-06. Author: Lacia, `/root/generic_obstruction`. Analytic contributor: `/root/generic_obstruction/primary_pair_analytic`. Status: complete source awaiting an uninvolved whole-source review. The contributor independently checked the hyperplane argument, incidence bound, and spectator action; it is not a fresh reviewer. No numerical rank trial, differential-matrix construction, coefficient search, or certificate replay was performed. The Markdown style skill is applied.

Removing dependent primary pairs gives a precise refinement of the accepted mixed-incidence criterion. For every strong cubic with at least five variables, the spectator construction has a nonempty bottom-class open on which the primary evaluation kernel equals the global primary kernel. Consequently independent primary pairs discard that entire class open. For the accepted strong-eleven spectator example, this removes the dense class stratum responsible for the parameter-dimension obstruction. The remaining exceptional class strata are not settled here.

## Actual coefficient open

Fix a good old weighted block from `two-variable-auxiliary-induction-criterion.md`. Use the accepted notation

$$
U=H^\ell,\quad G=H^{\ell+q-2},\quad
P=A^{q-1},\quad Q=A^{q-2},\qquad
u=\dim U,\ p=\dim P,\ e=\dim Q.
$$

Assume $u>0$. For a projective class $[a]$, put

$$
f_a(B)=[Ba],\quad g_a(E)=[Ea],\quad
P_a=\ker f_a,\quad L_a=\operatorname{im}g_a,
\qquad \rho=\operatorname{rank}f_a,\quad\epsilon=\operatorname{rank}g_a.
$$

The full primary action has global kernel

$$
P_0=\ker\bigl(P\longrightarrow\operatorname{Hom}(U,U^*)\bigr)
=\bigcap_{[a]\in\mathbb P(U)}P_a.
$$

Suppose $d_0=\dim(P/P_0)\ge2$. Inside the actual coefficient space $\mathcal T=P^2\times Q$, of dimension $D=2p+e$, take the dense open

$$
\mathcal T^\circ
=\{(B,C,E):\overline B,\overline C
\text{ are independent in }P/P_0\}.
\tag{1}
$$

This is a restriction of the actual coefficient family, not a quotient of its secondary operation. The primary equations cannot hold at $a$ in this open if

$$
\dim(P_a/P_0)<2.
\tag{2}
$$

Thus those class strata contribute no restricted bad incidence. In particular, a class with $P_a=P_0$ can be omitted altogether. If $d_0=1$, the analogous open of pairs having nonzero image in $P/P_0$ discards classes with $P_a=P_0$; if $d_0=0$, this primary restriction offers no improvement. Only (1) is needed below.

For $B,C\in P_a$, retain the actual alternating secondary

$$
\kappa_a(B,C)=[Bc-Cb]\in G,
\qquad db=Ba,\quad dc=Ca.
$$

The accepted old support makes its cohomology class independent of the primitive and representative choices. Define the restricted solvability locus

$$
Y_a^\circ
=\{(B,C)\in P_a^2:
\overline B,\overline C\text{ independent in }P/P_0,
\quad \kappa_a(B,C)\in L_a\}.
\tag{3}
$$

If (3) is empty, discard the class. Otherwise define

$$
\eta^\circ(a)=2(p-\rho(a))-\dim Y_a^\circ.
\tag{4}
$$

This dimension is taken in the actual primary pair space. In particular, variables in $P_0$ remain present in (3).

The complete bottom stack kills $a$ exactly when both primary equations hold and

$$
g_a(E)+\kappa_a(B,C)=0.
\tag{5}
$$

Over (3), a fixed linear splitting of $g_a$ identifies all solutions of (5) with $Y_a^\circ\times\ker g_a$. Hence the restricted bad fiber has the exact codimension

$$
\boxed{\ \operatorname{codim}_{\mathcal T^\circ}I_a^\circ
=2\rho(a)+\epsilon(a)+\eta^\circ(a).\ }
\tag{6}
$$

No unrelated conditions have been counted independently. If $Y_a^\circ$ is nonempty, it is an open part of the original solvability locus, so $\eta^\circ\ge\eta$; the inequality can be strict if all largest components were discarded. Its emptiness is a separate possibility and must not be represented by the original finite codimension.

## Restricted sufficient criterion and derivative gauge

Stratify the remaining projective classes into finitely many locally closed strata on which the primary and odd ranks and the dimension in (3) are constant. On each such stratum $S$, the restricted bad incidence has dimension

$$
\dim S+D-2\rho-\epsilon-\eta^\circ.
$$

Consequently

$$
\boxed{\ \dim S<2\rho+\epsilon+\eta^\circ
\quad\text{for every remaining stratum}\ }
\tag{7}
$$

is sufficient for some actual coefficient triple to have injective bottom stack. To justify the projection step, choose a contraction once for this old block. Its complete stack is polynomial in the coefficients and linear in the class. The total bad incidence is therefore closed in $\mathbb P(U)\times\mathcal T^\circ$, and its projection is proper because the first factor is projective. Under (7), its closed image has dimension below $D$ and is a proper subset of the coefficient open.

For a varying old-good open $\Omega$ of dimension $d$, first restrict to charts on which the rank of the global primary action is constant. Then $P_0$ is a subbundle, (1) defines a fiberwise dense coefficient open, and the same argument gives the sufficient condition

$$
\dim\Sigma-d<2\rho+\epsilon+\eta^\circ
\tag{8}
$$

for every remaining stratum in the projective bottom bundle. This does not assume a global polynomial contraction: the usual rank charts give regular choices, and support can also be expressed by the original polynomial complex.

The established secondary gauge remains only

$$
J_\delta=\{\iota_v\delta:v\in X^*\}\subset P_0.
$$

Indeed, $d\iota_v+\iota_vd=\mu_{\iota_v\delta}$, and for $B=\iota_v\delta$ the actual primitive $b=\iota_va$ gives

$$
Bc-C\iota_va=d\iota_vc+(\iota_vC)a.
\tag{9}
$$

The two terms are respectively an incoming boundary and an allowed odd action. Thus the secondary modulo $L_a$ descends through $J_\delta$ in each argument. Independence modulo $P_0$ is also invariant under translating either primary by $J_\delta$. Therefore (3) is the preimage of its corresponding locus in $(P_a/J_\delta)^2$, with affine fibers of dimension $2\dim J_\delta$; (4) has the same value after this justified gauge quotient.

There is no identity here allowing replacement of $J_\delta$ by all of $P_0$. The dependent-pair loci used in the earlier upper bounds on the unpruned $\eta$ are excluded by (1), even after quotienting by $J_\delta$. Those earlier bounds consequently do not constrain (4) in the same way.

## Prior strong-cubic hyperplane theorem, with the cone retained

The all-hyperplane support theorem and the following constant vector-action rank are prior results in `input/upstream/work/strong-hyperplane-jordan-audit.md`. The argument is included to make its exact quantifiers and incoming maps explicit. Let $\delta$ be any actual strong cubic on $V$ with

$$
\dim V=2n+1,\qquad
\operatorname{supp}H_\delta\subseteq[n,n+1],\qquad n\ge1.
$$

For every nonzero $v\in V$, choose a complement $W$ and write $\delta=\gamma+vL$, with $\gamma\in\Lambda^3W$ and $L\in\Lambda^2W$. The exact cone sequence gives

$$
0\longrightarrow
\operatorname{coker}\bigl(L:H_\gamma^{j-3}\to H_\gamma^{j-1}\bigr)
\longrightarrow H_\delta^j
\longrightarrow
\ker\bigl(L:H_\gamma^j\to H_\gamma^{j+2}\bigr)
\longrightarrow0.
\tag{10}
$$

Vanishing of the cokernel for $j<n$ makes $L:H_\gamma^{i-2}\to H_\gamma^i$ surjective for $i\le n-2$. Starting below degree zero shows that all these target groups vanish. Exterior duality on the $2n$-dimensional quotient then gives vanishing above $n+1$. Moreover, (10) in degree $n-1$ makes $L:H_\gamma^{n-1}\to H_\gamma^{n+1}$ injective, and in degree $n+2$ makes the same map surjective. Thus every such hyperplane quotient is good, and this endpoint map is an isomorphism.

Write its cohomology polynomial as

$$
H_\gamma(t)=t^{n-1}(a+bt+at^2).
$$

The complex Euler identity makes this polynomial congruent to $(1+t)^{2n}$ modulo $1+t^3$. Evaluating at $t=-1$ gives $b=2a$. If $\zeta^2-\zeta+1=0$, then $(1+\zeta)^2=1+2\zeta+\zeta^2=3\zeta$; substituting $b=2a$ gives

$$
3^n\zeta^n=3a\zeta^n.
$$

Hence

$$
a=3^{n-1},\qquad b=2\cdot3^{n-1}.
\tag{11}
$$

The degree-$n$ instance of (10) maps onto $H_\gamma^n$, since $H_\gamma^{n+2}=0$. The degree-$(n+1)$ instance injects $vH_\gamma^n$, since the possible incoming group $H_\gamma^{n-2}$ is zero. Multiplication by $v$ is precisely projection to the former group followed by inclusion of the latter, up to a harmless common sign. Therefore, writing $U=H_\delta^n$ and $K=3^{n-1}$,

$$
\boxed{\ \dim U=3K,\qquad
\operatorname{rank}(m_v:U\to H_\delta^{n+1})=2K,\qquad
\dim\ker m_v=K\quad\text{for every }v\ne0.\ }
\tag{12}
$$

This is an all-vector statement for every strong cubic. It neither assumes a generic hyperplane nor establishes existence of a strong cubic where that remains unknown.

## Generic class evaluation and exceptional stratum

The application needed here concerns a different evaluation map: fix a class and vary its vector coefficient. Define

$$
A_a=\{v\in V:va=0\text{ in }H_\delta^{n+1}\}.
$$

By (12), the incidence

$$
\mathcal Z=\{([v],[a])\in\mathbb P(V)\times\mathbb P(U):va=0\}
$$

is a projective bundle of fiber dimension $K-1$ over $\mathbb P(V)$. Thus, with $N=2n+1$,

$$
\dim\mathcal Z=N+K-2.
\tag{13}
$$

Its image in $\mathbb P(U)$ is closed. When $n\ge2$, the elementary inequality $2\cdot3^{n-1}>2n$ gives

$$
\operatorname{codim}_{\mathbb P(U)}\{[a]:A_a\ne0\}
\ge2K-(N-1)>0.
\tag{14}
$$

Consequently generic $a$ has injective vector evaluation $V\to H_\delta^{n+1}$. This conclusion is conditional on strongness at the chosen odd dimension. For $n=1$, the three-variable volume is an actual boundary case: $U=V$, and the class represented by $a\ne0$ is killed by the vector $a$, so no such injective evaluation exists.

There is a useful bound for the exceptional strata. On the exact locus $\dim A_a=k\ge1$, the projection of (13) has fibers $\mathbb P^{k-1}$. It follows that

$$
\boxed{\ \dim\{[a]:\dim A_a\ge k\}
\le N+K-1-k.\ }
\tag{15}
$$

The same bound for the closed rank locus follows by taking the finite union of the exact loci with dimension at least $k$. No generic-kernel dimension is substituted on an arbitrary smaller stratum.

## Spectator application and exact twelve-variable scope

Put the same cubic on $X=V\oplus\mathbb Cz$ with $z$ free. This is a good old block with support $[n,n+2]$ and bottom $U=H_\delta^n$. Every old quadratic acts trivially on that bottom, since $H_\delta^{n+2}=0$. The actual coefficient decompositions are

$$
P=\Lambda^2V\oplus zV,\qquad Q=V\oplus\mathbb Cz.
$$

For a primary coefficient $B_0+zv$, its action on $a$ is $z(va)$. The positive rank in (12) means that no nonzero vector acts identically as zero. Consequently the following identities hold for every nonzero bottom class:

$$
\boxed{\ P_0=\Lambda^2V,\qquad
P_a=\Lambda^2V\oplus zA_a.\ }
\tag{16}
$$

In particular, (14) proves $P_a=P_0$ on a nonempty class open for $n\ge2$. The full odd action has independent components $Va\oplus\mathbb Cza$. If $\dim A_a=k$, its exact evaluation ranks are therefore

$$
\rho=N-k,\qquad\epsilon=N+1-k.
\tag{17}
$$

Independence of the two primary coefficients modulo $P_0$ is exactly independence of their two vectors in $V$. Equations (2) and (16) then discard every class with $k=0$ or $k=1$. These statements retain all old-quadratic variables in the secondary; no quotient by $P_0$ is made.

Apply this to any strong cubic on eleven variables, including the accepted explicit seed. Then

$$
N=11,\quad n=5,\quad K=81,\quad u=243.
$$

Every nonzero vector action has rank $162$. The noninjective class-evaluation locus has dimension at most $90$ inside $\mathbb P^{242}$, so its codimension is at least $152$. After imposing (1), only $k\ge2$ classes remain, and (15) bounds their union by dimension $89$.

This is an actual removal of the dense class stratum that made the original unpruned inequality impossible when $u=243>2p+e=144$. It does not prove the remaining restricted inequality (7). On the exact-$k$ stratum, the estimate supplied here is only

$$
\dim S_k\le91-k,\qquad
2\rho+\epsilon=34-3k.
\tag{18}
$$

Those bounds alone do not compare in the needed direction. Sharper actual exceptional-stratum dimensions, secondary solvability, or a different projection argument remain necessary for an incidence-only closure.

The previously known direct extension with $E=z$ already establishes existence over the spectator base. Thus this note claims a corrected criterion and an actual repair of its formerly fatal dense-stratum input, not a new concentration dimension, a completed analysis of all exceptional strata, or universal two-variable induction. For higher odd $q$, the corresponding effective primary coefficients over a spectator include old degree-$(q-2)$ forms; the cubic vector-rank argument does not establish generic injectivity for that larger family.

## Source binding

The complete mixed-incidence source and its review were read, as were the complete incidence-obstruction source and its review. The exact induction criterion and its review retain the unchanged hashes from earlier whole reads. The complete archived hyperplane audit was newly read; (10)--(12) reproduce its prior theorem for this application. The strong-eleven seed, port audit, and complete self-independent review were read in the preceding source chain, with the seed and port audit read again here. Only their accepted strong-eleven cohomology conclusion is used.

| Source or review, relative to the research unit | SHA-256 |
| --- | --- |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-incidence-dimension-obstruction.md` | `5403817a3088f47fa58e5adb58718961500573bb349092dc370e2522824687e4` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `input/upstream/work/strong-hyperplane-jordan-audit.md` | `ce559bbf8071972b54e7c737c8dbae1c192ec6d36e3c7e0a132fc01f3c8b7f73` |
| `input/upstream/work/strong11-torus-seed.md` | `e5ea47a912f3d84aa080617be49c21ed0066b8a77024f251aa3a063ef862d1e5` |
| `input/upstream/work/strong11-torus-port-audit.md` | `84e5a3e174af0309dde3e36c8bdeffeb2bca6f45585067506787f7dbbe103027` |
| `input/upstream/work/strong11-torus-self-independent-review.md` | `c3618e473f2a3673661b0f7a644c8a3a6dd4c49cc66e314ea0fc976e85e67e08` |

The source requires a fresh complete review before promotion. No frozen source, review, input, aggregate, or certificate was edited, and no commit was made.
