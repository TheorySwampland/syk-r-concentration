# Review of the BCR range and refined Veronese length bound

Date: 2026-10-08. Reviewer: Lacia, `/root/generic_rc_independent_reset/bcr_range_fresh_review`. Verdict: **PASS** for the complete frozen [source](veronese-bcr-range-refinement.md), SHA-256 `71fff27b091b57a502900ba3e1d2b5e11aa5dc377c60e3b77124b9c1762d46ac`. No correction is required.

Lacia read the entire source, the complete [RESULT82 derivation](veronese-extremal-coordinate-filling.md) and its [PASS review](veronese-extremal-coordinate-filling-review.md), the [stable bridge](../work/veronese-bridge.md), and the width progress, literature audit, and original review linked below. The unit entry and input guide were read in full. This review independently checks every displayed equation, hypothesis, endpoint, and mathematical consequence of the submitted source. Its reviewer was not consulted during the source's construction or preliminary contributor check. A separate read-only subaudit checked the supporting width references; the whole-source verdict rests on the reviewer's own reading and derivation, including direct inspection of the primary BCR statement and proof. No numerical computation, rank scan, parameter evaluation, or certificate replay was performed. The Markdown style skill was applied.

## Primary theorem check

The primary source is [Bruns–Conca–Römer, arXiv:0902.2431v2, §3, Theorem 3.6 and Corollary 3.7, printed pp. 8–9](https://arxiv.org/pdf/0902.2431v2). Its polynomial ring has arbitrary variable number. Corollary 3.7 gives

\[
H_t(\mathfrak m^c)_{tc+j}=0
\quad\text{for }j\ge t+c,
\]

and, when \(t\ge c\), the threshold improves to \(j\ge t+c-1\) in characteristic zero or greater than \(c+1\). The ordinary clause is characteristic-free. Theorem 3.6 supplies

\[
(c+1)!\,\mathfrak m^{c-1}Z_1(\mathfrak m^c)^c
\subseteq B_c(\mathfrak m^c).
\]

The corollary's proof uses the remaining product \(Z_1^{t-c}\); this explains its homological restriction and the factorial explains its characteristic restriction. Neither is an auxiliary-dimension or module-twist hypothesis.

In the source's complex, each Koszul generator has polynomial degree \(q\). Fixing total degree \(qd+s\) gives coefficient degrees \(s-q,s,s+q\) in its three terms. Thus \((c,t,j)=(q,d,s)\), and source equations (1)–(3) use exactly the primary theorem's grading and hypotheses. Working over \(\mathbb C\) satisfies the improved clause.

## Range and endpoint check

Source equation (4) follows without dropping the homological restriction. If \(b\ge q\), its condition \(t\ge b+q-1\) invokes the improved clause. If \(0\le b<q\), then \(b+q\le2q-1\le t\), so the ordinary clause applies. At \(b=0\), the independent description \(H_0=S/\mathfrak m^q\) confirms vanishing for \(t\ge q\).

The source's counterexample to unrestricted \(s\ge d+q-1\) is valid as an analytic argument. At \(d=1,s=q\), the incoming map has image the antisymmetric tensors in \(\operatorname{Sym}^qW\otimes\operatorname{Sym}^qW\). Passing to that quotient identifies the homology with

\[
\ker\!\left(
\operatorname{Sym}^2(\operatorname{Sym}^qW)
\longrightarrow\operatorname{Sym}^{2q}W
\right).
\]

The two displayed monomials in the source's binomial are distinct polynomial-ring monomials, while both have image \(x^{2q-2}y^2\). Their difference is therefore a nonzero quadratic relation and represents nonzero homology. This tests the asserted shortcut without a rank calculation or a numerical specialization.

At \(s=2q+1\), the ordinary clause gives \(d\le q+1\); the improved clause includes \(d=q+2\), where \(d\ge q\) holds. This preserves the accepted full stable-vanishing interval \(0\le d\le q+2\). The [width-progress narrative](veronese-width-progress.md) abbreviates the improved condition without its homological qualification. The [literature audit's cutoff section](veronese-width-literature.md) and the [original review's bounded-degree section](veronese-width-review.md) explicitly include it. The submitted source correctly distinguishes these statements. RESULT82 uses only the ordinary clause, so this clarification does not invalidate its theorem.

## Actual complex check

The accepted stable transpose is applied before evaluation. At total degree \(L=qd+s\), its actual complex is

\[
C_k=\operatorname{Sym}^k(\Lambda^qE)\otimes\Lambda^{L-qk}E,
\]

with source differential (5). For two different omitted factors, the resulting exterior products differ by \((-1)^{q^2}=-1\). Their coefficients agree under ordinary symmetric multiplication, so their contributions cancel in \(\partial^2\). This verifies the normalization and the use of odd \(q\). Stable transposition preserves homology multiplicities; exact evaluation over \(\mathbb C\) carries a zero stable functor to zero in every dimension. No original partition is discarded through a premature auxiliary-dimension cutoff.

For \(E=\mathbb Ce\oplus U\), each coefficient factor contains \(e\) at most once, and the final exterior factor either contains it once or does not contain it. At fixed positive weight \(w\), these two alternatives give exactly source equation (6); there are no additional rows.

Omitting a \(Y\)-factor gives \(+\delta_Y\) in \(R\). In \(S\), moving that odd form past the exterior \(e\) gives \(-\delta_Y\). Omitting an \(X\)-factor from \(R_k\) produces an exterior \(e\) and lies in \(S_{k-1}\). Omitting one from \(S_k\) wedges \(e\) twice and vanishes. The cross-row map retains all its symmetric multiplicities. Therefore \(S\) is a subcomplex and \(R\) the quotient, with precisely the signs in source equation (7). This is an actual short exact sequence of complexes, not a decomposition that discards the cross-row differential.

To check both adjacent maps explicitly, take \(1\le w\le d\), set \(r=d-w\), and remove the fixed tensor factors and \(e\)-tags. The \(R\)-row at indices \(d+1,d,d-1\) is

\[
\operatorname{Sym}^{r+1}Y\otimes\Lambda^{s-q}U
\longrightarrow
\operatorname{Sym}^{r}Y\otimes\Lambda^{s}U
\longrightarrow
\operatorname{Sym}^{r-1}Y\otimes\Lambda^{s+q}U.
\]

The \(S\)-row is

\[
\operatorname{Sym}^{r+2}Y\otimes\Lambda^{s-q-1}U
\longrightarrow
\operatorname{Sym}^{r+1}Y\otimes\Lambda^{s-1}U
\longrightarrow
\operatorname{Sym}^{r}Y\otimes\Lambda^{s+q-1}U.
\]

The first has the usual residual differential and the second its negative. Negating a differential does not change its kernel or image. Negative powers are zero, including the outgoing \(R\)-term at \(r=0\). Thus source equation (8) identifies the actual two row homologies with residual indices \((r,s)\) and \((r+1,s-1)\), including the incoming and outgoing maps.

## Refined weight check

The condition \(w\ge d+q-s+1\) is equivalent to \(r\le s-q-1\). It gives \(s\ge r+q+1\), sufficient for ordinary vanishing of the \(R\)-homology. For the \(S\)-homology it gives

\[
s-1\ge(r+1)+q-1,
\qquad s\ge2q\Longrightarrow s-1\ge2q-1.
\]

These are exactly the two hypotheses of source equation (4). Both row homologies vanish, and exactness of

\[
H_d(S)\longrightarrow H_d(C^{(w)})\longrightarrow H_d(R)
\]

forces the entire middle homology at that weight to vanish. No condition on the connecting morphism is necessary.

At \(w=d+1\), \(R_d=0\), so \(H_d(R)=0\) even though an incoming \(R\)-term may exist. The \(S\)-row has residual homological degree zero and exterior degree \(s-1\). Its incoming wedge map fills that exterior power when \(s-1\ge q\). Equivalently its homology is the fixed tensor factor times \(\widetilde{\mathcal K}_{0,s-1}=0\). This treats the endpoint without a negative residual homological index. At \(d=0\), the direct wedge map \(\Lambda^qE\otimes\Lambda^{s-q}E\to\Lambda^sE\) is surjective; splitting an exterior basis monomial proves this, and the outgoing term is zero. All weights claimed in source equation (9) are therefore removed, including the endpoints.

At the proposed lower excess \(s=2q-1\), the limiting residual \(S\)-group would instead be \(\mathcal K_{q-1,2q-2}\). Its coefficient exponent is below the ordinary threshold, while its homological index is below the improved clause's range. Consequently these imported clauses do not supply that last vanishing. The source correctly states a limit of this proof, not nonvanishing of the group or impossibility of another argument.

## Stable length check

Every coordinate weight in \(C_d\) is at most \(d+1\). If an irreducible \(\mathbf S_\lambda E\) survived in homology with \(\lambda_1\ge d+q-s+1\), choose \(e\) as the first coordinate in a highest-weight basis. Its highest-weight line has positive \(e\)-weight \(\lambda_1\le d+1\), in the range just removed. This is impossible. Equivariance and semisimplicity make this an exclusion of every copy of the irreducible, irrespective of multiplicity.

Thus \(\lambda_1\le d+q-s\), and transposition gives exactly source theorem (10),

\[
\ell(\mu)\le d+q-s
\qquad(q\ge3\text{ odd},\ d\ge0,\ s\ge2q).
\]

Taking \(\dim E\ge L\) detects every partition of degree \(L\). Since \(L>0\), no constituent has zero first row or zero length; a nonpositive bound therefore forces zero homology. This also checks the case when the weight threshold is itself nonpositive. The RESULT82 bound \(\ell(\mu)\le d+q-s+1\) remains a valid, weaker conclusion over its original larger range \(s\ge q+1\).

## First-row and scope check

In the exact-width layer, subtracting the first row \(s+q\) from the total degree \(qd+s\) gives \(|\nu|=q(d-1)\). Since \(\ell(\mu)=1+\ell(\nu)\), the refined theorem gives source equation (11), \(\ell(\nu)\le d+q-s-1\). At \(d=1\), the length bound excludes the constituent. A surviving case therefore has \(d\ge2\) and a nonempty tail. If \(\nu_1\le q\), then

\[
q(d-1)=|\nu|
\le q\ell(\nu)
\le q(d+q-s-1)
<q(d-1),
\]

where the strict inequality follows from \(s\ge2q\). This contradiction establishes \(\nu_1>q\). At \(d=0\), the proposed first row exceeds the whole partition size, so the layer is empty independently.

At the first physical boundary, the bridge gives \(s=N-p=2q+1\). Its physical width cutoff \(\mu_1\le N=3q+1\), combined with the accepted all-degree lower bound \(\mu_1\ge s+q\), leaves exactly \(\mu_1=3q+1\). Substituting this excess in the refined theorem and using the partition inequality \(\nu_1\le\mu_1\) gives every condition in source equation (12):

\[
\mu=(3q+1,\nu),\qquad |\nu|=q(d-1),\qquad
\ell(\mu)\le d-q-1,\qquad
\ell(\nu)\le d-q-2,\qquad
q<\nu_1\le3q+1.
\]

These conditions apply to every surviving constituent, uniformly in coefficient degree. Their length bound improves RESULT82 by one. The proof does not eliminate all partitions obeying these conditions or determine their multiplicities. It supplies no new generic RC parameter pair, full first-row exclusion, or universal RC proof; the source also claims no extension of previously accepted finite coefficient-degree coverage. Its preservation of the older results and its stated acceptance boundary are accurate.

## File integrity

The frozen target hash was checked before the audit and again after the review was written. The dependency hashes match those quoted in the source:

* [RESULT82 source](veronese-extremal-coordinate-filling.md): `3b6bf51d0735aea8b6af513ab71265313fddbc33bfaae3d93b0b16c16be853ee`.
* [RESULT82 review](veronese-extremal-coordinate-filling-review.md): `12958b08621f43a77fc8293e0568ed800292c9ce72c784b18c865539096040f1`.
* [Stable bridge](../work/veronese-bridge.md): `4163ed0c0591260bd93ad0057318ea1dd0b35c13fb5a24c6724efeb13d266a9c`.

Only this new review file was written. The target, older source and review, and aggregate files were not edited; no commit was made. Lacia reread this completed review in full before reporting the verdict and its final hash.
