# Supersymmetric Lefschetz review

Date: 2026-10-06. Reviewer: Lacia, /root/critical_pfaffian/q9_schur_criterion. **PASS for the complete frozen source, without correction.**

The exact boundary-loss formula, normalized sufficient partial-power condition, weighted specialization, projected commutator, and literal ambient-lowering classification are valid. The generic-rank argument correctly identifies the harmonic strict inequality as equivalent to the desired lower vanishing. No independent uniform spectral estimate is established. The full-space counterexample and the infinite family obstructing full centered Lefschetz have the stated scopes.

## Source binding and independence

The complete [source](supersymmetric-lefschetz-progress.md) was read after freeze at SHA-256

    36a37b94bf65ed43b74d79bce5eac8f505c5e1f1ca9aae914542d94206d30927

All eleven complete direct premise and review files were read, and their current hashes match the source. Paths in the following table are relative to the research unit.

| Source or review | SHA-256 |
| --- | --- |
| [BGG source](bgg-global-structure.md) | 82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021 |
| [BGG review](bgg-global-structure-review.md) | fd38937d76a0c4fe91fbb9e9952c9b165a42c00f3166612ea5531d9610e3dfcb |
| [Weighted-socle source](two-variable-weighted-socle.md) | 02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de |
| [Weighted-socle review](two-variable-weighted-socle-review.md) | 0b8a0038d1f5bd7affc39dc0de564b4083f240a9399589fce3455b6406fc5103 |
| [Mixed-incidence source](two-variable-mixed-incidence.md) | c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780 |
| [Mixed-incidence review](two-variable-mixed-incidence-review.md) | b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b |
| [Two-variable criterion](two-variable-auxiliary-induction-criterion.md) | 325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb |
| [Quadratic-depth source](two-variable-quadratic-depth-obstruction.md) | 30a208c129d5b7310e38b18b0f45454e3f19411bad6bd8dec6688590ffd07a4c |
| [Even-auxiliary review](even-auxiliary-induction-review.md) | e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1 |
| [All-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) | b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c |
| [Final cubic transcription acceptance](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-all-dimensions-tex-final-status-addendum.md) | 6f8468f03d689fd0703fda0752041e17a86449256ba2ea7b79346d765136b5a4 |

The preceding complete [cubic transcription review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-all-dimensions-tex-transcription-independent-review.md) was also read and hash-checked at d80117458f63f70e24f296e7d6946b0131d3e3859ee779cbde4ec61292f6bc54. Its three requested status, ordering, and notation corrections are explicitly accepted by the final addendum at the current theorem hash. The historical finite certificates are imported as accepted results; none was replayed.

This reviewer did not derive, draft, or developmentally check the source. Earlier reviews of other critical-degree and weighted-port arguments are disclosed background, not participation in this source. The uninvolved component reviewer longest_even_port_check read the full source for context and independently checked the Hodge identity, norm constants, weighted metric, contraction signs, right-ideal test, cubic example, and projected commutator. It returned PASS without correction. This reviewer checked the complete source and dependency assembly, including the generic-GCW, full-space counterexample, descent, and centered-parity arguments.

The review is analytic. No differential matrix, numerical rank or determinant trial, count replay, finite certificate replay, or generator inspection was performed. The Markdown style skill was applied. Only this review was written; no source, earlier review, aggregate, or input was edited, and no commit was made.

## Exact boundary loss

For nonzero odd $C$, the differential $d=\mu_C$ squares to zero and is nonzero, so the finite positive semidefinite Hamiltonian has a smallest positive eigenvalue. Its Hodge decomposition retains both the actual incoming image and the outgoing condition. The Green operator commutes with $d$ and $d^\dagger$, since the Hamiltonian does and its inverse is taken on the orthogonal complement of the harmonic space.

For $\alpha\in\mathcal H^p$, the vector $w=L^k\alpha$ is closed because the even multiplier $L$ commutes with $d$. Set $\beta=Gd^\dagger w$. Then

$$
w=Pw+d\beta,\qquad d^\dagger\beta=0,\qquad
\Delta\beta=d^\dagger w.
$$

Here $d^\dagger w$ is orthogonal to the harmonic space, justifying the last equality. Orthogonality of harmonic vectors and boundaries, followed by $d^\dagger\beta=0$, gives

