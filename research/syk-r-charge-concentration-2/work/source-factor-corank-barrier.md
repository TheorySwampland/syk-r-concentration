# Source-factor corank barrier

Date: 2026-10-25. Author: Lacia research team. Status: uniform analytical deduction, awaiting independent review.

The unit [entry](../ENTRY.md) was read in full, and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank certificate is used. This note charges the remaining free coefficient equation in the [source-factor reduction](source-factor-secondary-gram.md). The unavoidable partial Gram radical is retained throughout.

The conclusion is a positive restriction on any surviving source factor. On a nonempty joint generic open, such a source can occur only at a line where the restricted secondary form has exponentially large excess corank. The note does not prove that this high-corank locus is empty.

## Statement

Let $q\ge15$ be odd, put $N=3q-3$, and write $E=\Lambda W$ for $\dim W=N$. Let $H\in E^{q-5}$ be an actual even form for which multiplication is an isomorphism

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
\tag{1}
$$

For $\eta\in E^q$, set

$$
K_{\eta,H}=\eta H^{-1}\eta:E^{q-4}\longrightarrow E^{2q+1},
\qquad
B_{\eta,H}(c,c')=\int_W(\eta c)H^{-1}(\eta c').
\tag{2}
$$

The form $B_{\eta,H}$ is symmetric and has $HW$ in its radical. For a line $\ell=\mathbb Cx\subset W$, define

$$
C_\ell=x\Lambda^{q-5}(W/\ell),
\qquad
S_\ell=C_\ell/\mathbb CHx.
\tag{3}
$$

The restricted form descends to $S_\ell$. Denote its corank there by

$$
h_\ell(H,\eta)
=\dim\operatorname{rad}\bigl(B_{\eta,H}|_{S_\ell}\bigr),
\qquad
R_q=\binom{2q-5}{q-1}.
\tag{4}
$$

Thus $h_\ell$ counts the partial radical after removing its forced line.

**Theorem.** There is a nonempty joint Zariski open of actual pairs $(H,\eta)$ satisfying (1), on which

$$
\boxed{
0\ne[c]\in\ker K_{\eta,H}/HW,\qquad c\in C_\ell
\quad\Longrightarrow\quad
h_\ell(H,\eta)\ge R_q-N+2.
}
\tag{5}
$$

The same assertion holds for a fixed symplectic power $H=X^{(q-5)/2}$ and generic actual $\eta$.

There is a stronger rank-corank version. For such a source class, put $Q=W/\ell$, let $\bar d$ be the image of $H^{-1}\eta c$ on $Q$, and set

$$
\rho_{\ell,c}
=\operatorname{rank}\left[
\bar d:\Lambda^{q-1}Q\to\Lambda^{2q}Q
\right].
$$

After shrinking the same nonempty generic open if necessary, every surviving nonforced source factor satisfies

$$
\boxed{R_q\le\rho_{\ell,c}\le h_\ell+N-2.}
\tag{5a}
$$

In particular, since $h_\ell\le m:=\binom{N-1}{q-5}-1$, exterior duality gives the actual quotient-output constraint

$$
\boxed{
\dim\ker\left[
\bar d:\Lambda^{q-4}Q\to\Lambda^{2q-3}Q
\right]
\ge\binom{N-1}{q-4}-\binom{N-1}{q-5}-N+3.
}
\tag{5b}
$$

This is a large annihilator requirement. It is stronger than merely saying that this multiplication has less than its largest possible rank.

More quantitatively, the joint parameter locus admitting such a source at a line of partial corank at most an integer $h\ge1$ has codimension at least

$$
\boxed{R_q-h-N+2}
\tag{6}
$$

relative to the open used below, whenever the displayed lower bound is positive. In particular all lines with $h_\ell\le R_q-N+1$ can be excluded simultaneously.

## Required output open

Work first on the nonempty joint open supplied by [the shifted odd row and output factor theorem](shifted-odd-row-factor-exclusion.md). On that open, for every line $\ell=\mathbb Cx$,

