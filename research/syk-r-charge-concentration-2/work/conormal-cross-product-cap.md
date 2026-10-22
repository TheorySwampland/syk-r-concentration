# Conormal product gives a sharper quotient cap

Date: 2026-10-23. Status: uniform theoretical deduction, awaiting review. The unit entry was read in full. No finite coefficient instance, numerical multiplication rank, or enumeration was used. The full RC proposition remains open.

This note applies a rectangular disjointness spectrum to the actual product of a degree-$q$ kernel and its degree-$(q+1)$ dual kernel. It gives a nonlinear codimension bound for every coefficient rank stratum and improves the uniform upper cap on all moving two-plane quotients. It does not control their remaining low-degree collective syzygies.

## Product estimate

Let $V$ have dimension $n$, let $r,s\ge1$ with $r+s\le n$, and let

$$
K\subset\Lambda^rV,\qquad A\subset\Lambda^sV.
$$

Write

$$
a=\frac{\dim K}{\binom nr},\qquad
b=\frac{\dim A}{\binom ns},\qquad
\sigma=\sqrt{\frac{rs}{(n-r)(n-s)}}.
$$

Then their actual exterior product span satisfies

$$
\boxed{\quad
\dim(KA)\ge\binom n{r+s}
\left[ab-\sigma\sqrt{a(1-a)b(1-b)}\right]_+,
\quad}
\tag{1}
$$

where $[x]_+=\max\{x,0\}$.

Choose one additive monomial weight with distinct subset weights and row-echelon bases for both subspaces. Let $\mathcal K,\mathcal A$ be their leading-support families. The product of two basis elements with disjoint leading supports has their union as its leading support. Selecting distinct unions therefore gives linearly independent products. It remains to bound the number of such unions.

Let $D$ be the rectangular zero-one matrix indexed by $r$-sets and $s$-sets, with entry one for a disjoint pair. Its row and column degrees are

$$
d_r=\binom{n-r}{s},\qquad d_s=\binom{n-s}{r}.
$$

The normalized operator $D/\sqrt{d_rd_s}$ maps the normalized constant vectors to each other. On their orthogonal complements its operator norm is $\sigma$.

Here is a direct verification of that spectral assertion. On each subset level use the incidence filtration spanned by $f_J(S)=\mathbf1_{J\subset S}$ for $|J|\le j$. For $|J|=j$,

$$
D f_J^{(s)}
=\binom{n-r-j}{s-j}
\sum_{I\subset J}(-1)^{|I|}f_I^{(r)}.
$$

The transpose has the corresponding formula with $r,s$ exchanged. Thus the squared singular value on the $j$th nonzero successive orthogonal quotient, after normalization, is

$$
\frac{\binom{n-r-j}{s-j}\binom{n-s-j}{r-j}}
{\binom{n-r}{s}\binom{n-s}{r}}
=\frac{(r)_j(s)_j}{(n-r)_j(n-s)_j}.
\tag{2}
$$

The incidence filtrations span the whole subset-function spaces at their final levels; extra levels on the larger side contribute zero singular values. Since $n\ge r+s$, the values in (2) are nonincreasing in $j$. The first nonconstant value is $\sigma^2$.

Separate the constant part of each family indicator and apply this operator norm. The number of disjoint ordered pairs is at least

$$
\binom nr d_r
\left[ab-\sigma\sqrt{a(1-a)b(1-b)}\right].
$$

Every union of size $r+s$ has at most $\binom{r+s}{r}$ ordered decompositions of the required sizes. Dividing by that number and using

$$
\binom nr\binom{n-r}{s}
=\binom n{r+s}\binom{r+s}{r}
$$

proves (1). The argument uses the same monomial degeneration for both subspaces and makes no independence assumption about them.

## Actual conormal space

Now let $q\ge5$ be odd and put

$$
n=3q+1,\qquad M=\binom nq,\qquad B=\binom n{q+1},
\qquad\eta=\frac MB=\frac{q+1}{2q+1}.
\tag{3}
$$

For $\beta\in\Lambda^qV$, set

