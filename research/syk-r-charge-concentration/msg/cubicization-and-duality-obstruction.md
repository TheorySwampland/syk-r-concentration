# Cubicization and duality obstruction

Date: 2026-10-06. Scope: reduction of arbitrary odd-order exterior multiplication to one homogeneous cubic on an ordinary exterior algebra, with enough degree information to transfer central-window concentration. This note gives exact obstructions and an auxiliary-transfer formula. It does not claim that every possible cubic encoding is impossible, and it does not add RC coverage.

## Target and archive boundary

The target is the full quantifier statement in [the baseline](../input/conjectures.baseline.tex): for each odd $q\ge3$ and every $N\ge q$, a nonempty open subset of $\Lambda^q\mathbb C^N$ must have cohomology supported in the closed interval $[(N-q)/2,(N+q)/2]$. All-dimensional GCW is equivalent to all-dimensional RC at fixed $q$. It suffices to handle every even dimension, but a proposed uniform change of model must state which parameters and which forms it covers.

The imported [RESULTS item 46](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md) already proves GCW for $q\le N\le3q$. The cubic result is accepted in every dimension in that snapshot. The potential new payoff of cubicization would therefore be the unbounded higher-order range $q\ge5$, $N>3q$.

The archive's [weighted Koszul normal form](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/weighted-koszul-exterior-normal-form.md) keeps polynomial-variable weight $q-1$ and differential degree $q$. Its [cubic weighted-model transform](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-weighted-model-transform.md) is cubic-to-cubic, retaining both linear and quadratic transferred operators. Neither is a conversion of arbitrary $q$ to an ordinary homogeneous cubic. The archive also uses Clifford filtration for a different [root-of-unity transport obstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/root-unity-ordinary-exterior-obstructions.md); the direct degree-reduction specialization is recorded below without claiming that filtration method as new.

The support obstruction below applies to every higher odd order in every even dimension, including $N>3q$: ordinary degrees cannot be retained by an injection into the cohomology of a concentrated cubic. A separate pointwise obstruction is stronger about the target: for odd $q\ge5$ with $3\nmid q$, the cohomology of a decomposable $q$-form cannot be the cohomology of any cubic, concentrated or otherwise, after a uniform degree shift and tensoring with any finite graded auxiliary space. That obstruction applies to generic inputs at $N=q$ and at the even dimension $N=q+1$.

## A support obstruction in every even dimension

**Theorem.** Let $q\ge5$ be odd, let $N\ge q$ be even, and let $C\in\Lambda^q\mathbb C^N$ be arbitrary. Let $D$ be a cubic on any $M$ generators whose cohomology satisfies cubic GCW. There is no injective graded map $H_C[s]\hookrightarrow H_D$ for any uniform degree shift $s$. There is also no identity $P_D(t)=t^sA(t)P_C(t)$ with $A$ a nonzero Laurent polynomial with nonnegative integral coefficients.

**Proof.** The exact index lemma in the baseline says that all $q$ residue indices $\chi_a(N,q)$ are nonzero when $N$ is even. Each residue complex therefore has nonzero cohomology, independently of $C$. Different residues require different exterior degrees, so $H_C$ has nonzero components in at least $q\ge5$ distinct degrees.

Cubic GCW confines $H_D$ to the closed interval $[(M-3)/2,(M+3)/2]$, which contains at most four integers. A uniform shift preserves the number of supported degrees, so the asserted injection is impossible. For the polynomial identity, choose any exponent with a positive coefficient in $A$; nonnegativity ensures that its shifted copy of the entire support of $P_C$ remains in the product. The product likewise has at least five supported degrees, a contradiction. $\square$

This theorem uses no conjectural assertion about the higher-order input and applies in the entire missing range $N>3q$. It says precisely why a degree-retaining cohomology embedding or positive tensor-factor equivalence cannot transfer the cubic window. A viable reduction must compress or otherwise change degrees, rather than only shift them. It does not exclude a more complicated relation that fails the injection or tensor-factor hypothesis.

## A cubic Euler invariant

For a homogeneous odd form $F\in\Lambda^r\mathbb C^n$, set

\[
P_F(t)=\sum_p\dim H_F^p\,t^p,
\qquad
B_F(t)=\sum_p\operatorname{rank}(M_F:\Lambda^p\to\Lambda^{p+r})t^p.
\]

The identity $h_F^p=\binom np-r_{p-r}-r_p$ gives

\[
P_F(t)=(1+t)^n-(1+t^r)B_F(t).
\tag{1}
\]

