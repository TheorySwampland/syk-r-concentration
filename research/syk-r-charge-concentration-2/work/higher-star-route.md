# Odd coefficient stars give higher binomial action ranks

Date: 2026-10-20.

Status: new analytic deduction, with a complete argument below from the accepted upstream degree-\(q\) input and small-injection seed. No independent review or new unconditional RC parameter is claimed. The result improves a sufficient wall-witness threshold; it does not supply the witness.

Continuation: the [unified monomial proof](unified-star-route.md) now gives the full binomial bound for either star parity, in the linear range \(q\ge\max\{3r,2r+3\}\), at every ambient dimension covered below. The [unified exterior correction](unified-correction-route.md) treats higher degrees under its stated lower-gap premise. The proof below retains its original auxiliary-coefficient method and range.

## Result

Let \(r\ge3\) be odd, let \(q\) be odd with

\[
q\ge r(r+1)-1,
\qquad n\ge3q+2,
\qquad W=\mathbb C^n.
\]

There is a nonempty open in the full coefficient space \(\Lambda^qW\), chosen before \(\alpha\), such that every

\[
\alpha\in\Lambda^{q+1}W\setminus\beta W
\]

satisfies

\[
\begin{aligned}
D_\alpha
&=\{\gamma\in\Lambda^{q-1}W:
              \alpha\gamma\in\beta\Lambda^qW\},\\
\operatorname{codim}D_\alpha
&\ge R_r(n,q):=\binom{n-2q+r}{r}.
\end{aligned}
\tag{1}
\]

The form \(\alpha\) need not be a cycle. In particular, (1) is a lower bound for the actual coefficient-action rank of every nonzero class of \(H_\beta^{q+1}\).

At the next wall \(n=3q+2\), the bound is

\[
R_r(3q+2,q)=\binom{q+r+2}{r}.
\tag{2}
\]

The [averaged-matching refinement](averaged-matching-star-range.md) lowers the required \(q\) at the primary and secondary walls to \(q\ge\max\{3r+1,\lceil(r^2+r-3)/2\rceil\}\). The stronger condition in this note remains the range of its statement for arbitrary \(n\ge3q+2\).

Thus \(r=3\) gives \(\binom{q+5}{3}\) for every odd \(q\ge11\), improving the accepted quadratic bound \(\binom{q+4}{2}\). At \(q=11\), the action bound increases from \(105\) to \(560\), and the sufficient raw wall-corank threshold increases from \(140\) to \(595\). The first \(r=5\) case is \(q=29\), where the action bound is \(\binom{36}{5}=376992\).

For fixed \(q\), the finitely many applicable odd \(r\), together with the accepted quadratic theorem, may be imposed on a common full coefficient open.

## Source and new mechanism

The input convention is fixed by [the unit entry](../ENTRY.md) and [input description](../input/README.md). The upstream sources are at commit `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`.

* [Quadratic-star compatibility](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-quadratic-star-compatibility-rank.md), especially Sections 2, 4, and 5, supplies the accepted fixed-\(\beta\) open, actual primitive division on supports, and extension mechanism.
* [The sharp quadratic primitive bound](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-quadratic-star-sharp-primitive-rank.md) gives the previous \(\binom{n-2q+2}{2}\) comparison.
* [The small coefficient-injection seed, Section 2](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md) gives degree-\(s\) injection in dimension \(q+2s+2\) for \(1\le s\le q-1\), by taking a line quotient of its simultaneous seed.
* [The lower-coefficient quadratic theorem, Sections 2 and 6](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/quadratic-star-secondary-and-lower-coefficient-ranks.md) records the accepted simultaneous all-line injection through degree \(q-1\) at \(n\ge3q+1\) and the actual two-variable secondary bridge.

The new point is that odd stars have the identity \(\eta F(\eta)=0\). A sufficiently large linear space of odd coefficients contains a coefficient with zero next-degree cohomology. This follows from a monomial degeneration and a matching argument. The incoming \(\omega U\) then remains present and is removed using a second actual product \(\omega\eta\), rather than by claiming that odd multiplication is injective in an incoming degree.

