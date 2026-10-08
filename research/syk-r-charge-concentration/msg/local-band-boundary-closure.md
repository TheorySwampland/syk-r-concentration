# Local band boundary closure

Date: 2026-10-07. Status: terminal bounded continuation; the actual finite-type closure problem remains unresolved. The Markdown style skill is applied. No physical rank calculation, degree-by-degree enumeration, new child agent, or modification of a reviewed source was made.

Fix odd $q\ge3$, set $R=2q-2$, and let $\mathcal B_{N,q}$ be the coefficient space of all forms supported on

$$
\mathcal F_{N,q,R}=\{I\subset[N]: |I|=q,\ \max I-\min I\le R-1\}.
$$

This continuation proves a uniform restriction on coefficient-independent cycles, records an exact distinction between spatial locality and finite module type, and closes two proposed protected-state shortcuts. It proves neither concentration nor its failure for the full threshold band family. In particular, it does not exhibit the requested coefficient-dependent nonmonomial obstruction on an unbounded sequence.

## Common cycle restriction

**Proposition.** Suppose $N\ge R$, write $N=aR+r$ with $a\ge1$ and $0\le r<R$, and put

$$
\tau(N,q)=a(q-1)+\max(0,r-q+1).
$$

The common annihilator

$$
K=\bigcap_{C\in\mathcal B_{N,q}}\ker(C\wedge-)
$$

has no nonzero vector in degree $p<\tau(N,q)$, and its degree-$\tau(N,q)$ part is nonzero. In particular,

$$
K^p=0\qquad\text{whenever }2p-N<-(q-1).
\tag{1}
$$

**Proof.** Since the coefficient monomials $e_I$ are independently available, a vector $v$ belongs to $K$ exactly when $e_Iv=0$ for every allowed $I$. For one fixed $I$, multiplication sends the basis vectors $e_S$ with $I\cap S=\varnothing$ to distinct nonzero basis vectors, up to signs. Its kernel is therefore the coordinate span of the $e_S$ satisfying $I\cap S\ne\varnothing$. Intersecting these coordinate subspaces gives

$$
K=\operatorname{span}\{e_S:S\cap I\ne\varnothing\text{ for all }I\in\mathcal F_{N,q,R}\}.
\tag{2}
$$

For such $S$, its complement $T=S^c$ has at most $q-1$ sites in every consecutive $R$-window. Partition $[N]$ into $a$ consecutive full $R$-windows and a final segment of length $r$. The final segment is contained in an $R$-window inside $[N]$, so it contains at most $\min(r,q-1)$ sites of $T$. Hence

$$
|T|\le a(q-1)+\min(r,q-1),
$$

which is equivalent to $|S|\ge\tau(N,q)$. Equality is attained by taking $T$ to be the initial segment of an $R$-periodic set with exactly $q-1$ sites per period, placed so that its first $r$ sites contain $\min(r,q-1)$ of them. Every full $R$-window then contains exactly $q-1$ sites of $T$. Finally,

$$
2\tau(N,q)-N
=2\max(0,r-q+1)-r
=-\min(r,R-r)
\ge-(q-1),
$$

proving (1). This proof is uniform in $N$ and uses the actual independent coefficients, not a dimension surrogate. $\square$

The same conclusion holds if a fixed vector is required to be a cycle only on a nonempty Zariski-open subset of $\mathcal B_{N,q}$: each coordinate of $C\wedge v$ is linear in the coefficients, so vanishing on that open set forces it to vanish identically.

Thus a coefficient-independent vector cannot provide a cycle below the closed concentration window, even before testing whether it is a boundary. A lower-window obstruction for this family must use cycles that vary with $C$. The proposition does not restrict such cycles. Nor does it say that every vector in the common annihilator represents nonzero cohomology: nonboundary status remains a separate requirement.

## Common harmonic subspace

There is a corresponding exact statement for a fixed harmonic subspace. Use the standard Hermitian exterior basis and put