$$
\|PL^k\alpha\|^2
=\|L^k\alpha\|^2-\|d\beta\|^2
=\|L^k\alpha\|^2-
\langle Gd^\dagger w,d^\dagger w\rangle.
$$

Since $d^\dagger\alpha=0$, one has $d^\dagger w=[d^\dagger,L^k]\alpha=A_k\alpha$. This proves the exact identity in the source. The subtracted term is precisely the norm of the actual boundary component; the proof neither removes boundaries from the problem nor assumes a contraction commuting with $L$.

On the ambient Lefschetz string with primitive bottom $b=p-2j$, the squared norm multiplier is

$$
\frac{(j+k)!}{j!}\,
\frac{(m-p+j)!}{(m-p+j-k)!}.
$$

When $p+k\le m$, both products are nondecreasing with $j$, with minimum

$$
c_{p,k}=k!\frac{(m-p)!}{(m-p-k)!}>0.
$$

The orthogonal string decomposition therefore gives the stated lower norm bound for every degree-$p$ vector. In odd dimension, the spectator summand has old exterior degree $p-1$ and hence a no-smaller bound. This validates the same constant with $m=\lfloor N/2\rfloor$.

Consequently the strict harmonic inequality in (3) is sufficient for the induced power to be injective. It is a sufficient estimate using the ambient minimum, not a claim that the exact norm of every vector equals that minimum. Since $0\le G\le\lambda_C^{-1}$, the full-degree operator bound (4) is a stronger sufficient condition. Restricting that operator norm to the harmonic domain gives the stated weaker sufficient condition.

## Actual coefficient operator and cubic example

For odd $C$, applying the contraction product rule twice gives

$$
[\Lambda,\mu_C]
=\mu_{\Lambda C}
+\sum_i\left(
\mu_{\iota_{a_i}C}\iota_{b_i}
-\mu_{\iota_{b_i}C}\iota_{a_i}
\right).
$$

The differentiated coefficients in the sum have even degree, which accounts for these signs. Taking adjoints gives $[\Lambda,d]^\dagger=[d^\dagger,L]$; the ordinary power-commutator identity then yields the ordering in (7). Thus the estimates concern literal contraction and multiplication operators of the same actual form.

An identity $A_k=Ud+Vd^\dagger$ on the indicated source degree kills every harmonic input. With boundary loss zero, the ambient lower bound supplies injection. The source does not assert a general such identity, and the review does not infer one from the displayed form of the commutator.

For the two disjoint cubic volumes, the harmonic tensor description is correct with the specified orthogonal metric. Bottom harmonic vectors have bidegree $(1,1)$, and their cross-quadratic images have bidegree $(2,2)$. Both cubic contractions kill that image, so it is harmonic and $A_1\mathcal H^2=0$. The constant is $c_{2,1}=1$, proving the accepted physical endpoint injection, and duality makes it an isomorphism.

The example also correctly distinguishes this port from an $\mathfrak{sl}_2$ structure on cohomology. For $\alpha=L1$, one has $\Lambda\alpha=3$ and $\Lambda L^2 1=4L1$. The scalar space is nonharmonic, while $\alpha$ and $L\alpha$ are harmonic. Hence the projected lowering kills $\alpha$ but sends the projected raising of $\alpha$ to $4\alpha$. The centered grading would instead give $\alpha$.

The general correction formula follows by inserting $1=P+Q$ into $P[\Lambda,L]P$. With $B=QLP$ and $D=Q\Lambda P$, the discarded terms are exactly

$$
P\Lambda QLP=B^\dagger B,\qquad
PLQ\Lambda P=D^\dagger D.
$$

Their signs in (10) are therefore $-B^\dagger B+D^\dagger D$. Degree preservation of $P$ identifies the remaining ambient term with $(m-\deg)|_{\mathcal H}$. Neither correction is forced to vanish by supersymmetry.

## Weighted metric and bottom condition

The prescribed truncated-polynomial norms give

$$
\frac{\|t^j\|^2}{\|t^{j-1}\|^2}=j(r-j),
\qquad
\mu_t^\dagger(t^j)=j(r-j)t^{j-1}.
$$

Thus the commutator on $t^j$ is $r-1-2j$, including the truncation endpoint. Tensoring with the ordinary exterior Lefschetz action gives

$$
[Q^\dagger,Q]=n+r-1-\deg=M-\deg.
$$