## A large odd-form space contains an exact coefficient

Let \(r\ge3\) be odd, let \(U\) have dimension \(u\ge r(r+2)\), and let

\[
K\subset\Lambda^rU,\qquad
c=\operatorname{codim}K<
T_r(u):=\binom{u-r(r+1)}r.
\tag{3}
\]

Then some \(\omega\in K\) has

\[
H_\omega^{r+1}(U)=0.
\tag{4}
\]

To see this, choose a basis of \(U\) and integer weights for its vectors with all degree-\(r\) monomial weights different, for example distinct powers of two. The diagonal one-parameter subgroup gives a Grassmannian limit \(K_0\) of \(K\) spanned by degree-\(r\) basis monomials. This can also be obtained directly by row elimination in increasing monomial weight. The dimension of \(K_0\) is \(\dim K\).

Regard its basis monomials as an \(r\)-uniform family \(\mathcal F\) on \(u\) vertices. If there were no \(r+2\) pairwise disjoint members, a maximal matching would have at most \(r+1\) members. Its union \(S\), with \(|S|\le r(r+1)\), would meet every member of \(\mathcal F\). Every \(r\)-subset of the complement of \(S\) would therefore be absent, giving

\[
c\ge\binom{u-|S|}r
\ge\binom{u-r(r+1)}r.
\]

This contradicts (3). Thus \(K_0\) contains disjoint monomials \(m_1,\ldots,m_{r+2}\). Put

\[
\omega_0=m_1+\cdots+m_{r+2}.
\]

On one \(r\)-dimensional block with coefficient equal to its volume, the only nonzero differential is the isomorphism from degree \(0\) to degree \(r\). Its cohomology is supported in degrees \(1,\ldots,r-1\). Because \(r\) is odd, multiplication by the sum of the block volumes is precisely the signed tensor-product differential. The cohomology of the \(r+2\) blocks therefore begins in degree \(r+2\). Spectator variables cannot lower that degree. Hence \(H_{\omega_0}^{r+1}=0\).

Exactness in this fixed degree is open in the coefficient space: the homology dimension is

\[
\binom u{r+1}
-\operatorname{rank}(\omega:\Lambda^{r+1}U\longrightarrow\Lambda^{2r+1}U)
-\operatorname{rank}(\omega:U\longrightarrow\Lambda^{r+1}U).
\]

Lift \(\omega_0\) to a regular section of the family of subspaces \(K(t)\) near \(t=0\). Its degree-\((r+1)\) cohomology vanishes for some \(t\ne0\). Each such \(K(t)\) is a diagonal transform of \(K\), so transporting the coefficient back proves (4). This uses a degeneration of the entire linear space, with its codimension preserved; it does not assume that \(K\) is a general subspace.

When \(u\ge r+3\), (4) also implies

\[
\omega:U\longrightarrow\Lambda^{r+1}U
\quad\text{is injective}.
\tag{5}
\]

Indeed, \(\omega v=0\) for \(v\ne0\) would make \(\omega=v a\). Then the \(\binom{u-1}r\)-dimensional space \(v\Lambda^r(U/\mathbb Cv)\) would lie in the degree-\((r+1)\) kernel, whereas the incoming space \(\omega U\) would have dimension at most \(u-1\). Since \(\binom{u-1}r>u-1\), this contradicts (4).

## Reconstruction on an odd star

Suppose that \(K\subset\Lambda^rU\) has codimension \(c\) satisfying

\[
c<T_r(u),
\qquad
c< B_r(u)-(u-1),
\qquad
B_r(u):=\binom{u-r-1}r,
\tag{6}
\]

and that \(u\ge r(r+2)\) and \(u\ge r+3\). Let

\[
F:K\longrightarrow\Lambda^{r+1}U
\]

be linear and satisfy the literal compatibility

\[
\eta F(\theta)=-\theta F(\eta)
\quad(\eta,\theta\in K).
\tag{7}
\]

