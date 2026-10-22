# Principal-transfer continuation

Date: 2026-10-22. This is the second general-theory batch on this date, following [the earlier analytical continuation](continuation-20261022.md) and commit 44a9c47. The [root entry](../ENTRY.md) was reread in full. The exact Physics Atlas #39 proposition remains neither proved nor refuted, and the full research objective remains active. No finite-parameter enumeration or numerical rank computation was performed.

The subsequent [coefficient-saturation continuation](continuation-20261022-saturation.md) makes the pairing regular on a large coefficient open and identifies an actual nonreflexive BGG module. It refines the coefficient gap described here without proving generic vanishing.

## Main advance

The [principal quadratic BGG theorem](principal-quadratic-bgg-transfer.md) uses the actual origin of $H_C=\operatorname{Ann}(C)/(C)$ to impose a condition unavailable for an arbitrary exterior module. For odd $q\ge7$, at $N=3q+3$, assume the accepted lower gap $H_C^p=0$ for $p\le q$. Duality confines cohomology to $[q+1,2q+2]$.

With $S=\operatorname{Sym}(V^*)$ and $\ell=\sum_i x_i e_i$, the operator $D_C=\ell\wedge-+C\wedge-$ is conjugate to the ordinary Koszul differential by the finite exponential of

$$
A_C=\frac1q\sum_i((\iota_i C)\wedge-)\frac{\partial}{\partial x_i}.
$$

This conjugacy is complex-linear, not $S$-linear, but the homology is exactly the residue field in total weight $N$. Give $x_i$ weight $q-1$ and exterior vectors weight one. Transferring $D_C$ across a contraction of the actual principal complex gives

$$
\partial_C=\ell-\pi\ell h\ell i.
$$

The support interval forces every higher transfer term, and every later spectral differential, to vanish. If $\mathcal B_C^p$ denotes forward linear BGG homology, its quadratic operation gives four isomorphisms

$$
\mathcal B_C^p(-2)\cong\mathcal B_C^{p-q+2}
\qquad(2q-1\le p\le2q+2).
$$

The unpaired middle is exactly $\mathcal B_C^{q+5}=\mathbb C(-2)$, with every other middle module zero. In particular, for the entire target module $T_C=M_C(2q+1)$ identified in the [linear-presentation note](exterior-bgg-initial-torsion.md),

$$
T_C(-2)\cong\mathcal B_C^{q+4},
\qquad
(H_C^{q+1})^*\cong\mathcal B_C^{q+4}{}_2.
$$

The partner has an explicit representative. For a top cycle $z\in\Lambda^{2q+2}V$, choose a primitive $Cu(x)=\ell z$. Then $\ell u(x)$ gives its quadratic BGG partner. It is nonzero whenever the initial top class is nonzero.

The theorem excludes both abstract initial-torsion models recorded earlier: their remaining central semisimple summand would give a free $S$-summand in $\mathcal B^{q+5}$, contradicting the forced residue field. It does not exclude every possible torsion module. An initial module and its quadratic partner can cancel while the total perturbed complex still has its one Koszul class.

## Extension and coefficient gap

The same actual transfer applies to $N=2a+q+1$ whenever $H_C$ is supported in $[a,a+q+1]$, with odd $q\ge7$. For the top module $T_{C,a}=\mathcal B_C^{a+q+1}$, the quadratic map

$$
T_{C,a}(-2)\longrightarrow\mathcal B_C^{a+3}
$$

can have a kernel only in unshifted source degree $a/(q-1)$, and a cokernel only in target degree $(a+q-2)/(q-1)$. Together these exceptions have dimension at most one. The whole map is an isomorphism if $a\not\equiv0,1\pmod{q-1}$. For every $a>q$, regardless of residue, its initial piece is always an isomorphism

$$
(H_C^a)^*\cong\mathcal B_C^{a+3}{}_2.
$$

This reaches every later potential even-dimensional first-defect layer under its inductive support hypothesis; it does not supply that hypothesis for all dimensions or prove the partner vanishes.

