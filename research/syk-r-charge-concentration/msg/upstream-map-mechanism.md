# Universal mechanism map

Date: 2026-10-06. Scope: accepted upstream RESULTS 46 and 59–74, with the later critical coefficient-rank improvement and abstract-realization warning checked for context. This note maps accepted results and proposes a test; it does not re-audit the accepted proofs or claim a new concentration theorem.

## Accepted scope

Write $E_a(V)=\Lambda^aV$, $H_B=\operatorname{Ann}(B)/(B)$, and $h_p(N)$ for generic degree-$p$ cohomology of an odd $q$-form on $N$ variables.

* **Uniform injection, RESULTS46.** If $0\le p<q$ and $N\ge q+2p+1$, generic $B:E_p\to E_{p+q}$ is injective. Consequently GCW, hence RC, holds for every odd $q\ge3$ and $q\le N\le3q$. Its rank-stratum mechanism uses
    \[
    \dim(AB)\ge\binom N{s+t}\left(1-\frac{\operatorname{codim}A}{\binom Ns}-\frac{\operatorname{codim}B}{\binom Nt}\right),
    \qquad
    \theta=\binom Np\left(\binom N{N-p-q}^{-1}+\binom Nq^{-1}\right)\le1.
    \]
    A rank-$r$ cycle-form stratum then has affine dimension at most $\theta r$, so its projective cycle incidence cannot dominate the coefficient space. This cannot be reused at $p\ge q$ by silently deleting the incoming boundaries. [Source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md).
* **Rigidity and first-boundary descent, RESULTS59,64,68.** For a fixed generic $B$ on $N\ge3q$ variables, every $\alpha\notin\mathbb CB$ has actual coefficient rank
    \[
    \rho_B(\alpha)=\dim\frac{\alpha E_{q-1}+BE_{q-1}}{BE_{q-1}}
    \ge\max\{q,(N-3q+1)(q-1)\}.
    \]
    If $k_N=\dim\operatorname{Ann}^q(B)=h_q(N)+1$, then for $s\ge1$
    \[
    k_{3q+s}\le\max\left(1,k_{3q}-(q-1)\frac{s(s+1)}2-1\right).
    \]
    Generic quotient planes suffice; no every-plane hypothesis is hidden. [Source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/grassmannian-partial-rigidity-quadratic-kernel-descent.md).
* **Annihilator reconstruction and levelness, RESULTS60,73.** At $N=3q$, the generic annihilator ideal is generated in degrees $q,q+1$. Every nonzero $L\subset H_B^q$ generates an $E(V)$-submodule whose socle is entirely in degree $2q-1$. This excludes a common coefficient annihilator of a nonzero endpoint class. It supplies neither a top-dimension inequality for every $L$ nor one coefficient acting injectively on the whole endpoint. [Reconstruction](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/principal-image-reconstruction-and-annihilator-tail.md), [level theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-principal-bottom-submodules-are-level.md).
* **Higher-boundary descent, RESULTS61,63,65,66,71,74.** The full incoming boundary resolution is retained. With the stated earlier lower gaps and sufficient bad-quotient codimension, one obtains
    \[
    h_p(q+2p+s)\le\max\left(0,h_p(q+2p)-(q-1)\frac{s(s+1)}2\right).
    \]
    Here $p\ge q+1$. The precise cutoff is
    \[
    F_{2q}^{(q)}(\delta_0)\ge\left\lfloor\frac{p-1}{q}\right\rfloor+2,
    \]
    where $\delta_0$ is the full lower-gap bad-locus codimension through degree $p-q-1$ at dimension $2p-q-1$, and $F$ shifts each upper entry in the canonical $q$-binomial expansion. Mere properness gives $F_{2q}^{(q)}(\delta_0)\ge\binom{3q}q$, enough only for $p\le q(\binom{3q}q-1)$. The stronger rank-$q$ extension also retains its finite degree bound $p\le q(q-2)$ and stronger cutoff. [Interface](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-partial-factor-first-critical-induction-interface.md), [cumulative theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/higher-boundary-conditional-quadratic-descent.md).

RESULTS62 constrains annihilators of higher classes but permits them to exist. RESULTS67 and 72 concern selected physical-spin blocks, with the lower blocks and full fusion still absent; they do not provide an all-$q$ induction.

## Exact induction obstruction

For degree $p$, the first dimension where this degree lies strictly below the window is even:
\[
N=q+2p+1.
\]
The preceding odd dimension $n=q+2p$ permits $H_B^p$ as a zero-index endpoint. Earlier-degree GCW does not control its multiplicity. The first descent step proves only
\[
h_p(n+1)\le\max(0,h_p(n)-(q-1)),
\]
with stronger decrements in the stated special ranges. Thus a quadratic cumulative decrement is useful only after the unresolved first step; it cannot substitute for first-critical vanishing. At higher $p$, the bad-quotient codimension cutoff is a second independent limitation, even if endpoint multiplicities were bounded.

There is a later accepted refinement at $p=q,N=3q$: for odd $q\ge5$, every nonzero endpoint class has $\rho_B\ge q+1$. Therefore the sufficient initial bound is now $h_q(3q)\le q+1$, improving the stronger target $\le q$ in RESULTS64. It remains unproved uniformly; it would settle the degree-$q$ tail, not all higher degrees. [Later source](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/critical-endpoint-small-bad-line-locus-and-rank-q-plus-one.md).