Then one unique \(w\in U\) satisfies

\[
F(\eta)=\eta w
\quad(\eta\in K).
\tag{8}
\]

Choose \(\omega\in K\) from the preceding section. Setting \(\eta=\theta=\omega\) in (7) gives \(\omega F(\omega)=0\). Actual degree-\((r+1)\) exactness, including its incoming space, gives

\[
F(\omega)=\omega w
\]

for a unique \(w\), by (5). Subtract the compatible map \(\eta\mapsto\eta w\), and call the difference \(G\). Then \(G(\omega)=0\), and (7) gives

\[
\omega G(\eta)=0.
\]

Consequently there is a unique linear map \(v:K\to U\) with

\[
G(\eta)=\omega v(\eta).
\tag{9}
\]

The diagonal instance of (7) is now

\[
\omega\eta v(\eta)=0.
\tag{10}
\]

It remains to show that \(\omega\eta:U\to\Lambda^{2r+1}U\) is injective for a nonempty open set of \(\eta\in K\). For every fixed \(0\ne x\in U\), (5) says \(\omega x\ne0\). Multiplication by this degree-\((r+1)\) form has rank at least

\[
B_r(u)=\binom{u-r-1}r
\]

on \(\Lambda^rU\). The elementary bound follows by choosing a nonzero coefficient on \(r+1\) basis vectors, restricting the inputs to their complement, and projecting outputs to terms containing those \(r+1\) vectors. Restriction to \(K\) lowers the rank by at most \(c\).

The incidence

\[
\{(\eta,[x])\in K\times\mathbb P(U):
                       \omega\eta x=0\}
\]

therefore has dimension at most

\[
\dim K-B_r(u)+c+(u-1)<\dim K.
\]

Its projection is closed because the second factor is projective. Thus its complement is a nonempty open in \(K\). Equation (10) forces \(v(\eta)=0\) there. By linearity, \(v=0\) on all of \(K\), proving (8). Uniqueness again follows from (5).

## The numerical range

For the application set

\[
k=q-1-r,\qquad
u=n-k=n-q+1+r,\qquad
R=\binom{u-q-1}r.
\tag{11}
\]

The assumptions on \(q,n,r\) imply

\[
u\ge2q+r+3\ge2r^2+3r+1.
\tag{12}
\]

Since \(q+1\ge r(r+1)\),

\[
R\le T_r(u).
\tag{13}
\]

The other inequality needed in (6) also follows. Because \(q\ge r+1\),

\[
B_r(u)-R
\ge\binom{u-r-2}{r-1}
>u-1.
\tag{14}
\]

For an explicit elementary check of the last inequality, put \(m=u-r-2\). In the range (12), \(2\le r-1\le m-2\), so \(\binom m{r-1}\ge\binom m2\). Also \(u\ge2r+5\), so \(m\ge(u+1)/2\); since \(u\ge28\), \(\binom m2\ge(u^2-1)/8>u-1\). In particular, every \(c<R\) satisfies (6).

## The coefficient open

Retain the accepted full coefficient open on which

\[
\ker(\beta:\Lambda^qW\longrightarrow\Lambda^{2q}W)
=\mathbb C\beta,
\tag{15}
\]

the quotient-line good set

\[
\mathcal G=\{\mathbb Cv:
              H_{\beta\bmod v}^q(W/\mathbb Cv)=0\}
\tag{16}
\]

is nonempty, \(\beta\) has no linear factor, and \(\beta\) remains nonzero after quotienting by every two-plane. These are the inputs used in the accepted quadratic-star argument; they precede \(\alpha\).

Add the condition that, for general \(A\in\operatorname{Gr}(k,W)\), the projected form \(\beta_A\) is injective in degree \(2r+1\):

\[
\beta_A:\Lambda^{2r+1}(W/A)
\longrightarrow\Lambda^{q+2r+1}(W/A).
\tag{17}
\]

