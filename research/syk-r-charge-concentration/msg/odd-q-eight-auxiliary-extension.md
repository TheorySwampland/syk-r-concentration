# Three power injections give an eight-variable extension

Date: 2026-10-06. Author: `/root/upstream_map`. Status: complete analytic theorem and septic application, frozen for a fresh whole-source review. This is the uniform version of the separately reviewed nonic eight-variable construction. It also assembles the independently accepted strong septic seed at dimension 23 with the accepted depth bridge to give new isolated septic dimensions 29 and 31.

The parent suggested the original eight-variable nonic construction. The author and `/root/upstream_map/linear_auxiliary_scope` derived the uniform statement and its weaker three-injection hypothesis. `/root/upstream_map/nonic_seed_scope_review` independently checked the septic premise assembly and coverage scope. These participants are contributors, not fresh reviewers. No rank search, historical certificate replay, immutable input edit, or change to an earlier frozen source was made.

## Uniform theorem

**Theorem.** Let $q=2h+3\ge7$, and let $D\in\Lambda^qV$ be strong on $n=2m+q-2$ variables, so $H_D$ is supported in $[m,m+2h+1]$. Suppose the same quadratic $L\in\Lambda^2V$ satisfies

$$
\begin{aligned}
L^h &: H_D^m\longrightarrow H_D^{m+2h},\\
L^{h-1} &: H_D^{m+1}\longrightarrow H_D^{m+2h-1},\\
L^{h-2} &: H_D^{m+2}\longrightarrow H_D^{m+2h-2}
\end{aligned}
\tag{1}
$$

injectively. For $h=2$ the last condition is the identity and is automatic. Full depth $h$ implies (1), but the other depth conditions are unnecessary.

Let $X$ have dimension eight. Choose actual auxiliary forms $\Psi\in\Lambda^3X$, $\rho\in\Lambda^5X$, and $\sigma\in\Lambda^7X$ such that

$$
\Psi:\Lambda^2X\hookrightarrow\Lambda^5X,
\qquad \rho\notin\Psi\wedge\Lambda^2X,
\qquad \rho:X\hookrightarrow\Lambda^6X,
\qquad \sigma\ne0.
\tag{2}
$$

Then the actual $q$-form

$$
\boxed{F=D+L^h\Psi+L^{h-1}\rho+L^{h-2}\sigma}
\tag{3}
$$

has cohomology supported in $[m+3,m+q+3]$. This is exactly the closed GCW on $n+8=2m+q+6$ variables. The same conclusion holds on a nonempty full coefficient open. An arbitrary added $L^{h+1}\tau$, $\tau\in X$, does not change the cohomology dimensions of this family.

The auxiliary conditions (2) are simultaneously attainable and are independent of $q$. As proved completely in `nonic-eight-auxiliary-extension.md`, choose a strong cubic on seven variables and add a spectator to obtain the required $\Psi$. For a fixed $[x]\in\mathbb P(X)$, the space of $\rho$ satisfying $x\rho=0$ has dimension $\binom74=35$. Thus the entire bad incidence has dimension at most $7+35=42<56=\dim\Lambda^5X$, and vector-injective $\rho$ form a nonempty open. It intersects the complement of the $28$-dimensional space $\Psi\Lambda^2X$. Choose any nonzero $\sigma$. These are actual shared exterior coefficients, not independent matrix entries.

## Proof using only the three hypotheses

Apply the complete one-even-operator theorem in `nonic-seed-bridge.md`. It identifies the cohomology of (3) with the primary differential

$$
\delta=\Gamma_H\bigl(t^h\Psi+t^{h-1}\rho+t^{h-2}\sigma\bigr)
\quad\text{on }H_D\otimes\Lambda X,
\qquad t=L.
\tag{4}
$$

This model is exact even when a chosen contraction produces mixed higher terms. Decompose $H_D$ into homogeneous $\mathbb C[t]$ strings. On one beginning in degree $a$ and of length $r$, the operator $\Gamma_H$ is the constant scalar $(-1)^a$ and can be suppressed when testing injectivity.

Only strings beginning at $m$, $m+1$, or $m+2$ can contribute below the desired lower endpoint. For a string beginning at $m$, the first injection in (1) forces $r\ge h+1$, whereas the upper support bound forces $r\le h+1$. For a string beginning at $m+1$, the second injection forces $r\ge h$, and the support bound gives $r\le h+1$. For a string beginning at $m+2$, the third injection forces $r\ge h-1$, and the support bound gives $r\le h$. Thus the complete list relevant to the three lowest degrees is

