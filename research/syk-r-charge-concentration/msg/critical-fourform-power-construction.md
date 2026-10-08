# Critical four-form power construction

Date: 2026-10-07. Author: Lacia, `critical_fourform_power_construction`. Status: analytic contribution, not a fresh whole-source review. This bounded investigation proves the critical endpoint statement at $k=2$, using an accepted cubic theorem and a new dominance argument, and constructs the incoming injection for every $k\ge2$. It supplies no endpoint witness for $k\ge3$, no successful degree recursion, and no new RC range. No finite rank scan, determinant trial, or certificate replay was performed.

## Exact target

Let $V$ have dimension $N=6k-1$, where $k\ge2$, and put $q=2k-1$. Fix a nonzero volume covector $\nu$. For an actual four-form $\Theta\in\Lambda^4V^*$, define $C_\Theta\in\Lambda^qV$ by

\[
\nu(C_\Theta\wedge u)=\Theta^k(u),
\qquad u\in\Lambda^{4k}V.
\tag{1}
\]

The symmetric middle pairing is

\[
B_{\Theta^k}(x,y)=\nu(C_\Theta\wedge x\wedge y),
\qquad x,y\in\Lambda^{q+1}V=\Lambda^{2k}V.
\tag{2}
\]

Because $q$ is odd, $C_\Theta^2=0$, so

\[
C_\Theta\wedge V\subseteq\operatorname{rad}B_{\Theta^k}.
\]

On the open set where $v\mapsto C_\Theta\wedge v$ is injective, the desired rank is

\[
\binom{6k-1}{2k}-(6k-1).
\tag{3}
\]

This is the incoming-boundary regime $N=3q+2$. The [earlier power note](fourform-power-uniform-progress.md) instead assumes $N\ge6k+1$, where its corresponding odd degree exceeds the middle input degree and its target is nonsingularity. That target cannot be imposed here.

## A positive critical base

**Proposition.** A nonempty Zariski-open subset of $\Lambda^4(\mathbb C^{11})^*$ satisfies

\[
\operatorname{rad}B_{\Theta^2}=C_\Theta\wedge V,
\qquad \dim(C_\Theta\wedge V)=11.
\tag{4}
\]

Thus the actual pairing has rank $\binom{11}{4}-11=319$.

Write $V=W\oplus\mathbb CZ$, with $\dim W=10$, and let $z(Z)=1$. Choose a symplectic two-form $\omega\in\Lambda^2W^*$, extended by zero on $Z$. Consider the polynomial square map

\[
F:\Lambda^4V^*\longrightarrow\Lambda^8V^*,
\qquad F(\Theta)=\Theta^2.
\]

Its differential at $\Theta_0=\omega^2$ is $dF_{\Theta_0}(\eta)=2\omega^2\eta$. Splitting by the $z$-degree gives

\[
\begin{aligned}
\omega^2\wedge- &: \Lambda^4W^*\longrightarrow\Lambda^8W^*,\\
\omega^2\wedge- &: z\Lambda^3W^*\longrightarrow z\Lambda^7W^*.
\end{aligned}
\tag{5}
\]

The first map is surjective and the second is an isomorphism by symplectic Lefschetz decomposition. Their ranks are 45 and 120, respectively, covering all 165 target dimensions. Therefore $dF_{\Theta_0}$ is surjective and $F$ is dominant over $\mathbb C$.

Volume duality identifies the target with the full cubic coefficient space $\Lambda^3V$. The accepted [cubic concentration theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), Theorem 1, supplies a nonempty full-space strong cubic open at $N=11$, with cohomology polynomial $243t^5(1+t)$. Its nonemptiness was already recorded in [RESULTS, item 4](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md); no old certificate is replayed here. Dominance makes the inverse image of this nonempty open under $\Theta\mapsto C_\Theta$ nonempty and open.

For every cubic in that open, $H_C^1=H_C^4=0$. Consequently $C:V\to\Lambda^4V$ is injective and the entire degree-four kernel is its image. This proves (4).

The argument uses the actual polynomial map, not a free choice of coefficients for $\Theta^2$. It does not claim that the symplectic point $\Theta_0$ itself has the required endpoint rank. That point certifies dominance of the family.

For $k\ge3$, the same transfer cannot follow from dominance onto all $q$-forms:

\[
\binom{6k-1}{4}<\binom{6k-1}{2k-1}.
\tag{6}
\]

A generic good open in the latter space need not meet the image of the power map. No replacement for the dominance argument is established here.

## Uniform incoming injection

**Proposition.** For every $k\ge2$, a nonempty Zariski-open subset of the actual four-form coefficient space satisfies