$$
H^{-1}(\eta c)\in xE^q
\quad\Longrightarrow\quad
c\in\mathbb CHx.
\tag{7}
$$

The theorem proves this simultaneously over all lines for $q\ge15$, first at a symplectic power and then on a nonempty joint open of full actual $H$ and $\eta$. The present argument uses (7); it does not infer it from a rank calculation on a special quotient.

Condition (1) implies injectivity of $H$ in every degree at most $q+1$. In particular $H$ is injective on $W$ and on $\Lambda^2W$, and

$$
C_\ell\cap HW=\mathbb CHx.
\tag{8}
$$

Indeed, if $Hv$ has the factor $x$, then $H(xv)=0$, so $xv=0$ and $v$ is proportional to $x$. Consequently the spaces in (3) form vector bundles over the projective line parameter space and the admissible $H$ parameter space.

## Actual free coefficient

Fix a line and a local splitting $W=Q\oplus\mathbb Cx$. Write

$$
\eta=\eta_0+x\eta_1,
\qquad
\eta_0\in\Lambda^qQ,
\quad
\eta_1\in\Lambda^{q-1}Q.
\tag{9}
$$

Every source in $C_\ell$ has the form $c=xu$, where $u\in\Lambda^{q-5}Q$. Put

$$
d=H^{-1}(\eta c)=\bar d+x d_x,
\qquad
\bar d\in\Lambda^{q+1}Q,
\quad
d_x\in\Lambda^qQ.
\tag{10}
$$

Since $(x\eta_1)c=0$, the entire form $d$ is determined by $(H,\eta_0,c)$ and is independent of the free coefficient $\eta_1$. Expansion of the full cycle equation gives

$$
\boxed{
\eta d=0
\quad\Longleftrightarrow\quad
\eta_0\bar d=0,
\qquad
\eta_1\bar d-\eta_0d_x=0.
}
\tag{11}
$$

No component of this equation has been discarded.

