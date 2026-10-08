# Four-form power degree recursion

Date: 2026-10-06. Scope: characteristic zero, over \(\mathbb C\). This note studies the actual operation \((N,k)\mapsto(N+6,k+1)\). It proves obstructions to specified direct-sum and mixed-coefficient recursions and gives their exact block replacement. It proves no obstruction for generic unrestricted four-forms, no successful uniform recursion, and no new RC range. No numerical rank trial or accepted-certificate replay was performed.

## Outcome

Let \(k\ge1\) be an integer, let \(V\) have odd dimension \(N\ge6k+1\), let \(\dim U=6\), and put \(d=2k+2\). The desired new pairing is

\[
B_{\Xi^{k+1}}(x,y)=\Xi^{k+1}(x\wedge y),
\qquad x,y\in\Lambda^d(V\oplus U).
\tag{1}
\]

The old premise would be nonsingularity of \(B_{\Theta^k}\) on \(\Lambda^{2k}V\). The following failures hold without needing that premise.

* A disjoint addition \(\Xi=\Theta+\Psi\), \(\Psi\in\Lambda^4U^*\), always fails.
* At the first step \(k=1\), every even-auxiliary extension \(\Xi=\Theta+M+\Psi\) with tensor rank at most two for \(M\in\Lambda^2V^*\otimes\Lambda^2U^*\) fails. Its corank is at least two. Tensor rank at most one gives corank at least fourteen.
* At every \(k\), the symplectic mixed family
  \[
  \Xi=\Theta+\omega\sigma+c\sigma^2,
  \quad \omega\in\Lambda^2V^*,\quad
  \sigma\in\Lambda^2U^*\text{ symplectic},
  \tag{2}
  \]
  has the quantitative parity obstruction (15) below. In particular it cannot propagate the accepted \((N,k)=(21,3)\) witness to \((27,4)\): the new corank is at least twenty.

Thus neither adding a disjoint six-dimensional seed nor coupling it through one or two quadratic tensor terms supplies an induction starting at \(k=1\). Arbitrary mixed coefficients require a new determinant argument. The old seed does give a concrete nonsingular block in that argument, described in (17).

## Archive overlap

The accepted [inverse-four-form construction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/inverse-fourform-seeds.md), Section 4, already glues primitive cubic blocks to prove the \(k=1\) theorem in all odd dimensions. Its gluing concerns a degree-two middle pairing with fixed symplectic leading term; it does not increase \(k\). The reviewed [four-form-power reduction](fourform-power-uniform-progress.md) and [two-variable companion](fourform-power-two-variable-extension.md) hold \(k\) fixed and identify the constrained coefficients needed for dimension extension.

The six-dimensional common-annihilator mechanism is also upstream. [Strong-odd symplectic Schur reduction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur.md), Section 6, and its [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/strongodd-symplectic-schur-independent-review.md) exclude two local-block constructions. The later [degree-raising joint-annihilator source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/degree-raising-six-variable-joint-annihilator.md) and [review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/degree-raising-six-variable-joint-annihilator-independent-review.md) prove the \(20-6-1=13\) bound for a different odd-form recursion \(D\omega+A\rho\). The common-kernel dimension argument is therefore not a new mechanism.

