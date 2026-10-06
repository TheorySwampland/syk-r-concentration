# Cubicization and duality independent review

Date: 2026-10-06.

Reviewer: `/root/upstream_map/bgg_structure/jacobian_audit`.

Reviewed source: [cubicization-and-duality-obstruction.md](cubicization-and-duality-obstruction.md), repository path `research/syk-r-charge-concentration/msg/cubicization-and-duality-obstruction.md`.

Reviewed source SHA-256: `911197acad5fbfe72c1ccd4664c27027008b44422f78e0553a80c03497d196ce`.

Status: **PASS** for the direct mathematical claims and their stated scope. The reviewer did not derive the note's new obstruction theorems before receiving this review task. The complete source at the hash above was reread, and its actual hash was verified. The source was not edited during this review. No correction is required.

## Support obstruction

* For even $N$, the baseline's exact index lemma makes all $q$ residue indices nonzero. For every input $C$, each residue complex must therefore have nonzero cohomology. Distinct residues require distinct exterior degrees, so the number of supported degrees is at least $q$, without assuming genericity or higher-order GCW.
* A cubic satisfying GCW on $M$ generators has at most four supported integer degrees: there are three integers in its prescribed interval when $M$ is even and four when $M$ is odd. A uniform shift does not change the number of supported degrees. Thus the asserted graded injection is impossible for every odd $q\ge5$ and every admissible even $N$, including even $N>3q$.
* If $A$ is a nonzero Laurent polynomial with nonnegative coefficients, any exponent in its support produces a translate of the entire support of $P_C$ inside the support of $A P_C$. There is no cancellation. Consequently the positive tensor-factor identity is also impossible under the same hypotheses.
* This theorem requires the target cubic itself to satisfy GCW. It does not assert the same support bound for every special cubic, and it does not exclude recovery maps that fail the stated injection or tensor-factor hypotheses. This distinction from the arbitrary-cubic cyclotomic theorem is correctly retained.

## Cyclotomic obstruction

* Equation (1) follows by summing $h_F^p=\binom np-r_{p-r}-r_p$ over all exterior degrees. The term for incoming boundaries is exactly $t^rB_F(t)$, so the displayed polynomial identity has the correct shift.
* At $\zeta=e^{i\pi/3}$, every cubic satisfies $P_D(\zeta)=(1+\zeta)^M$, including the zero cubic. The norm identities in (3) are correct because $\zeta+\bar\zeta=1$ and $\zeta\bar\zeta=1$. A nonzero element of $\mathbb Z[\zeta]$ has positive integral norm.
* For a decomposable $q$-form, equation (5) correctly removes degree zero and degree $q$ from the volume-block cohomology and tensors with the spectator exterior algebra.
* The factorizations (6) and (7) are correct. Writing $a=1+\zeta$ gives $a^2=3\zeta$, $a^6=-27$, and $a^5=9(\zeta-2)$. For $q=6\ell+1$, subtraction of $1+\zeta^q=a$ yields (6). For $q=6\ell+5$, subtraction of $1+\zeta^q=2-\zeta$ yields (7). In both cases the integer factor $b$ has $|b|>1$ and is prime to three under the stated bounds on $q$ and $\ell$.
* Equation (8) follows with exponent $N-q+1$. A Laurent polynomial evaluated at $\zeta$ is still an algebraic integer because $\zeta$ is a unit. Evaluating the proposed identity (4) forces its auxiliary value to be nonzero; taking norms then leaves a prime divisor of $b$ on the right side of a power of three. This proves the theorem even for signed integral Laurent factors, hence also for Hilbert polynomials of finite graded auxiliary spaces. The quintic value $10(\zeta-2)$ and its norm $300$ are correct.
* Every nonzero $q$-form is decomposable at $N=q$ and $N=q+1$. Therefore the obstruction includes generic inputs at the even dimension $N=q+1$. The added scope paragraph is necessary and correct: these generic instances lie in the accepted short range, and the theorem does not by itself exclude a construction required only for generic inputs with $N>3q$. Decomposable forms are special there. When $3\mid q$, the same root satisfies $1+\zeta^q=0$, so this invariant supplies no obstruction.

## Ungraded obstruction

* Equation (9) is valid without a rank search. For a nonzero cubic coefficient on a three-dimensional summand $U$, restriction to $\Lambda W$ followed by projection to $\Lambda^3U\otimes\Lambda W$ is injective up to that nonzero scalar. Hence the total multiplication rank is at least $2^{M-3}$, and the square-zero identity gives total cohomology at most $3\cdot2^{M-2}$.
* The residue-index recurrence proving (10) is correct. Modulo $1+t^3$, the relation $a-b+c=0$ holds for $M\ge1$. Direct multiplication by $(1+t)^2$ gives $3(-c,a,b)$, so the absolute-index sum grows by a factor of three every two dimensions. The initial sums are $2$ and $4$.
* These bounds exclude total cubic cohomology dimension $30$: a nonzero cubic with $3\le M\le5$ has at most $24$ classes, and every cubic with $M\ge6$ has at least $36$. Zero cubics, including all cases with fewer than three generators, have total cohomology $2^M$. This is an obstruction to preservation of the ungraded vector space without an extra factor; it is not an obstruction to every encoding with additional cohomology.