The first condition in (11) is precisely the restricted-radical condition. Indeed, pairing $B_{\eta,H}(xu',c)$ against all $u'\in\Lambda^{q-5}Q$ yields, up to one fixed exterior sign,

$$
\int_Q u'\eta_0\bar d.
\tag{12}
$$

Exterior duality on $Q$ shows that all these pairings vanish exactly when $\eta_0\bar d=0$. In particular $h_\ell$ depends only on $(H,\eta_0,\ell)$; it is independent of the free block $\eta_1$.

The remaining equation is well defined on the quotient by the forced line. Replacing $c$ by $c+\lambda Hx$ replaces $d$ by $d+\lambda\eta x$, hence leaves $\bar d$ unchanged and changes $d_x$ by $-\lambda\eta_0$. Thus $\eta_0d_x$ is unchanged because $\eta_0^2=0$.

By (7), every nonzero class in the partial radical has

$$
\bar d\ne0.
\tag{13}
$$

This is the point where the established output-factor open removes the exceptional zero slice.

## Rank charged by the free equation

For any nonzero $f\in\Lambda^aV$, multiplication on $\Lambda^bV$ has rank at least $\binom{\dim V-a}{b}$. Choose a nonzero leading exterior coordinate monomial of $f$; products with coordinate $b$-monomials supported on its complement have distinct nonzero leading monomials and are linearly independent.

Apply this bound to the nonzero $\bar d$ in (13), of degree $q+1$ on the $(N-1)$-dimensional space $Q$. The linear part of the free equation in (11) is

$$
\Lambda^{q-1}Q\longrightarrow\Lambda^{2q}Q,
\qquad \eta_1\longmapsto\eta_1\bar d.
\tag{14}
$$

Its rank is at least

$$
\binom{(N-1)-(q+1)}{q-1}
=\binom{2q-5}{q-1}=R_q.
\tag{15}
$$

For each fixed actual source class, the affine equation $\eta_1\bar d=\eta_0d_x$ therefore imposes at least $R_q$ independent conditions on the free coefficient block, or has no solution. The inhomogeneous term depends on $(H,\eta_0,c)$ and is retained exactly.

The rank bound in (15) is sharp as a statement about unrestricted nonzero exterior forms $\bar d$: a decomposable form realizes it. Sharpness is not needed for the incidence proof, and no decomposability assumption is imposed on an actual output.

## Incidence over the partial radical

Fix $(H,\eta_0,\ell)$ on a stratum where the partial corank equals $h\ge1$ and the map induced by $c\mapsto\bar d$ is injective on $S_\ell$. The projective partial radical has dimension $h-1$. Over it, (15) bounds the dimension of the affine solution space in $\eta_1$ by

$$
\dim\Lambda^{q-1}Q-R_q.
$$

Thus the locus of free coefficients for which some nonzero partial-radical class satisfies the full equation has codimension at least

$$
\boxed{R_q-h+1.}
\tag{16}
$$

This estimate is uniform over the fixed-base stratum. There is no assumption that the partial Gram form has maximal rank or small corank for generic coefficients.

There is also a direct rank-stratified refinement. Stratify the projective partial radical into locally closed sets $Z_\rho$ on which multiplication by $\bar d$ in (14) has rank $\rho$. Then the same fiber argument gives

$$
\operatorname{codim}(\text{bad free coefficients})
\ge\min_{Z_\rho\ne\varnothing}\bigl(\rho-\dim Z_\rho\bigr).
\tag{16a}
$$

This retains the actual image of the partial radical under $c\mapsto\bar d$; it does not replace that image by all nonzero exterior forms. Inequality (16) is the uniform consequence obtained by using $\rho\ge R_q$ and $\dim Z_\rho\le h-1$.

Now allow $H$, $\eta_0$, and the line to vary. Local splittings in (9) identify the full coefficient restriction with an affine bundle having free fiber $\Lambda^{q-1}Q$. Corank strata and their projective kernel bundles are algebraic. The estimate (16) continues to hold fiberwise, while the line contributes $N-1$ parameters. Therefore the global bad incidence for corank at most $h$ has codimension at least

$$
(R_q-h+1)-(N-1)=R_q-h-N+2.
\tag{17}
$$

There are only finitely many corank strata. If the right side is positive, their bad images have proper closures in the full parameter space. Removing those closures and intersecting with the nonempty output open (7) leaves a nonempty joint Zariski open. This proves (6).

Take $h=R_q-N+1$ to obtain (5). The fixed-power statement follows from the same incidence argument with $H$ fixed, using the fixed-power nonempty open in (7). No dimension cost for varying $H$ is needed: it is part of the fixed-base parameter space in the uniform fiber estimate.

For (5a), additionally stratify by the actual rank $\rho$ in (14), rather than replacing it by $R_q$. On the stratum with partial corank $h$, the same argument gives codimension at least $\rho-h-N+2$. There are finitely many pairs of integer ranks $(h,\rho)$. Removing the proper closures of all bad strata with $\rho\ge h+N-1$ leaves another nonempty open and proves (5a). Duality on $Q$ identifies $\rho$ with the rank of multiplication by $\bar d$ in source degree $q-4$; the upper bound $h\le m$ then proves (5b).

## Symplectic block interpretation

For $H=(L+xy)^{(q-5)/2}$ and $Q=U\oplus\mathbb Cy$, the coefficient in (9) is, up to the chosen exterior sign,

$$
\eta_1=\alpha+y\varepsilon.
$$

For a source with factor $x$, the quotient output in the earlier block calculation is $\bar d=d_0\in P_U^{q+1}$. The map (14) splits into the two independent free coefficient maps

$$
(\alpha,\varepsilon)\longmapsto(\alpha d_0,\varepsilon d_0).
\tag{18}
$$

Their elementary rank bounds add to

$$
\binom{2q-6}{q-1}+\binom{2q-6}{q-2}
=R_q.
\tag{19}
$$

The two affine right sides are exactly $\beta d_1$ and $\delta d_1-\beta d_{12}$ from the previous note. Thus the general argument charges both remaining equations together, without making them homogeneous or asserting that they follow from $\beta d_0=\delta d_0=0$.

## Primitive output rank stratum

The rank restriction in (5a) puts the primitive output in a quantitatively small cone in the power specialization. This statement does not assert that the actual partial-radical image is generic in that primitive space.

Write $q=2s+3$, $p=s-1$, $M=\dim U=N-2$, and let

$$
\mathcal A=P_U^{q+1},\qquad a=\dim\mathcal A.
$$

For $z\in\mathcal A$, let $\rho(z)$ be the rank of the free block map in (18). Since $L^pz=0$, the dual low-degree multiplication maps factor through

$$
\begin{aligned}
\mathcal B_0&=\Lambda^{q-5}U/\mathbb CL^p,
&b_0&=\binom M{q-5}-1,\\
\mathcal B_1&=\Lambda^{q-4}U/L^pU,
&b_1&=\binom M{q-4}-M.
\end{aligned}
\tag{20}
$$

Put $b=b_0+b_1$. Thus $\rho(z)\le b$. Project the two actual products onto the Lefschetz summands

$$
\mathcal T_0=L^sP_U^{q-1},\qquad
\mathcal T_1=L^{s+1}P_U^{q-2},
\qquad
t_i=\dim\mathcal T_i.
\tag{21}
$$

Every irreducible source summand couples nontrivially to its indicated target. Here is a uniform witness. For $\varepsilon\in\{0,1\}$, $1\le j\le s-1$, take a highest-weight source

$$
v_{j,\varepsilon}=L^{s-1-j}x_I,
\qquad |I|=2j+\varepsilon.
$$

Choose $J\subseteq I$ of size $j+1+\varepsilon$ and a disjoint set $T$ of pair indices outside $I$ of size $q-j-\varepsilon$. These choices exist because $j\ge1$ and the number of remaining pair indices is $s-j-1\ge0$. The actual coefficient

$$
z=y_Jx_T\in P_U^{q+1}
$$

is primitive. The unpaired factor of $zv_{j,\varepsilon}$ is

$$
g=x_{I\setminus J}x_T\in P_U^{q-1-\varepsilon}.
$$

Its symplectic complement has $s+\varepsilon$ pair indices. The product already contains $j+1+\varepsilon$ completed pairs, and its power $L^{s-1-j}$ fills the remaining ones. Hence

$$
zv_{j,\varepsilon}
\in\mathbb C^\times L^{s+\varepsilon}g,
\tag{22}
$$

which survives the projection in (21).

Choose compact-symplectic invariant Hermitian metrics and rescale the pairwise inequivalent source summands in (20) so that the source Gram operator is the identity. The coefficient representation $\mathcal A$ is irreducible. Schur's lemma and traces give coefficient Gram scalar $b/a$ and target Gram scalars $b_0/t_0$, $b_1/t_1$. Elementary binomial ratios give

$$
\begin{aligned}
\frac{b_0}{t_0}
&<\frac{(q-2)(q-3)(q-4)}
{(2q-1)(2q)(3q-4)}<\frac1{12},\\
\frac{b_1}{t_1}
&<\frac{j_q}{1-j_q}<\frac13,
\qquad
j_q=\frac{(q-2)(q-3)}{(2q-2)(2q-1)}<\frac14.
\end{aligned}
\tag{23}
$$

Let $Z_{r_0,r_1}\subseteq\mathcal A$ be a smooth affine stratum on which the two projected blocks have ranks $r_0,r_1$. Differentiating local kernel sections makes the tensor vanish on the tangent space, source kernel, and target cokernel simultaneously. The three commuting slot projections therefore have total contribution at most twice the squared tensor norm. Their contributions are $(b/a)\dim Z_{r_0,r_1}$, $b-r_0-r_1$, and

$$
b-\frac{b_0}{t_0}r_0-\frac{b_1}{t_1}r_1.
$$

Keeping the two target weights separate gives

$$
\boxed{
\frac ba\dim Z_{r_0,r_1}
\le\left(1+\frac{b_0}{t_0}\right)r_0
+\left(1+\frac{b_1}{t_1}\right)r_1.
}
\tag{24}
$$

There is an additional rank relation that improves the larger target weight. Let $\rho_0(z)$ and $\rho_1(z)$ denote the full multiplication ranks in low source degrees $q-5$ and $q-4$ respectively, so that $\rho(z)=\rho_0(z)+\rho_1(z)$. They are adjacent Hilbert-function values of the actual exterior quotient $\Lambda U/\operatorname{Ann}(z)$. Passing to a coordinate initial ideal preserves these values and makes the surviving monomials a downward-closed family. Counting edges between its degree-$k$ and degree-$(k+1)$ monomials gives $(k+1)h_{k+1}\le(M-k)h_k$. Therefore

$$
\boxed{\rho_1(z)\le\frac{2q}{q-4}\rho_0(z).}
\tag{24a}
$$

No genericity of $z$ is required. Since $r_i\le\rho_i(z)$, further stratification by these full ranks and (23)--(24a) give

$$
\boxed{
\dim Z_{\rho_0,\rho_1}
<\frac ab(1+\gamma_q)(\rho_0+\rho_1),
\qquad
\gamma_q=\frac{9q-4}{12(3q-4)}\le\frac7{24}.
}
\tag{24b}
$$

The strict inequality (24b) is for strata of nonzero forms. The positive scalar coefficient Gram operator implies that the common projected-rank-zero locus is only the origin; it is handled separately and has dimension zero. For a nonzero stratum, the weighted term $\rho_0/12+\rho_1/3$, at fixed sum, is largest at the largest permitted ratio $\rho_1/\rho_0=2q/(q-4)$. Its average is $\gamma_q$. The bound $\gamma_q\le7/24$ holds for $q\ge7$, and $\gamma_q\to1/4$.

Put

$$
\rho_*=m+N-2,
\qquad
m=\binom{N-1}{q-5}-1.
$$

One has $\rho_*<b/2$ for every $q\ge7$. To verify this, put $Q_0=N-1$; then $b=\binom{Q_0}{q-4}-Q_0$ and $\rho_*=\binom{Q_0}{q-5}+Q_0-2$, so

$$
b-2\rho_*
=\frac9{q-4}\binom{Q_0}{q-5}-3Q_0+4>0.
\tag{25}
$$

Indeed $\binom{Q_0}{q-5}\ge\binom{Q_0}{2}$ and $(Q_0-1)/(q-4)>3$.

Stratify the nonzero part of the closed cone $\{z\in\mathcal A:\rho(z)\le\rho_*\}$ by the full block ranks in (24b), and include the origin separately. Its dimension is strictly less than $(1+\gamma_q)a/2$. Consequently

$$
\boxed{
\operatorname{codim}_{P_U^{q+1}}
\{z:\rho(z)\le m+N-2\}
>\frac{1-\gamma_q}{2}\dim P_U^{q+1}
\ge\frac{17}{48}\dim P_U^{q+1}.
}
\tag{26}
$$

By (5a), every primitive output of a surviving generic source-factor kernel must lie in this high-codimension cone. This is an actual primitive multiplication-rank locus. Its small ambient dimension does not prove that the constrained image of the partial radical avoids it; that intersection remains to be controlled.

## Remaining locus

The moving-line determinant theorem only forces a partial restricted radical somewhere. It does not force the large corank in (5). The present theorem therefore separates that unavoidable partial degeneracy from a possible full source-factor kernel: small-corank degeneracies are generically removed by the actual free coefficient equation.

A proof that the restricted corank is uniformly below $R_q-N+2$ on a nonempty actual coefficient open would now exclude every nonforced source with a linear factor. No such upper bound has been established here. High-corank strata, or a sharper rank-stratified version of (16), remain the focused source-factor problem. Generic minimality of the full secondary kernel and RC are not claimed.