Coefficient variation has a concrete additional obstacle. Let $R=\mathbb C[c_I]$ be the physical coefficient ring, distinct from $S$, and let $z$ be a universal top cycle of coefficient degree $e$. The classes $[e_i z]\in\mathcal H^{2q+3}$ vanish after coefficient localization, but may be nonzero $R$-torsion. Put

$$
J(z)=\bigcap_i\operatorname{Ann}_R[e_i z].
$$

Only after choosing $f\in J(z)$ can one choose polynomial primitives $\mathcal C u_i=f e_i z$. The resulting partner has coefficient degree $e+\deg f-1$. The formal degree shift $-1$ is a true descent only when one can take $f$ constant. Reflexivity of the lower defect module does not remove these different upper torsion modules. This prevents an unsupported identification of the quadratic $x$-degree with low polynomial degree in the physical coefficients.

## Other conclusion

* The [generic defect divisor](generic-defect-divisibility.md) comes from determinant characters of the actual $GL_N$ representation on each universal coefficient piece. At $N=2p+q+1$, the full prime-power part of $N$ supported on primes dividing $q$ divides $h_{\mathrm{gen}}^p$. At the first wall it gives the factor three when $3\mid q$. The note also raises the necessary coefficient degree for a reflexive rank-one first-wall defect to $7(q+1)$ or $8(q+1)$ according to $q$ modulo three. These are lower constraints, not vanishing.
* The [incidence-component theorem](uniform-wall-component-kernel.md) exploits the full generic fiber of an actual irreducible zero-product component. For its projection $X$, generic kernel $K$, and tangent space $H=T_\beta X$, it proves $K\subseteq H$, $K^3=0$, and $K^2\subseteq\beta H$. The last inclusion comes from $\beta[f,g]=-2fg$ for tangent kernel sections. With $k=\dim K$, $t=\dim K^2$, $c=\operatorname{codim}X$, and $M=\binom{3q}{q}$, it gives $t\le c\le M-k-t$ and $k\le\lfloor5M/9\rfloor$. The global incidence upper bound remains $4M/3$, too large for the desired $M+3q-1$.
* The [positive scalar recurrence obstruction](local-band-positive-recurrence-obstruction.md) rules out a finite constant positive scalar recurrence for any actual cohomology family with bounded charge width when odd $q\ge5$. Positivity forces centered shifts; the Euler evaluation then contradicts the multiple positive conjugates of $2+2\cos(\pi/q)$. A concrete nonnegative matrix recurrence has these conjugates as eigenvalues, so several boundary types evade the obstruction. No actual local-band transfer with controlled cohomology was constructed.

## Remaining question

The first uniformly missing group is still $H_C^{q+1}$ at $N=3q+3$, and full all-$N$ propagation is still required. The established RC parameter coverage is unchanged. The strongest new directions now have explicit targets.

* Prove generic vanishing of the quadratic partner $\mathcal B_C^{q+4}{}_2$, using its actual principal origin and exterior multiplication. The transfer theorem alone pairs the obstruction and does not remove it.
* Control the universal classes $[e_i z]$, their annihilator ideal $J(z)$, or the resulting rational operation across coefficient rank-drop loci. A coefficient-degree descent argument must account for the clearing factor; generic support cannot simply replace universal support.
* For actual zero-product incidence components, prove a bound such as $\dim K^2\ge\dim K-3q+1$, using the full-fiber, tangent, and bracket restrictions. The dominant component's square-zero kernel is part of this problem, not an excluded exceptional case.
* For a local construction, retain several actual boundary complexes and their coefficient-dependent transferred maps. The positive matrix above is an index model and cannot be substituted for those complexes.

These directions concern the unresolved defect and upper-bound mechanism. More auxiliary action-rank improvements or further exclusions of isolated structured families should not take priority without a concrete implication for one of these targets.

## Evidence and state

The batch consists of four new theoretical notes, this continuation record, and updates linking them into the result and earlier torsion analysis. All mathematical claims are exploratory derivations awaiting review; no independent review of this batch or the inherited proof chain is claimed. The unchanged numerical certificates were not rerun.

All delegated research tasks reached a terminal state. No numerical pipeline or large matrix was launched. The input, older research unit, repository instruction files, and retained large artifacts were left unchanged. This batch is substantive progress toward the original question, not a completion of it.
