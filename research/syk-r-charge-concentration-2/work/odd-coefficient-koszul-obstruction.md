# Odd coefficient Koszul obstruction

Date: 2026-10-22. Author: Lacia research team. Status: a uniform exterior-strength bound and the resulting exclusion of one boundary mechanism; no adjacent-degree syzygy vanishing or new RC case is claimed. No finite-instance computation was used.

The [two-plane filtration](two-plane-syzygy-filtration.md) asks for control of degree-$(q-2)$ syzygies among three pairwise zero-product $q$-forms on dimension $3q-1$. The odd parity of both the generators and the coefficients permits two super Koszul presentations. Neither presentation supplies the missing exactness. A further generic open does, however, show that every actual relation is a nonboundary for the reversed presentation formed from its own coefficients.

## Uniform strength bound

Let $q\ge5$ be odd, put $n=3q-1$, and let $V$ have dimension $n+4=3q+3$. There is a nonempty Zariski-open subset of $\Lambda^qV$ such that, for every four-plane $U\subset V$, the quotient coefficient
\[
b=C\bmod U\in\Lambda^qQ,\qquad Q=V/U,
\]
cannot be written as
\[
b=\sum_{i=1}^{4} a_i\alpha_i,
\qquad a_i\in\Lambda^{q-2}Q,\quad \alpha_i\in\Lambda^2Q.
\tag{1}
\]
Thus every such quotient has exterior strength at least five for the indicated degree split. The assertion excludes the closure of the locus in (1), so it also excludes limiting representations of that length.

To prove this, set
\[
A=\binom n{q-2},\qquad B=\binom n2,\qquad M=\binom nq.
\]
For fixed $Q$, the closure of (1) has dimension at most $4A+4B$, by its explicit product parametrization. Its codimension is therefore at least
\[
\begin{aligned}
M-4A-4B
&=\frac{6}{q-1}A-4B\\
&\ge\frac{6}{q-1}\binom n3-4\binom n2\\
&=n(n-1)>4n.
\end{aligned}
\tag{2}
\]
Here $M/A=4+6/(q-1)$, $\binom n{q-2}\ge\binom n3$, and $n-2=3(q-1)$. Quotient restriction $\Lambda^qV\to\Lambda^qQ$ is surjective. Moving $U$ costs $\dim\operatorname{Gr}(4,V)=4n$, strictly less than (2). The relative closed strength locus therefore projects to a proper closed subset of $\Lambda^qV$. Its complement proves the assertion. It can be intersected with all previously established generic opens.

This is an additional generic-full-coefficient statement. It is not deduced from the single-generator injection hypothesis alone.

## Reversed boundary exclusion

Fix one quotient $Q$ and three independent forms $b,h,u\in\Lambda^qQ$. Consider an actual relation
\[
bf+hg+uk=0,
\qquad f,g,k\in\Lambda^{q-2}Q.
\tag{3}
\]
Both degrees are odd. For $a=(f,g,k)$, define the super Koszul differential
\[
\delta=\sum_{i=1}^3 a_i\frac{\partial}{\partial t_i}
\]
on $\Lambda Q\otimes\operatorname{Sym}(\mathbb C^3)$. Exterior anticommutation gives $\delta^2=0$. In internal degree $D=2q-2$, its relevant strand is
\[
\operatorname{Sym}^2(\mathbb C^3)\otimes\Lambda^2Q
\xrightarrow{\delta_2}
\mathbb C^3\otimes\Lambda^qQ
\xrightarrow{\delta_1}
\Lambda^{2q-2}Q.
\tag{4}
\]
Equation (3) says that $(b,h,u)$ is a cycle. A boundary in (4) has exactly the form
\[
\begin{pmatrix}b\\h\\u\end{pmatrix}
=P\begin{pmatrix}f\\g\\k\end{pmatrix},
\qquad P=P^{\mathsf T},\qquad P_{ij}\in\Lambda^2Q.
\tag{5}
\]
Indeed, differentiating $t_it_j$ gives the two symmetric off-diagonal terms; differentiating $t_i^2/2$ gives a diagonal term. The entries of $P$ are even and commute with the odd coefficients.

Formula (5) would express the same distinguished coefficient $b$ as three products of degrees $(q-2,2)$, contradicting (1). Consequently, on the uniform open above, every cycle (3) determines a nonzero class
\[
[(b,h,u)]\ne0
\quad\text{in}\quad H_1(K(f,g,k))_{2q-2}.
\tag{6}
\]
This deduction retains the actual shared coefficient $b$; it does not replace the three generators by independently generic forms. The pairwise zero-product condition is not needed for this boundary exclusion. For a tensor-rank-three relation, (6) is intrinsic under simultaneous changes of generator and coefficient bases. If the coefficient triple is dependent, the fixed three-generator complex still gives (6), but redundant generators can already force homology; no stronger conclusion is inferred for that case.

## Coefficient rank stratum

The exterior tensor supplies a quantitative rank-stratum bound for the coefficient triple itself. This bound concerns unrestricted output triples; its intersection with the zero-product locus is the unresolved issue.

