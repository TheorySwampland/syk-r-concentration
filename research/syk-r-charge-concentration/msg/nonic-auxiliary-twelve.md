# A twelve-variable auxiliary extension for the nonic window

Date: 2026-10-06. Status: complete analytic proof, frozen for fresh independent review. The parent supplied the construction and open-intersection argument. Lacia checked the physical degrees, signs, and complete block list. `/root/higher_critical_probe/replay` and its algebraic checker independently checked the analytic criterion, including the extra top exterior row in the length-three block. These participants are contributors to this source, not its uninvolved reviewers. No numerical rank calculation or prior certificate replay is used.

## Statement and premise

Import the separately reviewed [nonic seed and one-operator foundation](nonic-seed-bridge.md), source SHA-256 `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`. Thus a strong nonic form $D$ on $V$ of dimension 25 has depth three for an actual quadratic $L$, and the exact one-operator cohomology model applies.

There is an actual tuple on a twelve-dimensional auxiliary space $X$,

$$
\tau\in\Lambda^9X,\quad\sigma\in\Lambda^7X,\quad
\rho\in\Lambda^5X,\quad\Psi\in\Lambda^3X,
$$

for which

$$
\boxed{C=D+\tau+L\sigma+L^2\rho+L^3\Psi}
$$

satisfies

$$
\boxed{\operatorname{supp}H_C\subseteq[14,23].}
$$

This proves GCW at $(q,N)=(9,37)$ and hence the accepted RC statement at that parameter pair. By semicontinuity the conclusion holds on a nonempty open of the full nonic coefficient space. No conclusion about dimension 36, strongness at dimension 37, or a universal induction is made.

## Exact model and complete map

The foundation gives the eight string types

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

On each shifted string $R_r\otimes\Lambda X$, with $R_r=\mathbb C[t]/(t^r)$ and $|t|=2$, the exact differential, after dropping its common nonzero factor $(-1)^a$, is left multiplication by

$$
\delta=\tau+t\sigma+t^2\rho+t^3\Psi.
$$

All coefficients are actual exterior forms and are placed to the left of the input. The common factor is the only old-variable tensor sign, since all string degrees have the same parity. This gives the plus signs below without treating shared coefficients as independent entries.

For every physical degree $p\le13$, the incoming source has degree $p-9\le4$, below every old bottom. There are no incoming maps in the exact model. The maximum offsets $d=p-a$ that need injectivity are $d=1,2,3,4$ for lengths $r=1,2,3,4$, respectively. At each fixed length, injectivity at this maximum offset implies injectivity at every smaller nonnegative offset by right-wedging a putative kernel vector with a suitable auxiliary monomial. The wedge can be chosen nonzero on one $t$ component, and the resulting auxiliary degree is at most four, less than $\dim X$. Different $t$ components cannot cancel.

The four maximal maps are therefore the following literal maps; powers of $t$ are labels on the target summands.

$$
\begin{aligned}
T_1:X&\longrightarrow\Lambda^{10}X,
&x&\longmapsto\tau x,\\
T_2:\Lambda^2X\oplus t\mathbb C
&\longrightarrow\Lambda^{11}X\oplus t\Lambda^9X,
&(\alpha,c)&\longmapsto(\tau\alpha,\sigma\alpha+\tau c),\\
T_3:\Lambda^3X\oplus tX
&\longrightarrow\Lambda^{12}X\oplus t\Lambda^{10}X\oplus t^2\Lambda^8X,
&(\alpha,\beta)&\longmapsto(\tau\alpha,\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta),\\
T_4:\Lambda^4X\oplus t\Lambda^2X\oplus t^2\mathbb C
&\longrightarrow t\Lambda^{11}X\oplus t^2\Lambda^9X\oplus t^3\Lambda^7X,
&(\alpha,\beta,\gamma)&\longmapsto(\sigma\alpha+\tau\beta,\rho\alpha+\sigma\beta+\tau\gamma,\Psi\alpha+\rho\beta+\sigma\gamma).
\end{aligned}
$$

Their domain and target dimensions are $12\to66$, $67\to232$, $232\to562$, and $562\to1024$, respectively. These are dimension counts only; no matrix rank computation is needed. The $\Lambda^{12}X$ row of $T_3$ is present, although the injectivity argument below already works using its other two rows.

Each injectivity condition is open in the common irreducible coefficient space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

Separate nonemptiness proofs for these four opens imply a nonempty simultaneous intersection.

## Available coefficient map

The accepted [generic injection theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/work/exterior-product-density-rank-stratum-injectivity.md) states that a generic odd $q$-form acts injectively in degree $p<q$ when $N\ge q+2p+1$. At dimension twelve it supplies each of