This positive metric makes the ambient representation an orthogonal sum of the same normalized finite strings. The previous norm proof therefore applies with $M$ in place of $m$. The Hodge proof applies as well because the actual $Q$ is even and commutes with the weighted odd multiplier.

For the accepted weighted parameters, $\ell=M-(h+1)$. At $p=\ell$ and $k=h+1$, the minimum squared norm multiplier is exactly

$$
k!\frac{(M-\ell)!}{(M-\ell-k)!}=(k!)^2.
$$

This proves the constant in (11). If $\ell<0$, there is no bottom vector to test. If $d=0$, the identity uses $G=0$ directly and does not invoke an undefined positive gap. These cases are handled correctly.

Under the strict condition, the actual coefficient $(t+\omega)^{h+1}$ injects the old bottom into its complementary endpoint. Its pure $t^{h+1}$ term vanishes because $r\le h+1$, so it lies in the permitted physical coefficient space. The accepted two-variable cone criterion then gives the stated support advance with a free second variable.

Separate successful witnesses for all required lengths would define nonempty support opens in the common coefficient space, to which the accepted intersection argument applies. The norm criterion itself does not supply those witnesses, show that it persists after a cone, or bypass the one-primary parity and quadratic-inheritance obstructions. The full mixed extension retains its secondary operation.

## Generic-rank implication and exact limitation

On the common nonempty open where all differentials have maximal rank, the cycle spaces are locally vector bundles. Extending a cycle locally and differentiating in every actual coefficient direction gives

$$
D\alpha=-C\,\partial_D\alpha
\qquad(D\in\Lambda^qV).
$$

Thus every degree-$q$ exterior coefficient acts trivially on cohomology. Factoring higher-degree exterior monomials through degree $q$ proves $\mathfrak m^qH_C=0$. This uses the full coefficient open and is distinct from iterating a first-derivative null-homotopy. The source makes no pointwise claim for every special coefficient.

For even $N=2m$ and $k=(q+1)/2$, the induced $L^k$ is consequently zero on this open. The degrees $p\le m-k$ are exactly the strict lower degrees outside the closed GCW window. For a nonzero harmonic vector in any such degree, the exact boundary-loss identity becomes

$$
\langle GA_k\alpha,A_k\alpha\rangle
=\|L^k\alpha\|^2
\ge c_{p,k}\|\alpha\|^2.
$$

The Green-operator bound gives the second inequality in (13). Hence the strict condition on harmonic inputs can hold there exactly when the harmonic space is zero. If it is zero, the condition is vacuous; if it is nonzero, every nonzero vector violates it. This verifies the source's explicit warning that the restricted criterion is an exact diagnostic equivalent to lower vanishing, not an independent theorem establishing that vanishing.

A separately proved full-degree norm bound or a literal annihilating operator identity would be stronger usable input. None is furnished for the general family. If such input held in every strict lower degree at one coefficient in the generic-rank open, duality would remove the upper strict degrees and prove GCW at that pair.

The conditional global assembly has the correct quantifiers. Vanishing at one actual coefficient gives a nonempty full-coefficient open for that fixed pair. An even-dimensional witness with support $[m-(q-1)/2,m+(q-1)/2]$ acquires precisely the closed odd window after one free spectator. The remaining $N=q$ volume case and the already accepted short range do not supply any missing higher-dimensional estimate. No infinite intersection across dimensions is asserted.

## Full-space equality counterexample

At $N=q+1=2k$, every nonzero $(N-1)$-form is unitarily equivalent to a scalar multiple of a coordinate volume on an $(N-1)$-plane. Its only nonzero differential arrows are from degree zero to degree $N-1$, and from degree one to degree $N$. Both have the sole nonzero singular value $\|C\|$. Thus all positive Hamiltonian eigenvalues are $\|C\|^2$, proving $\lambda_C=\|C\|^2$.

In the fixed normalized Darboux basis,

$$
L^k1=k!\operatorname{vol}_V,\qquad
\|d^\dagger\operatorname{vol}_V\|=\|C\|.
$$

Since $d^\dagger1=0$, the squared full degree-zero commutator norm is $(k!)^2\|C\|^2$. The constant is $c_{0,k}=(k!)^2$. Therefore the full-space bound is exactly an equality and fails its strict requirement, while $H_C^0=0$ because $C\ne0$.

