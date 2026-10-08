# Supersymmetric Lefschetz progress

Date: 2026-10-06. Analytic source, awaiting fresh whole-source review. The main result is an exact formula for the part of an ambient Lefschetz image lost to actual boundaries, and a sufficient norm criterion for selected powers to remain injective on cohomology. It applies directly to the weighted blocks in the accepted two-variable criterion. A separate conditional spectral estimate would imply all-dimensional GCW; that estimate is not proved. No matrix, rank trial, certificate replay, or degree-five generator inspection was used.

## Actual partial-power criterion

Let $V$ have dimension $N=2m$ or $2m+1$, with orthonormal Darboux vectors $x_i,y_i$, and one orthogonal spectator in the odd case. On the exterior algebra, use the induced positive Hermitian inner product and set

$$
L=\mu_{\sum_{i=1}^m x_i y_i},\qquad \Lambda=L^\dagger.
$$

Fix a nonzero odd coefficient $C\in\Lambda^qV$, $q\ge3$, and use the actual differential and Hamiltonian

$$
d=\mu_C,\qquad \Delta=dd^\dagger+d^\dagger d.
$$

Let $P$ be orthogonal projection to $\mathcal H=\ker\Delta$, and let $G$ be the Green operator: zero on $\mathcal H$ and $\Delta^{-1}$ on its orthogonal complement. The natural map identifies $\mathcal H^p$ with $H_C^p=\operatorname{Ann}(C)^p/(C)^p$. Let $\lambda_C>0$ be the smallest positive eigenvalue of $\Delta$. These definitions fix the normalization of every adjoint, norm, and gap below.

For $k\ge1$ put

$$
A_k=[d^\dagger,L^k],\qquad
c_{p,k}=k!\frac{(m-p)!}{(m-p-k)!},\qquad p+k\le m.
\tag{1}
$$

**Partial-power criterion.** For every $\alpha\in\mathcal H^p$,

$$
\boxed{
\|P L^k\alpha\|^2
=\|L^k\alpha\|^2
-\langle G A_k\alpha,A_k\alpha\rangle.
}
\tag{2}
$$

In particular, multiplication by $L^k:H_C^p\to H_C^{p+2k}$ is injective if

$$
\langle G A_k\alpha,A_k\alpha\rangle
<c_{p,k}\|\alpha\|^2
\quad\text{for every }0\ne\alpha\in\mathcal H^p.
\tag{3}
$$

A stronger sufficient condition, involving only an operator norm on the full exterior degree, is

$$
\boxed{
\|A_k|_{\Lambda^pV}\|_{\mathrm{op}}^2
<\lambda_C c_{p,k}.
}
\tag{4}
$$

One may replace the domain in (4) by $\mathcal H^p$ for a weaker sufficient condition. No estimate of either norm is asserted generically. The distinction between the full-space norm and the harmonic restriction is essential.

**Proof.** Multiplication by $L$ commutes with $d$, so $w=L^k\alpha$ is closed. Hodge decomposition of a closed vector gives

$$
w=Pw+d\beta,\qquad \beta=Gd^\dagger w,
\qquad d^\dagger\beta=0.
$$

Since $\Delta\beta=d^\dagger w$,

$$
\|d\beta\|^2
=\langle\Delta\beta,\beta\rangle
=\langle Gd^\dagger w,d^\dagger w\rangle.
$$

The harmonic input satisfies $d^\dagger\alpha=0$, hence $d^\dagger w=A_k\alpha$. Orthogonality proves (2), with the full incoming boundary space retained.

On a normalized ambient Lefschetz string whose primitive bottom has degree $b=p-2j$, the squared norm multiplier of $L^k$ in degree $p$ is

$$
\frac{(j+k)!}{j!}
\frac{(m-p+j)!}{(m-p+j-k)!}.
$$

For $p+k\le m$, this is at least its value at $j=0$, namely $c_{p,k}$. Orthogonality of the strings gives

$$
\|L^k\alpha\|^2\ge c_{p,k}\|\alpha\|^2.
\tag{5}
$$

For odd $N$, decompose into spectator-free degree $p$ and spectator degree $p-1$. The latter has the same formula with $p-1$, hence a no-smaller lower bound. Thus (5) remains valid with $m=\lfloor N/2\rfloor$. Equations (2) and (5) prove (3). Finally $0\le G\le\lambda_C^{-1}$ proves (4). $\square$

