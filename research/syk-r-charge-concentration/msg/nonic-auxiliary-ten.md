# A ten-variable auxiliary extension for the nonic window

Date: 2026-10-06. Status: complete analytic proof with an optional explicit integer witness, frozen for fresh independent review. The parent proposed the ten-variable test and hardest string block. Lacia derived the small matrices and found the deterministic integer tuple. `/root/higher_critical_probe/replay` supplied the analytic nonemptiness argument and, with a separate algebraic checker, verified its block reduction. Those participants are contributors, not uninvolved reviewers of this source. No earlier certificate was replayed and no immutable input was changed.

## Statement and premise

Assume the separately reviewed [nonic seed and one-operator foundation](nonic-seed-bridge.md): there are a strong nonic form $D$ on a 25-dimensional space $V$ and an actual quadratic $L\in\Lambda^2V$ for which $H_D$ has depth three. The one-operator formality theorem in that source is also imported. Its source SHA-256 is `fd207ae3738bd8689e733fb288843db4ec14a0b5f6f3b70066a72fab21a41a81`.

Let $X$ have dimension ten. There exist actual forms

$$
\tau\in\Lambda^9X,\quad \sigma\in\Lambda^7X,\quad
\rho\in\Lambda^5X,\quad\Psi\in\Lambda^3X
$$

such that the actual nonic form

$$
\boxed{C=D+\tau+L\sigma+L^2\rho+L^3\Psi}
$$

on $V\oplus X$ satisfies

$$
\boxed{\operatorname{supp}H_C\subseteq[13,22].}
$$

This is GCW at $(q,N)=(9,35)$ and hence, by the accepted GCW-to-RC implication, RC at that parameter pair. Existence of one such form gives a nonempty full coefficient open by rank semicontinuity. No conclusion at $N=34$, no strongness at $N=35$, and no all-dimensional nonic theorem is asserted.

The proof below is analytic and does not depend on the optional modular witness.

## Exact string model and sign

The imported depth and duality statements decompose $H_D$, as a graded module over $\mathbb C[t]$ with $|t|=2$ and $t=L$, into copies of strings with bottom degree $a$ and length $r$ in the list

$$
(a,r)=(9,4),(10,4),(10,3),(11,3),(11,2),(12,2),(12,1),(13,1).
$$

Their multiplicities do not enter the argument. The imported exact formality theorem identifies the cohomology of $C$ with the direct sum of the corresponding complexes

$$
R_r\otimes\Lambda X,
\qquad R_r=\mathbb C[t]/(t^r),
\qquad
\delta=\tau+t\sigma+t^2\rho+t^3\Psi,
$$

shifted by $a$. This is multiplication by actual exterior coefficients. Ordering old variables before auxiliary variables gives a common factor $(-1)^a$ in the differential on an entire string: the old degree of $t^j$ times its bottom vector is $a+2j$, and every auxiliary coefficient is odd. Removing this common nonzero factor leaves the displayed $\delta$. Within each auxiliary product the convention is coefficient on the left, so all exterior signs remain literal.

For total physical degree $p\le12$, the source has auxiliary offset $d=p-a$. If $d<0$ it is zero. Otherwise the complete list gives the bounds $d\le r-1$; the largest bound occurs at the smaller bottom of each fixed length. There is no incoming differential, since its physical source would have degree $p-9\le3$, below every old bottom $a\ge9$. It therefore suffices to prove that $\delta$ is injective at offsets $0\le d\le r-1$ for $r=1,2,3,4$.

Only the top offset $d=r-1$ needs a separate proof. If a nonzero lower-offset vector $u=\sum_jt^ju_j$ were killed by $\delta$, choose a nonzero component $u_j$ and an auxiliary monomial $\beta$ of degree $r-1-d$ such that $u_j\beta\ne0$. Such a monomial exists because the resulting auxiliary degree is at most $r-1\le3<10$. Then $u\beta\ne0$, since different $t$ powers do not cancel, and $\delta(u\beta)=(\delta u)\beta=0$ at the top offset, a contradiction.

## Four maximal maps

At the respective top offsets, the required maps are