## Amplification limitation

The accepted strong-bundle theorem assumes an actual strong form and obtains a self-dual bundle from its linear maps plus quadratic return. Its Segre pullback proves lower bounds on the corank of middle-port amplifications, including a strictly positive bound for the uniform strong family on $q+4$ variables. It therefore obstructs unrestricted matrix-amplification closure of those ports. It is not an existence mechanism for the needed next form. [Standalone proof](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/strong-bundles-and-amplification.tex).

Similarly, socle purity, scalar indices, and perfect pairing alone cannot force RC. RESULTS227 realizes both concentrated and deficient abstract self-dual complexes. The missing actual-principal condition is
\[
dM_v+M_vd=0\quad(v\in V),
\]
which is equivalent to $d=M_{d(1)}$. Any new rank-growth argument must retain these shared exterior coefficients. [Accepted report](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md).

## Recommended universal opening

An opening is a **rank-stratified incidence theorem for actual coefficient action on the endpoint**, extending the successful mechanism of RESULTS46 through the boundary quotient. It would avoid requiring a small endpoint dimension and could address every critical degree $p$. A subsequent archive search located the exact first-endpoint criterion already derived in [fixed endpoint coefficient ranks](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata.md), with [its review](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/fixed-endpoint-coefficient-rank-strata-generator-gap-review.md). The derivation below is therefore a restatement of that existing reduction, not a new opening by itself; new progress requires its unresolved relative product bound or a replacement.

For a generic critical $B$ on $n=q+2p$ variables with its earlier lower gap, put
\[
U=H_B^p,\qquad A=E_{q-1}(V),\qquad T=H_B^{p+q-1},\qquad
\mu_u:A\to T,\quad a\mapsto au.
\]
For each possible rank $r$, let $X_r\subset\mathbb P(U)$ be the locally closed rank-$r$ locus. The concrete sufficient target is
\[
\boxed{\dim X_r<r\quad\text{for every nonempty }X_r.}
\]
Indeed the incidence $\{([u],a):au=0\}$ over $X_r$ has dimension $\dim X_r+\dim A-r<\dim A$. A generic actual coefficient $a$ then acts injectively on $U$, and the cone $B+za$ removes the endpoint in the first required even dimension. Existing rigidity supplies only a uniform lower bound on $r$, so replaces this target by the unproved coarse estimate $\dim U\le r_{\min}$.

### Concrete research test

Test the relative conormal-product inequality at the first boundary $p=q,n=3q$, for all odd $q\ge5$. For a nonzero class $u\in U=H_B^q$, let
\[
D_u=\ker\mu_u\subset E_{q-1},\qquad
K_u=\ker\bigl(H_B^{q+1}\xrightarrow{\ u\wedge-\ }E_{2q+1}\bigr).
\]
This second map is literal and well-defined: changing a representative by $Bv$ does not change its product with the cycle $u$. Let $Z_u\subset U^*$ be spanned by the functionals
\[
v\longmapsto[\,v a\gamma\,]_{\mathrm{top}},\qquad a\in D_u,\quad\gamma\in K_u.
\]
The formula for $Z_u$ descends in both cohomology arguments: changing $v$ by a multiple of $B$ or $\gamma$ by $B\eta$ makes the product zero because the other representative is a $B$-cycle.

The ordinary determinantal tangent condition gives the proposed route
\[
T_u\{\operatorname{rank}\mu\le r\}\subset Z_u^\perp.
\]
Thus the **specific unproved inequality to test** is
\[
\boxed{\dim Z_u\ge\dim H_B^q-r\qquad(\operatorname{rank}\mu_u=r).}
\]
If valid on the actual generic $B$-open, it bounds each affine rank-$r$ locus by $r$, giving the desired projective bound and first-boundary exactness uniformly. It suffices to establish the inequality on a dense smooth open of each rank-stratum component. The task is to establish a product-density bound inside this principal quotient, or find a principal example showing this sufficient condition is too strong. An arbitrary level or self-dual module is not a valid test object. The archived source already proves that ordinary ambient density followed by full boundary subtraction cannot supply this inequality, and gives a nongeneric three-volume quintic failure. The product bound under the generic maximal-rank hypotheses remains unproved.

## Exact alternative diagnostic

The smaller symplectic slice offers a second concrete realization of the same missing endpoint control. On $W$ of dimension $3q-1$, set $a=\omega^{(q-1)/2}$, $L_a:E_q(W)\to E_{2q-1}(W)$, and
\[
Q_B=\epsilon_B L_a^{-1}\epsilon_B:E_{q-1}(W)\to E_{2q}(W).
\]
It is alternating of size $\binom{3q-1}{q-1}$, one third of the full endpoint matrix, and
\[
h_q(B+za)=\operatorname{corank}Q_B-1.
\]
The current sufficient raw-corank target is $\operatorname{corank}Q_B\le q+2$. At maximal rank, with $R_B=\ker Q_B$ and $T_B=L_a^{-1}\epsilon_B$, actual coefficient stationarity forces
\[
xT_By=yT_Bx\qquad(x,y\in R_B).
\]
A bound on the dimension of this **actual principal** polar-zero radical would directly supply the initial estimate. Abstract polar-zero spaces are insufficient, and first-order vanishing is not a converse to maximality. [Slice](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-symplectic-slice-and-secant-obstruction.md), [polar criterion](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/endpoint-symplectic-polar-radical-criterion.md).