Let $\zeta=e^{i\pi/3}$, so $\zeta^2-\zeta+1=0$ and $\zeta^3=-1$. Every cubic $D$ on $M$ ordinary generators, including a special or zero cubic, satisfies

\[
P_D(\zeta)=(1+\zeta)^M\ne0.
\tag{2}
\]

For $z\in\mathbb Z[\zeta]$, its algebraic norm is $z\bar z$. In particular

\[
\operatorname{Nm}(\zeta)=1,
\qquad
\operatorname{Nm}(1+\zeta)=3,
\qquad
\operatorname{Nm}(u+v\zeta)=u^2+uv+v^2\in\mathbb Z.
\tag{3}
\]

Thus the norm of the value in (2) is always a power of three. This constraint concerns every cubic, so it does not require that a constructed auxiliary family meet the generic cubic open set.

## No graded tensor-factor cubicization for two classes of odd order

**Theorem.** Let $q\ge5$ be odd with $3\nmid q$, let $N\ge q$, and let $C$ be any nonzero decomposable $q$-form on $\mathbb C^N$. There do not exist a cubic $D$ on any finite-dimensional ordinary exterior space, an integer $s$, and a Laurent polynomial $A(t)\in\mathbb Z[t,t^{-1}]$ such that

\[
P_D(t)=t^sA(t)P_C(t).
\tag{4}
\]

In particular there is no such graded cohomology equivalence with a finite graded tensor factor, whose Hilbert polynomial would have nonnegative integral coefficients. Neither $D$ nor the factor is required to be uniform in $C$.

**Proof.** Write $V=U\oplus W$, $\dim U=q$, and $C=\operatorname{vol}_U$. The only nonzero map on $\Lambda U$ is from degree zero to degree $q$. Therefore

\[
P_C(t)=\bigl((1+t)^q-1-t^q\bigr)(1+t)^{N-q}.
\tag{5}
\]

Put $a=1+\zeta$; then $a^2=3\zeta$ and $a^6=-27$. If $q=6\ell+1$, $\ell\ge1$, direct substitution gives

\[
(1+\zeta)^q-1-\zeta^q
=a\bigl((-1)^\ell3^{3\ell}-1\bigr).
\tag{6}
\]

If $q=6\ell+5$, $\ell\ge0$, it gives

\[
(1+\zeta)^q-1-\zeta^q
=(\zeta-2)\bigl((-1)^\ell3^{3\ell+2}+1\bigr).
\tag{7}
\]

In either case the integer in parentheses has absolute value greater than one and is coprime to three. Since $\operatorname{Nm}(\zeta-2)=3$, equations (5)–(7) yield

\[
\operatorname{Nm}P_C(\zeta)=3^{N-q+1}b^2,
\qquad |b|>1,\quad \gcd(b,3)=1.
\tag{8}
\]

Evaluating (4) at $\zeta$ forces $A(\zeta)\ne0$ by (2). Its norm is a nonzero integer by (3). Taking norms in (4) would give

\[
3^M=\operatorname{Nm}(A(\zeta))\,3^{N-q+1}b^2,
\]

which is impossible because the right side has a prime divisor different from three. $\square$

For the quintic volume, the particularly simple value is

\[
P_C(\zeta)=10(\zeta-2),\qquad
\operatorname{Nm}P_C(\zeta)=300
\quad(N=q=5).
\]

All nonzero $q$-forms are decomposable when $N=q$ or $N=q+1$. For the latter assertion use $\Lambda^{N-1}V\simeq V^*\otimes\det V$: every nonzero covector can be put in one coordinate direction. Consequently this is not merely an obstruction at special inputs. At the even-dimensional generic input $(N,q)=(q+1,q)$, it rules out (4) whenever $q\ge5$ and $3\nmid q$.

These generic counterexamples lie in the already proved short range. They exclude an equivalence required uniformly at all admissible parameters. They do not by themselves exclude a construction required only for generic inputs in $N>3q$, where decomposable forms are special.

The theorem requires the original cohomology grading to be retained up to one shift and a tensor factor. It does not exclude a construction that changes degrees separately in each residue, uses a distinguished subquotient instead of all cubic cohomology, or retains further operators. When $3\mid q$, $\zeta^q=-1$ and equation (1) already gives $P_C(\zeta)=(1+\zeta)^N$ for every $C$. The present cyclotomic invariant supplies no obstruction in that case.

## Even ungraded scalar preservation fails

There is no cubic on any number of generators whose total cohomology dimension is $30$. Since a quintic volume on five generators has $2^5-2=30$ cohomology classes, a universal cubicization preserving the cohomology merely as an ungraded vector space is already impossible without an additional factor or subquotient.