This requires only a nonempty full coefficient open. Indeed \(2r+1\le q-1\), and the accepted small-injection seed gives such an injection in dimension \(q+4r+4\). Spectators preserve injection in every degree up to \(2r+1\). The target quotient dimension satisfies

\[
u\ge2q+r+3\ge q+4r+4,
\]

because \(q\ge r(r+1)-1\ge3r+1\). Choose a fixed \(k\)-plane \(A_0\); projection of the full \(\beta\)-space onto \(\Lambda^q(W/A_0)\) is surjective. Thus (17) at \(A_0\) defines a nonempty open in the full coefficient space. Every \(\beta\) in it satisfies (17) for a dense open of \(A\). Intersect with the preceding opens.

No assertion of (17) at every support, or of literal injectivity in an incoming degree, is used.

## Actual principal division

Fix such a \(\beta\) and suppose for contradiction that \(\alpha\notin\beta W\) has \(\rho=\operatorname{codim}D_\alpha<R\). Equation (15) gives the actual division map

\[
P:D_\alpha\longrightarrow\Lambda^qW/\mathbb C\beta,
\qquad
\beta P(\gamma)=\alpha\gamma.
\tag{18}
\]

For \(A\in X=\operatorname{Gr}(k,W)\), choose \(a_A\in\det A\setminus\{0\}\), and set

\[
K_A=\{\eta\in\Lambda^r(W/A):a_A\eta\in D_\alpha\}.
\tag{19}
\]

Then \(\operatorname{codim}K_A\le\rho\). Whenever \(\mathbb P(A)\) meets \(\mathcal G\), actual division gives a unique map

\[
F_A:K_A\longrightarrow\Lambda^{r+1}(W/A),
\qquad
P(a_A\eta)=a_AF_A(\eta)\pmod{\mathbb C\beta}.
\tag{20}
\]

Here is the divisibility argument, to retain the incoming term explicitly. Reduce a representative of \(P(a_A\eta)\) modulo a good line \(\mathbb Cv\subset A\). Its product with \(\beta\bmod v\) vanishes, so (16) makes that reduction a scalar \(c_v\) times \(\beta\bmod v\). Modulo two distinct good lines, nonvanishing of the projected \(\beta\) identifies the scalars. Subtract their common multiple of \(\beta\). The resulting degree-\(q\) form is divisible by every good \(v\in A\), hence by every \(v\in A\) by density, and therefore by \(a_A\). Uniqueness follows because \(\beta\) has no linear factor. This works for every element of the linear space \(K_A\), rather than only for decomposable ones.

With the convention in (20), the quotient equation retains the parity sign

\[
\alpha_A\eta=(-1)^k\beta_AF_A(\eta).
\tag{21}
\]

Here \(k=q-1-r\) is odd. Multiplying two instances of (21) by \(\theta,\eta\), respectively, gives

\[
\beta_A\bigl(\eta F_A(\theta)+\theta F_A(\eta)\bigr)=0.
\]

For general \(A\), (17) makes this the literal anticompatibility (7). The preceding reconstruction lemma applies because \(\operatorname{codim}K_A\le\rho<R\). It gives a unique

\[
w_A\in W/A,\qquad F_A(\eta)=\eta w_A.
\tag{22}
\]

This is a rational section of the tautological quotient bundle \(Q\) on \(X\). Notice that (21) and \(k\equiv r\pmod2\) make the corrected form \(\alpha-\beta w\), with exactly this sign, the one that will vanish on the stars.

## Extension across every divisor

The primitive construction (20) is regular on its original support domain. More explicitly, the image of

\[
\det S\otimes\Lambda^{r+1}Q
\longrightarrow
(\Lambda^qW)/\mathbb C\beta
\]

is a subbundle: its intersection with \(\mathbb C\beta\) is zero since \(\beta\) has no linear factor. The inverse into this image gives \(F\) regularly wherever the star-kernel sheaf is locally free.