\[
V\longrightarrow\Lambda^{2k}V,
\qquad v\longmapsto C_\Theta\wedge v
\quad\text{injective}.
\tag{7}
\]

For a witness, write $V=W\oplus\mathbb CZ$, where $\dim W=2m=6k-2$, so $m=3k-1$. Let $\omega$ be symplectic on $W$, and choose a nonzero primitive cubic $\tau\in P^3W^*$. For example, in Darboux covectors $a_i,b_i$, the form $a_1a_2a_3$ is primitive. Put

\[
\Theta=\omega^2+z\tau,
\qquad
\Theta^k=\omega^{2k}+kz\tau\omega^{2k-2}.
\tag{8}
\]

This is a literal power expansion; $(z\tau)^2=0$. By (1), $C_\Theta\wedge v=0$ is equivalent to $\iota_v\Theta^k=0$. If $v=w+\lambda Z$, the part of this contraction without $z$ is

\[
2k(\iota_w\omega)\omega^{2k-1}
+\lambda k\tau\omega^{2k-2}.
\tag{9}
\]

These terms lie in the distinct Lefschetz summands $L^{2k-1}P^1W^*$ and $L^{2k-2}P^3W^*$, respectively. Both string maps are injective on their primitive sources: $2k-1\le m-1$, and $2k-2\le m-3$ because $k\ge2$. Therefore (9) can vanish only if $\iota_w\omega=0$ and $\lambda=0$. Nondegeneracy of $\omega$ gives $w=0$. This proves (7) at the explicit witness, and hence on a nonempty coefficient open.

This verifies only an incoming-rank premise. In fact the same slice cannot establish concentration when $k\ge3$. Under symplectic identification of old covectors with vectors, the volume dual in (8) has the form

\[
C_\Theta=\Omega^{k-2}\wedge D,
\qquad
D=aZ\wedge\Omega+b\tau^\sharp\ne0,
\tag{10}
\]

where $\Omega$ is the corresponding symplectic bivector and $a,b$ are fixed nonzero normalization constants. The ordinary primitive-star formula gives the exponents $k-1$ for the horizontal term of (8) and $k-2$ for its primitive cubic term; the coefficients in (10) are not independently selected.

Since $D$ has odd degree three, $C_\Theta\wedge D=0$. For $k\ge3$, $q\ge5$, so no incoming boundary reaches degree three. Thus this witness has $H_{C_\Theta}^3\ne0$, strictly below the closed window. This degree has nonzero index: the zero-index residue is $q+1\equiv1\pmod q$, whereas $3\not\equiv1\pmod q$. The construction proves the premise (7) while failing RC and GCW as an individual special form. It says nothing adverse about unrestricted generic $\Theta$.

The cubic-factor mechanism is already present in the [symplectic contraction note](odd-symplectic-seed-schur.md), under its different range $m\ge3k$. Formula (10) applies the same primitive-star mechanism at the critical value $m=3k-1$; it is not a new general obstruction.

## The first even boundary would follow from a successful endpoint

The proposed endpoint is in the allowed zero-index residue at this odd dimension. Its relevance to RC therefore requires an additional argument. Here is the exact conditional implication, including the lower degrees.

Suppose some $C\in\Lambda^qV$, with $N=3q+2$, satisfies injectivity on $V$ and the endpoint identity

\[
\ker(C:\Lambda^{q+1}V\to\Lambda^{2q+1}V)=C\wedge V.
\tag{11}
\]

These two conditions define a nonempty open in the full coefficient space if they have any witness, including a power witness. The accepted [uniform injection corollary](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/uniform-concentration-through-3q.tex) separately provides nonempty full-space injection opens in every degree $p<q$: its inequality $N\ge q+2p+1$ holds here. Their finite intersection with the open of (11) is therefore nonempty. This intersection is in the full $C$-space; no assertion that all these additional opens pull back nontrivially to the power locus is needed.

Choose $C$ in that intersection. For a degree-$q$ cycle $\alpha$, (11) gives a unique linear endomorphism $T:V\to V$ such that

\[
\alpha\wedge v=C\wedge T(v)
\qquad(v\in V).
\tag{12}
\]

Wedging (12) with $v$ gives $C\wedge T(v)\wedge v=0$. The available degree-two injection implies $T(v)\wedge v=0$. Hence $T$ preserves every vector line, so $T=\lambda I$. Now $(\alpha-\lambda C)\wedge v=0$ for every $v$; because $q<N$, this forces $\alpha=\lambda C$. Therefore $H_C^q=0$. Together with the lower injection and (11),

\[
H_C^p=0\qquad(0\le p\le q+1).
\tag{13}
\]

