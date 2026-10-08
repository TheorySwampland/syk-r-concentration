# Universal homology in the second incoming layer

Date: 2026-10-08. Lacia reread `ENTRY.md` and the fixed definitions, and compared the accepted [first-layer saturation](../work/veronese-saturation.md), [Veronese bridge](../work/veronese-bridge.md), and [module-support test](generic-module-support-reset.md). This note concerns the actual universal exterior complex, including its incoming image. No numerical rank trial, certificate replay, aggregate edit, or commit was performed.

## Result

Write $\mathcal H_{d,p}(N,q)$ for universal polynomial cohomology in coefficient degree $d$ and physical degree $p$. The proposed first cubic torsion test instead has complete polynomial exactness:

$$
\boxed{\mathcal H_{d,6}(N,3)=0
\quad\text{for every }N\ge16\text{ and every }d\ge0.}
\tag{1}
$$

More generally, for $t=0,1,2$,

$$
\mathcal H^{6+t}(N,3)\text{ is torsion-free if }N\ge11+2t,
\tag{2}
$$

and therefore

$$
\boxed{\mathcal H_{d,6+t}(N,3)=0
\quad(N\ge16+2t,\ d\ge0).}
\tag{3}
$$

The final implication uses the accepted all-dimensional cubic GCW theorem, recorded in [upstream result 21](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/RESULTS.md). It does not infer polynomial exactness merely from specialization. The added argument proves saturation of the actual incoming image.

Here is the more general statement that gives (2). Let $q\ge3$ be odd, $0\le t<q$, $k=q+t$, and

$$
N\ge3q+2t+2.
\tag{4}
$$

Assume generic cohomology in dimension $N-1$ vanishes in physical degrees $k$ and $k-1$. Then the universal image of multiplication from degree $k$ to degree $k+q$ in dimension $N$ is saturated. Consequently

$$
\boxed{\mathcal H^{2q+t}(N,q)\text{ is torsion-free}.}
\tag{5}
$$

If generic cohomology at degree $2q+t$ in dimension $N$ also vanishes, (5) makes every coefficient-degree component zero. The hypotheses in dimension $N-1$ are explicit; their all-order existence is not asserted here.

## Algebraic setup

Put $V=\mathbb C^N$, $E_j=\Lambda^jV$, $S=\operatorname{Sym}(E_q^*)$, and $F_j=S\otimes E_j$. Let $\mathcal C$ be the universal form, and write $D_j:F_j\to F_{j+q}$ for multiplication by it, suppressing coefficient shifts. Let $L=\operatorname{Frac}(S)$.

The archived first-layer theorem gives, for $N\ge3q+2t+1$, that $D_t$ is injective, its image is saturated, and $\mathcal H^{q+t}$ is torsion-free. It also proves an incidence estimate for the rank-drop locus of $D_t$. We first strengthen its codimension consequence to obtain reflexivity of

$$
Q_t=F_{q+t}/\operatorname{im}D_t.
\tag{6}
$$