$$
(a,r)=(m,h+1),\ (m+1,h),\ (m+1,h+1),\ (m+2,h-1),\ (m+2,h).
\tag{5}
$$

No assertion about centers or lengths of strings beginning later is required.

On $(m,h+1)$, degree $m$ is detected by the nonzero $\Psi$, and degree $m+1$ by the injection $\Psi:X\to\Lambda^4X$. The latter follows from the injection on $\Lambda^2X$ by wedging a hypothetical nonzero vector kernel up to degree two. The degree-$m+2$ source is $\Lambda^2X\oplus\mathbb C$, represented by $u\alpha+tu\,c$. Its two possibly nonzero target components give

$$
(\alpha,c)\longmapsto
t^hu(\Psi\alpha+c\rho)
+t^{h-1}u(\rho\alpha+c\sigma).
\tag{6}
$$

The omitted $t^{h-2}\sigma\alpha$ term has auxiliary degree nine, and the omitted $t^{h+1}\Psi c$ term vanishes in the string. The first component of (6) is injective by the first two conditions in (2).

On $(m+1,h+1)$, the only relevant sources are a scalar and $X$, detected by $\Psi$ and $\Psi X$. On $(m+1,h)$, they are detected by $\rho$ and $\rho X$, because the $t^h$ term vanishes. On $(m+2,h)$, the scalar is detected by $\rho$. On $(m+2,h-1)$, only $t^{h-2}\sigma$ survives, and $\sigma\ne0$ detects the scalar. This covers all types in (5).

The model starts in degree $m$, so there are no incoming differentials to degrees $m,m+1,m+2$ from degrees $m-q,m+1-q,m+2-q$. They all lie below $m$ because $q\ge7$. Hence the three injections established above kill all cohomology through degree $m+2$. Actual exterior duality on dimension $2m+q+6$ kills all degrees from $m+q+4$ upward. The remaining support is $[m+3,m+q+3]$, with endpoints

$$
\left\lceil\frac{n+8-q}{2}\right\rceil=m+3,
\qquad
\left\lfloor\frac{n+8+q}{2}\right\rfloor=m+q+3.
$$

Rank semicontinuity turns the actual witness into a nonempty full coefficient open. Finally, $L^{h+1}=0$ on $H_D$ because its degree shift $2h+2$ exceeds the support width $2h+1$. The exact model therefore also proves the assertion about the linear auxiliary term.

## Quintic and cubic case

For $q=5$, let $D$ be strong on $2m+3$ variables and suppose $L:H_D^m\to H_D^{m+2}$ is injective. Use

$$
F=D+L\Psi+\rho,
$$

with the first three conditions of (2); no $\sigma$ term is present. The relevant low strings are $(m,2)$, $(m+1,1)$, $(m+1,2)$, and $(m+2,1)$. Their maps are exactly the corresponding maps above with the negative power omitted. In particular the mixed first component is still $\Psi\alpha+c\rho$, and the singleton strings are detected by the pure auxiliary $\rho$. Thus GCW holds with support $[m+3,m+8]$ on $2m+11$ variables. An added $L^2\tau$ is harmless by the same exact model.

For $q=3$, every strong old form has support $[m,m+1]$. Take $F=D+\Psi$ with the same cubic on eight auxiliary variables. The accepted strong cubic on seven variables has support $[3,4]$, so its spectator on eight has support $[3,5]$. Tensor-product cohomology gives support $[m+3,m+6]$, exactly the GCW after adding eight variables. An added $L\tau$ acts as zero in the exact model because the old support has width one.

These small cases are included for a uniform mechanism. No new quintic or cubic coverage is claimed here.

## New septic application at dimension 29 and 31

Two independent accepted inputs can now be combined.

* The immutable seven-quotient theorem, accepted as upstream RESULTS item 147, supplies a nonempty full strong coefficient open at dimension 19 with full depth two for a prescribed maximal-rank quadratic. Its support is $[7,12]$, and the same quadratic has $L^2:H^7\to H^{11}$ and $L:H^8\to H^{10}$ injective.
* The separately reviewed current source `septic-strong23-concentration.md`, accepted in current result 10, supplies a nonempty full strong coefficient open at dimension 23, with support $[9,14]$. Its independent replay and complete assembly review have already passed. The frozen source's initial pending-certificate wording is resolved by that accepted review.

