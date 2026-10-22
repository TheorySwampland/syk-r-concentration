# Monomial compatibility gives coefficient-star ranks in every parity

Date: 2026-10-20.

Status: complete new deduction from the accepted generic degree-\(q\) input, the accepted small-injection seed, and the new [monomial reconstruction lemma](monomial-star-reconstruction.md). No independent review or new unconditional RC parameter is claimed.

## Result

Let \(r\ge2\), let \(q\) be odd, and suppose

\[
q\ge\max\{3r,2r+3\}.
\tag{1}
\]

For \(r\ge3\), the condition is simply \(q\ge3r\); for \(r=2\), it is \(q\ge7\).

For every \(n\ge3q+2\), a nonempty open in the full space of coefficients \(\beta\in\Lambda^q\mathbb C^n\), chosen before \(\alpha\), has the following property: every \(\alpha\in\Lambda^{q+1}W\setminus\beta W\) satisfies

\[
\operatorname{codim}
\{\gamma\in\Lambda^{q-1}W:
           \alpha\gamma\in\beta\Lambda^qW\}
\ge R_r(n,q):=\binom{n-2q+r}r.
\tag{2}
\]

There is no parity restriction on \(r\), and \(\alpha\) need not be a cycle. At \(n=3q+2\),

\[
R_r(3q+2,q)=\binom{q+r+2}r.
\tag{3}
\]

For every \(n\ge3q+1\), another common nonempty full coefficient open gives, simultaneously for every \(r\le\ell\le q-2\),

\[
\operatorname{codim}
\{\gamma\in\Lambda^\ell W:
           \gamma\alpha\in\beta\Lambda^{\ell+1}W\}
\ge R_{\ell,r}(n,q)
 :=\binom{n-q-\ell+r-1}r
\tag{4}
\]

for every \(\alpha\notin\beta W\).

The finite collection of applicable \(r\) and \(\ell\) can be imposed on one open before choosing \(\alpha\).

| \(q\) | \(r\) | Wall action rank \(\binom{q+r+2}r\) | Sufficient raw wall corank \(3q+2+\binom{q+r+2}r\) |
| --- | --- | --- | --- |
| \(7\) | \(2\) | \(55\) | \(78\) |
| \(9\) | \(3\) | \(364\) | \(393\) |
| \(11\) | \(3\) | \(560\) | \(595\) |
| \(13\) | \(4\) | \(3876\) | \(3917\) |
| \(15\) | \(5\) | \(26334\) | \(26381\) |
| \(17\) | \(5\) | \(42504\) | \(42557\) |

The \(q=9,r=3\) case uses the smaller injection seed recorded below. The \(q=13,r=4\) case is a new even-star application. Unlike a matching argument confined to the wall, (2) is the full binomial bound for every \(n\ge3q+2\).

## Source

The input and authority convention are those of [the unit entry](../ENTRY.md) and [input description](../input/README.md). All upstream sources in this section are pinned to commit `f429890f86e15b07b2a4dec3ac01ee1cbb96920c`.