This is a sufficient condition for a selected physical power, not a claim that ambient lowering acts on the quotient. It does not require a homotopy commuting with $L$.

## Literal coefficient test and a positive port

Let $a_i,b_i$ be the covectors dual to $x_i,y_i$, so $\Lambda=\sum_i\iota_{b_i}\iota_{a_i}$. The exterior product rule gives the exact coefficient identity

$$
[\Lambda,d]
=\mu_{\Lambda C}
+\sum_i\left(
\mu_{\iota_{a_i}C}\iota_{b_i}
-\mu_{\iota_{b_i}C}\iota_{a_i}
\right).
\tag{6}
$$

Consequently

$$
A_k=\sum_{j=0}^{k-1}
L^j[\Lambda,d]^\dagger L^{k-1-j}.
\tag{7}
$$

Thus the norm condition concerns actual contractions of $C$, not independently assigned coefficient maps. A useful stronger algebraic condition is $A_k\mathcal H^p=0$. For example, it follows from a literal operator identity on degree $p$ of the form

$$
A_k=U d+Vd^\dagger.
\tag{8}
$$

Such an identity can be proved in the exterior operator algebra without a determinant or a cohomology basis. Equations (2) and (5) then supply injectivity. No assertion that identities (8) exist in the general family is made.

There is a concrete positive case. On two orthogonal three-spaces $A,B$, put

$$
C=x_1x_2x_3+y_1y_2y_3,
\qquad L=\mu_{x_1y_1+x_2y_2+x_3y_3}.
\tag{9}
$$

The actual harmonic space has the multigraded description

$$
\mathcal H=(\Lambda^1A\oplus\Lambda^2A)
\otimes(\Lambda^1B\oplus\Lambda^2B).
$$

For $p=2$, the harmonic vectors have bidegree $(1,1)$. Their $L$-images have bidegree $(2,2)$ and are killed by both cubic contractions, so $d^\dagger L\alpha=0$. Therefore $A_1\mathcal H^2=0$, and (2) with $m=3$, $c_{2,1}=1$ proves the actual port $L:H_C^2\to H_C^4$ is injective. Duality makes it an isomorphism. This port is already accepted in the [quadratic-depth source](two-variable-quadratic-depth-obstruction.md); the added point is its direct verification by the harmonic condition above.

Even this successful port does not make the projected lowering an $\mathfrak{sl}_2$ operator. Write $\ell=PLP$ and $\lambda=P\Lambda P$ on $\mathcal H$. The vector $\alpha=L(1)$ lies in $\mathcal H^2$, but

$$
\lambda\alpha=0,\qquad
\lambda\ell\alpha=4\alpha,
$$

because $\Lambda L(1)=3$ and $\Lambda L^2(1)=4L(1)$, while $H_C^0=0$. Thus $[\lambda,\ell]\alpha=4\alpha$, whereas the ambient centered grading would require $(3-2)\alpha=\alpha$.

For any even-dimensional example, this discrepancy has an exact expression. Put $Q=1-P$, $B=QLP$, and $D=Q\Lambda P$. Then on harmonic representatives

$$
[P\Lambda P,PLP]
=(m-\deg)|_{\mathcal H}-B^\dagger B+D^\dagger D.
\tag{10}
$$

It follows by inserting $1=P+Q$ into $P[\Lambda,L]P$. The two correction terms have opposite signs; neither is supplied as zero by supersymmetry or by first-derivative null-homotopies.

## Weighted bottom criterion

The same proof applies to the actual weighted algebra

$$
\mathcal A=\mathbb C[t]/(t^r)\otimes\Lambda X,
\qquad \dim X=2n,\quad |t|=2,
\qquad Q=\mu_{t+\omega},
$$

where $\omega$ is the normalized Darboux quadratic on $X$. Make the monomials $t^j$ orthogonal and set

$$
\|t^j\|^2=\frac{j!(r-1)!}{(r-1-j)!},\qquad 0\le j<r,
$$

using the usual exterior metric on $X$. Multiplication by $t$ then has adjoint $t^j\mapsto j(r-j)t^{j-1}$. Its tensor product with the exterior Lefschetz action gives

