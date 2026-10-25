# Shifted symplectic transfer

Date: 2026-10-25. Author: Lacia research team. Status: new general theorem, awaiting independent review. The unit entry was read in full. No finite exterior instance, enumeration, or numerical rank calculation was used. The theorem gives new actual cohomology injections on two shifted dimension families; it does not establish a new full RC range.

The [global secondary reduction](global-symplectic-transfer-20261025.md) identifies the obstruction to symplectic cohomology injection with the kernel of a canonical quadratic map on $H(\Lambda V/(\omega^k),\beta)$. This note proves that the source of that map vanishes in two further dimension families. It extends the earlier [almost Lefschetz theorem](symplectic-almost-lefschetz.md), which treated dimension $3q-1$.

## Theorem

Let

$$
q=2s+3\ge5,\qquad a\in\{1,2\},\qquad
m=3q+2a-1=6s+2a+8,\qquad n=m/2.
\tag{1}
$$

Fix an independent symplectic form $\omega\in\Lambda^2V$, where $\dim V=m$, and put $L=\omega\wedge-$. For every $0\le t\le s-1$, set

$$
p=q+a+t,\qquad k=s-t=n-1-p,
\qquad r=p+2k-q=2s+a-t.
\tag{2}
$$

**Theorem 1.** On a nonempty Zariski-open set of full coefficients $\beta\in\Lambda^qV$, simultaneously for all the indicated $t$,

$$
\boxed{\quad
L^kx\in\beta\Lambda^rV,\quad x\in\Lambda^pV
\quad\Longrightarrow\quad
x\in\beta\Lambda^{a+t}V.
\quad}
\tag{3}
$$

In particular,

$$
L^{n-1-p}:H_\beta^p\longrightarrow H_\beta^{m-2-p}
\quad\text{is injective for }q+a\le p\le n-2.
\tag{4}
$$

The ambient implication (3) does not assume that $x$ is a cycle and does not require a lower cohomology gap. The coefficient open can be intersected with any independently established full-coefficient open.

One coefficient open works for **every** symplectic $\omega$ in the following ranges:

$$
\boxed{\quad
a=1,\ q\ge7;
\qquad a=2,\ q\ge11.
\quad}
\tag{5}
$$

For smaller $q\ge5$, Theorem 1 still holds for every fixed independent symplectic form. The thresholds in (5) are sufficient bounds from the incidence estimate, not claimed optimal thresholds.

## Primitive quotient

Let $P^j$ denote the primitive symplectic representation in degree $j\le n$. Its dimension is

$$
\dim P^j=\binom mj-\binom m{j-2}.
\tag{6}
$$

For $Q=\Lambda V/(L^k)$, the actual source and target are

$$
\begin{aligned}
\mathcal B_{a,t}=Q^r
&\cong\bigoplus_{j=1}^{k}L^{k-j}P^{a+t+2j},\\
\mathcal T_{a,t}=Q^{r+q}
&\cong L^{k-1}P^{p+2}.
\end{aligned}
\tag{7}
$$

Multiplication followed by quotient projection is an $\operatorname{Sp}(V)$-equivariant tensor

$$
P^q\otimes\mathcal B_{a,t}\longrightarrow\mathcal T_{a,t}.
\tag{8}
$$

Its slot dimensions are

$$
\begin{aligned}
A&=\binom mq-\binom m{q-2},\\
B_{a,t}&=\binom m{2s+a-t}-\binom m{a+t},\\
T_{a,t}&=\binom m{q+a+t+2}-\binom m{q+a+t}.
\end{aligned}
\tag{9}
$$

In these two families, $r=q+a-3-t<q$. Hence $Q^r$ has no incoming $\beta$-boundary. The injectivity established below is therefore an actual vanishing of $H^r(Q,\beta)$, and makes the canonical secondary map's source zero.

## Uniform physical rank

Write $\omega=\sum_{i=1}^n e_if_i$. For the $j$th summand in (7), choose its highest-weight vector

$$
b_j=L^{k-j}e_1\cdots e_{a+t+2j}.
\tag{10}
$$

Let $I=\{1,\ldots,a+t+2j\}$, choose $J\subset I$ with $|J|=j-1$, and let $Z$ be the symplectic span of pairs with indices outside $I$. Put $d=k-j$. Then

$$
\operatorname{rank}_{\mathrm{Sp}}Z=s+t+4+2d,
\qquad q-j+1=s+t+4+d.
\tag{11}
$$