* The [quadratic-star compatibility argument](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/next-degree-quadratic-star-compatibility-rank.md), Sections 2, 4, and 5, supplies the generic degree-\(q\) exactness, quotient-line division, and regularity input.
* [The smaller injection seed, Section 6](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/universal-structure/uniform-line-quotient-gap-from-coupled-blocks.md) gives a degree-\(s\) injection on dimension \(q+2s+1\) for \(1\le s\le q-2\), by taking a line quotient of its coefficient on dimension \(q+2s+2\).
* The [lower-coefficient quadratic argument](https://github.com/chimingchang/syk-r-concentration/blob/f429890f86e15b07b2a4dec3ac01ee1cbb96920c/research/rc-universal-acacia-20261013/work/mixed-induction/quadratic-star-secondary-and-lower-coefficient-ranks.md), Sections 2 and 6, records the accepted all-line injection through degree \(q-1\) at \(n\ge3q+1\), and the actual affine secondary bridge.

The new reconstruction is proved in [the companion monomial note](monomial-star-reconstruction.md). The earlier [odd-star proof](higher-star-route.md) remains a valid alternative argument; its matching restriction on \(q\) is no longer necessary for this result.

## Reconstruction used here

For a vector space \(U\) of dimension \(u\ge3r+1\), let \(K\subset\Lambda^rU\) satisfy

\[
c=\operatorname{codim}K<
\binom{u-2r-1}r.
\tag{5}
\]

Every linear map \(F:K\to\Lambda^{r+1}U\) satisfying

\[
\eta F(\theta)=(-1)^r\theta F(\eta)
\tag{6}
\]

is uniquely of the form \(F(\eta)=\eta w\), with \(w\in U\).

The proof needs no selected Lefschetz coefficient. Diagonal degeneration takes \(K\) to a coordinate monomial subspace \(K_0\) of the same dimension; for nonzero degeneration parameter the subspace is a \(\operatorname{GL}(U)\)-transform of \(K\). On \(K_0\), support counting first forces \(F(e_I)\) to be divisible by \(e_I\). For each coordinate outside \(I\), compatibility identifies its remaining coefficient along the graph of disjoint present supports. Condition (5) supplies a common neighbor for every two supports, so these coefficients form one global vector \(w\).

Thus the compatibility kernel on \(K_0\) has dimension exactly \(u\). It is the kernel of a regular bundle map on the Grassmannian of subspaces \(K\), so its dimension is upper semicontinuous. Therefore the compatibility kernel on the original \(K\) has dimension at most \(u\). Multiplication by vectors already gives \(u\) independent compatible maps: if \(w\ne0\), its annihilator in \(\Lambda^rU\) has codimension \(\binom{u-1}r>c\), so \(K\) cannot be contained in that annihilator. The kernel dimension is consequently exactly \(u\), and every compatible map is multiplication by \(w\).

This use of upper semicontinuity acts on the compatibility equations for the whole subspace. It does not degenerate an abstract family of unrelated primitive sections or assert that an arbitrary \(K\) contains a special coefficient.

## Fixed coefficient open

For the primary statement put

\[
k=q-1-r,\qquad u=n-q+1+r,\qquad
R=\binom{u-q-1}r.
\tag{7}
\]

Retain the accepted generic \(\beta\)-conditions

\[
\ker(\beta:\Lambda^qW\longrightarrow\Lambda^{2q}W)
=\mathbb C\beta,
\tag{8}
\]

the nonempty set of good quotient lines

\[
\mathcal G=\{\mathbb Cv:
                 H_{\beta\bmod v}^q(W/\mathbb Cv)=0\},
\tag{9}
\]

absence of a linear factor of \(\beta\), and nonvanishing of its projection on every two-plane quotient.

For a general \(k\)-plane \(A\), also require

\[
\beta_A:\Lambda^{2r+1}(W/A)
\longrightarrow\Lambda^{q+2r+1}(W/A)
\quad\text{injective}.
\tag{10}
\]

This is a nonempty full coefficient-open condition. Set \(s=2r+1\). By (1), \(s\le q-2\), so the smaller seed gives an injective coefficient in dimension

\[
q+2s+1=q+4r+3.
\]

The quotient in (7) has dimension

\[
u\ge2q+r+3\ge q+4r+3.
\]

Adding spectators preserves the injections through degree \(s\). At one fixed \(A_0\), projection from the full \(\beta\)-space onto \(\Lambda^q(W/A_0)\) is surjective, hence (10) at \(A_0\) defines a nonempty full coefficient open. For each \(\beta\) on this open, (10) holds on a dense open of the support Grassmannian. All these conditions precede \(\alpha\).

Only generic-support injection is required. No degree-\((2r+1)\) injection at every support is asserted.

## Actual primitive and compatibility

Fix \(\beta\) on this open, let \(\alpha\notin\beta W\), and suppose its division domain \(D\) in (2) has codimension \(\rho<R\). Equation (8) gives the actual division map

\[
P:D\longrightarrow\Lambda^qW/\mathbb C\beta,
\qquad \beta P(\gamma)=\alpha\gamma.
\tag{11}
\]

For \(A\in X=\operatorname{Gr}(k,W)\) and \(a_A\in\det A\setminus\{0\}\), set

\[
K_A=\{\eta\in\Lambda^r(W/A):a_A\eta\in D\}.
\tag{12}
\]

Then \(\operatorname{codim}K_A\le\rho\). On supports meeting the good-line set, actual division has the unique form

\[
P(a_A\eta)=a_AF_A(\eta)\pmod{\mathbb C\beta},
\qquad
F_A:K_A\to\Lambda^{r+1}(W/A).
\tag{13}
\]

Indeed, reduce a primitive modulo a good line in \(A\). Its degree-\(q\) product with the projected \(\beta\) vanishes, so exactness makes it a scalar multiple of that \(\beta\). Two good lines give the same scalar because \(\beta\) remains nonzero on their two-plane quotient. Subtracting this common multiple leaves a form divisible by every good line in \(A\), hence by all of \(A\), and therefore by \(a_A\). The incoming line \(\mathbb C\beta\) is retained exactly in this argument.

Cancelling the support factor gives the signed quotient equation

\[
\alpha_A\eta=(-1)^k\beta_AF_A(\eta).
\tag{14}
\]

Since \(\alpha\) has even degree and \(r(r+1)\) is even, multiplying two instances and comparing gives

\[
\beta_A\bigl(\eta F_A(\theta)
             -(-1)^r\theta F_A(\eta)\bigr)=0.
\]

The bracket has degree \(2r+1\), so (10) makes it literally zero at general \(A\). Because \(q\ge2r\),

\[
\rho<R=\binom{u-q-1}r
\le\binom{u-2r-1}r.
\]

The reconstruction theorem therefore yields a unique

\[
w_A\in W/A,\qquad
F_A(\eta)=\eta w_A.
\tag{15}
\]

The solution of this regular linear system defines a rational section of the tautological quotient bundle \(Q\).

## Extension and literal rank

The map in (13) is regular on its original support domain. Its target is the subbundle

\[
\det S\otimes\Lambda^{r+1}Q
\hookrightarrow(\Lambda^qW)/\mathbb C\beta,
\]

whose intersection with \(\mathbb C\beta\) is zero because \(\beta\) has no linear factor.

The supports disjoint from \(\mathcal G\) have codimension at least \(k\), by the ordered-frame argument. Here \(k=q-1-r\ge3\), so every divisor has a good generic point. At its local DVR, the star kernel is saturated in \(\Lambda^rQ\), and both kernel and quotient are free. Its reduction \(K_0\) has codimension at most \(\rho\); \(F\) is regular there.

A pole of \(w_A\), with leading vector \(w_0\ne0\), would make every \(\eta\in K_0\) satisfy \(\eta w_0=0\). But

\[
\dim K_0\ge\binom ur-\rho
>\binom ur-R
\ge\binom{u-1}{r-1},
\]

whereas \(\binom{u-1}{r-1}\) is the dimension of the annihilator of \(w_0\) on \(\Lambda^rQ_0\). Thus the section has no divisorial poles. It extends globally, and \(H^0(X,Q)=W\) gives one fixed vector \(w\).

Since \(k\equiv r\pmod2\), equations (14) and (15) show that the corrected form is exactly

\[
\zeta=\alpha-\beta w.
\]

It is nonzero. Its projected multiplication by \(\Lambda^r(W/A)\) has rank at most \(\rho\) for general \(A\), hence for every \(A\) by the closed determinantal rank condition.

Choose a quotient retaining a nonzero degree-\((q+1)\) coefficient of \(\zeta\). The elementary monomial multiplication bound then gives

\[
\operatorname{rank}
\bigl(\zeta_A:\Lambda^r(W/A)\to\Lambda^{q+r+1}(W/A)\bigr)
\ge\binom{u-q-1}r=R.
\]

This contradicts \(\rho<R\) and proves (2).

## Lower coefficient degree

For (4), put

\[
k=\ell-r,\qquad u=n-\ell+r,\qquad
R=\binom{u-q-1}r.
\]

The minimum quotient dimension is again \(u=2q+r+3\), at \(n=3q+1,\ell=q-2\), so the same coefficient-injection and reconstruction estimates apply.

Now the actual primitive

\[
P:D_{\alpha,\ell}\longrightarrow\Lambda^{\ell+1}W,
\qquad
\beta P(\gamma)=\gamma\alpha
\]

is unique, because \(\ell+1\le q-1\). The accepted all-line injection through degree \(q-1\) forces this primitive to be divisible by every vector of its support \(A\). Therefore (13) holds for every support, with no bad-support locus and no incoming scalar ambiguity.

The same degree-\((2r+1)\) injection gives parity-correct compatibility, and the same monomial lemma reconstructs \(w_A\). For \(k\ge1\), the preceding pole argument applies at every divisor, including \(k=1\). For \(k=0\), the support Grassmannian is a point. In either case one obtains a fixed \(w\in W\).

The signed correction for this general coefficient degree is

\[
\zeta=\alpha-(-1)^\ell\beta w.
\]

It is nonzero, and the same quotient rank contradiction proves (4). The finitely many fixed-support injection opens can be intersected before choosing \(\alpha\).

## Physical consequence

For a nonzero class of \(H_\beta^{q+1}\), the division domains in (2) and (4) are exactly the kernels of its actual induced coefficient actions, including all incoming boundaries. Projective incidence and the accepted one-variable cone therefore give

\[
h^{q+1}(n+1)
\le\max\left\{0,h^{q+1}(n)-\binom{n-2q+r}r\right\}.
\tag{16}
\]

At \(n=3q+2\), any actual wall coefficient with raw multiplication corank at most

\[
3q+2+\binom{q+r+2}r
\]

would thus suffice to prove the next degree-\((q+1)\) exactness step. Its rank open must be intersected with the fixed coefficient open above, and the full actual incoming dimension \(3q+2\) is subtracted exactly once.

At \(n=3q+1,\ell=q-2\), the lower-coefficient threshold is again \(S=\binom{q+r+2}r\). For an actual primary pair with common kernel \(K\), the accepted affine secondary map for

\[
\beta+x\gamma+y\delta+xy\epsilon
\]

has generic residual kernel dimension at most \(\max\{0,\dim K-S\}\). Thus the same table gives sufficient common-primary-kernel dimensions for this two-variable construction.

Neither a primary pair attaining these thresholds nor a wall coefficient attaining the raw-corank threshold is constructed here. In particular, an improved action lower bound is not an upper bound on the wall cohomology.

## The excluded \(q=11,r=4\) injection

The abstract monomial lemma does cover the desired reconstruction threshold at \(q=11,r=4,u=29\):

\[
\binom{u-2r-1}r=\binom{20}4=4845
>
\binom{u-q-1}r=\binom{17}4=2380.
\]

The failure of the present application at this parameter is instead in (10). A degree-\(11\) coefficient on \(29\) variables gives a square map

\[
\beta:\Lambda^9\mathbb C^{29}
\longrightarrow\Lambda^{20}\mathbb C^{29}.
\]

Its top-wedge pairing on \(\Lambda^9\) is skew-symmetric, since interchanging two degree-nine inputs contributes \((-1)^{81}=-1\). Its dimension is the odd integer \(\binom{29}9=10015005\), so this map is singular for every \(\beta\). Consequently literal degree-nine injection cannot justify the proposed \(2380\) action bound there.

This does not refute that bound. The following conditional argument retains and eliminates the degree-nine compatibility residual inside the actual kernel. Its required kernel upper bound remains to be constructed.

## A small compatibility kernel is enough

There is a useful conditional replacement for literal coefficient injection. Let \(r,t\ge1\), let \(K\subset\Lambda^rU\) have codimension \(c\), and suppose a linear map \(F:K\to\Lambda^{r+t}U\) satisfies

\[
G(\eta,\theta)
 :=\eta F(\theta)-(-1)^r\theta F(\eta)\in Z
\]

for a fixed space \(Z\subset\Lambda^{2r+t}U\) of dimension \(h\). Then \(G=0\) whenever

\[
\binom{u-2r-t}r-c>2h.
\tag{17}
\]

Indeed, put \(s=(-1)^r\). Direct expansion gives the triple identity

\[
\zeta G(\eta,\theta)
=s\eta G(\zeta,\theta)-\theta G(\zeta,\eta).
\tag{18}
\]

For fixed \(\eta,\theta\), the image of multiplication by \(G(\eta,\theta)\) on \(K\) is therefore contained in \(\eta Z+\theta Z\), a space of dimension at most \(2h\). If \(G(\eta,\theta)\ne0\), the elementary monomial multiplication bound gives rank at least \(\binom{u-2r-t}r-c\), contradicting (17). Thus the actual compatibility residual vanishes. The [general monomial lemma](monomial-star-reconstruction.md) then reconstructs \(F(\eta)=\eta a\), provided its independent codimension condition holds.

In the principal \(t=1\) application, take

\[
Z=\ker\bigl(\beta_A:\Lambda^{2r+1}U
                    \longrightarrow\Lambda^{q+2r+1}U\bigr),
\quad
T=\binom{u-2r-1}r,\quad R=\binom{u-q-1}r.
\]

Since the contradiction assumption is \(c<R\), a sufficient uniform quotient-kernel bound is

\[
h\le\left\lfloor\frac{T-R}{2}\right\rfloor.
\tag{19}
\]

It need only hold at a general support \(A\), on a full coefficient open chosen before \(\alpha\). One actual fixed-quotient coefficient with that corank supplies a nonempty rank open, which can be intersected with the other accepted full coefficient opens.

For \(q=11,r=4,u=29\), condition (19) becomes

\[
h^9_\beta(\mathbb C^{29})\le1232,
\qquad
T=4845,\quad R=2380.
\]

Here degree nine is below \(q\), so this \(h^9\) is exactly the raw kernel dimension. Any actual degree-eleven coefficient on \(29\) variables meeting this bound would therefore prove the stronger action bound \(2380\) at the next wall and the sufficient raw wall-corank threshold \(35+2380=2415\). The inevitable odd-dimensional skew kernel of dimension at least one is compatible with this condition.

No such degree-nine corank witness is constructed here. The triple identity makes its required bound precise and removes the need for impossible literal degree-nine injection.

## Subsequent extension

The [quantitative star-radical theorem](star-curvature-radical.md), dated 2026-10-22, supplies a different replacement for the failed injection: it uses the absence of linear factors in the actual kernel and bounds the codimension of the span of line stars. It proves the full binomial bounds in the additional family $q=3r-1$, even $r\ge10$, and an effective unconditional corner bound for every even $r\ge4$. Its degree-adapted injection criterion also allows larger stars at lower coefficient degrees. These additions do not require a small-kernel witness and do not establish a new RC parameter.
