# BGG structure and the exterior Jacobian obstruction

Date: 2026-10-06. Scope: a global structural audit for the exact RC baseline. No numerical rank search, finite replay, input edit, or generic counterexample is used. The Jacobian-socle calculation below was independently checked by a second agent. The result excludes several proposed shortcuts; it does not establish all-degree concentration.

## Target and prior boundary

Write $E=\Lambda V$, $N=\dim V$, and $d_C=M_C$ for multiplication by a nonzero odd form $C\in E^q$, $q\ge3$. The target is a nonempty open subset of the full space $E^q$, for each admissible $(N,q)$, on which

\[
H_C^p=\operatorname{Ann}_E(C)^p/(C)^p=0
\quad\text{whenever}\quad |2p-N|>q.
\]

This is GCW, equivalent to all-dimensional RC for each fixed $q$. The window is closed; none of the arguments below attempts to remove the permitted odd-dimensional endpoint classes. This route adds no parameter coverage to the imported ranges recorded in [the upstream map](upstream-map.md); it makes no claim about progress from another current route.

The archive already contains the exact [weighted Koszul normal form](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/weighted-koszul-exterior-normal-form.md), its [tensor-square Jacobian action](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/weighted-koszul-tensor-square.md), the [linear BGG first-failure calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generator-gap-betti.md), and the [failure of a free flag after minimal transfer](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generator-gap.md). The [quintic submodule BGG analysis](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-principal-submodule-bgg-slope-gap.md) also retains the correction sheaves omitted by an endpoint-bundle slope argument. Those results are used as prior work, not claimed again as new progress.

The main additional deduction here is precise: the natural Jacobian socle in $E/(C)$ equals $H_C$ exactly when $C$ has a linear factor. For generic forms in $N>3q$, that socle has a forced class outside the GCW window. A concentration theorem for the whole Jacobian socle would therefore be false.

## Jacobian action and its exact surplus

Let $f\in V^*$, let $\iota_f$ be left contraction, and put

\[
I=\operatorname{Ann}_E(C),\qquad
J=J_C=(\iota_fC:f\in V^*),\qquad
A=E/(C).
\]

Contraction of a product gives the chain identity

\[
\iota_fM_C+M_C\iota_f=M_{\iota_fC}.
\tag{1}
\]

Thus each first derivative acts null-homotopically on the $C$-complex, $JH_C=0$, and $JI\subseteq(C)$. Euler's formula $\sum_i e_i\wedge\iota_{e_i^*}C=qC$ also gives $C\in J$.

The Jacobian quotient $E/J$ acts on $H_C$, but there is no supplied identification of these two modules. A more natural attempted replacement for $H_C$ is the Jacobian socle

\[
Q_C=0:_A J=((C):J)/(C).
\]

Equation (1) gives a canonical inclusion $H_C\subseteq Q_C$. The following calculation identifies its failure to be an equality.

**Jacobian-socle formula.** The top exterior pairing gives a perfect pairing

\[
(Q_C/H_C)^p\ \times\ ((C)/(JI))^{N-p}\longrightarrow\mathbb C.
\tag{2}
\]

In particular,

\[
Q_C=H_C
\quad\Longleftrightarrow\quad
I^1\ne0
\quad\Longleftrightarrow\quad
C\text{ has a linear factor}.
\tag{3}
\]

If $I^1=0$, then

\[
\dim (Q_C/H_C)^{N-q}=1.
\tag{4}
\]

**Proof.** The exterior algebra is Frobenius: the annihilator of a homogeneous ideal is its orthogonal complement under the top pairing. In particular $\operatorname{Ann}(I)=(C)$. Therefore

\[
(C):J=\operatorname{Ann}(JI),
\]

because $aJ\subseteq\operatorname{Ann}(I)$ is equivalent to $aJI=0$. Passing to complementary annihilator quotients gives (2). Consequently $Q_C=H_C$ exactly when $JI=(C)$.