Put
\[
\mathcal A=(\Lambda^{q-2}Q)^3,\qquad
\mathcal B=(\Lambda^qQ)^3,\qquad
\mathcal C=\Lambda^{q+1}Q,
\]
and write $a=\binom n{q-2}$, $m=\binom nq$, $c=\binom n{q+1}$. Fix a Hermitian structure and unit volume form. The normalized tensor
\[
\tau((f_i),(w_i),z)=\operatorname{vol}\!\left(z\sum_{i=1}^3 f_iw_i\right)
\]
has one-factor reduced operators $I_{\mathcal A}/(3a)$, $I_{\mathcal B}/(3m)$, and $I_{\mathcal C}/c$. This follows directly from unitary invariance on $Q$ and the simultaneous unitary action on the three coefficient and generator copies, with dual actions on those two copy factors.

For $0\ne\sigma=(f,g,k)$, let $\rho$ be the rank of
\[
M_\sigma:\mathcal B\longrightarrow\Lambda^{2q-2}Q,
\qquad (w_1,w_2,w_3)\longmapsto fw_1+gw_2+kw_3.
\]
If $Y\subset\mathcal A$ is a smooth constant-rank stratum and $T_\sigma Y$ its tangent space, differentiating the rank condition gives
\[
\tau(T_\sigma Y,\ker M_\sigma,\ker M_\sigma^*)=0,
\]
where the last kernel denotes the annihilator of the image under the top-wedge pairing, of dimension $c-\rho$.

Use the three orthogonal projections onto these spaces in the normalized tensor. The component with all three projections present vanishes. Hence the expected number of present projections is at most two, giving
\[
\frac{\dim Y}{3a}
+\frac{3m-\rho}{3m}
+\frac{c-\rho}{c}\le2.
\]
Consequently
\[
\boxed{\qquad
\dim Y\le\theta_q\rho,
\qquad
\theta_q=\frac am+\frac{3a}{c}
=\frac{5q^2-3q-2}{8q^2-2}<\frac58.
\qquad}
\tag{7}
\]
Every nonzero coefficient triple has
\[
\rho\ge\binom{2q+1}{q}.
\]
Indeed, retain one nonzero coefficient form among $f,g,k$ and one nonzero degree-$(q-2)$ monomial coefficient in that form. Inputs supported on its coordinate complement give a diagonal multiplication minor of the displayed size.

Projectivizing the coefficient triple and adding the kernel fiber of $M_\sigma$ now shows that the locus of triples $(b,h,u)\in(\Lambda^qQ)^3$ admitting a nonzero degree-$(q-2)$ relation has codimension at least
\[
\boxed{\qquad
(1-\theta_q)\binom{2q+1}{q}+1
>\frac38\binom{2q+1}{q}+1.
\qquad}
\tag{8}
\]
The projective coefficient incidence is closed, and finite rank stratification justifies the common bound. No Boolean stability refinement is needed, because $\theta_q$ is already bounded away from one.

Equation (8) cannot be subtracted independently from the codimension of $bh=bu=hu=0$. The zero-product triple locus could meet this rank-drop locus in excess dimension or lie partly inside it. The shared regular coefficient and the original restriction lift must still be used to control that intersection. Thus (8) supplies a rank-stratum gap for the unrestricted relation incidence, not the missing relative incidence bound for the problem.

## Exact remaining obstruction

The reversed homology in (6) is necessarily large for every coefficient triple, not generically zero. From (4),
\[
\begin{aligned}
\dim H_1(K(f,g,k))_{2q-2}
&\ge3\binom nq-\binom n{q+1}-6\binom n2\\
&=\left(1+\frac3{q+1}\right)\binom nq-6\binom n2>0.
\end{aligned}
\tag{9}
\]
The last inequality follows, for example, from $\binom nq\ge\binom n4>6\binom n2$ for $n\ge14$. Thus reversed exactness is impossible at this degree. The strength theorem excludes boundaries; it does not show that the surviving cycles cannot occur.

In the forward Koszul presentation on $(b,h,u)$, the same internal degree has
\[
K_1=\mathbb C^3\otimes\Lambda^{q-2}Q,
\qquad
K_2=\operatorname{Sym}^2(\mathbb C^3)\otimes\Lambda^{-2}Q=0.
\]
Hence the desired relation space is exactly
\[
S_{q-2}(Q,W)=H_1(K(b,h,u))_{2q-2}.
\tag{10}
\]
If multiplication by $b$ is injective through degree $q-1$ and $bh=bu=0$, projection onto $(g,k)$ also identifies (10) with the kernel of the actual collective action
\[
(\Lambda^{q-2}Q)^2\longrightarrow H_b^{2q-2},
\qquad(g,k)\longmapsto[hg+uk].
\tag{11}
\]
For a zero cohomology product, the coefficient $f$ is its unique $b$-primitive. Thus this formulation preserves, rather than resolves, the adjacent-degree gap.

Finally, the coefficient triple $(f,g,k)$ varies with the syzygy. Formula (6) does not define a linear map from $S_{q-2}(Q,W)$ into one fixed homology space. Neither the uniform strength bound nor the dimension of the moving reversed homology gives an upper bound for $\dim S_{q-2}$. The unresolved step remains control of these actual nonboundary relations, sufficient for the inequality in the two-plane filtration note.