Here is a symbolic proof. If $D\ne0$ is cubic on $M$ generators, choose a three-plane $U$ on which its volume coefficient is nonzero, and a complement $W$. Multiplication on $\Lambda W$, followed by projection to $\Lambda^3U\otimes\Lambda W$, is that nonzero coefficient times the identity. Hence

\[
\operatorname{rank}M_D\ge2^{M-3},\qquad
\dim H_D\le3\cdot2^{M-2}.
\tag{9}
\]

For $3\le M\le5$, this gives $\dim H_D\le24$. On the other hand the sum of the absolute cubic residue indices gives the lower bound

\[
\dim H_D\ge
\begin{cases}
2\cdot3^{(M-1)/2},&M\text{ odd},\\
4\cdot3^{M/2-1},&M\text{ even}.
\end{cases}
\tag{10}
\]

For completeness, reduce $(1+t)^M$ modulo $1+t^3$ and write its coefficients as $(a,b,c)$. They obey $a-b+c=0$ for $M\ge1$, because evaluation at $t=-1$ vanishes. Multiplication by $(1+t)^2$ then sends this triple to $3(-c,a,b)$, so the sum of its absolute values is multiplied by three every two dimensions. The initial values at $M=1,2$ are $2,4$, proving (10). Thus every $M\ge6$ has $\dim H_D\ge36$. Finally $D=0$ has cohomology dimension $2^M$, never $30$, also covering $M<3$.

This result is distinct from the graded tensor-factor theorem: it allows arbitrary relabeling of the cohomology degrees but no extra factor. Neither statement claims to exclude every encoding involving additional cohomology.

## Exact transfer through a cubic auxiliary block

There is also a uniform obstruction to producing a scalar higher-order differential by eliminating a concentrated cubic auxiliary block.

Let $V$ be the old space and $U$ an auxiliary space, both with ordinary degree-one generators. Every homogeneous cubic on their direct sum has a unique decomposition

\[
D=T+\delta_1+\delta_2+\delta_3,
\quad
T\in\Lambda^3U,
\quad
\delta_r\in\Lambda^rV\otimes\Lambda^{3-r}U.
\tag{11}
\]

Choose a normalized contraction of $(\Lambda U,M_T)$ onto its graded cohomology $H_T$, with auxiliary homotopy $h$ of degree $-3$, and extend it across $\Lambda V$ with the usual tensor signs. Let $I,P$ be the extended inclusion and projection, and write $\delta=\sum_r\delta_r$. The finite homological perturbation formula is

\[
d_{\mathrm{eff}}
=\sum_{k\ge0}(-1)^kP M_\delta(hM_\delta)^kI
\quad\text{on}\quad\Lambda V\otimes H_T.
\tag{12}
\]

Indeed, $hM_{\delta_r}$ has bidegree $(r,-r)$, so it strictly lowers auxiliary degree. This proves termination without a completion or convergence assumption.

A word with coefficient degrees $r_0,\ldots,r_k$ has old degree $R=\sum_i r_i$ and auxiliary degree

\[
\sum_i(3-r_i)-3k=3-R.
\]

All operators in (12) respect the old exterior-module action with its super sign. Therefore each old-degree-$R$ exterior coefficient is accompanied by an auxiliary operator of the form

\[
A_R:H_T^a\longrightarrow H_T^{a+3-R}.
\tag{13}
\]

This yields the following exact consequences.

* For $R>3$, every such coefficient operator strictly lowers auxiliary degree and is nilpotent. It cannot be a nonzero scalar identity or an invertible endomorphism of the full auxiliary cohomology.
* If $H_T$ has degree width $w$, no old-degree coefficient with $R>w+3$ can occur. In particular a cubic auxiliary form satisfying GCW has $w\le3$, so it cannot produce an old term of odd degree $q\ge7$ at all. If its cohomology lies in two adjacent degrees, then $w\le1$, excluding every odd old degree $q\ge5$.
* Even when a sufficiently wide auxiliary block permits a high-order term, that term is matrix-valued between different auxiliary degrees. Replacing it by scalar multiplication on the old exterior algebra drops actual surviving data.

For example, suppose the entire transfer happened to be $M_C\otimes A_q$ for some nonzero $q$-form with $q>3$ and some nonzero auxiliary cohomology space $W=H_T$. Equation (13) makes $A_q$ nilpotent, so $\ker A_q\ne0$. Ordinary tensor-product rank then gives