The bad supports with \(\mathbb P(A)\cap\mathcal G=\varnothing\) have codimension at least \(k\): their ordered independent frames lie in the \(k\)-fold product of the proper bad affine cone, and passage from frames to the Grassmannian subtracts the same \(\dim\operatorname{GL}_k\) from both dimensions. Here \(k\ge7\), so every divisor has a good generic point.

At the local DVR of such a divisor, the star-kernel sheaf is the saturated kernel of the regular bundle map

\[
\Lambda^rQ\longrightarrow
(\Lambda^{q-1}W/D_\alpha)\otimes(\det S)^*.
\]

Both it and its quotient are free over the DVR. Its special-fiber subspace \(K_0\) has codimension at most \(\rho\) in \(\Lambda^rQ_0\), and \(F\) is regular there.

If the rational vector \(w_A\) had a pole, its nonzero leading vector \(w_0\in Q_0\) would satisfy

\[
\eta w_0=0\quad(\eta\in K_0).
\]

The kernel of multiplication by a nonzero vector on \(\Lambda^rQ_0\) has dimension \(\binom{u-1}{r-1}\). But

\[
\dim K_0\ge\binom ur-\rho
>\binom ur-R
\ge\binom{u-1}{r-1},
\]

because \(R\le\binom{u-1}r\). This is impossible. Hence \(w_A\) has no divisorial pole and extends across the smooth Grassmannian. The accepted identity \(H^0(X,Q)=W\) now gives a single \(w\in W\) with \(w_A=w\bmod A\).

## The final literal rank

Put \(\zeta=\alpha-\beta w\ne0\). Equations (21) and (22), with their displayed signs, give

\[
\zeta_A\eta=0\quad(\eta\in K_A)
\]

for general \(A\). Thus

\[
\operatorname{rank}
 \bigl(\zeta_A:\Lambda^r(W/A)\longrightarrow
                    \Lambda^{q+r+1}(W/A)\bigr)\le\rho.
\tag{23}
\]

This is a closed determinantal condition on \(X\), so it holds for every \(A\).

Some quotient by a \(k\)-plane preserves a nonzero coefficient of \(\zeta\): choose \(A\) in the coordinate complement of one nonzero degree-\((q+1)\) monomial. The inequality \(u\ge q+1\) ensures enough room. On this quotient the elementary monomial multiplication bound gives

\[
\operatorname{rank}(\zeta_A:\Lambda^r(W/A)\longrightarrow
                         \Lambda^{q+r+1}(W/A))
\ge\binom{u-q-1}r=R.
\]

This contradicts (23) and \(\rho<R\), proving (1).

## Lower coefficient degree

The same reconstruction also gives the following lower-coefficient statement. For odd \(r\ge3\), odd \(q\ge r(r+1)-1\), and \(n\ge3q+1\), there is a common nonempty full \(\beta\)-open such that, simultaneously for every \(r\le\ell\le q-2\) and every \(\alpha\notin\beta W\),

\[
\begin{aligned}
D_{\alpha,\ell}
&=\{\gamma\in\Lambda^\ell W:
             \gamma\alpha\in\beta\Lambda^{\ell+1}W\},\\
\operatorname{codim}D_{\alpha,\ell}
&\ge R_{\ell,r}(n,q)
 :=\binom{n-q-\ell+r-1}r.
\end{aligned}
\tag{25}
\]

Here use

\[
k=\ell-r,\qquad
u=n-\ell+r,\qquad
R_{\ell,r}(n,q)=\binom{u-q-1}r.
\]

The worst case \(\ell=q-2,n=3q+1\) again has \(u=2q+r+3\), so every numerical estimate above applies.

The accepted all-line injection gives unique actual division

\[
P:D_{\alpha,\ell}\longrightarrow\Lambda^{\ell+1}W,
\qquad
\beta P(\gamma)=\gamma\alpha,
\]

because \(\ell+1\le q-1\). For every support \(A\) and every \(\eta\in K_A\), reduction modulo each line of \(A\) forces the primitive to vanish modulo that line: its degree is still below \(q\), and the projected \(\beta\) is injective in that degree. Hence