The degree-$q$ part of $JI$ is $J^{q-1}I^1$: the ideal $J$ begins in degree $q-1$, and $I^0=0$. Hence $JI=(C)$ implies $I^1\ne0$. Conversely choose $0\ne v\in I^1$ and $f$ with $f(v)=1$. Contracting $vC=0$ yields

\[
C=v\wedge\iota_fC\in JI.
\]

Together with $JI\subseteq(C)$, this proves equality. The standard decomposition $V=\mathbb Cv\oplus\ker f$ shows that $vC=0$ is equivalent to divisibility of $C$ by $v$, proving (3). Finally $I^1=0$ gives $(JI)^q=0$, whereas $(C)^q=\mathbb CC$ is one-dimensional. Equation (2) proves (4). $\square$

The no-linear-factor condition is generic for every $N\ge2q$. To see nonemptiness without a rank computation, split $V=U\oplus W\oplus S$ with $\dim U=\dim W=q$ and take

\[
C=\operatorname{vol}_U+\operatorname{vol}_W.
\]

For $v=u+w+s$, the nonzero terms of $vC$ have distinct $(U,W,S)$ multidegrees. Each map from $u$, $w$, or $s$ is injective, so $vC=0$ implies $v=0$. Injectivity of $V\xrightarrow{M_C}E^{q+1}$ is open in the full coefficient space.

For $N>3q$ one has

\[
N-q>\frac{N+q}{2}.
\]

Equations (2)–(4) therefore force $Q_C^{N-q}\ne0$ generically outside the target window, independently of whether GCW holds. This is an obstruction to the Jacobian-socle replacement, not to RC. It also shows that equality of the socle and homology is characteristic of a particularly nongeneric family, rather than an expected generic simplification.

## Why the homotopy cannot be iterated into a larger annihilator

Contraction is generally not an operation on cohomology. If $\alpha$ is a cycle, (1) says

\[
d_C(\iota_f\alpha)=(\iota_fC)\alpha,
\]

which need not vanish as a chain. Thus taking another contraction of the first derivative does not produce another null-homotopy by the same argument.

There is an explicit generic counterexample to the claim that second derivatives annihilate cohomology. In dimension six take

\[
C=e_1e_2e_3+e_4e_5e_6,
\qquad U=\langle e_1,e_2,e_3\rangle,
\qquad W=\langle e_4,e_5,e_6\rangle.
\]

The two volume complexes give, by the tensor product decomposition,

\[
H_C=(\Lambda^1U\oplus\Lambda^2U)
\otimes(\Lambda^1W\oplus\Lambda^2W).
\]

A second contraction of $C$ is $e_3$ up to sign, and it acts nontrivially:

\[
[e_1e_4]\longmapsto[e_3e_1e_4]\ne0.
\]

This is generic in the full cubic parameter space: the orbit tangent is $VJ$, and

\[
VJ=\Lambda^3U\oplus(\Lambda^2U\otimes W)
\oplus(U\otimes\Lambda^2W)\oplus\Lambda^3W
=\Lambda^3V.
\]

Hence the orbit is open. First-derivative null-homotopy is valid, while its proposed higher-derivative extension is false even generically.

The archive also proves the stronger, different generic identity $\mathfrak m^qH_C=0$, where $\mathfrak m=E^{>0}$, by varying the coefficients of $C$ on a constant-rank open set. This is not obtained by repeatedly contracting (1). Even the combined module condition

\[
(J+\mathfrak m^q)H_C=0
\]

does not give a support-width theorem for abstract graded modules: the residue field placed in degrees $a$ and $N-a$ is a self-dual module over $E/(J+\mathfrak m^q)$ for arbitrary $a$. This countermodel addresses only those module constraints; it does not claim realization as an actual principal-form cohomology module with the prescribed index.

## What BGG retains and what a support argument discards

For the actual graded exterior module $H_C$, the ordinary linear BGG complex on the space of lines $\mathbb P(V)$ is

