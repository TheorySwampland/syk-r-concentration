# Conormal synthesis review

Date: 2026-10-06. Reviewer: Lacia (`linear_cycle_review`), uninvolved in the construction of this synthesis. **Pass** for the stated diagnostic results and the remaining conditional conormal question. This review binds the complete [synthesis](conormal-inequality-progress.md) at SHA-256 `3ba9d99c6cf50bdf363d0ce700edf0507e43ce63b9c366bdb56c89e5573ec2cd`. No correction to that source is required. No general reachable-stratum inequality or new RC range is established.

## Source boundary

The synthesis was read in full, together with the [cubic review](conormal-cubic-review.md), [reachable-control review](conormal-reachable-control-review.md), [factor-family proof](conormal-factor-family.md), and [pencil-extension review](conormal-pencil-extension-review.md). The hyperplane filter and the exact factor-family identity were checked directly below. The other constituent proofs have the separate fresh analytic reviews linked here; their conclusions and hypotheses were checked against every use in the synthesis.

All 16 files in the [frozen artifact inventory](conormal-artifact-inventory.md) matched their recorded SHA-256 values. In particular, this review uses the cubic review at `225ce1d8a8d5abbf8ae8a20e16beb3d199e6224673e1b240a24a63d359d3f8e9`, the reachable-control review at `f850b1167d9f4633c0bf9268246b1b8c3e2c5d8e1f7a0bde2c4202b18095063c`, the factor-family proof at `eaeb4d7db029d3f30aa5d0982836db9bef36ae6413305f095e391f3c979f05b6`, and the pencil-extension review at `6e15d1124a13d276cd10e4bf0bb5542f4b5a7807b499a61faf9420a916b1bdb2`. This metadata verification did not execute any rank certificate.

Throughout, the annihilators are full kernels in the exterior algebra, and a product of spaces means the span of their literal wedge products. No quotient by boundaries or additive codimension estimate is substituted for those spaces.

## Cubic diagnostic

The synthesis accurately separates the three cubic situations.

* For the five-term cubic, the independent multigraded proof gives $(\dim R,\dim L,\dim T,\dim L^2,\dim Q)=(1,22,91,13,21)$ and $R=\mathbf C e_{12}$ with $e_{12}L=0$. This refutes the unrestricted inequality when degree three is included, and excludes lower-regular reachability for every representative in its orbit.
* For the six-term cubic, the same block model with its $xyz$ term removed gives $(\dim R,\dim L,\dim T,\dim L^2,\dim Q)=(1,30,91,28,28)$. The separate cubic review verifies the displayed lower-regular witness by its nonzero $36\times36$ minor $2^{28}$. Thus the existence of a lower-regular element of $L$ does not repair the inequality. This also refutes the proposed common lower annihilator implication: a nonzero annihilator of degree below $q-1$ can be wedged with a suitable exterior form to obtain a nonzero degree-$(q-1)$ annihilator.
* The reachable control has $(\dim R,\dim L,\dim T,\dim L^2,\dim Q)=(9,46,99,46,46)$. Its analytic review derives the new product dimensions using the actual active six-space and its three-dimensional complement. The already accepted ranks of the form witnessing joint reachability are imported; they are not inferred from the new product calculation.

The global cubic middle rank $80$ and the control witness's lower rank $36$ remain accepted source inputs. This review did not recompute them, or the separately reviewed witness minor. The six-term example's uniform middle-rank upper bound $76$ follows from the general filter below. Hence neither cubic failure lies in the joint globally maximal-middle-rank, lower-regular reachable locus.

## Hyperplane filter

Let $n=3q-1$, $V=H\oplus\mathbf Cz$, and $\alpha\in\Lambda^qH$. For $B=\gamma+z\eta$, the two $z$-degrees in $B\alpha=0$ separately give
\[
\gamma\in\operatorname{Ann}^q_H(\alpha),\qquad
\eta\in\operatorname{Ann}^{q-1}_H(\alpha).
\]
Identify multiplication $m_B^q$ with its top-degree pairing on $\Lambda^qV$. This identification preserves rank. With
\[
\Lambda^qV=X\oplus zY,\qquad X=\Lambda^qH,\quad Y=\Lambda^{q-1}H,
\]
the alternating matrix has the form
\[
\begin{pmatrix}A_\eta&C\\-C^{\mathsf T}&0\end{pmatrix}.
\]
The lower diagonal block vanishes because its two inputs contain $z$. The upper diagonal block uses only $z\eta$: its pairing on $H$ is $\eta u u'$, so its rank equals that of
\[
\eta:\Lambda^qH\longrightarrow\Lambda^{2q-1}H.
\]
In particular, the codomain degree in the synthesis is correct. Rank subadditivity, together with the rank $2\operatorname{rank}C$ of the off-diagonal matrix, proves
\[
\operatorname{rank}m_B^q\le\operatorname{rank}A_\eta+2\dim Y
=\operatorname{rank}A_\eta+2\binom{3q-1}{q-1}.
\]