This proves that the full-space strict bound is stronger than necessary and cannot hold unchanged as an all-parameter theorem. It does not contradict the harmonic condition, whose degree-zero domain is zero here, nor exclude an independently proved estimate in a different range.

## Literal lowering and homotopy correction

If $\Lambda_\omega$ preserves the principal ideal $(C)$, then $\Lambda_\omega C=0$ because its degree is $q-2$, below the ideal. Likewise $\Lambda_\omega(Cv)=0$ for every vector $v$, because this has degree $q-1$. Substituting the actual contraction formula gives

$$
\sum_i\left(
b_i(v)\iota_{a_i}C-a_i(v)\iota_{b_i}C
\right)=0.
$$

Varying $v$ through a Darboux complement to the radical separately forces every symplectic-direction contraction of $C$ to vanish. This is equivalent to $C\in\Lambda^qR$. Conversely, for such $C$, all differentiated terms vanish, so $[\Lambda_\omega,d]=0$. The operator preserves cycles and boundaries. This proves both directions of (14), including the rank-zero case.

For maximal rank, $\dim R$ is at most one, so no nonzero form of degree at least three satisfies that condition. The obstruction holds even if the maximal-rank quadratic is chosen after the coefficient.

For the specified correction $[d,T]_{\rm s}$, the degree of $T$ makes $TC$ and $T(Cv)$ zero, and $dC=d(Cv)=0$. Hence the correction vanishes on the two boundary types that already force the classification. It cannot repair descent. Its supercommutator with $d$ is also zero by $d^2=0$, consistent with the stated unchanged coefficient commutator. Corrections adding an actual boundary to a cycle's output likewise cannot alter these low-degree outputs, where no boundary exists.

This conclusion concerns literal ambient lowering and the stated correction class. It does not prohibit an operator defined on chosen harmonic representatives, a different weighted free-model construction, or an unspecified corrected action. The projected operator always exists, while the earlier exact commutator formula explains why it need not be part of an $\mathfrak{sl}_2$ representation.

## Centered-power parity and premise scope

For even $N=2m$, the top pairing of $L^{m-p}$ on $H_C^p$ has symmetry $(-1)^p$. Thus any odd-dimensional odd-degree group below the center makes that map singular for every actual quadratic.

The accepted cubic theorem gives the generic profile

$$
3^{m-1}t^{m-1}(1+t)^2.
$$

For even $m$, its bottom degree $m-1$ is odd and its dimension is odd. The quadratic endpoint action is therefore singular for every quadratic at every coefficient in that accepted open. This gives the claimed infinite family $N\equiv0\pmod4$, including unbounded dimensions beyond $3q$. Cubic GCW itself remains valid. An $\mathfrak{sl}_2$ action with the actual quadratic raising and the stated centered grading would force the forbidden centered-power isomorphisms and is excluded there.

In odd dimension, the proposed single grading center $N/2$ would give half-integral eigenvalues for the Cartan normalization in which the quadratic changes weight by two. Finite-dimensional characteristic-zero $\mathfrak{sl}_2$ modules have integral Cartan weights. The ambient maximal-rank construction instead splits into the spectator-free and spectator-containing centers $m$ and $m+1$. The source correctly supplies no induced cohomological action with those two centers.

The other accepted premise scopes are retained. The BGG source distinguishes generic coefficient annihilation from derivative null-homotopies and from abstract supersymmetry. The corrected weighted-socle theorem supplies a zero common kernel above its threshold, not an injective member. The mixed-incidence source retains the actual secondary solvability codimension and gives exactly $2\rho+\epsilon+\eta$; it proves no universal inequality making the bad projection proper. None supplies the missing norm estimate or weighted witness by implication.

## Disposition

**PASS at SHA-256 36a37b94bf65ed43b74d79bce5eac8f505c5e1f1ca9aae914542d94206d30927, without correction.** The boundary-loss and literal-descent results are exact statements about actual principal-form cohomology, and the norm conditions are correctly normalized sufficient criteria. Their limitations are explicit and mathematically justified.

The source does not establish a uniform spectral bound, new GCW or RC parameter, simultaneous weighted-block closure, or positive corrected $\mathfrak{sl}_2$ theorem. On the generic-rank locus, the harmonic strict inequality remains equivalent to the lower vanishing it would be used to prove; additional independent input is still required.