\[
\mathcal L(H_C)^p=H_C^p\otimes\mathcal O(p),
\qquad
\delta_1=\sum_i x_iM_{e_i}.
\tag{5}
\]

The convention here gives exterior generators degree $+1$; it reverses the exterior grading used in Eisenbud–Fløystad–Schreyer. Their BGG construction and reciprocity theorem relate these linear complexes to exterior resolutions. They do not assert generic purity for the principal-form family. Their Theorem 3.1 supplies eventual exactness of the linear part of an exterior resolution, and explicitly allows arbitrarily late onset. A finite central-width estimate requires an additional argument. [Primary source, §2 and Theorem 3.1](https://arxiv.org/pdf/math/0104203).

BGG as an equivalence does not inherently lose the module: an argument using the complete corresponding object and its maps could still work. The loss occurs when that object is replaced by its support, numerical character, endpoint bundle, or the homology support of the full weighted differential. The archive's [quintic calculation](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/q5-principal-submodule-bgg-slope-gap.md) explicitly exhibits the middle and quotient-kernel correction sheaves left out by the endpoint-only approximation.

For the full polynomial construction, set

\[
S=\mathbb C[x_1,\ldots,x_N],\quad \deg x_i=q-1,
\quad \ell=\sum_i x_ie_i,
\quad F_C=(S\otimes E,M_{\ell+C}).
\]

The exterior filtration gives $H(F_C)\cong\mathbb C$, in total degree $N$, for every $C$. More directly, on the open set $x_i\ne0$ let $\iota=x_i^{-1}\iota_{e_i^*}$. Then

\[
\{M_{\ell+C},\iota\}=1+M_{\iota C}.
\]

The even positive-exterior-degree operator $M_{\iota C}$ is nilpotent. Consequently

\[
h=(1+M_{\iota C})^{-1}\iota
\quad\text{satisfies}\quad
M_{\ell+C}h+hM_{\ell+C}=1.
\tag{6}
\]

Thus the full weighted differential is locally contractible away from the polynomial origin for every $C$. Its support there supplies no generic concentration information.

Cancel the constant $C$-differential by a normalized contraction $(i,\pi,h_C)$, with $d_Ch_C+h_Cd_C=1-i\pi$. The resulting minimal polynomial differential on $S\otimes H_C$ is

\[
D=\sum_{k\ge1}(-1)^{k-1}\pi M_\ell(h_CM_\ell)^{k-1}i.
\tag{7}
\]

Its degree-$k$ polynomial piece changes exterior degree by

\[
q-k(q-1).
\tag{8}
\]

The sum is finite. Its linear part is (5), but the quadratic term changes degree by $2-q$ and can cancel homology of that linear complex. The implication “the full weighted object is acyclic off the origin, therefore the ordinary BGG linear complex is exact” is invalid.

This is concrete at a hypothetical first even-dimensional failure. The accepted [generator-gap reduction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/generator-gap.md) allows support $[p,p+q+1]$ at $N=2p+q+1$. For a good hyperplane restriction, the linear BGG fiber can have homology in degrees $p+1,p+2,p+q-1,p+q$. The quadratic term in (8) has exactly the degree needed to join the high two degrees to the low two. Therefore no degree obstruction or automatic collapse removes the first failure.

The full weighted Koszul construction also fits the differential-module framework of Brown–Erman: minimal cancellation can destroy the free flag, a distinction explicitly retained in their Remark 1.3 and Theorem 3.2. Banks–VandeBogert's Construction 4.4 supplies higher Koszul contractions, but does not assert the generic Betti-support estimate required here. [Brown–Erman](https://arxiv.org/pdf/2103.08471), [Banks–VandeBogert](https://arxiv.org/pdf/2203.15017).

## Why a hypersurface or super Lie interpretation is insufficient

The operation $d_C$ is not a derivation of $E$: $d_C(1)=C\ne0$. It defines a differential module, not a unital differential graded algebra on the given exterior multiplication. A derived-zero-locus or de Rham theorem therefore needs an additional construction identifying its cohomology with $H_C$; that identification cannot be obtained just by calling $C$ a potential.

Moreover every positive-degree element of $E$ is nilpotent. The even Jacobian generators $\iota_fC$ are therefore zero divisors, and cannot be a regular sequence in this algebra. The reduced even spectrum of $E/J$ is a point for every $C$. Its being supported at an isolated point is automatic, not the analogue of the substantive isolated-singularity hypothesis for a polynomial hypersurface. The projective space in BGG is the projective space of the polynomial Koszul dual; it is not a nonempty ordinary projectivization of this nilpotent exterior quotient. These are direct algebraic obstructions to transferring a polynomial Jacobian or Lefschetz theorem without checking its hypotheses.

The universal supersymmetry also allows arbitrary zero-energy charge. Choose a Hermitian inner product on the exterior Fock space for which exterior degrees are orthogonal, for example the one induced from a Hermitian inner product on $V$. Put $Q=M_C$, $Q^\dagger=Q^*$, and $\Delta=\{Q,Q^\dagger\}$. With $R=(\deg-N/2)/q$,

\[
Q^2=(Q^\dagger)^2=0,\qquad
[R,Q]=Q,\qquad [R,Q^\dagger]=-Q^\dagger,\qquad
[\Delta,Q]=[\Delta,Q^\dagger]=0.
\]

Finite-dimensional Hodge decomposition identifies $H_C$ with $\ker\Delta$. On a one-dimensional representation with $Q=Q^\dagger=\Delta=0$, the eigenvalue of $R$ is arbitrary. Pairing opposite charges retains the same duality as the exterior problem. These super Lie relations consequently impose no central charge window by themselves. The full exterior realization and its coefficient dependence must do the additional work.

There are actual wide principal complexes sharing the universal structural features: for $C=\operatorname{vol}_U$ on $V=U\oplus W$, $\dim U=q$, one has

\[
H_C=\left(\bigoplus_{j=1}^{q-1}\Lambda^jU\right)\otimes\Lambda W,
\]

with support in every degree $1,\ldots,N-1$. These forms obey (1), (6), the residue-field weighted homology, and the supersymmetry relations. They are special forms, so they do not refute generic concentration. They prove that those universal properties alone cannot be the missing theorem.

## Sharp missing statement

There are two precise possible continuation targets, with different logical strength.

* **Weighted Betti purity.** For generic $C$, the minimal differential module in (7) has no free generator of total degree outside $[(N-q)/2,(N+q)/2]$. Its degree-$p$ generator multiplicity is exactly $\dim H_C^p$. This is an exact geometric-algebraic reformulation of GCW, not an independent theorem established by BGG or by residue-field homology. A useful new result must prove this purity using the special higher contraction data, rather than assume a free flag or discard the nonlinear terms.
* **Lower Jacobian-socle vanishing.** Prove generically that $Q_C^p=0$ for every $p<(N-q)/2$. This would imply GCW by the inclusion $H_C\subseteq Q_C$ and exterior duality. It is stronger than the desired lower vanishing: equation (2) shows that it additionally requires $((C)/(JI))^{N-p}=0$ in those degrees. Full central-window support for $Q_C$ is impossible by (4), and replacing this surplus with zero without proof is invalid. No lower-vanishing theorem for this actual family was located or proved here.

The first is equivalent to the open target, and the second isolates a concrete stronger hypothesis with an exactly measured surplus. Neither can currently be promoted to a solution. The independently checked new obstruction is (2)–(4), together with the generic second-derivative counterexample. A bounded primary-source search on BGG, odd exterior forms, Jacobian ideals, and differential modules found no theorem removing these gaps; this is not an exhaustive literature nonexistence claim.

Independent readback checked the direct Jacobian formulas, generic derivative example, local contraction, transfer sign and degree, and the lower-socle implication. Its sole correction was to specify the grading-orthogonal inner product in the supersymmetry paragraph; that correction is incorporated above.