The coefficient subspace $f_JP_Z^{q-j+1}\subseteq P_V^q$ is irreducible under $\operatorname{Sp}(Z)$. Its multiplication map by $b_j$ into the target is nonzero: take an isotropic monomial $e_T$ of degree $q-j+1$ in $Z$, and put

$$
\beta=f_Je_T,
\qquad \gamma=e_{I\setminus J}e_T.
$$

The primitive form $\gamma$ has degree $p+2$. Filling its symplectic complement gives, up to a nonzero scalar and sign,

$$
b_j\beta=L^{k-1}\gamma\ne0
\quad\text{in }\mathcal T_{a,t}.
\tag{12}
$$

Irreducibility makes this restriction injective. Inside $Z$, choose a symplectic subspace of rank $s+t+4$ and $d$ isotropic vectors in its complement. Wedging their volume embeds the middle primitive representation of that subspace into $P_Z^{q-j+1}$. Its dimension is the Catalan number

$$
R_t=\operatorname{Cat}_{s+t+5},
\qquad \operatorname{Cat}_u=\frac1{u+1}\binom{2u}{u}.
\tag{13}
$$

Every nonzero source vector degenerates along a symplectic one-parameter subgroup to one of the highest-weight lines (10): use its largest nonzero primitive summand and then a strictly dominant one-parameter subgroup. Rank cannot increase at the limit. Consequently every nonzero $b\in\mathcal B_{a,t}$ satisfies

$$
\operatorname{rank}(P^q\xrightarrow{\ b\ }\mathcal T_{a,t})
\ge R_t.
\tag{14}
$$

This is a rank bound for the actual exterior multiplication tensor, with the same coefficient appearing in every slot. No replacement by a free matrix is used.

## Rank-stratum slope

The coefficient and target slots in (8) are irreducible; the source is a multiplicity-free sum of irreducibles, each coupling nontrivially by (14). Invariant Hermitian metrics, rescaled on the source summands, make all three reduced tensor operators scalar. The three-projection tangent argument from the earlier almost Lefschetz proof therefore gives, for an affine rank-$\rho$ stratum $Y\subset\mathcal B_{a,t}$,

$$
\dim Y\le\theta_{a,t}\rho,
\qquad
\theta_{a,t}=B_{a,t}\left(\frac1A+\frac1{T_{a,t}}\right).
\tag{15}
$$

The needed uniform bounds are

$$
\boxed{\qquad
\theta_{1,t}<\frac{11}{24},
\qquad
\theta_{2,t}<\frac34.
\qquad}
\tag{16}
$$

First, $\binom m{2s+a-t}$ decreases with $t$. Moreover, for $0\le t\le s-2$,

$$
\frac{T_{a,t+1}/\binom m{2s+a-t-1}}
{T_{a,t}/\binom m{2s+a-t}}
=
\frac{4s+a+5-t}{2s+a+6+t}
\frac{s-t-1}{s-t}
\frac{4s+a+t+9}{2s+a-t}>1.
\tag{17}
$$

The factors are respectively greater than one, at least one half, and greater than two; the last comparison uses $a\le2$. Thus it suffices to bound both slot ratios at $t=0$, replacing $B_{a,0}$ by its larger first binomial term.

For $a=1$, adjacent-binomial ratios give

$$
\frac{\binom m{q-2}}A<\frac13,
\qquad
\frac{\binom m{q-2}}{T_{1,0}}
=\frac{q(q-1)(q+2)(q+3)}
{2(2q+3)(2q+1)(3q+2)(q-3)}<\frac18.
\tag{18}
$$

The final inequality is equivalent to positivity of

$$
8q^4-20q^3-75q^2-45q-18.
$$

At $q=u+5$, this is $8u^4+140u^3+825u^2+1705u+382$, which is positive for $u\ge0$. This proves the first part of (16).

For $a=2$, the two ratios are bounded by

$$
U(q)=\frac{q(2q+5)}{3q^2+19q+20},
\qquad
V(q)=\frac{q(q+3)(q+4)}{4(2q+3)(3q+4)(q-3)}.
\tag{19}
$$

Their exact margin is

$$
\frac34-U(q)-V(q)
=\frac{q^4+59q^3-47q^2-573q-540}
{4(q-3)(q+5)(2q+3)(3q+4)}>0.
\tag{20}
$$

The numerator at $q=u+5$ is $u^4+79u^3+988u^2+3882u+3420$. This proves the second part of (16). These are symbolic polynomial inequalities, not exterior-instance rank calculations.

## Coefficient incidence