Two standard module criteria used below are precisely [Stacks Project, Tag 0AVB](https://stacks.math.columbia.edu/tag/0AVB): over a Noetherian normal domain, a finite module is reflexive exactly when it is torsion-free and satisfies $S_2$; a reflexive module is the intersection of its height-one localizations inside its fraction-field extension. The source was checked directly.

## Reflexive quotient

Let $\mathcal B_t$ be the coefficient locus where $D_t(C)$ is not injective. In the notation of the accepted incidence proof, set

$$
\theta=\binom Nt\left(
\frac1{\binom Nq}+\frac1{\binom N{N-t-q}}\right)
\le\frac{2(t+1)}{N-t}<1.
$$

For $0\ne\alpha\in E_t$, put $\rho=\operatorname{rank}(\alpha\wedge-:E_q\to E_{q+t})$. Its projective rank-$\rho$ stratum has dimension at most $\lfloor\theta\rho\rfloor-1$. Since the coefficient equation $C\wedge\alpha=0$ has codimension $\rho$, the same incidence calculation gives

$$
\operatorname{codim}\mathcal B_t
\ge\min_{\rho}\{\rho-\lfloor\theta\rho\rfloor+1\}.
\tag{7}
$$

There is a useful uniform lower bound on $\rho$. Choose a nonzero monomial coefficient of $\alpha$, with support $I$ of size $t$. Restrict the $q$-form input to the coordinate complement of $I$, and project the output onto monomials containing all of $I$. Only the $I$-coefficient of $\alpha$ contributes, so this restriction followed by projection is injective. Hence

$$
\rho\ge\binom{N-t}{q}\ge N-t.
$$

Substituting in (7), under $N\ge3q+2t+1$, yields

$$
\operatorname{codim}\mathcal B_t
\ge N-3t-1\ge3q-t\ge2q+1\ge7.
\tag{8}
$$

For $t=0$, the bad locus is directly the coefficient origin; the same bound holds. Only codimension at least three is needed below.

The quotient $Q_t$ is torsion-free by accepted saturation. At primes of height at most two, (8) supplies a unit maximal minor of $D_t$, so $Q_t$ is free. At every prime $P$ of height at least three, the exact sequence

$$
0\longrightarrow F_t\xrightarrow{D_t}F_{q+t}
\longrightarrow Q_t\longrightarrow0
$$

and the depth lemma give $\operatorname{depth}(Q_t)_P\ge\operatorname{ht}P-1\ge2$. Thus $Q_t$ satisfies $S_2$ and is reflexive. This is the additional depth input; reflexivity is not assumed to propagate to arbitrary later quotients.

## Divisor exclusion

We use a simple equivariant lemma. Suppose a polynomial matrix $A(C)$ on $\Lambda^q\mathbb C^N$ is $\mathrm{GL}_N$-equivariant, its entries are homogeneous, and it has generic rank $r$. If it attains rank $r$ at an $\mathrm{SL}_N$-unstable form $C_0$, its rank-drop locus has no codimension-one component.

Indeed, the rank-drop locus is homogeneous and $\mathrm{GL}_N$-stable. A connected group fixes each of its finitely many irreducible components. If a component were a divisor, its homogeneous irreducible equation $f$ would span a one-dimensional $\mathrm{GL}_N$-representation, hence restrict to an invariant under $\mathrm{SL}_N$. Its degree is positive, so it vanishes on the nullcone, including $C_0$. This contradicts maximal rank at $C_0$. In our application no general nullcone theorem is needed: an explicit one-parameter subgroup below gives $f(C_0)=0$ directly. The only character fact used is that $\mathrm{SL}_N$ has no nontrivial algebraic character; elementary unipotent matrices generate it, and each additive one-parameter subgroup has trivial character.

Now put $n=N-1$ and choose $B\in\Lambda^q\mathbb C^n$ with

$$
H_B^k=H_B^{k-1}=0.
\tag{9}
$$

We also choose $B$ in the accepted boundary-free injection opens in degrees $t$ and, when $t>0$, $t-1$. These opens exist in the present range, and their intersection with (9) is nonempty. Regard $C_0=B$ as a form on $\mathbb C^n\oplus\mathbb Cz$.

The spectator decomposition gives $H_{C_0}^k=H_B^k\oplus zH_B^{k-1}=0$. More explicitly, the two blocks of $D_k(C_0)$ have ranks

$$
\binom nk-\binom nt,
\qquad
\binom n{k-1}-\binom n{t-1},
$$

where the last binomial is zero at $t=0$. Therefore

$$
\operatorname{rank}D_k(C_0)
=\binom Nk-\binom Nt=:r.
\tag{10}
$$

This is the generic rank. On the generic injection open for $D_t$, nilpotence bounds the outgoing rank by $r$; (10) attains that bound. A larger generic rank would contradict the bound on the intersection of two nonempty coefficient opens.

For $u\in\mathbb C^*$,

$$
g(u)=\operatorname{diag}(uI_n,u^{-n})\in\mathrm{SL}_N,
\qquad g(u)C_0=u^qC_0.
$$

If $f$ is the homogeneous invariant equation of a putative rank-drop divisor, of degree $a>0$, then

$$
f(C_0)=f(g(u)C_0)=u^{qa}f(C_0),
$$

forcing $f(C_0)=0$. Thus the rank-drop locus of $D_k$ has codimension at least two.

## Saturation of the next image

The spectator witness also proves generic vanishing of $\mathcal H^k$ in dimension $N$. Since $k=q+t$ is in the first incoming layer and (4) lies in its strict lower range, accepted first-layer saturation implies

$$
\mathcal H^k=0
$$

as a polynomial module. Consequently $D_k$ induces an injection

$$
j:Q_t\hookrightarrow F_{k+q},
\qquad\operatorname{im}j=\operatorname{im}D_k.
\tag{11}
$$

At every height-one prime $P$, (10) and divisor exclusion supply a unit rank-$r$ minor. The image of $D_k$ is then a direct summand of $(F_{k+q})_P$; equivalently, $j_P$ has a left inverse.

Suppose $0\ne f\in S$, $v\in F_{k+q}$, and $fv\in\operatorname{im}j$. There is a unique $x\in Q_t\otimes_SL$ with $j_L(x)=v$. The height-one left inverses show $x\in(Q_t)_P$ for every height-one $P$. Reflexivity gives

$$
x\in\bigcap_{\operatorname{ht}P=1}(Q_t)_P=Q_t,
$$

so $v\in\operatorname{im}j$. This proves saturation. The quotient $F_{k+q}/\operatorname{im}D_k$ is torsion-free, and its submodule $\mathcal H^{k+q}$ is torsion-free as well. This proves (5).

## Cubic application

For $q=3$ and $t=0,1,2$, condition (4) is $N\ge11+2t$. In dimension $n=N-1$, one has

$$
3+t<\frac{n-3}{2},
$$

so the accepted cubic GCW theorem gives both vanishings (9). The general theorem proves (2). At $N\ge16+2t$,

$$
6+t<\frac{N-3}{2},
$$

and cubic GCW makes $\mathcal H^{6+t}\otimes_SL=0$. A torsion-free module of rank zero is zero, proving (3). Odd-dimensional zero-index endpoints are not used as exactness inputs.

For the requested $t=0$ case, there is also an elementary alternative to the divisor argument for $N\ge15$. Split fifteen variables into five triples, with volume forms $\omega_i$, and choose distinct scalars $\lambda_i$. The projective pencil

$$
C(s,t)=\sum_{i=1}^5(s+\lambda_i t)\omega_i
$$

has at least four nonzero volume summands at every $[s:t]\in\mathbb P^1$. Each active triple contributes cohomology only in physical degrees one and two. Tensor-product cohomology therefore starts in degree at least four, even after adjoining spectators. Hence $H_{C(s,t)}^3=0$ and $D_3$ has constant rank $\binom N3-1$ on the entire pencil. Every positive-degree projective hypersurface meets this line, so the rank-drop locus has no divisorial component. Combined with reflexivity of $F_3/S\mathcal C$, this independently supplies the saturation needed for (1).

## Scope

The new conclusion is absence of actual polynomial torsion, and indeed all-degree universal vanishing, in the stated cubic strict lower degrees. It adds no generic RC parameter, since cubic RC was already accepted. Through the Veronese bridge it gives all-degree width exclusion at these physical positions, extending beyond the original $p<2q$ saturation range.

The first-layer incidence estimate, its saturation theorem, and cubic GCW are imported premises. The new steps are the reflexive quotient consequence of its stronger codimension bound, the unstable maximal-rank spectator excluding divisors, and the resulting saturated second image. The module-support note already proves reflexivity of $F_q/S\mathcal C$ at $t=0$, but does not saturate its image in degree $2q$.

An independent contributor checked the complete cubic $t=0$ proof, including the invariant-divisor argument and height-one saturation; a separate check passed the five-volume pencil. Root supplied and checked the uniform codimension strengthening used for the conditional second-layer extension. No reflexivity claim or torsion conclusion for $p\ge3q$ follows from this note without additional depth control.