\[
P(a_A\eta)=a_AF_A(\eta)
\]

on the whole star. There is no incoming scalar ambiguity and no bad-support locus in this application.

The fixed-quotient degree-\((2r+1)\) injection again gives literal anticompatibility. Reconstruction gives \(F_A(\eta)=\eta w_A\). For \(k\ge1\), the same pole-residue dimension argument applies at every divisor, including the case \(k=1\). Global sections of \(Q\) give one \(w\in W\). For \(k=0\), the support Grassmannian is a point and reconstruction already gives \(w\in W\).

The sign in the original equation now makes the corrected form

\[
\zeta=\alpha-(-1)^\ell\beta w.
\]

It is nonzero, and its quotient multiplication rank on \(\Lambda^r(W/A)\) is at most \(\operatorname{codim}D_{\alpha,\ell}\). Some quotient retains a nonzero coefficient, giving the opposite lower bound \(\binom{u-q-1}r\) and proving (25). The fixed-quotient opens can be intersected over the finitely many \(\ell\) before choosing \(\alpha\).

At \(n=3q+1\) and \(\ell=q-2\), the secondary action threshold is therefore the same

\[
S_r(q)=\binom{q+r+2}r.
\tag{26}
\]

For an actual primary pair \(\gamma,\delta\), let \(K\) be the common kernel of their induced primary maps on \(H_\beta^{q+1}\). The accepted two-variable bridge identifies the relevant homology of

\[
\beta+x\gamma+y\delta+xy\epsilon
\]

with the kernel on \(K\) of its affine secondary map

\[
\sigma_\epsilon=\sigma_0+(\epsilon\wedge-)|_K.
\]

For every nonzero \(h\in K\), (25) makes the equation \(\sigma_\epsilon(h)=0\) either inconsistent or of coefficient codimension at least \(S_r(q)\). Projective incidence therefore gives

\[
\dim\ker\sigma_\epsilon
\le\max\{0,\dim K-S_r(q)\}
\tag{27}
\]

for generic actual \(\epsilon\). Thus an actual common primary kernel of dimension at most \(560\) suffices at \(q=11\), and one of dimension at most \(376992\) suffices at \(q=29\) with \(r=5\). This supplies neither primary pair and does not add primary ranks as if the coefficients were independent matrix entries.

## Cone consequence and remaining problem

For \(\alpha\) representing a nonzero class of \(H_\beta^{q+1}\), the map

\[
\Lambda^{q-1}W\longrightarrow H_\beta^{2q},
\qquad
\gamma\longmapsto[\gamma\alpha]
\]

has kernel \(D_\alpha\), so its rank is at least \(R_r(n,q)\). Projective incidence over the nonzero classes therefore gives, for general actual \(\gamma\),

\[
\dim\ker\bigl(\gamma:H_\beta^{q+1}
                    \longrightarrow H_\beta^{2q}\bigr)
\le\max\{0,h_\beta^{q+1}-R_r(n,q)\}.
\]

Since \(H_\beta^q=0\), the one-variable cone \(\beta+e\gamma\) identifies this kernel with its degree-\((q+1)\) cohomology. Consequently the generic dimensions obey

\[
h^{q+1}(n+1)
\le\max\left\{0,h^{q+1}(n)-\binom{n-2q+r}r\right\}.
\tag{24}
\]

At \(n=3q+2\), an actual coefficient whose square multiplication map has raw corank at most

\[
(3q+2)+\binom{q+r+2}r
\]

would suffice to prove degree-\((q+1)\) exactness at \(3q+3\). Its rank open can be intersected with the fixed full coefficient open above; the actual incoming \(\beta W\) then has dimension \(3q+2\) and is subtracted exactly once.

This record provides the larger sufficient target, with actual division, shared primitives, and the incoming \(\omega U\) retained throughout. It supplies neither an upper bound on the unrestricted wall cohomology nor a coefficient meeting that target. Those remain the obstruction to turning (24) into a new unconditional RC parameter.