$$
[Q^\dagger,Q]=M-\deg,\qquad M=n+r-1.
$$

Thus the ambient norm bound (5) holds with $Q$ in place of $L$ and $M$ in place of $m$. For the actual odd multiplier $d=\mu_\delta$, the proof of (2) is unchanged because $Q$ is even and commutes with $d$.

Use precisely the accepted weighted parameters

$$
q=2h+3,\qquad 1\le r\le h+1,\qquad
\ell=n-h+r-2=M-(h+1),
$$

and assume the actual old support lies in $[\ell,\ell+q-1]$. With $k=h+1$, a sufficient bottom condition is

$$
\boxed{
\langle G[d^\dagger,Q^{h+1}]\alpha,
[d^\dagger,Q^{h+1}]\alpha\rangle
<((h+1)!)^2\|\alpha\|^2
\quad(0\ne\alpha\in\mathcal H^\ell).
}
\tag{11}
$$

The zero-commutator test (8) also applies, as does the full-space gap bound when the actual differential has a positive eigenvalue. If $d=0$, use $G=0$ directly in (11). If $\ell<0$, the old bottom is zero and the bottom criterion is vacuous; no factorial formula in a negative physical degree is needed.

Under (11), the accepted [two-variable criterion](two-variable-auxiliary-induction-criterion.md) applies with

$$
\delta'=\delta+x(t+\omega)^{h+1},
$$

and a free second variable $y$. The primary bottom action is $Q^{h+1}$, so the new support is $[\ell+1,\ell+q]$. The term $t^{h+1}$ vanishes in every allowed $R_r$, so these are permitted physical coefficients. If suitable actual witnesses are found separately for every required $r$, the accepted common-coefficient open-intersection argument applies.

This conditional application retains all old boundaries and does not assume an $R_r$-linear homotopy. It is a sufficient one-primary subroute of the full mixed criterion. The accepted parity and quadratic-inheritance obstructions still apply: no claim is made that (11) holds for every required block, or that it survives the cone step. The general mixed stack retains its actual secondary term.

## Conditional spectral route to GCW

For ordinary exterior cohomology, the accepted generic identity is

$$
\mathfrak m^q H_C=0,
\tag{12}
$$

where $\mathfrak m$ is the positive-degree exterior ideal. The [BGG source](bgg-global-structure.md) and [complete review](bgg-global-structure-review.md) distinguish this identity from first-derivative null-homotopies and from an abstract module-width assertion.

