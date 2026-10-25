# Chain, support, and global continuation

Date: 2026-10-25. Author: Lacia.

Status: general analytical progress, awaiting independent review. The exact RC proposition remains neither proved nor refuted. This batch excludes the full literal common-line chain in the stated generic quotient family, proves the linear-primitive injection, and restricts the remaining secondary defect to factorless square-zero outputs. It also proves simultaneous codimension-ten support exclusion in a uniform large-$q$ range. Actual principal-boundary alignment and all-dimensional propagation remain unresolved.

The subsequent [secondary continuation](continuation-20261025-secondary.md) excludes every three-plane square-ideal output, adds a second-variation constraint and lower-degree descent, and proves two shifted almost Lefschetz families. It also records the limitations of square-zero maximality and ordinary column Koszul compatibility.

The [unit entry](../ENTRY.md) was reread in full after resumption. The authoritative worktree was clean at commit `8417cc1`; the earlier [odd-base continuation](continuation-20261023-odd-base.md) is the starting record. No finite exterior instance, enumeration, or numerical rank certificate is used.

## Robust source extension

The [new tensor lemma](robust-quartic-cycle-exclusion.md#enlarging-a-controlled-tensor-source) extends a controlled source without assuming that its extra directions have the same symmetry. Suppose the restricted tensor on a subspace $P$ has source Gram operator $I$, coefficient Gram bound $\mu$, and target Gram bound $\nu$, with $\lambda=\mu+\nu<1$. If every nonzero full coefficient slice has rank at least $R_0$, then for every fixed $Z\supset P$, with $d=\dim(Z/P)$,

$$
\operatorname{codim}\{\gamma:T(\gamma,-)|_Z\text{ is not injective}\}
\ge\left\lceil(1-\lambda)R_0-d+1\right\rceil.
$$

The proof applies the original Gram estimate to the tangent directions inside each affine coset of $P$. Their right and left kernels are taken from the full actual slice. This is stronger than merely intersecting two generic injection opens.

For $R$ of dimension $3q-2$, $P=X^2\Lambda^{q-4}R$, and maximal-rank $X$, the established quartic tensor has $\lambda_q<2/3$. The full multiplication slice has rank at least $L_q=\binom{2q-2}{q}$. Hence the quartic cycle exclusion tolerates any fixed extension by at most $\lfloor L_q/3\rfloor$ dimensions. An algebraic family of extensions is also allowed after subtracting its parameter dimension.

## Quadratic chain and actual cycle

The [2026 two-quadric Hilbert theorem](quadratic-chain-defect-20261025.md#source) changes the earlier exactness target. Put $q=2s+3$, $n=3q-3$, and take a generic pair of actual quadrics $X,Y$ on $W$ of dimension $n$. Its first Koszul homology satisfies

$$
\mathsf H_{q-1}=0,
\qquad
\dim\mathsf H_{q+1}=\binom n2-2.
$$

Thus ordinary Koszul exactness at the upper degree is false. However, the adjacent-pair map for

$$
\mathcal K=
\{(u_0,u_1,u_2):Xu_0+Yu_1=Xu_1+Yu_2=0\},
\qquad u_i\in\Lambda^{q-1}W,
$$

gives a canonical injection

$$
\mathcal K/\{(Y^2v,-XYv,X^2v):v\in\Lambda^{q-5}W\}
\hookrightarrow\mathsf H_{q+1}^{\oplus2}.
$$

The entire possible defect therefore has dimension at most $9q^2-21q+8$. Projection to the third component is injective. Its image differs from $X^2\Lambda^{q-5}W$ by at most this same number of dimensions.

The robust quartic theorem absorbs that defect. It also absorbs the full moving-line and quotient-pair parameter dimension $(3q-3)^2$. Consequently, for every odd $q\ge7$, one generic full coefficient $\gamma$ on $R$ works simultaneously for every line $x$ and every quotient pair $(X,Y)$ in the specified generic-pair open:

$$
(u_0,u_1,u_2)\in\mathcal K,\qquad
\gamma xu_i=0\ (i=0,1,2)
\quad\Longrightarrow\quad u_0=u_1=u_2=0.
$$

For $D=X^s$, $E=X^{s-1}Y$, hard Lefschetz reduces the literal higher-multiplier chain to this quadratic chain. Thus the whole literal common-line kernel is excluded in this family. Neither exact Pfaffian generation nor cancellation of a noninvertible exterior factor is needed. Exceptional quotient pairs outside the stated open are not covered.

## Linear primitive and secondary kernel

The [linear-primitive theorem](linear-primitive-two-quadric-injection.md) proves, for every odd $q\ge5$ and generic actual $X,Y,\eta$ on $\dim W=3q-3$,

$$
\eta:W\hookrightarrow[\Lambda W/(X,Y)]^{q+1}.
$$

It uses a diagonal symplectic pencil, a further quotient by all coordinate pair products, and two actual exterior coefficient forms with disjoint coordinate types. Rank openness then passes to the full coefficient space. Therefore right sides $\eta v_0,\eta v_1$ in the quadratic chain vanish once that stage has been reached.

The preceding step remains the [secondary map](secondary-kernel-incidence.md). Allow any actual even $H\in\Lambda^{q-5}W$ with middle isomorphism $H:\Lambda^{q+1}W\to\Lambda^{2q-4}W$, and set

$$
K_{\eta,H}=\eta H^{-1}\eta:
\Lambda^{q-4}W\longrightarrow\Lambda^{2q+1}W.
$$

This is symmetric under exterior duality, contains $HW$ in its radical, and is unchanged by $\eta\mapsto\eta+H\xi$, $\xi\in\Lambda^5W$. On the lower-gap open, its extra radical is exactly the middle principal-cohomology defect of multiplication by $H$.

A kernel persisting on the generic constant-rank open in the full actual $(H,\eta)$ family supplies $d=H^{-1}\eta c$ with

$$
Hd=\eta c,\qquad \eta d=0,\qquad cd=0,\qquad d^2=0.
$$

These last two equations follow by differentiating the actual radical form, not by replacing its entries with independent variables. Incidence also excludes every decomposable $c$ for $q\ge7$, and every $c$ with $q-6$ independent linear factors for $q\ge11$.

The [shifted odd-row theorem](shifted-odd-row-factor-exclusion.md) adds a stronger output restriction. For every odd $q\ge15$, generic actual $(H,\eta)$ satisfies, simultaneously for every line $x$,

$$
H^{-1}(\eta c)\in x\Lambda^qW
\quad\Longleftrightarrow\quad c\in\mathbb CHx.
$$

Its proof uses a new primitive row tensor of Gram slope below $5/24$, an explicit slice-rank bound, and proper incidence over all lines. A symplectic-power witness promotes by openness to full $H$-variation. Consequently every nonzero extra secondary class has every output representative $d+\eta v$ free of linear factors. The remaining factorless square-zero locus is not excluded.

Together, these results remove the ambient-cycle and later linear-primitive gaps from the common-line construction. Generic equality $\ker K_{\eta,H}=HW$ is still required. A complete row theorem must additionally control chains without a common line and the exceptional quotient families.

## Column support

The [moving-support theorem](moving-support-ten-column-cycle.md) proves that, for every odd $q\ge881$, one full coefficient open has

$$
\gamma:\Lambda^{q+1}H\hookrightarrow\Lambda^{2q+1}R
\quad\text{for every codimension-ten }H\subset R.
$$

The actual carrier-weighted Gram slope tends to $8192/10223<1$. Its explicit margin absorbs the support Grassmannian. Every nonzero degree-$(q+1)$ cycle therefore has support codimension at most nine on this open.

Ten maximal-rank two-forms with independent support normals have their common ambient power kernel inside such an $H$. Thus their powers have no common literal $\gamma$-cycle, simultaneously for every such tuple. The same note proves that any fixed number of powers necessarily retains ambient kernel for sufficiently large $q$; for ten powers this already holds in the stated range. The coefficient removes its cycles, rather than the powers removing all its vectors.

The principal equations still have independent primitives

$$
\gamma a=0,\qquad \Omega_i^s a=\gamma b_i.
$$

Their alignment $b_i=\Omega_i^s v$ would reduce to the completed literal-cycle result. No argument establishes that alignment.

The [mixed supported calculation](supported-mixed-column-obstruction.md) also proves the exact transverse secondary map $C_{\alpha,D}$ and its shear identity. Six odd multipliers need only detect the actual common kernel of the four established even core columns; this is a weaker premise than detecting all of $H_\beta^{q+1}$. Nevertheless, the natural shared-body $6+4$ candidate fails even this weaker premise, because its common primitive cycle space exceeds the full supported cycle target by asymptotic ratio $512/243$. The [local-carrier theorem](odd-multiplier-local-carrier-obstruction.md) rules out the stronger odd-column premise for every fixed even carrier of dimension at most ten and at most seven odd multipliers, for all sufficiently large $q$.

The [actual-multiplier incidence note](20261025-actual-multiplier-high-factor-incidence.md) takes a separate cohomological approach. Existing balanced principal generation already implies that the full multiplier space separates every column class. The new quantitative consequences are that each nonzero class has multiplier rank at least $q+1$, and eight generic actual multipliers detect every class with at least $q-2$ cohomological linear annihilators. Every decomposable multiplier has exact column rank $\binom{2q+1}{q}-2q-2$, independently of the balanced coefficient; consequently any ten decomposable multipliers fail for every odd $q\ge11$. Classes with few linear annihilators still lack the rank-stratum bounds needed for ten unrestricted multipliers.

## Global constraint

Three independent deductions address the all-$N$ part of RC.

* The [cohomological-strength theorem](global-literature-20261025.md) shows that, for each fixed cutoff $p$, every coefficient with some $H_C^j\ne0$, $j\le p$, has bounded exterior strength uniformly in the ambient dimension. The low-cohomology locus is a proper closed polynomial subfunctor. Its explicit bound does not reach a moving central degree. More decisively, the quotient-stable closure of all moving-window defects is the entire exterior-form functor, so that closure cannot prove RC.
* The [equivariant extension theorem](global-recurrence-20261025.md) proves that a single-valued rational $GL(V)$-equivariant rule using only old degree-$q$ coefficients cannot create mixed old/new coefficients when the auxiliary directions have trivial action. The scalar stabilizer $\mu_q$ forces their vanishing. A two-variable step is then two spectators and fails concentration. Independent symplectic data, other extra structure, or sufficient algebraic branching escapes this specified obstruction.
* The [global symplectic transfer](global-symplectic-transfer-20261025.md) proves that the first-wall primitive quotient injection becomes impossible at $N\ge3q+5$, because incoming odd-coefficient boundaries enter. It supplies the exact replacement: a canonical quadratic secondary map on the actual cohomology of $\Lambda V/(\omega^k)$, whose kernel is the almost-Lefschetz defect under the lower gap. Its injection in all dimensions is unproved.

The [source refresh](global-literature-20261025.md#source-refresh) also records the 16 October 2026 revision of the relevant SYK paper. Its rank formula remains conjectural. The input files have not been altered.

## Remaining target

The current first-wall strategy still requires both a row witness and at most ten principal columns. The most focused remaining row problem is minimality of the actual secondary kernel, now with every surviving output representative factorless and with the literal equations above retained. On the column side, the ten-power construction has completed its literal-cycle obligation in the stated uniform range, leaving independent boundary alignment. Neither result supplies the further all-dimensional propagation required by RC.