$$
K_\beta=\operatorname{Ann}(\beta)^q,\qquad
A_\beta=\operatorname{Ann}(\beta)^{q+1},\qquad k=\dim K_\beta.
$$

Top-wedge duality makes the multiplication maps in source degrees $q$ and $q+1$ transposes, up to a sign. Therefore, without requiring any lower-degree injection,

$$
\dim A_\beta=B-M+k.
\tag{4}
$$

Let $X\subset\Lambda^qV$ be an irreducible locally closed constant-rank stratum, and take a smooth general point $\beta$. Local kernel sections $h$ of degree $q$ satisfy $\beta h=0$. Differentiating in a tangent direction $\dot\beta$ and multiplying by any $z\in A_\beta$ gives

$$
\dot\beta\,h z=0,
$$

because $\beta z=0$. The perfect pairing between degrees $q$ and $2q+1$ identifies $K_\beta A_\beta$ with a subspace of the conormal space. Consequently,

$$
\operatorname{codim}X\ge\dim(K_\beta A_\beta).
\tag{5}
$$

Put $\alpha=k/M$ and $b=1-\eta+\eta\alpha$. In (1), take $r=q$, $s=q+1$. Its target dimension is $M$ and

$$
\sigma^2=\frac{q(q+1)}{(2q+1)(2q)}=\frac\eta2,
\qquad 1-b=\eta(1-\alpha).
$$

Combining (1), (4), and (5) gives the nonlinear bound

$$
\boxed{\quad
\operatorname{codim}X\ge M f_\eta(\alpha),\qquad
f_\eta(\alpha)=
\left[\alpha(1-\eta+\eta\alpha)
-\frac\eta{\sqrt2}(1-\alpha)
\sqrt{\alpha(1-\eta+\eta\alpha)}\right]_+.
\quad}
\tag{6}
$$

This concerns the full coefficient stratum, with both actual kernel spaces retained. No generic positioning of those spaces is used.

## Uniform explicit cap

For every $q\ge5$, one has $1/2<\eta\le6/11$. We claim

$$
\alpha\ge\frac15\quad\Longrightarrow\quad
f_\eta(\alpha)>\frac1{125}.
\tag{7}
$$

Write $z=\sqrt{\alpha(1-\eta+\eta\alpha)}$. Both $z$ and $z-\eta(1-\alpha)/\sqrt2$ are increasing functions of $\alpha$. Once their product is positive, it is increasing. At $\alpha=1/5$ that product is

$$
f_\eta(1/5)
=\frac{5-4\eta-2\sqrt2\eta\sqrt{5-4\eta}}{25}.
$$

Its derivative in $\eta$ is negative throughout $1/2\le\eta\le6/11$: the derivative of $\eta\sqrt{5-4\eta}$ has numerator $5-6\eta>0$. Hence

$$
f_\eta(1/5)\ge
\frac{31-12\sqrt{62/11}}{275}>\frac1{125}.
$$

For the final strict inequality, $\sqrt{62/11}<12/5$, since $1550<1584$, so the numerator exceeds $11/5$. This also proves the positivity used in the monotonicity argument, establishing (7).

Moreover,

$$
\frac Mn=\frac1q\binom{3q}{q-1}
\ge\frac1q\binom{3q}{4}
=\frac{(3q-1)(3q-2)(3q-3)}8
\ge273>250.
\tag{8}
$$

The binomial comparison follows from $4\le q-1\le3q/2$. Equations (6)–(8) show that the closed determinantal locus

$$
\mathcal B_{1/5}
=\left\{\beta:\dim\operatorname{Ann}(\beta)^q\ge M/5\right\}
$$

has codimension greater than $2n$. Indeed, apply (6) to each constant-rank stratum; there are finitely many possible ranks.

Let now $\dim\widetilde V=n+2=3q+3$. For a fixed two-plane $U$, coefficient restriction $\Lambda^q\widetilde V\to\Lambda^q(\widetilde V/U)$ is surjective, while $\dim\operatorname{Gr}(2,\widetilde V)=2n$. The closed bad-quotient incidence therefore has image of positive codimension. Its projection is proper because the Grassmannian is projective. Thus a nonempty full coefficient open satisfies