For nonzero decomposable $\eta$, choose its $q-1$ factors as coordinate vectors. Precisely the degree-$q$ monomials on the remaining $2q$ coordinates survive multiplication, and their images are distinct coordinate monomials. Thus $\operatorname{rank}A_\eta=\binom{2q}{q}$; for $\eta=0$ the rank is zero. At the six-term cubic, $\operatorname{Ann}^2_H(\alpha_1)=\mathbf C e_{27}$ gives $20+2\cdot28=76$ uniformly over its full annihilator. Comparison with the accepted global value $80$ proves the stated exclusion.

For general $q$, a larger separately established global rank lower bound is still required. The synthesis explicitly retains this condition, so it does not turn the filter into an unsupported uniform exclusion.

## Symplectic product

Write $q=2k+1$, $\dim W=2m=6k+2$, and $\mathsf L=\omega\wedge-$. Linear Lefschetz decomposition makes $\mathsf L^k$ injective up to degree $2k+1$, and its degree-$(2k+2)$ kernel is $P^{2k+2}W$. Splitting each form by its $v$-degree therefore gives exactly the three displayed annihilator spaces. In particular $L^2=0$ and $RT=vU$, where
\[
U=P^{2k+2}W\cdot\Lambda^{2k-1}W\subset\Lambda^{4k+1}W.
\]

The proof of the exact product identity correctly takes the annihilator $U^\perp$ in degree $2k+1$. Its multiplicity-free symplectic decomposition is
\[
\Lambda^{2k+1}W=\bigoplus_{j=0}^{k}\mathsf L^jP^{2k+1-2j}W.
\]
The last summand $\mathsf L^kW$ annihilates $U$, since $\mathsf L^kp=0$ for every primitive $p$ of degree $2k+2$. To exclude each other summand, put $a=2k+2$ and $r=2k+1-2j$, and use
\[
\eta=\mathsf L^j(e_1\cdots e_r),\qquad
p=f_1\cdots f_r e_{r+1}\cdots e_a.
\]
The form $p$ uses one vector from each of $a$ distinct symplectic pairs and is primitive. In $p\eta$, the surviving terms of $\omega^j$ are precisely the choices of $j$ among the $m-a=k-1$ unused pairs. Such choices exist for every $j<k$; distinct choices give distinct monomials with nonzero coefficient. Thus $p\eta\ne0$. Its degree is $4k+3$, so it pairs nontrivially with a degree-$(2k-1)$ form. This proves that $\eta\notin U^\perp$ and, by invariance and irreducibility, excludes the entire corresponding summand. Consequently
\[
U^\perp=\mathsf L^kW,
\qquad
U=\ker\bigl(\mathsf L^k:\Lambda^{4k+1}W\to\Lambda^{6k+1}W\bigr).
\]

The dimension follows because $\mathsf L^k$ is injective on $W$ and the top exterior pairing is perfect. Also $\binom{6k+2}{2k+1}=2\binom{6k+2}{2k}$ and $\binom{6k+2}{2k}>6k+2$ for $k\ge1$. These facts verify the exact dimension and strict inequality in the synthesis. The separate elementary estimate is also valid: the exceptional coordinate monomials number $(6k+2)\binom{3k}{2k}$, bounded by $\dim L$ via the stated Vandermonde estimate for $k\ge2$, with $k=1$ checked directly. That estimate independently proves the needed non-strict inequality without the irreducibility step.

Every element of $L$ is divisible by $v$ and has a nonzero lower annihilator. The calculation therefore verifies an unrestricted family test but contributes no reachable lower-regular family. The synthesis preserves this distinction.

## Higher-degree extension

The pencil-extension review independently reconstructs the actual monomial ideal, its degree-$q$ product criterion, and both counts of the omitted target monomials. For odd $q\ge5$, the four radius-one balls of complementary $q$-sets have only the shared-$D$ pairwise overlap, of size $3q$. Their union therefore has cardinality $8q^2-3q+4$. The source's diagonal minor from a nonzero coefficient supplies the independent lower bound $\binom{2q}{q}$ on middle rank. These two estimates combine in the asserted direction to give
\[
\dim Q-\dim L\ge\binom{2q}{q}-(8q^2-3q+4)>0.
\]
The separate cubic overlaps are excluded by the $q\ge5$ hypothesis. There is no contradiction with the cubic failure, and no reachability claim is imported from this positive family calculation.

## Scope decision

The completed synthesis proves actual cubic failures outside the intended joint reachable locus, a positive reachable cubic control, a positive symplectic factor family, a uniform conditional hyperplane exclusion, and positivity for the specified higher-degree pencil. It does not decide the unrestricted inequality for all odd $q\ge5$ or prove the inequality at a general point of every lower-irregular stratum reachable from a globally maximal-middle-rank, lower-regular form. The final target is stated with both reachability hypotheses intact. The frozen document passes at exactly this scope.
