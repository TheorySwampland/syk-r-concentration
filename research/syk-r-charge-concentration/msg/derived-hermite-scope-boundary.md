# Derived Hermite reciprocity: applicability boundary

Date: 2026-10-08. Author: Lacia (`/root/generic_rc_independent_reset`). Status: bounded source and map comparison, with an independent contributor check of the Laughlin calculation. No new concentration theorem, rank bound, or global impossibility result is claimed. No numerical calculation was used.

## Actual complex

Raicu–Sam–Weyman–Yang, *Powers of binary forms and derived Hermite reciprocity*, proves the relevant complex isomorphism as [Theorem 3.1 in v1](https://arxiv.org/html/2602.15175v1#S3) and [Theorem 3.5 in v2](https://arxiv.org/html/2602.15175v2#S3.SS2). The updated general pairing theorem is [v2 Theorem 3.2](https://arxiv.org/html/2602.15175v2#S3.SS1).

Put $U=\mathbb C^2$, $a,b\ge1$, and $d=ab$. The binary theorem concerns the specific map

\[
\varphi:\operatorname{Sym}^{d+b-2}U\otimes\mathcal O_{\mathbb P^b}(-1)
\longrightarrow\operatorname{Sym}^{d}U\otimes\mathcal O_{\mathbb P^b},
\]

obtained by dualizing the first transvectant

\[
\omega(F,G)=F_{x_1}G_{x_2}-F_{x_2}G_{x_1}.
\]

Its cokernel is $\mathcal O_{\mathbb P^b}(a)$ and its kernel has rank $b-1$. With the paper's binary duality conventions, the theorem identifies the complexes $\operatorname{Sym}^{b-1}(\varphi)$ and $\bigwedge^{b-1}(\varphi^\vee(-1))$, including their differentials. The general theorem assumes constant rank and a line-bundle cokernel; it does not establish those hypotheses for another matrix.

The paper's actual power-pullback theorem, Theorem 1.4, already supplies the accepted [double-cluster restriction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-double-cluster-injectivity.md). That application does not identify the full Laughlin shuffle with the first-transvectant complex.

## Universal Veronese comparison

The accepted [Veronese bridge](../work/veronese-bridge.md) uses the ordinary multiplication Koszul complex

\[
\Lambda^{r+1}(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s-q}W
\longrightarrow
\Lambda^r(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s}W
\longrightarrow
\Lambda^{r-1}(\operatorname{Sym}^qW)\otimes\operatorname{Sym}^{s+q}W.
\]

These are different specified maps. The inspected theorem supplies no intertwiner from this stable polynomial-functor complex to its first-transvectant complex.

There is also a separate detection issue. Evaluation on a binary space kills every Schur functor $\mathbf S_\mu$ with $\ell(\mu)>2$. The physical bridge instead retains every partition with $\mu_1\le N$, with no two-row restriction. Consequently even an applicable binary calculation alone would not establish the required stable width exclusion. This is a limitation of that deduction, not a claim that no additional functorial construction could connect the problems.

## Exponent beyond three

The actual exponent-three argument uses the square-zero identity in [the archived Sekiguchi source, §2](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-sekiguchi-identity.md), followed by the [contravariant ideal descent](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/adjacent-laughlin-contravariant-ideal-descent.md). Its local algebra is commutative:

\[
R=\mathbb C[x_1,\ldots,x_p,\epsilon_1,\ldots,\epsilon_p]/(\epsilon_1^2,\ldots,\epsilon_p^2).
\]

For distinct $i,j$, set $\delta=x_j-x_i$ and $\eta=\epsilon_j-\epsilon_i$. Then $\eta^3=0$, while $\eta^2=-2\epsilon_i\epsilon_j\ne0$. Direct expansion gives, for every integer $m\ge1$,

\[
(\delta+\eta)^m(\delta-\eta)
=\delta^{m+1}+(m-1)\delta^m\eta
+\frac{m(m-3)}2\delta^{m-1}\eta^2.
\tag{1}
\]

At $m=3$ the last term disappears, giving precisely

\[
\Delta(x+\epsilon)^3\Delta(x-\epsilon)
=\Delta(x)^3\Delta(x+2\epsilon),
\]

which is the archived step converting the normal symbol into a Sekiguchi determinant. For $m>3$, (1) differs from the proposed replacement $\delta^m(\delta+(m-1)\eta)$ by a nonzero pair term. Already with two variables there is only one pair, so that failed polynomial identity cannot be repaired by cancellation between different pairs.

Thus the original normal-symbol proof does not extend by merely changing the Sekiguchi parameters from $(-3,-2)$ to $(-m,1-m)$. The abstract ideal-descent hypothesis itself is not the obstruction: at $D=(m-1)p+1$ and $\kappa=1-m$, its coefficients satisfy

\[
D+\kappa j=(m-1)(p-j)+1\ne0\qquad(0\le j<p),
\]

and this negative integer $\kappa$ is regular by the classification already used in the archived source. The missing input is an identification or a new estimate for the actual confluent operator with its additional terms. Derived Hermite reciprocity supplies neither in the inspected statement and proof.

Equation (1) only excludes this unchanged parameter-substitution template. It does not exclude another conjugation, normalization, corrected operator, clustering pattern, or proof of a generalized Laughlin witness. No new application to full universal lower cohomology was obtained. The contributor `generic_descent_check` independently confirmed the version numbering, local expansion, and scope distinction; root review of this complete handoff remains separate.