For a projective rank-$\rho$ stratum, (15) bounds its dimension by $\theta_{a,t}\rho-1$. The equation $[\beta b]=0$ imposes at least $\rho$ linear conditions on the full coefficient space. The projection of this incidence is closed because the source parameter is projective. By (14), its codimension is at least

$$
(1-\theta_{a,t})\operatorname{Cat}_{s+t+5}+1.
\tag{21}
$$

Thus a nonempty full-coefficient open makes $d:\mathcal B_{a,t}\to\mathcal T_{a,t}$ injective. If $L^kx=\beta b$, this injection forces $b=L^kc$ for some $c\in\Lambda^{a+t}V$. Ambient injectivity of $L^k$ on $\Lambda^pV$ then gives $x=\beta c$, proving (3). Intersect over the finite range of $t$ to obtain the stated common open.

Scaling $\omega$ does not change (3), so its parameter space has dimension $\binom m2-1$. The gap in (21) absorbs this moving cost uniformly in the ranges (5). For $a=1$, it suffices that

$$
\frac{13}{24}\operatorname{Cat}_{s+5}>\binom{6s+10}{2},
\qquad s\ge2.
\tag{22}
$$

At the first integer, the difference after multiplication by $24$ is $33>0$. The successive Catalan ratio is greater than three, whereas the successive ratio of the binomial expression is less than three, so the inequality persists for all $s\ge2$.

For $a=2$, the sufficient inequality

$$
\frac14\operatorname{Cat}_{s+5}>\binom{6s+12}{2},
\qquad s\ge4,
\tag{23}
$$

holds at the initial integer and persists by the same ratio comparison. All symplectic forms are linearly equivalent, so the fixed-form codimension estimate is uniform over their parameter space. Projection of the moving bad incidence has proper closure, proving (5).

## The accepted even seed

For $a=1$, the inherited lower gap on $m=3q+1$ variables gives

$$
H_\beta^j=0\quad(j<q+1),
\qquad
\operatorname{supp}H_\beta\subseteq[q+1,2q].
\tag{24}
$$

Intersecting that accepted coefficient open with Theorem 1 supplies a concrete strengthening of the seed used by two-variable propagation. For every fixed symplectic form, and for every symplectic form on one coefficient open when $q\ge7$, all graded Jordan strings $[u,v]$ of $L$ on the actual cohomology satisfy

$$
\boxed{\qquad m-2\le u+v\le m+2.\qquad}
\tag{25}
$$

Indeed a string with $u+v<m-2$ has $u\le n-2$ and would be killed by the injective map $L^{n-1-u}$ in (4). Top-wedge duality reflects strings by $[u,v]\mapsto[m-v,m-u]$ and gives the opposite inequality. Thus their centers are precisely among $n-1,n,n+1$.

The middle pairing on the bottom group is

$$
L^{(q-1)/2}:H_\beta^{q+1}\longrightarrow H_\beta^{2q}.
\tag{26}
$$

Only strings $[q+1,2q-2]$ can contribute to its kernel; their reflected partners are $[q+3,2q]$. The preceding power $L^{(q-3)/2}$ is injective by the new theorem. This reduces the middle defect to a specified string type on the already available seed, and retains actual coefficient dependence for any independent symplectic perturbation.

The corank in (26) is cohomological. A raw primitive model must also remove the incoming coefficient line. Explicitly, put $D=L^{(q-1)/2}$; ambient Hard Lefschetz makes $D:\Lambda^{q+1}V\to\Lambda^{2q}V$ an isomorphism. For

$$
T_\beta:\Lambda^qV\longrightarrow\Lambda^{2q+1}V,
\qquad T_\beta(b)=\beta D^{-1}(\beta b),
$$

the accepted lower gap gives the exact identification

$$
\ker\left[D:H_\beta^{q+1}\to H_\beta^{2q}\right]
\cong\ker T_\beta/(DV+\mathbb C\beta).
\tag{27}
$$

Indeed, if $D^{-1}(\beta b)=\beta v$ is a boundary, then $\beta(b-Dv)=0$; degree-$q$ exactness says $b-Dv\in\mathbb C\beta$. Conversely both displayed summands give boundaries or the zero source. Thus dropping the extra line $\mathbb C\beta$, or replacing this quotient by the raw kernel, would change the middle-defect problem.

No proof here excludes those remaining strings or separates their kernels using two middle multipliers. The positive new input is (3)–(5) and its application (24)–(26), not a claim that a formal Lefschetz analogy completes dimension induction.