\[
\begin{aligned}
\dim H(d_{\mathrm{eff}})
-\dim W\,\dim H_C
&=2\operatorname{rank}(M_C)\bigl(\dim W-\operatorname{rank}A_q\bigr)\\
&=2\operatorname{rank}(M_C)\dim\ker A_q>0.
\end{aligned}
\tag{14}
\]

Thus this most direct higher-order term has unavoidable extra cohomology. Further mixed operators, a wide nongeneric auxiliary block, a further reduction, or a distinguished subquotient are genuine additional requirements, not optional bookkeeping. Equations (12)–(14) do not rule out constructions that retain and control those features.

## Why substitution and duality do not lower the order

An ordinary algebra substitution cannot provide the missing conversion. A unital homomorphism between finite exterior algebras sends each nilpotent element into the radical of the target; hence it preserves every radical power. A homogeneous $q$-form belongs to $\mathfrak m^q$, so its image belongs to $\mathfrak m^q$. For $q>3$, that image cannot be a nonzero homogeneous cubic. This remains true for substitutions using additional exterior variables and for ungraded algebra homomorphisms. Ordinary polarization or replication of linear variables preserves the degree instead of reducing it.

Hodge/complement duality is a different operation, but it also fails to produce the proposed lower-order multiplier. Fix a volume covector $\Omega\in\Lambda^NV^*$ and define $\star\alpha=\iota_\alpha\Omega$. For $\alpha\in\Lambda^pV$,

\[
\star(C\wedge\alpha)=(-1)^{pq}\iota_C(\star\alpha).
\tag{15}
\]

The transformed operator is contraction by the same $q$-vector; its order is still $q$. It is not multiplication by the complementary form $\star C$. For a decomposable $C$, the total ranks of these two proposed multipliers are

\[
\operatorname{rank}M_C=2^{N-q},\qquad
\operatorname{rank}M_{\star C}=2^q.
\tag{16}
\]

They usually differ, precluding even ungraded conjugacy. In particular $N=q+3$ makes $\star C$ cubic, but for $q>3$ the two ranks are $8$ and $2^q$. Furthermore that dimension is already in the accepted short range. In the unresolved range $N>3q$, the complementary order $N-q$ exceeds $2q$, so complementing the coefficient does not reach a fixed low order anyway.

More generally, let $W\oplus W^*$ carry the canonical anticommutation pairing and act on $\Lambda W$ by creation and contraction. Its complex Clifford algebra acts faithfully as $\operatorname{End}(\Lambda W)$. A nonzero pure $q$-creation operator has nonzero degree-$q$ principal symbol, so it lies in filtration $F_q$ and not in $F_{q-1}$. Every linear canonical/Bogoliubov change preserves this filtration. Therefore, even after adding arbitrary spectator generators, no such transformation can carry $M_C$ with $q>3$ into a pure cubic multiplier, which belongs to $F_3$. Partial particle-hole transformation is included in this statement. Nonlinear conjugation or projection is outside its scope.

Likewise, a nonzero chain map of a fixed ordinary-degree shift cannot intertwine a degree-$q$ differential and a degree-three differential while remaining injective on the nonzero differential image: the two sides would have different degrees. Regrading the separate residue chains can avoid that formal mismatch, but then the action of every old exterior generator cannot continue to have degree one. If the new degree assigned to an old degree-$p$ vector is $g(p)$, generator compatibility requires $g(p+1)-g(p)=1$, whereas compatibility with the differential requires $g(p+q)-g(p)=3$; the two equations force $q=3$. Such a regrading needs a new proof relating its support back to the original central charge.

## Remaining possibility

A new cubic reduction capable of proving the full conjecture must evade the precise hypotheses excluded above. It would need an actual homogeneous cubic on ordinary degree-one generators and a proved recovery map for the original cohomology or its vanishing, with every change in degree stated. For a construction landing in a special cubic family, it must additionally prove that the needed family meets the generic cubic GCW locus; genericity in the ambient coefficient space alone does not imply that intersection. If recovery uses a subquotient, convergence page, or further differential, those data must be controlled as well.

The index-support obstruction excludes a degree-retaining injection or positive tensor-factor equivalence into a GCW cubic for every higher odd order and every even dimension, including the unresolved range. The cyclotomic obstruction additionally excludes any cubic target for the indicated decomposable inputs, even after a finite graded tensor factor. The transfer formula shows why an auxiliary cubic with already concentrated cohomology cannot silently manufacture arbitrary old degree. Hodge duality, ordinary substitution, and linear canonical transformations do not remove these obstructions. No alternative construction satisfying all the needed conditions is established here.