$$
K_{\mathrm{harm}}=
\bigcap_{C\in\mathcal B_{N,q}}
\bigl(\ker d_C\cap\ker d_C^*\bigr).
$$

Specializing $C=e_I$ forces both $e_I\wedge v=0$ and $(e_I\wedge-)^*v=0$. The first kernel excludes basis supports disjoint from $I$, as above. The adjoint sends basis vectors containing $I$ to distinct output basis vectors, so its kernel excludes supports containing $I$. Consequently

$$
K_{\mathrm{harm}}
=\operatorname{span}\{e_S:I\cap S\ne\varnothing,
\ I\cap S^c\ne\varnothing\text{ for every allowed }I\}.
\tag{3}
$$

At $R=2q-2$, these are exactly the balanced $R$-periodic supports classified in the reviewed [harmonic support source](local-band-harmonic-support.md). Their degrees satisfy $|2p-N|\le q-1$. Thus a coefficient-independent entangled harmonic vector, or a fixed harmonic subspace, cannot supply any additional outside-window obstruction. Requiring the fixed vector or subspace only on a nonempty Zariski-open coefficient set gives the same result, by the linear equations for $d_C$ and their conjugates for $d_C^*$.

This common-kernel statement must not be confused with the harmonic space for one coefficient $C$. The latter can contain nonmonomial vectors whose coefficients depend on $C$, and (3) does not calculate them.

## Exact spatial transfer

The reviewed [endpoint construction](local-band-construction.md) gives a single-block HPL reduction with a nonzero quadratic term. One can preserve bounded spatial support under further exact transfers, provided that the entire resulting boundary vector space is retained.

More precisely, at a cut after site $n$, retain a finite graded vector space $M$ and a transferred differential on

$$
M\otimes\Lambda\langle e_{n+1},\ldots,e_N\rangle.
$$

It can have the form of the unchanged pure-tail differential plus matrix-valued exterior multiplication terms whose tail variables lie among the first $R-1$ sites beyond the cut. To move the cut by $q$ sites, regard $M$ together with those next $q$ sites as the new internal space. Let $d_0$ be the entire differential obtained by setting every farther exterior variable to zero. Because the differential uses only creation in the surviving variables, $d_0^2=0$. Contract this finite complex onto

$$
M_{\mathrm{new}}=H\bigl(M\otimes\Lambda^\bullet\mathbb C^q,d_0\bigr).
\tag{4}
$$

Separate off the scalar pure-tail differential. It graded-commutes with the internal contraction and passes through unchanged. Every other perturbation has positive exterior degree on at most the first $R-1$ surviving sites: old boundary terms have this property, and a native band edge touching the newly eliminated block cannot reach farther. Products arising in HPL cannot enlarge the union of these sites. Since the homotopy acts only on the internal space, every successive perturbation increases exterior degree on that fixed set. The perturbation series therefore terminates after finitely many terms, with the same bound on spatial support.

This proves a moving-cut spatial locality invariant. It does not bound $\dim M_{\mathrm{new}}$ independently of the cut, determine the transferred matrices, or identify a finite set of boundary module types. Retaining the original prefix quasi-isomorphism identifies the zero-external-variable boundary space with the cohomology of that prefix; this is why its possible growth is essential information, not an artifact that can simply be discarded.

For orientation, write $P_C(t)=\sum_p\dim H_C^p\,t^p$. The elementary Euler identity already gives, for every odd $q$-form on $n$ sites,

$$
P_C(\zeta)=(1+\zeta)^n,
\qquad \zeta=e^{\pi i/q},
$$

because a boundary pair in degrees $p,p+q$ contributes zero at $\zeta$. Hence

$$
\dim H_C\ge |P_C(\zeta)|
=\bigl(2\cos(\pi/(2q))\bigr)^n.
\tag{5}
$$

A bounded literal boundary vector space is therefore impossible if arbitrarily long prefixes can terminate at the cut. This elementary fact does not exclude a finite set of types with growing multiplicities, a parametric encoding, or a tensor representation. It is not a new obstruction to the physical concentration conjecture.