For any quotient by a vector line, write $C=D+Z\wedge A$ on $V=W\oplus\mathbb CZ$. The mapping-cone exact sequence contains

\[
H_D^{p-q}\xrightarrow{\ A\ }H_D^{p-1}
\longrightarrow H_C^p.
\tag{14}
\]

Using (13), the negative source degrees first give $H_D^j=0$ for $0\le j\le q-2$. Then $p=q$ and $p=q+1$ give $H_D^{q-1}=H_D^q=0$, using $H_D^0=H_D^1=0$. Exterior duality supplies the upper vanishings. Thus $D$ satisfies GCW in even dimension $N-1=3q+1$; openness gives generic GCW and therefore RC there. Equation (13) also gives the odd-dimensional strong endpoint statement for the chosen full-space $C$.

Consequently a uniform proof of (3) would settle this first even boundary after the stated lower-degree intersection. The present note proves (3) only at $q=3,N=11$, where those RC cases were already accepted. It makes no unconditional first-boundary claim for higher $q$.

## Ambient restriction needs more than nondegeneracy

A sharp limitation prevents an automatic restriction construction. Let $U$ have **even** dimension $6k$, choose a symplectic two-form $\omega$, and set $\Theta=\omega^2$. The middle pairing $B_{\omega^{2k}}$ on $\Lambda^{2k}U$ is nondegenerate. One way to check this is the symplectic primitive formula: on $L^jP^{2k-2j}$, its symplectically identified eigenvalue is

\[
(-1)^{k-j}(2k)!\binom{m-2k+j}{j},
\qquad m=\tfrac12\dim U=3k,
\]

which never vanishes.

Every hyperplane $V\subset U$ has $\omega|_V$ of rank $6k-2$. Split $V=W\oplus\mathbb CE$, with $E$ its null vector. Restriction gives

\[
\operatorname{rad}B_{\Theta^k|_V}
=E\wedge\Lambda^{2k-1}W,
\qquad
\dim\operatorname{rad}B_{\Theta^k|_V}
=\binom{6k-2}{2k-1}.
\tag{15}
\]

Indeed the displayed space is killed because the form has no $E$-coordinate. The horizontal block remains nondegenerate by the same primitive formula with $m=3k-1\ge2k$.

The actual dual charge is $C\propto E\wedge\Omega^{k-1}$, and its incoming image has dimension $6k-2$, since wedge multiplication by $\Omega^{k-1}$ is injective on $W$. This image is much smaller than (15). In particular this example does not satisfy the incoming-injectivity premise, and its excess radical is measured against its actual incoming image, not against a falsely assumed dimension $6k-1$.

Thus nondegeneracy of an ambient actual power alone cannot justify critical exactness after restriction. The example concerns restriction by one dimension from an even ambient space. It does **not** disprove a more specific construction starting with a successful odd-dimensional power and restricting by two dimensions with additional hypotheses.

## Archive comparison and check

The [degree recursion source](power-degree-recursion-progress.md) and [whole review](power-degree-recursion-review.md) were read before recording a new recursion claim. Their old premise is nonsingularity in the no-incoming range $N\ge6k+1$; their inherited $E_2$ block and conditional residual determinant do not prove the critical quotient rank. The [two-variable power extension](fourform-power-two-variable-extension.md) likewise retains power coefficients correctly but supplies no nonvanishing theorem in the present regime. No new Schur reformulation is offered as progress here.

The bounded archive search did not locate the $N=11$ square-map dominance argument above. Its strong cubic premise is explicitly imported from accepted work. The symplectic factor warning and the pure symplectic radical calculation have the precedents identified above; the latter is also used in the earlier uniform power note as an ordinary-Lefschetz counterexample. The present ambient-restriction example is an application of that calculation, not a new spectral theorem.

The [first-boundary strict-descent source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/first-boundary-kernel-strict-descent.md) and [critical-endpoint coefficient-rank source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-small-bad-line-locus-and-rank-q-plus-one.md) were also read in full. They already use factor-preserving scalar rigidity and actual quotient/cone arguments to control first-boundary cohomology. Equations (12)–(14) give an elementary conditional implication under the stronger premise (11), so that the present power target has a justified RC consequence. This implication supplies no new nonvanishing input.

The parent independently checked the dominance decomposition and independently derived the incoming-injection witness. One analytic contributor checked the ambient-restriction example and its actual incoming dimension. The endpoint-to-even-boundary implication is given in full above. These are contributor checks, not an uninvolved whole-source audit. No uniform $k\mapsto k+1$, $N\mapsto N+6$ construction was obtained.
