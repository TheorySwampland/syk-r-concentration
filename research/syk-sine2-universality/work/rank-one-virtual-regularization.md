# Virtual regularization of a real rank-one double transition

Date: 2026-11-15. The entry was reread in full. Status: a local bounded-density theorem is proved for an isolated double zero with one real transition channel, an independent diagonal shift, and two nondegenerate virtual self-energy directions. The proof uses established results on rational singularities and real pushforwards, with the relevant primary sources stated below. The hypotheses are not proved for every quartic collision.

## Actual coefficient criterion

Let \(H_0\) be a full quartic Hamiltonian with isolated zero space

\[
\mathcal K=\operatorname{span}_{\mathbb C}\{\psi,\phi\},
\qquad \langle\psi,\phi\rangle=0,
\]

and let \(P\) project onto \(\mathcal K\), \(Q=I-P\). Assume \(\psi\) is quartic-flat. Put

\[
R=(QH_0Q|_{Q\mathcal H})^{-1}.
\]

Assume the following actual quartic conditions:

* After fixing the phase of \(\phi\), every transition \(\langle\psi,A\phi\rangle\), \(A\in\mathcal V_4\), is real, and the map

    \[
    A\longmapsto
    \bigl(\langle\psi,A\phi\rangle,\langle\phi,A\phi\rangle\bigr)
    \]

    has real rank two.

* There are \(B_1,B_2\in\mathcal V_4\) with \(PB_iP=0\) for which

    \[
    G_{ij}=
    \operatorname{Re}
    \langle QB_i\psi,R\,QB_j\psi\rangle,
    \qquad 1\leq i,j\leq2,
    \tag{1}
    \]

    is nonsingular.

No definiteness of \(G\) is required. The second condition describes two virtual paths through the actual complementary Hamiltonian; it is not a condition on a simple-eigenvalue Hessian, since the base eigenvalue is double.

Then a full coefficient neighborhood of \(H_0\) contributes bounded mean spectral density uniformly near energy zero. More precisely, for a bounded coefficient density supported on a sufficiently small compact neighborhood,

\[
\int \#\{\lambda_j(H(J))\in[E-t,E+t]\}\,f(J)\,dJ
\leq Ct
\tag{2}
\]

for all sufficiently small \(t>0\) and all nearby \(E\). The Gaussian coefficient law satisfies this local hypothesis.

## Four genuine directions

The first condition allows actual directions \(A_x,A_s\) with kernel compressions

\[
PA_xP=
\begin{pmatrix}0&1\\1&0\end{pmatrix},
\qquad
PA_sP=
\begin{pmatrix}0&0\\0&1\end{pmatrix}.
\tag{3}
\]

Use linear coefficient coordinates

\[
\delta H=xA_x+sA_s+uB_1+vB_2+W(w),
\]

where \(w\) completes these four directions to the full real quartic coefficient space. The directions are linearly independent: the first two have independent kernel compressions, and nonsingularity of (1) forces \(B_1,B_2\) to be independent.

Write

\[
p_E(x,s,u,v,w)=\det(H_0+\delta H-EI).
\tag{4}
\]

This is a real polynomial in all its displayed variables. We will prove a local bounded-density statement for (4) strong enough to imply (2).

## The virtual cubic term

First restrict to \(w=0,E=0\). The complementary block \(Q(H_0+\delta H)Q\) is invertible nearby. Its Schur complement on \(\mathcal K\) starts with

\[
S=
\begin{pmatrix}0&x\\x&s\end{pmatrix}
-P\delta H Q\,R\,Q\delta H P
+O(\|\delta H\|^3).
\]

Assign positive costs

\[
\operatorname{cost}(x)=3,\qquad
\operatorname{cost}(s)=\operatorname{cost}(u)=\operatorname{cost}(v)=2.
\]

The lowest-cost part of the full determinant is a nonzero constant multiple of

\[
f_0=x^2+s\,q(s,u,v),
\tag{5}
\]