$$
\begin{array}{rcl}
T_1:\mathbb C&\longrightarrow&\Lambda^9X,
&c&\longmapsto c\tau,\\[2pt]
T_2:X&\longrightarrow&\Lambda^{10}X\oplus t\Lambda^8X,
&x&\longmapsto(\tau x,\sigma x),\\[2pt]
T_3:\Lambda^2X\oplus t\mathbb C&\longrightarrow&t\Lambda^9X\oplus t^2\Lambda^7X,
&(x,c)&\longmapsto(\sigma x+\tau c,\rho x+\sigma c),\\[2pt]
T_4:\Lambda^3X\oplus tX&\longrightarrow&t\Lambda^{10}X\oplus t^2\Lambda^8X\oplus t^3\Lambda^6X,
&(x,y)&\longmapsto(\sigma x+\tau y,\rho x+\sigma y,\Psi x+\rho y).
\end{array}
$$

The powers of $t$ label target summands; each displayed coordinate is its exterior coefficient. Terms with auxiliary degree above ten vanish. All plus signs follow from the common string parity factor already removed; no odd coefficient has been interchanged with an odd input in these formulas.

Each injectivity condition is a Zariski-open condition on the same affine coefficient space

$$
\mathcal P=\Lambda^9X\oplus\Lambda^7X\oplus\Lambda^5X\oplus\Lambda^3X.
$$

It suffices to show separately that these four opens are nonempty. Since $\mathcal P$ is irreducible, their finite intersection will then be nonempty. The witnesses used to prove the separate nonemptiness statements need not be equal.

## Elementary coefficient existence

There are seven-forms $\sigma$ for which $\sigma:X\to\Lambda^8X$ is injective. One explicit verification uses the volume dual of the covariant cubic

$$
G=\epsilon_0\epsilon_1\epsilon_2+\epsilon_3\epsilon_4\epsilon_5
+\epsilon_6\epsilon_7\epsilon_8+\epsilon_9\epsilon_0\epsilon_3.
$$

The contraction vectors $\iota_{x_i}G$, $0\le i\le9$, are independent: inspect successively the two-form coordinates $12,02,01,45,35,34,78,68,67,03$. Each detects just the indicated contraction vector. Volume duality identifies this injectivity with the required multiplication by $\sigma$. Thus the injective seven-form locus is a nonempty open.

There are five-forms $\rho$ for which $\rho:\Lambda^2X\to\Lambda^7X$ is injective. This also follows from accepted GCW at $(q,N)=(5,10)$, but an elementary incidence argument suffices. For each nonzero $\alpha\in\Lambda^2X$, choose a Darboux basis with

$$
\alpha=x_0x_1+\alpha',\qquad \alpha'\in\Lambda^2W,\qquad \dim W=8.
$$

On coefficients $\rho\in\Lambda^5W$, projection of $\alpha\rho$ onto $x_0x_1\Lambda^5W$ is exactly $x_0x_1\rho$. Consequently the coefficient map $\rho\mapsto\alpha\rho$ has rank at least $\binom85=56$. The incidence of $\rho\alpha=0$ over $\mathbb P(\Lambda^2X)$ has dimension at most

$$
\binom{10}{5}-56+\left(\binom{10}{2}-1\right)=240<252=\dim\Lambda^5X.
$$

Its projection is proper, so generic $\rho$ gives the asserted injectivity.