Apply the accepted depth inheritance theorem from dimension 19 to 23. This adds four variables, so $d=2$; with $q=7$ and $h=2$ its exact cutoff is

$$
d+2h=2+4=6=q-1.
$$

The independently nonempty strong target open is precisely the second input above. The theorem therefore gives an actual strong septic $D$ at dimension 23, and indeed a nonempty full coefficient open for a prescribed rank-22 quadratic $L$, with

$$
\boxed{L^2:H_D^9\hookrightarrow H_D^{13},\qquad
L:H_D^{10}\hookrightarrow H_D^{12}.}
\tag{7}
$$

These conditions use one physical $L$. They are not inferred for the sparse determinant witness itself, and the construction does not presume compatibility between the two accepted seed formulas.

First apply the already accepted six-auxiliary theorem to this pair, with $m=9$, $h=2$, and $q=7$. It gives the actual form

$$
F_{29}=D+L^2(x_1x_2x_3+x_4x_5x_6)+L\rho_5,
\qquad 0\ne\rho_5\in\Lambda^5\mathbb C^6,
$$

with support $[11,18]$. These are exactly the closed GCW endpoints in dimension 29.

Next apply the eight-auxiliary theorem proved above. Its third condition in (1) is the identity because $h=2$, so (7) supplies every required hypothesis. With the coefficients (2), the actual form

$$
F_{31}=D+L^2\Psi_3+L\rho_5+\sigma_7
$$

has support $[12,19]$, exactly the closed GCW endpoints at dimension 31. The pure auxiliary septic term is essential to the displayed sufficient criterion: it detects the singleton strings beginning at degree eleven. Both constructions give nonempty full generic coefficient opens, and the accepted fixed-parameter GCW-to-RC implication applies.

Thus the septic covered set expands from every $7\le N\le27$ to that range together with the isolated dimensions $29$ and $31$. No claim at $28$ or $30$ follows, and this is not a consecutive range through 31. Spectators preserve the resulting fixed low-degree vanishings but do not establish the intervening moving GCW windows.

## Frozen dependency and review boundary

| Source or review | SHA-256 |
| --- | --- |
| `msg/nonic-seed-bridge.md` | `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81` |
| `msg/nonic-seed-bridge-review.md` | `077a3493dfa66cfd12862235db7673b1015f5aa296c83285621d1df8f89c1800` |
| `msg/nonic-eight-auxiliary-extension.md` | `ec334ea3983aeac3fa33988aa77ce0b96ff2a422a3b4c5f521a4cdb9c696a8fa` |
| `msg/nonic-eight-auxiliary-extension-review.md` | `a20374b85edce235d877710a9d8e17e85a181a2c4bc6d1f26e61c583fac8ea1a` |
| `msg/septic-strong23-concentration.md` | `17bc569555601893f9beed1cd4dde27ac1448bb888ce385421c75e9fa9c741b7` |
| `msg/septic-symmetric-review.md` | `7ef005610a2beb231105135e1626c1687146521e8e05578b3fb33143c9f61b82` |
| `input/upstream/work/q7-critical-quartic-seven-quotient-jet-closure.md` | `b2689a2e6ffcdcfdf844ce66fe08eb26a92a369564880df443e19ec17e8742ae` |
| Its `-scaling-fresh-review.md` | `693b45937b6308777bedccb9d2099309e55e1d203f05fd688847f7b530fdff03` |
| `input/upstream/work/all-odd-q-lefschetz-depth-and-conditional-first-gap.md` | `97127100644cb989008a7670b53398f0b6bf5fead091ae1fc5f0bb4caf22dee8` |
| Its `-fresh-review.md` | `1a560246f2b4131d7098ea489aedc1035146831c33d098181bc93fea51e0cbc4` |
| `input/upstream/work/all-odd-q-six-auxiliary-extension-and-septic25.md` | `1ab4a09385e715fc3583c668764d68d003e2d9ed339fe072fc3b2a50b7ea1171` |
| Its `-scaling-fresh-review.md` | `af1b634983039b8bf0351f0dbff753c65366b354914d266a0841711f02bf05b9` |

The cubic auxiliary seed is the accepted inverse-four-form theorem already bound and completely reviewed in the nonic eight-auxiliary source. The strong septic determinant is imported only through its completed source-bound replay and full assembly review; no historical certificate is rerun here.

The uniform theorem, weaker three-injection hypothesis, small-order specialization, and complete septic premise assembly require a fresh uninvolved whole-source review before promotion. Their conclusions do not depend on any later search in ten auxiliary variables.