of cost six. Here \(q\) is a real quadratic form whose restriction to \((u,v)\) is exactly the form \(G\) in (1).

To check (5), the leading top-left Schur entry is minus the quadratic form
\(\langle\delta H\psi,R\,\delta H\psi\rangle\), while the leading bottom-right entry is \(s\). Their product gives the cubic virtual term. The leading off-diagonal product is \(x^2\). A quadratic correction to the off-diagonal multiplied by \(x\) has cost at least seven. The varying determinant of the complementary block changes only terms of cost at least eight. Thus no unrecorded term contributes at cost six.

Nonsingularity of \(G\) permits completing the square in \(u,v\), including their terms linear in \(s\). Over \(\mathbb C\), an invertible linear change in these cost-two coordinates transforms (5) into

\[
x^2+suv+c s^3
\tag{6}
\]

for some constant \(c\). Complex coordinates are used only to verify the geometric singularity property; the original coefficient map remains real.

## Why the principal map is regular enough

The needed geometric facts are:

* Finite quotients of smooth complex varieties have rational singularities. This is the finite-group case of [Greb, Theorem 1.1](https://arxiv.org/html/0906.4623v2#S1), extending Boutot's quotient theorem.
* The property of being flat with reduced rational-singularity fibers, abbreviated FRS, passes from a weighted degeneration to the original polynomial map. The precise tool is [Aizenbud–Avni, Corollaries 2.1.1–2.1.2 and 2.1.16](https://arxiv.org/html/1307.0371v2#S2.SS1.SSS1), based on Elkik's deformation theorem.
* A real FRS map from a smooth source sends compactly supported continuous densities to continuous densities. We use [Reiser, Theorem 1.12](https://arxiv.org/html/1807.00079#S1).

Here the geometric hypotheses can be verified explicitly, rather than assumed for an unrestricted determinant variety.

Consider

\[
g(x,s,u,v)=x^2+suv.
\]

After changing one sign, its zero fiber has coordinate ring

\[
\mathbb C[x,s,u,v]/(x^2-suv)
\cong
\mathbb C[a,b,c]^{\Gamma},
\]

where

\[
\Gamma=\{(\epsilon_1,\epsilon_2,\epsilon_3)\in\{\pm1\}^3:
\epsilon_1\epsilon_2\epsilon_3=1\}
\]

acts by coordinate sign changes. Indeed, the invariant monomials have either three even exponents or three odd exponents, and are generated by

\[
s=a^2,\quad u=b^2,\quad v=c^2,\quad x=abc.
\]

Their sole relation is \(x^2=suv\). The zero fiber is therefore reduced and has rational singularities. Every nonzero fiber of \(g\) is smooth: a critical point has \(x=0\) and at least two of \(s,u,v\) zero, so its value is zero. The scalar map is flat because its defining polynomial is a nonzero divisor. Thus \(g\) is FRS.

Now assign costs \(2,2,1,1\) to \(x,s,u,v\) in (6). Its lowest-cost part is \(g\), while \(cs^3\) has strictly higher cost. Weighted degeneration therefore makes (6), and hence (5), FRS at the origin.

Finally assign every coordinate of \(w\), and the energy \(E\), a cost greater than six. For the full polynomial map

\[
\mathcal F:(x,s,u,v,w,E)
\longmapsto (p_E(x,s,u,v,w),w,E),
\tag{7}
\]

the corresponding lowest-cost map is

\[
(f_0(x,s,u,v),w,E),
\]

up to a nonzero constant in its first component. This is the product of an FRS map with an identity map. A second weighted degeneration proves that (7) is FRS at the base point.

In the cited elimination theorem, “symbol” uses highest integer weight; taking the negatives of the positive costs above gives exactly that convention. All maps used in this argument are polynomial maps between affine spaces. No passage from a merely formal Taylor series to a measure estimate is needed.

The FRS locus is open, so (7) may be restricted to a neighborhood where its fibers satisfy the required properties.

## From the determinant map to spectral mass

Apply Reiser's theorem to a compactly supported continuous coefficient cutoff, multiplied by an energy cutoff equal to one near zero. The pushforward through (7) has a locally bounded joint density in its determinant, \(w\), and energy coordinates.

An arbitrary bounded nonnegative coefficient density on a smaller compact neighborhood is dominated by a constant times such a continuous cutoff. It is therefore enough to establish the estimate for the cutoff.

Integrating over the bounded \(w\)-range gives

\[
\int\mathbf1_{\{|p_E(J)|\leq\delta\}}f(J)\,dJ
\leq C\delta
\tag{8}
\]

for almost every nearby \(E\). This bound holds for every nearby \(E\): for each fixed \(\delta>0\), the left side is continuous in \(E\) by dominated convergence. Its possible boundary sets \(p_E=\pm\delta\) have coefficient measure zero, since the polynomial \(p_E\) remains nonconstant near the base point.

The local Hamiltonians have bounded norm. If any eigenvalue lies within \(t\) of \(E\), then the product of all other factors in the determinant is uniformly bounded, giving

\[
|p_E(J)|\leq C_0t.
\]

Only the two cluster eigenvalues can lie in the selected energy window. Hence (8), with \(\delta=C_0t\), proves (2).

This uses determinant regularity as a sufficient upper bound. It does not identify determinant density with spectral density or claim that a determinant criterion is necessary at an arbitrary multiple zero.

## An even–even block-collision test

The criterion addresses the real-transition collision type left open in [double-zero regularization](multiple-zero-regularization.md).

Consider a block-sum Hamiltonian with a flat product zero \(\psi=\psi_1\otimes\psi_2\otimes|+\rangle\) and an isolated second zero

\[
\phi=\phi_1\otimes\phi_2\otimes|+\rangle,
\]

where both \(\phi_b\) have even block parity and nonzero block energies. Suppose a grade-\(2+2\) quartic supplies a nonzero transition between \(\psi,\phi\). In the real block representation these transitions have one real phase. A block Hamiltonian itself supplies an independent partner-diagonal shift, so (3) is available.

Quartics using one Majorana in each block and both Majoranas of the final pair map \(\psi\) into the odd–odd block sector. They have zero compression to \(\operatorname{span}\{\psi,\phi\}\), and are therefore legitimate choices in the space containing \(B_1,B_2\).

Let \(\mathcal W\) be the real span of these actual vectors \(B\psi\), and let \(H_{\mathrm{oo}}\) be the restriction of the resonant block sum to the odd–odd sector. It is invertible under the isolated-double-zero assumption. If

\[
(v,w)\longmapsto
\operatorname{Re}\langle v,H_{\mathrm{oo}}^{-1}w\rangle
\quad\text{on }\mathcal W
\]

has rank at least two, it contains a nondegenerate two-dimensional restriction. Choosing the corresponding actual quartic combinations gives (1), and the full coefficient neighborhood has bounded mean density.

Thus a real transition can be regularized by two nondegenerate virtual self-energy channels, even though no imaginary first-order transition is present. The rank of this inverse form has not been proved universally for block-code collisions. Isolation of the double resonance, a nonzero direct grade-\(2+2\) transition, and the virtual-rank condition are explicit remaining tests.

## Scope

This theorem covers a class of actual rank-one double transitions beyond the first-order complex-rank-two criterion. It does not require the virtual form to be positive, and the resulting estimate includes arbitrary small perturbations in the full coefficient space and nearby energies.

The uncovered cases include a missing independent partner-diagonal direction, virtual self-energy rank at most one, and larger deficient-compression clusters. The companion [higher-cluster theorem](higher-cluster-regularization.md) supplies a different criterion for some higher multiplicities. Neither criterion is established at every quartic critical configuration, so general finiteness of \(c_N\) remains open.