For clarity, its short physical proof is as follows. Work on the nonempty full coefficient open where every differential rank is maximal. A cycle $\alpha$ extends locally to a section $\alpha(C')$ of the cycle bundle. Differentiating $C'\alpha(C')=0$ at $C$ in an arbitrary direction $D\in\Lambda^qV$ gives

$$
D\alpha=-C\,\partial_D\alpha.
$$

Thus every actual $q$-form kills cohomology. Higher exterior degrees factor through these products, proving (12). This does not assert (12) for arbitrary special coefficients.

Now restrict to even $N=2m$ and put $k=(q+1)/2$. Equation (12) makes the induced $L^k$ zero. For every strict lower degree

$$
0\le p\le m-k,
$$

the ambient bound (5) is applicable. Consequently either of the sufficient conditions (3) or (4), at a coefficient in the stated generic-rank open, would force $H_C^p=0$: it makes the zero map $L^k$ injective. If those conditions hold for all strict lower degrees, exterior duality proves GCW at that even pair.

Equivalently, any surviving class in those degrees has the exact obstruction

$$
\boxed{
\langle G A_k\alpha,A_k\alpha\rangle
=\|L^k\alpha\|^2
\ge c_{p,k}\|\alpha\|^2,
\qquad
\|A_k\alpha\|^2\ge\lambda_C c_{p,k}\|\alpha\|^2.
}
\tag{13}
$$

On this generic-rank locus, the harmonic-restricted strict inequality is therefore equivalent to the desired lower vanishing: it is an exact diagnostic, not an independent vanishing theorem. To obtain a proof, one must establish a stronger physical estimate or an operator identity such as (8) without presupposing that the harmonic space is zero. A bound on the full exterior-degree operator norm would be one such stronger estimate. None is established here, and no generic plausibility assertion about it is made.

The full-space bound is strictly stronger than necessary and can fail even when the relevant cohomology vanishes. At $N=q+1=2k$, $p=0$, every nonzero $C\in\Lambda^{N-1}V$ has $\lambda_C=\|C\|^2$: after a unitary change of basis the only two nonzero differential arrows have singular value $\|C\|$. Since $L^k(1)=k!\operatorname{vol}_V$ in the fixed normalized Darboux basis and $\|d^\dagger\operatorname{vol}_V\|=\|C\|$,

$$
\|[d^\dagger,L^k]1\|^2=(k!)^2\|C\|^2
=\lambda_C c_{0,k}.
$$

Thus (4) is an equality, not a strict inequality, although $H_C^0=0$. This rules out using the full-space strict bound unchanged as an all-parameter theorem.

Together with the already accepted short range, an independently verified sufficient condition at one generic-rank coefficient in each remaining even dimension would suffice: cohomology vanishing is open in the full coefficient space. For odd $N>q$, a spectator added to an even witness at $N-1$ gives exactly the closed odd window; the remaining $N=q$ case is the volume coefficient. This conditional route uses no full centered Lefschetz action and avoids its parity obstruction below. It supplies no new witness.

## Ambient lowering cannot descend

There is a precise obstruction to using the uncorrected ambient operator directly. More generally, let $\omega\in\Lambda^2V^*$ have any rank, let $R=\operatorname{rad}\omega$, and let $\Lambda_\omega$ be contraction by its corresponding two-covector. For a nonzero odd $q$-form $C$,

$$
\boxed{
\Lambda_\omega((C))\subseteq(C)
\quad\Longleftrightarrow\quad
C\in\Lambda^qR.
}
\tag{14}
$$

Indeed, preserving boundaries forces $\Lambda_\omega C=0$, because its degree is $q-2<q$, below the principal ideal. For every $v\in V$, it similarly forces $\Lambda_\omega(Cv)=0$. In Darboux covectors $a_i,b_i$, formula (6) gives

$$
\Lambda_\omega(Cv)
=(\Lambda_\omega C)v
+\sum_i\bigl(b_i(v)\iota_{a_i}C-a_i(v)\iota_{b_i}C\bigr).
$$

Varying $v$ shows that every contraction in the symplectic directions kills $C$. Equivalently, $C$ uses only vectors in $R$. Conversely, that condition makes every derivative term and $\Lambda_\omega C$ in (6) zero, so $[\Lambda_\omega,d]=0$. It preserves both cycles and boundaries and therefore descends. This proves (14).

For a maximal-rank form, $\dim R$ is zero or one. Thus no nonzero $C$ of degree $q\ge3$ admits such ambient descent, even if the quadratic is chosen after $C$. The statement is pointwise, stronger than a generic fixed-quadratic failure.

A chain-homotopy correction $\Lambda_\omega+[d,T]_{\mathrm s}$, with $T$ of degree $-q-2$, cannot repair (14). Its correction vanishes on the boundaries $C$ and $Cv$: $T$ would send them to negative degrees, and $dC=d(Cv)=0$. Equivalently, the correction commutes with $d$, so it does not change (6). Corrections that merely add a boundary to the output of a cycle have the same immediate problem.

This does not exclude changing representatives and constructing different operators in a weighted free model, nor does it exclude a corrected operator such as $P\Lambda P$. The latter always defines an operator on harmonic representatives, but (10) records its additional commutator terms. The obstruction concerns literal ambient descent and the specified homotopy corrections, not every possible corrected action.

## Why full centered Lefschetz is too strong

For even $N=2m$, full centered Lefschetz would require every map

$$
L^{m-p}:H_C^p\longrightarrow H_C^{N-p}
\qquad(p\le m)
$$

to be an isomorphism. Its Frobenius bilinear form on $H_C^p$ has symmetry $(-1)^p$. Therefore an odd-dimensional odd-degree group below the center obstructs this property for every quadratic. This is the same paired-parity principle retained in the accepted [even-auxiliary review](even-auxiliary-induction-review.md).

There are generic ordinary examples, including infinitely many dimensions. The accepted [all-dimensional cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex), with its [final accepted transcription](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/cubic-all-dimensions-tex-final-status-addendum.md), gives

$$
P_{H_C}(t)=3^{m-1}t^{m-1}(1+t)^2
\qquad(q=3,N=2m).
$$

If $m$ is even, $p=m-1$ is odd and $\dim H_C^p=3^{m-1}$ is odd. Thus $L:H_C^{m-1}\to H_C^{m+1}$ is singular for every quadratic, at every coefficient in that accepted generic open. This includes every $N\equiv0\pmod4$, and unbounded examples beyond $N=3q$. It refutes the proposed uniform full Lefschetz strengthening, while cubic GCW itself holds.

Likewise, an $\mathfrak{sl}_2$ action with raising operator the actual quadratic action and centered grading $m-\deg$ would force these centered power isomorphisms, so no such corrected action exists at those pairs. In odd dimension a single center $N/2$ would already give half-integral weights rather than the integral weights of a finite-dimensional $\mathfrak{sl}_2$ representation; the ambient maximal-rank model instead has centers $\lfloor N/2\rfloor$ and $\lceil N/2\rceil$. No cohomological action with those two centers is supplied here.

## Archive scope and binding

The bounded archive search found the first-derivative null-homotopy, the generic second-derivative counterexample, and the limitations of supersymmetry already proved in the BGG source. It also found the exact weighted mixed criterion, top-two weighted socle theorem, and conormal incidence test. The latter retains the actual bad-fiber codimension $2\rho+\epsilon+\eta$ and proves no general inequality making the bad projection proper. Its zero-common-kernel input supplies neither one injective coefficient nor the estimate (11). No conormal codimensions are added here, and no abstract module is substituted for principal-form cohomology.

The added result is the exact boundary-loss identity (2), its normalized partial-power criterion, the weighted specialization (11), and the conditional GCW estimate (13), together with the literal descent classification (14). The successful cubic port and the parity principle are existing accepted examples and mechanisms, used here to distinguish these conclusions. No uniform spectral estimate, new concentration pair, or positive corrected $\mathfrak{sl}_2$ theorem is claimed.

The following complete sources and reviews were read and hash-checked. Existing source bytes and aggregates were not changed.

| Source or review | SHA-256 |
| --- | --- |
| `msg/bgg-global-structure.md` | `82c67804604e76d2de27ade5ec5123c35282b50bbd524cd18e50746a6a7e2021` |
| `msg/bgg-global-structure-review.md` | `fd38937d76a0c4fe91fbb9e9952c9b165a42c00f3166612ea5531d9610e3dfcb` |
| `msg/two-variable-weighted-socle.md` | `02c31612ae1332bfa9d5b1f8d47eeb8e1fd27bf956eb6992575e5fbb687302de` |
| `msg/two-variable-weighted-socle-review.md` | `0b8a0038d1f5bd7affc39dc0de564b4083f240a9399589fce3455b6406fc5103` |
| `msg/two-variable-mixed-incidence.md` | `c52bd6ee3026e4f985e531522c631df5216f3d6d18c0eb6935f5b249055de780` |
| `msg/two-variable-mixed-incidence-review.md` | `b5dcdbcf01d9c76195bd35621e8b4dbb4097f367a87b9224881bf38363d7b31b` |
| `msg/two-variable-auxiliary-induction-criterion.md` | `325d2cc1ba7b05693953a62ddb1780dd5ccc13bfd3af3b78bb1936d98cb5ccdb` |
| `msg/two-variable-quadratic-depth-obstruction.md` | `30a208c129d5b7310e38b18b0f45454e3f19411bad6bd8dec6688590ffd07a4c` |
| `msg/even-auxiliary-induction-review.md` | `e050eacc172a2c8a82a42fb0b894ccc337fe26d4b1f283a8a2c2a63e113f61e1` |
| `input/upstream/output/cubic-concentration-all-dimensions.tex` | `b74a0f6589832ac94b31f1f9e7b2ce4aa185bd6ac56cbecff79657c819f1e47c` |
| `input/upstream/work/cubic-all-dimensions-tex-final-status-addendum.md` | `6f8468f03d689fd0703fda0752041e17a86449256ba2ea7b79346d765136b5a4` |