$$
\boxed{\qquad
\dim\operatorname{Ann}(C\bmod U)^q<\frac15\binom{3q+1}{q}
\quad\text{for every two-plane }U,
\qquad q\ge5\text{ odd}.
\qquad}
\tag{9}
$$

In particular the quotient coefficient is nonzero. If $d=h_{C\bmod U}^q$, the incoming image is its one-dimensional coefficient line, so (9) reads $d+1<M/5$, or

$$
d\le\lceil M/5\rceil-2.
\tag{10}
$$

The earlier [restriction-core cap](restriction-core-quotient-cap.md) is $d+1\le K_q$, where $K_q=\binom{3q-1}{q-1}$ and

$$
\frac{K_q}{M}=\frac{2q+1}{3(3q+1)}>\frac15.
$$

Thus (9) is a strictly stronger uniform cap for every interaction order asserted here.

## Sharper asymptotic threshold

The positive part in (6) starts at

$$
\alpha_*(\eta)=
\frac{\eta^2}
{\sqrt{1-2\eta+3\eta^2}+1-\eta+\eta^2}.
\tag{11}
$$

This follows by squaring the positive equality

$$
\sqrt{\alpha(1-\eta+\eta\alpha)}
=\frac\eta{\sqrt2}(1-\alpha)
$$

and rationalizing its positive root. Since $\eta\to1/2$,

$$
\alpha_*(\eta)\longrightarrow
\alpha_\infty=\frac2{\sqrt3}-1.
\tag{12}
$$

For every fixed $\varepsilon>0$, (6) therefore exceeds $2n$ uniformly when $\alpha\ge\alpha_\infty+\varepsilon$ and $q$ is sufficiently large. The function is increasing once positive, its value at this threshold has a positive limit, and $M/n\to\infty$ by (8). The same moving-incidence argument gives the sharper eventual cap $d+1<(\alpha_\infty+\varepsilon)M$. No explicit first $q$ for this refinement is asserted.

## Consequence for collective syzygies

Retain the notation of the [two-plane syzygy filtration](two-plane-syzygy-filtration.md):

$$
e=\binom n{q-1},\qquad K_q=\binom{3q-1}{q-1},\qquad
\lambda_q=2+\frac{q-2}{2q+2}.
$$

At a remaining independent obstruction the [collective coefficient incidence](exceptional-quotient-collective-relation.md#moving-coefficient-consequence) requires the non-Cartan defect $t_W$ to satisfy

$$
t_W\ge2e-2d-5n+2.
$$

Using (9) gives

$$
t_W>2e-\frac{2M}{5}-5n+4.
\tag{13}
$$

The exact filtration bound for any further two-plane quotient $Q$ of the same fixed three-space is

$$
t_W\le\dim S_W\le2K_q+\lambda_q s_{q-2}(Q,W_Q).
$$

Consequently it now suffices to find one such quotient with

$$
\boxed{\qquad
\lambda_q s_{q-2}(Q,W_Q)
<2e-2K_q-\frac{2M}{5}-5n+4.
\qquad}
\tag{14}
$$

The exponential part of the right side is asymptotic to $7M/45$, improving the previous $M/9$ allowance. The sharper eventual cap (12) raises its asymptotic coefficient toward $5/9-2\alpha_\infty$. The stronger quotient hypotheses needed by the syzygy filtration must still be imposed; (9) does not replace them.

Neither (14) nor collective injection is proved here. The unconditional advance is the nonlinear conormal estimate (6) and its uniform moving-quotient consequence (9). An exponentially large interval of possible nonzero quotient cohomology remains.

The subsequent [shadow argument](conormal-shadow-cap.md) uses the same small conormal product more sharply. It gives the explicit cap $d+1\le M-\binom{3q-1}{q+1}$ for every odd $q\ge51$, with limiting fraction $1/9$. The $M/5$ bound above retains its wider explicit range $q\ge5$.