## Auxiliary transfer

* The decomposition (11) is the ordinary exterior bidegree decomposition. With contraction convention $M_Th+hM_T=1-IP$ and the usual tensor signs, the alternating transfer formula (12) is the homological perturbation formula for the source's normalization.
* Each $hM_{\delta_r}$ has bidegree $(r,-r)$ for $r\in\{1,2,3\}$. It strictly lowers auxiliary exterior degree, so the transfer terminates on the finite exterior algebra without a convergence hypothesis.
* A word containing $k+1$ perturbations and $k$ auxiliary homotopies has total old degree $R=\sum_i r_i$ and auxiliary degree $\sum_i(3-r_i)-3k=3-R$. The old exterior-module compatibility, with its super sign, therefore gives exactly the operator degree in (13).
* For $R>3$, each coefficient operator strictly lowers the finite auxiliary grading and is nilpotent. It cannot be a nonzero scalar identity or an invertible endomorphism of the complete auxiliary cohomology. If that cohomology has width $w$, all coefficients with $R>w+3$ vanish. In particular width at most three excludes odd old degrees at least seven, and width at most one excludes odd old degrees at least five.
* Equation (14) follows from ordinary tensor-product rank and $\dim H(d)=\dim E-2\operatorname{rank}d$ for a square-zero operator. For the original odd $q>3$, the operator $A_q$ has negative auxiliary degree; on nonzero $W$ its kernel is nonzero. Since nonzero $C$ gives positive multiplication rank, the asserted excess is strictly positive. The calculation applies when the entire transfer is the displayed single tensor term. It does not eliminate constructions that retain other terms or perform a further justified reduction.

## Substitution and duality

* A unital algebra homomorphism between finite ordinary exterior algebras maps nilpotent elements into the target radical and consequently preserves its powers. The image of a $q$-form for $q>3$ therefore cannot be a nonzero homogeneous cubic. Additional exterior generators and removal of the grading requirement on the homomorphism do not evade this argument.
* Equation (15) has the correct sign for the convention $\iota_{v_1\wedge\cdots\wedge v_p}=\iota_{v_p}\cdots\iota_{v_1}$. Complement duality produces contraction by the same $q$-vector, not multiplication by the complementary form. For decomposable $C$, the ranks in (16) are respectively $2^{N-q}$ and $2^q$. At $N=q+3$ and $q>3$, they are $8$ and $2^q$, so the suggested cubic multiplier is not even conjugate as an ungraded linear map.
* The Clifford filtration argument is valid for the stated linear canonical transformations. The complex Clifford algebra of $W\oplus W^*$ acts faithfully on $\Lambda W$, a nonzero pure $q$-creation operator has nonzero symbol in degree $q$, and a linear canonical automorphism preserves the filtration in both directions. It cannot send this operator into $F_3$ when $q>3$. Adding spectators and partial particle-hole changes preserve these facts. Nonlinear conjugation and projection remain outside the claim.
* A fixed-degree-shift chain map intertwining degree-$q$ and degree-three differentials must send the original differential image to zero when $q\ne3$, because its two intertwining expressions have distinct degrees. Thus it cannot also be injective on that nonzero image. A regrading that preserves the degree-one action of every old exterior generator forces $g(p+q)-g(p)=q$, contrary to the required value three unless $q=3$. The note correctly leaves residue-dependent regrading with changed generator degrees outside this obstruction.

## Scope and status

The accepted support theorem excludes a uniformly shifted graded injection or positive tensor-factor equivalence into a GCW cubic for every higher odd order and every admissible even dimension, including the unresolved range. The separately accepted cyclotomic theorem excludes arbitrary cubic targets for decomposable forms of odd order $q\ge5$ with $3\nmid q$, including generic inputs at $N=q$ and $N=q+1$. The independent ungraded obstruction and exact auxiliary-transfer restrictions are also accepted within their explicit hypotheses.

These results do not prove RC or GCW, do not supply a generic counterexample to either concentration statement, and do not add parameter coverage. The support theorem excludes the stated degree-retaining reductions even for generic inputs in the unresolved even-dimensional range; constructions that change degrees or fail its recovery hypotheses remain outside that conclusion. The results do not exclude every subquotient construction, every residue-dependent regrading, or every nonlinear transformation. The need to control the actual constructed cubic family and its recovery map is correctly retained.

This review independently checks the complete note's direct algebra and logical scope. It treats the cited imported RC/GCW coverage and archive results as the stated prior boundary; it does not recertify those sources. No numerical rank computation, finite replay, or exploratory expansion was performed.