Finally, the accepted [cubic theorem](https://github.com/chimingchang/syk-r-concentration/blob/5a646ba5413b1417475c5390c95d6214da2c4bbd/research-runs/rc-universal-goal-20260929/output/cubic-concentration-all-dimensions.tex) at dimension ten supplies a nonzero $\Psi$ with $H_\Psi^3=0$. Since the incoming degree is zero, this says exactly

$$
\ker(\Psi:\Lambda^3X\to\Lambda^6X)=\mathbb C\Psi.
$$

Only this cubic consequence is used; its historical certificate is not replayed here.

## Nonemptiness of the four opens

For $T_1$, take any $\tau\ne0$.

For $T_2$, take $\sigma:X\to\Lambda^8X$ injective. Its second component alone then proves injectivity, for every $\tau$.

For $T_3$, take $\rho:\Lambda^2X\to\Lambda^7X$ injective and choose $\sigma$ outside the image $\rho\Lambda^2X$. This image has dimension $45<120=\dim\Lambda^7X$. The second equation $\rho x+\sigma c=0$ forces $c=0$ and then $x=0$, independently of $\tau$ and $\Psi$.

For $T_4$, set $\rho=0$ and choose $\Psi$ with the displayed cubic kernel property. Choose $\sigma$ satisfying both

$$
\sigma:X\hookrightarrow\Lambda^8X,
\qquad \sigma\Psi\ne0.
$$

These are two nonempty opens in $\Lambda^7X$: the first was proved above, and the second is the complement of a hyperplane by the perfect pairing $\Lambda^7X\times\Lambda^3X\to\Lambda^{10}X$ and $\Psi\ne0$. Their intersection is nonempty. If $T_4(x,y)=0$, its third equation gives $x=c\Psi$. Its second equation gives $\sigma y=0$, hence $y=0$. Its first equation then gives $c\sigma\Psi=0$, hence $c=0$. Thus $T_4$ is injective, for arbitrary $\tau$.

This proves that all four injectivity opens in $\mathcal P$ are nonempty. Their intersection supplies one simultaneous actual tuple $(\tau,\sigma,\rho,\Psi)$. In particular, using $\rho=0$ only to prove the fourth open nonempty does not require the final simultaneous tuple to have $\rho=0$.

## Cohomology and generic conclusion

The maximal-map criterion and wedge argument prove injectivity on every string in every physical degree $p\le12$. The absence of incoming maps there gives $H_C^p=0$ for $p\le12$. Perfect exterior duality for the actual nonic differential on dimension 35 then gives $H_C^p=0$ for $p\ge23$. Thus its support is contained in $[13,22]$, exactly the closed window $|2p-35|\le9$.

The principal complex is finite-dimensional, and its differential entries are polynomial in the full nonic coefficients. Cohomology vanishing in each of the finitely many required degrees is open. The constructed coefficient lies in their intersection, giving the claimed nonempty full generic open. This argument neither restricts the final generic statement to the displayed polynomial family nor assumes that an arbitrary prescribed auxiliary tuple succeeds.

## Optional integer witness

The files [nonic-auxiliary-ten.py](nonic-auxiliary-ten.py) and [nonic-auxiliary-ten.json](nonic-auxiliary-ten.json) retain a deterministic actual integer tuple, independent of the analytic nonemptiness proof. The nine-form is $\tau=x_0\cdots x_8$. The coefficients of degrees $3,5,7$ lie in $[-3,3]$ and are given both by a fixed SHA-256 rule in the script and by explicit index-mask arrays in the JSON. Zero coefficients are omitted. A mask represents the increasing exterior monomial of its set bits.

For each length and offset the script constructs the literal left-wedge matrix in the basis ordered first by $t$ power and then by lexicographic index subset. It records row indices of a square full-column minor and its determinant modulo $65521$. All entries before reduction are integers, so a nonzero recorded minor also proves rational injectivity.

| Length $r$ | Offset $d$ | Matrix size | Rank | Minor determinant modulo $65521$ |
| --- | --- | --- | ---: | ---: |
| $1$ | $0$ | $10\times1$ | $1$ | $1$ |
| $2$ | $0$ | $130\times1$ | $1$ | $1$ |
| $2$ | $1$ | $46\times10$ | $10$ | $49360$ |
| $3$ | $0$ | $382\times1$ | $1$ | $1$ |
| $3$ | $1$ | $256\times10$ | $10$ | $49360$ |
| $3$ | $2$ | $130\times46$ | $46$ | $41317$ |
| $4$ | $0$ | $502\times1$ | $1$ | $1$ |
| $4$ | $1$ | $466\times10$ | $10$ | $49360$ |
| $4$ | $2$ | $382\times46$ | $46$ | $41317$ |
| $4$ | $3$ | $256\times130$ | $130$ | $26714$ |

The complete optional replay command is

```sh
uv run --with python-flint python research/syk-r-charge-concentration/msg/nonic-auxiliary-ten.py
```

Only these ten matrices were constructed. No full nonic multiplication matrix or prior accepted certificate was run.

| Artifact | SHA-256 |
| --- | --- |
| `nonic-auxiliary-ten.py` | `ea86229212b17e8333b31fe6c33ac1b994680f54e8c07954f7b18935409f6d81` |
| `nonic-auxiliary-ten.json` | `71a037677bf54ba5c31ec902de205051ef327d47d876117ee5cd331434741cfa` |

The analytic theorem and optional witness require a fresh source-bound review before promotion. The separate seed foundation remains an imported premise rather than being numerically re-certified here.