The present bounded search located no archived statement of the rank-two four-form-power obstruction in (10), or the two multiplicity-parity tests for (2). This is a record of the search scope, not a literature-priority claim. The elementary symplectic decomposition used below is also consistent with the linear-algebra treatment in [Faulkner Valiente–Miller Eismeier, Section 2](https://arxiv.org/html/2507.00844v1#S2); its Lefschetz theory is not being used as a theorem about (1).

## Actual auxiliary-degree block

Write the general four-form by its auxiliary degree:

\[
\Xi=\Theta+A_1+M+A_3+\Psi,
\qquad
A_j\in\Lambda^{4-j}V^*\otimes\Lambda^jU^*,
\quad M=A_2.
\]

Let \(F_s\) be the auxiliary-degree-\(s\) component of \(\Xi^{k+1}\). Define

\[
E_a=\Lambda^{d-a}V\otimes\Lambda^aU,
\qquad 0\le a\le6,
\]

with out-of-range exterior powers zero. The old factors are placed before the auxiliary factors. For \(x\otimes u\in E_a\) and \(y\otimes v\in E_b\), the exact block is

\[
B_{ab}(x\otimes u,y\otimes v)
=(-1)^{ab}F_{a+b}(x\wedge y,u\wedge v).
\tag{3}
\]

Indeed moving \(u\) past \(y\) gives \((-1)^{a(d-b)}=(-1)^{ab}\), since \(d\) is even. The block vanishes when \(a+b>6\). Its coefficients are components of one actual power, not independent matrix entries.

For the even-auxiliary family \(\Xi=\Theta+M+\Psi\), only \(F_0,F_2,F_4,F_6\) occur, and literal exterior multiplication gives

\[
\begin{aligned}
F_0&=\Theta^{k+1},\\
F_2&=(k+1)\Theta^kM,\\
F_4&=(k+1)\Theta^k\Psi+\binom{k+1}{2}\Theta^{k-1}M^2,\\
F_6&=k(k+1)\Theta^{k-1}M\Psi
+\binom{k+1}{3}\Theta^{k-2}M^3.
\end{aligned}
\tag{4}
\]

The last term is absent when \(k=1\); no negative exterior power is used. All products in (4) are literal wedge products. Their total degrees are even, so no extra sign occurs in the binomial expansion.

Auxiliary parity makes the even and odd sectors orthogonal. In the order \(E_1,E_3,E_5\), the odd matrix has shape

\[
\begin{pmatrix}
T_{11}&T_{13}&T_{15}\\
T_{13}^{\mathsf T}&T_{33}&0\\
T_{15}^{\mathsf T}&0&0
\end{pmatrix}.
\tag{5}
\]

If \(F_6=R\otimes\nu_U\), then

\[
T_{33}=-B_R\otimes J_U,\qquad
J_U(u,v)=\nu_U(u\wedge v).
\tag{6}
\]

Both \(B_R\) on \(\Lambda^{2k-1}V\) and \(J_U\) on \(\Lambda^3U\) are alternating; their tensor product is symmetric. A radical of \(T_{33}\) alone need not be a radical of (5), since \(T_{13}\) can couple it to \(E_1\). That distinction is essential below.

## Disjoint addition fails

For \(\Xi=\Theta+\Psi\), the six-dimensional auxiliary space gives \(\Psi^2=0\), hence

\[
\Xi^{k+1}=\Theta^{k+1}+(k+1)\Theta^k\Psi.
\tag{7}
\]

Set

\[
K_3(\Psi)=
\ker\{\Lambda^3U\longrightarrow U^*,\quad
u\longmapsto[v\mapsto\Psi(u\wedge v)]\}.
\]

Its dimension is at least \(20-6=14\). An input from \(E_3\) can pair only with \(E_1\), and that block uses precisely this auxiliary contraction. Therefore

\[
\Lambda^{2k-1}V\otimes K_3(\Psi)
\subseteq\operatorname{rad}B_{\Xi^{k+1}}.
\tag{8}
\]

There are further disjoint radical subspaces:

\[
\begin{aligned}
&\Lambda^{2k-2}V\otimes\ker(\Psi:\Lambda^4U\to\mathbb C),\\
&E_5,\qquad E_6.
\end{aligned}
\]

The first has dimension at least \(14\binom N{2k-2}\), and the last two have dimensions \(6\binom N{2k-3}\) and \(\binom N{2k-4}\). Thus, with negative lower binomial indices interpreted as zero,

\[
\operatorname{corank}B_{\Xi^{k+1}}
\ge14\binom N{2k-1}+14\binom N{2k-2}
+6\binom N{2k-3}+\binom N{2k-4}>0.
\tag{9}
\]

This holds for every old \(\Theta\), including every successful old seed.

## Two quadratic tensor terms cannot start the recursion

Take \(k=1\). Suppose

\[
\Xi=\Theta+\omega_1\sigma_1+\omega_2\sigma_2+\Psi,
\qquad
\omega_i\in\Lambda^2V^*,\quad
\sigma_i\in\Lambda^2U^*.
\]

Then

\[
\boxed{\operatorname{corank}B_{\Xi^2}\ge2.}
\tag{10}
\]

This includes every \(M\) of tensor rank at most two in the bipartite space \(\Lambda^2V^*\otimes\Lambda^2U^*\). Tensor rank here is the matrix rank of this tensor, not the rank of a skew form.

To prove (10), choose a nonzero auxiliary volume \(\nu_U\) and let \(\sigma_i\Psi=c_i\nu_U\). If the functional \(\sigma\mapsto\sigma\Psi\) is nonzero on the auxiliary span of \(M\), choose a basis of that span with \(c_1\ne0\), \(c_2=0\), transforming the corresponding old coefficients contragrediently. If it vanishes on the span, both \(c_i\) are zero and retain any decomposition. Rank less than two can be padded with a zero term.

Since \(N\) is odd, there is a nonzero \(w\in\ker\omega_1\). The auxiliary-degree-six component is

\[
F_6=2(c_1\omega_1+c_2\omega_2)\nu_U,
\]

so contraction by \(w\) annihilates its old two-form in either case. Next,

\[
F_4=2\Theta\Psi+\omega_1^2\sigma_1^2
+2\omega_1\omega_2\sigma_1\sigma_2
+\omega_2^2\sigma_2^2.
\tag{11}
\]

Because \(\iota_w\omega_1=0\), the surviving auxiliary four-forms after old contraction by \(w\) lie in the span of

\[
\Psi,\qquad \sigma_1\sigma_2,\qquad \sigma_2^2.
\]

Their three cubic-contraction maps have combined codomain dimension at most \(18\). Consequently their common kernel \(K\subset\Lambda^3U\) has dimension at least \(20-18=2\).

For \(u\in K\), the vector \(w\wedge u\) belongs to \(E_3=V\otimes\Lambda^3U\). The only possible partners have auxiliary degrees one and three. Pairing with the first is zero by (11) and the definition of \(K\); pairing with the second is zero by the displayed formula for \(F_6\). Formula (3) gives a minus sign in both cases, without changing either vanishing. Hence \(w\otimes K\) is an actual radical subspace of dimension at least two.

For one tensor term \(\Xi=\Theta+\omega\sigma+\Psi\), the stronger inclusion is

\[
\ker\omega\otimes K_3(\Psi)
\subseteq\operatorname{rad}B_{\Xi^2},
\qquad
\operatorname{corank}B_{\Xi^2}\ge14\dim\ker\omega\ge14.
\tag{12}
\]

Indeed \(\iota_w\omega^2=0\) removes the sole \(M^2\) term from \(F_4\), leaving only \(\Psi\) in the common-kernel condition. Neither (10) nor (12) assumes symplectic auxiliary coefficients or any property of \(\Theta\). They are first-step statements; no analogous rank-two theorem at every \(k\) is inferred.

## Symplectic coupling at every degree

For (2), write

\[
\Xi^{k+1}=H_0+\sigma H_1+\sigma^2H_2+\sigma^3H_3,
\]

where

\[
\begin{aligned}
H_0&=\Theta^{k+1},\\
H_1&=(k+1)\omega\Theta^k,\\
H_2&=(k+1)c\Theta^k+\binom{k+1}{2}\omega^2\Theta^{k-1},\\
H_3&=k(k+1)c\omega\Theta^{k-1}
+\binom{k+1}{3}\omega^3\Theta^{k-2}.
\end{aligned}
\tag{13}
\]

Again the final term is absent for \(k=1\).

Choose a Darboux basis \(e_i,f_i\) of \(U\), with \(\sigma=\sum_{i=1}^3e_i^*\wedge f_i^*\), and use the bivector convention \(\Pi=\sum_{i=1}^3e_i\wedge f_i\). The odd exterior powers split as

\[
\Lambda^1U=U,\qquad
\Lambda^3U=P^3U\oplus\Pi U,\qquad
\Lambda^5U=\Pi^2U,
\]

where \(P^3U=\ker(\iota_\sigma:\Lambda^3U\to U)\) has dimension fourteen. The primitive summand is orthogonal to all three copies of \(U\) for every auxiliary pairing occurring in (13). Explicitly, \(\sigma^2(u\wedge v)=0\) for \(u\in P^3U\), \(v\in U\), and the \(\sigma^3\) pairing makes \(P^3U\) orthogonal to \(\Pi U\). Its restriction to \(P^3U\) is nondegenerate and alternating.

Consequently the odd sector is an orthogonal direct sum with multiplicity spaces

\[
\begin{aligned}
X_3&=\Lambda^{2k-1}V,
&d_3&=\binom N{2k-1},\\
X_1&=\Lambda^{2k+1}V\oplus\Lambda^{2k-1}V
\oplus\Lambda^{2k-3}V,
&d_1&=\binom N{2k+1}+\binom N{2k-1}+\binom N{2k-3}.
\end{aligned}
\tag{14}
\]

On \(X_3\otimes P^3U\), the actual pairing is \(-B_{H_3}\otimes J_3\), where \(J_3(u,v)=\sigma^3(u\wedge v)\). The first factor is alternating because its input degree \(2k-1\) is odd.

On \(X_1\otimes U\), the pairing is likewise the tensor product of an alternating multiplicity form and the symplectic form on \(U\). This can be checked without assuming independent coefficient blocks: for \(a,b\in\{0,1,2\}\), the auxiliary evaluation on \(\Pi^a u,\Pi^b v\) is a scalar multiple of \(\sigma(u,v)\), with constants \(1,4,12\) when \(a+b=0,1,2\), and zero when \(a+b>2\). The old factors have odd degree, and every Koszul sign from (3) is minus. Thus the multiplicity form is alternating even though its blocks use the same \(H_j\).

An alternating form of odd dimension has a nonzero radical. Since the two summands are orthogonal and \(\dim U=6\), this proves

\[
\boxed{\operatorname{corank}B_{\Xi^{k+1}}
\ge14(d_3\bmod2)+6(d_1\bmod2).}
\tag{15}
\]

Several consequences follow.

* For \(k=1\), \(d_3=N\) is odd, so (2) cannot make the first step in any odd old dimension.
* At the accepted old pair \((N,k)=(21,3)\),
  \[
  d_3=\binom{21}{5}=20349,\qquad
  d_1=\binom{21}{7}+\binom{21}{5}+\binom{21}{3}
  =116280+20349+1330=137959.
  \]
  Both are odd, giving corank at least twenty for every member of (2), regardless of which old witness is used.
* For every fixed \(k\), there are infinitely many admissible odd \(N\) with \(d_3\) odd. Choose \(2^s>2k-1\) and \(N\equiv2k-1\pmod{2^s}\). Over \(\mathbb F_2\), \((1+x)^{2^s}=1+x^{2^s}\), so the coefficient of \(x^{2k-1}\) in \((1+x)^N\) is one. Taking \(N\) sufficiently large ensures \(N\ge6k+1\).

These parity tests do not exclude all higher-\(k\) parameters. For instance, at \((N,k)=(13,2)\), both \(d_3=286\) and \(d_1=1586\) are even; (15) makes no nonsingularity assertion there.

## Why arbitrary mixed coefficients are different

A general even-auxiliary \(M\) destroys the primitive-sector orthogonality used in (14). The following literal example shows this already with tensor rank three, without claiming that the full pairing is nonsingular.

Take \(k=1\), an old seven-dimensional space with covector basis \(v,a,b,c,d,e,f\), and auxiliary covectors \(u_1,\ldots,u_6\). Use juxtaposition for exterior products, and set

\[
\eta=ab+cd+ef,\qquad
\sigma=u_1u_2+u_3u_4+u_5u_6,
\]

\[
M=\eta\sigma+(va)(u_1u_3)+(bc)(u_2u_5),
\qquad \Psi=\frac12\sigma^2.
\tag{16}
\]

The old four-form \(\Theta\) is arbitrary, and can in particular be an accepted seven-dimensional seed. Since \(u_1u_3\Psi=u_2u_5\Psi=0\), equation (4) gives

\[
F_6=\eta\sigma^3.
\]

Write \(V_v,V_a,\ldots,V_f\) and \(U_1,\ldots,U_6\) for the respective dual vector bases. The vector \(V_v\) lies in the radical of \(\eta\), and \(U_2U_3U_5\) is primitive for \(\sigma\). Nevertheless the coefficient of

\[
vabc\otimes u_1u_2u_3u_5
\]

in \(F_4=2\Theta\Psi+M^2\) is exactly \(-2\), coming from the product of the last two terms of \(M\). The other terms have no such coefficient. Thus \(V_v\otimes U_2U_3U_5\) couples nontrivially to \(V_aV_bV_c\otimes U_1\) through \(T_{13}\).

This is an exact example of the coupling omitted by a naive inference from (6). It is not a matrix-rank trial, not a nonsingular power witness, and not a proof that three terms suffice.

## A genuine degree-raising Schur criterion

The old premise does supply one explicit block for a larger recursion. Suppose

\[
A=B_{\Theta^k}\quad\text{on }\Lambda^{2k}V
\quad\text{is nonsingular},
\]

and choose \(\Psi=\sigma^2\) on \(U\). Its middle pairing \(B_\Psi\) on \(\Lambda^2U\) is nonsingular: symplectic identification gives eigenvalues \(-2\) on the fourteen-dimensional primitive subspace and \(4\) on the symplectic line.

At the direct-sum point \(\Xi_0=\Theta+\Psi\), the \(E_2\) principal block is exactly

\[
A_{22}(0)=(k+1)A\otimes B_\Psi,
\tag{17}
\]

and all its couplings to \(E_a\), \(a\ne2\), vanish. This is a nonsingular block inherited from the old power, at the new middle degree \(2k+2\).

Allow any actual mixed four-form \(\Delta\) and put

\[
\Xi(t)=\Theta+\Psi+t\Delta.
\]

The power has the exact expansion

\[
\Xi(t)^{k+1}
=\sum_{j=0}^{k+1}\binom{k+1}{j}
t^j\Xi_0^{k+1-j}\Delta^j.
\tag{18}
\]

In the decomposition \(E_2\oplus\mathcal R\), where
\(\mathcal R=\bigoplus_{a\ne2}E_a\), write its full middle matrix as

\[
\mathcal B(t)=
\begin{pmatrix}A_{22}(t)&C(t)\\
C(t)^{\mathsf T}&D(t)\end{pmatrix}.
\]

The first block is invertible near \(t=0\), and

\[
\det\mathcal B(t)
=\det A_{22}(t)\,
\det\bigl(D(t)-C(t)^{\mathsf T}A_{22}(t)^{-1}C(t)\bigr).
\tag{19}
\]

This is a degree-raising criterion rather than an \(N\)-only criterion. It remains constrained by all the shared coefficients in (18).

For completeness, choose any complement \(L\) to the radical
\(K=\operatorname{rad}\mathcal B(0)\). The restriction \(G=\mathcal B(0)|_L\) is nonsingular. Write the coefficients of (18) as matrices \(\mathcal B_0+t\mathcal B_1+t^2\mathcal B_2+\cdots\). Eliminating \(L\) gives the effective pairing on \(K\)

\[
t\,\mathcal B_1|_K+
t^2\left(
\mathcal B_2|_K-
\mathcal B_{1,KL}G^{-1}\mathcal B_{1,LK}
\right)+O(t^3).
\tag{20}
\]

The coefficient \(\mathcal B_2\) is the actual pairing of
\(\binom{k+1}{2}\Xi_0^{k-1}\Delta^2\); it cannot be discarded or replaced by an independent coefficient. If the first displayed coefficient is nonsingular, or if it vanishes and the second is nonsingular, the determinant is nonzero for all but finitely many \(t\). Other cases require further elimination or higher terms.

Hence the precise remaining induction assertion is

\[
\boxed{\text{Choose an old seed and actual mixed }\Delta
\text{ for which the residual determinant in (19) is not identically zero in }t.}
\tag{21}
\]

The old seed alone proves (17), not (21). Equations (10) and (15) show that several simple coefficient families cannot establish the missing assertion. They neither exclude unrestricted mixed coefficients nor force the full generic determinant to vanish. No such nonvanishing recursion is proved here.

## Check provenance

An independent algebraic contributor checked the direct-sum radical, expansion (13), both multiplicity dimensions, the auxiliary constants, every odd-block Koszul sign, and the corank-twenty specialization. The rank-one first-step inclusion (12) received a separate explicit block check.

A second algebraic contributor checked (3)–(6), independently checked the normalization and literal radical in the rank-two proof, and supplied the actual rank-three coupling (16). A further delegated algebra check confirmed the rank-two argument. These are component checks of analytic claims, not a numerical experiment or a fresh whole-source review of this note.