$$
\tau:X\hookrightarrow\Lambda^{10}X,
\qquad
\sigma:\Lambda^2X\hookrightarrow\Lambda^9X,
\qquad
\rho:\Lambda^3X\hookrightarrow\Lambda^8X.
$$

The parameters are respectively $(q,p)=(9,1),(7,2),(5,3)$, all at equality in the dimension bound. These are separate existence statements, to be combined through open intersection when needed.

The accepted [cubic GCW theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) gives a cubic $\Psi$ on $X$ whose cohomology lies in degrees $5,6,7$. In particular,

$$
\ker(\Psi:\Lambda^4X\to\Lambda^7X)=\Psi X,
\qquad
\Psi:\Lambda^2X\hookrightarrow\Lambda^5X,
\qquad
\Psi:\Lambda^7X\twoheadrightarrow\Lambda^{10}X.
$$

The last map is dual to the preceding injection. The kernel equality retains the actual incoming image from degree one and does not replace it by zero.

## Product injection

Fix such a cubic $\Psi$. There is a nonempty open of seven-forms $\sigma$ satisfying both

$$
\sigma:\Lambda^2X\hookrightarrow\Lambda^9X,
\qquad
\sigma\Psi:X\hookrightarrow\Lambda^{11}X.
$$

The first open is nonempty by the injection theorem. For the second, the linear map $\sigma\mapsto\sigma\Psi$ is surjective onto $\Lambda^{10}X$ by the preceding cubic surjectivity, with an irrelevant sign from interchanging two odd forms. Ten-forms that multiply $X$ isomorphically onto $\Lambda^{11}X$ form a nonempty open: for any symplectic quadratic $\omega$ on dimension twelve, $\omega^5:X\to\Lambda^{11}X$ is an isomorphism by ordinary symplectic Lefschetz theory. Thus the inverse image of this open under $\sigma\mapsto\sigma\Psi$ is nonempty. The two opens intersect in the irreducible seven-form coefficient space.

Such a $\sigma$ cannot lie in $\Psi\Lambda^4X$, since then $\sigma\Psi=0$ by $\Psi^2=0$. This exclusion follows from product injectivity and requires no extra choice.

## Four nonempty opens

For $T_1$, choose $\tau:X\to\Lambda^{10}X$ injective.

For $T_2$, choose $\sigma:\Lambda^2X\to\Lambda^9X$ injective and choose $\tau$ outside $\sigma\Lambda^2X$. This is possible because that image has dimension $66$, whereas $\dim\Lambda^9X=220$. The second equation $\sigma\alpha+\tau c=0$ forces $c=0$ and $\alpha=0$, proving injectivity independently of the first row.

For $T_3$, set $\sigma=0$, choose $\rho:\Lambda^3X\to\Lambda^8X$ injective, and choose $\tau:X\to\Lambda^{10}X$ injective. Its second and third rows are then $\tau\beta$ and $\rho\alpha$, so both inputs vanish. The extra first row is retained but not needed.

For $T_4$, set $\rho=0$ and choose $\Psi,\sigma$ as in the product-injection paragraph; $\tau$ is arbitrary. The third equation is

$$
\Psi\alpha+\sigma\gamma=0.
$$

Since $\sigma\notin\Psi\Lambda^4X$, it forces $\gamma=0$ and then $\alpha=\Psi a$ for some $a\in X$. The second equation becomes $\sigma\beta=0$, hence $\beta=0$. The first becomes $\sigma\Psi a=0$, hence $a=0$. Therefore $\alpha=\beta=\gamma=0$, proving injectivity.

All four opens are nonempty in $\mathcal P$, so their intersection is nonempty. The special zero choices made for different separate proofs do not impose conflicting conditions on the simultaneous tuple.

## Assembly and scope

For a tuple in this simultaneous open, every string differential is injective in every physical degree $p\le13$. There are no incoming maps there, so the exact cohomology model gives $H_C^p=0$ for $p\le13$. Actual exterior duality on dimension 37 then gives vanishing for $p\ge24$. This proves the support bound $[14,23]$, equal to $|2p-37|\le9$.

The finite set of cohomology vanishings is open in the full nonic coefficient space. Existence in the displayed actual coefficient family therefore supplies a nonempty full coefficient open, and the accepted GCW-to-RC implication gives RC at dimension 37. The argument uses only finitely many intersections at fixed dimension. It does not claim one tuple works in several dimensions or that the output remains a strong seed suitable for iteration.

The fresh review must check this complete assembly and its imported foundation; the contributor-level small-block audit alone is not an acceptance certificate for the new parameter pair.