## Finite type does not follow from the exterior relation

A useful compression could permit growing multiplicities of finitely many fixed indecomposable graded modules, possibly with degree shifts. Fixed boundary width and the usual exterior relations alone do not imply such a conclusion.

Here is a direct algebraic demonstration over the fixed boundary algebra $A=\Lambda(x,y)$; let any additional boundary generators act by zero. For every $m\ge1$, put

$$
M_m=U_m\oplus V_m,
\qquad \dim U_m=\dim V_m=m,
\qquad |U_m|=0,\quad |V_m|=1.
$$

Let $x:U_m\to V_m$ be the identity matrix and let $y:U_m\to V_m$ be one nilpotent Jordan block $J_m$. Both generators annihilate $V_m$. All products of two generators vanish, so all exterior relations hold; the degree support has width one for every $m$.

Every ungraded $A$-module endomorphism has block form

$$
f=\begin{pmatrix}P&0\\Q&P\end{pmatrix},
\qquad PJ_m=J_mP.
$$

The centralizer of one Jordan block is $\mathbb C[J_m]\cong\mathbb C[t]/(t^m)$, which has no idempotents other than zero and one. If $f$ is idempotent, then $P$ is either zero or the identity. The lower-left equation $QP+PQ=Q$ gives $Q=0$ in either case. Thus $M_m$ has no nontrivial idempotent endomorphism and is indecomposable even without the grading. Their dimensions $2m$ are unbounded, so they cannot all be sums of shifts of a fixed finite collection of finite-dimensional indecomposable modules.

This is a boundary-algebra warning, not a realization theorem. No $M_m$ is asserted to arise as the actual boundary cohomology of the complete interval family. The transferred matrix differential also contains more information than an ordinary exterior module, so this example does not prove failure of a more structured compression scheme. The exact missing physical premise is a restriction on the modules and transferred operators that actually occur for literal band forms.

The general insufficiency of module-only reasoning is already documented in the upstream [secondary module obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/secondary-module-obstruction.md), which uses a related local-endomorphism argument and constructs indecomposable modules of unbounded degree spread. The two-degree family above is included to distinguish finite support width from finite indecomposable type; it is not presented as the first abstract module obstruction in this project.

## Frozen buffer limitation

A fixed occupied/empty buffer does not, merely by its length, make an adjacent unrestricted interior into a common reducing subspace for both $d_C$ and $d_C^*$. Suppose the interior has at least $q-1$ sites. The allowed support family includes the edge consisting of the buffer site immediately at the interface together with the next $q-1$ interior sites; its interval length is $q\le R$.

If that buffer site is empty, creation by this edge acts nontrivially on the empty state of these interior sites and changes the buffer pattern. If it is occupied, the adjoint acts nontrivially on the fully occupied state of those interior sites and again changes the buffer pattern. Thus neither binary choice makes both actions vanish uniformly on the unrestricted interior. Specializing to this edge prevents cancellation from other coefficients from repairing the proposed coefficient-uniform construction.

This only rules out that elementary common reducing-subspace argument. An invariant subcomplex for $d_C$ alone can still exist, and a more restrictive or coefficient-dependent interior space can behave differently. Such alternatives require an actual nonboundary argument; they are not excluded here.

## Terminal boundary

The concrete uniform implication is (1): a fixed coefficient-independent nonzero cycle cannot occur below the central window in this threshold support family. Equation (3) closes the corresponding fixed entangled-harmonic shortcut. The exact HPL construction preserves spatial width while allowing a growing boundary space; the elementary module example shows why fixed width and exterior relations do not themselves give finitely many indecomposable types.

No finite-type decomposition of the actual band boundary complexes was established. No actual nonmonomial outside-window cohomology class was proved for every band coefficient on an unbounded sequence. The surviving tasks are therefore genuinely physical: either identify additional relations that force a closed, compressible boundary model with the required induced-map injectivity, or construct coefficient-dependent cycles and prove that they survive the actual incoming image. The archive sources, cone formulas, and abstract module analogies do not supply either missing step.
