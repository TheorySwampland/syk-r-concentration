# The actual compound bundle is cohomologically special

Date: 2026-11-01. Status: the bundle identification and simultaneous cohomology below follow exactly from the accepted actual saturation sequence. The comparison with general-bundle interpolation gives a scope obstruction, not a new compound-rank or RC theorem. Independent review is pending.

The [entry](../ENTRY.md) was reread in full after Owner resumed the goal. This note examines a possible uniform geometric replacement for the weighted body-channel calculations. No finite physical parameter instance is computed.

## The normalized actual bundle

Let $S=\mathbb C[x,y,z]$, $h\ge2$, $q=2h+1$, and let $\Omega$ be an actual ternary alternating $q\times q$ matrix with height-three maximal-Pfaffian ideal. Write its degree-$h$ signed Pfaffian vector as $P$. On $\mathbb P^2$, the vector $P$ has no common zero, so

$$
0\longrightarrow\mathcal O(-h)
\xrightarrow{P}\mathcal O^{q}
\longrightarrow\mathcal E_\Omega\longrightarrow0
\tag{1}
$$

defines a vector bundle of rank $2h$. All maps use the same original net.

Put $Q_2=\operatorname{coker}(\Lambda^2\Omega)$. The accepted [torsion and saturation sequence](../../syk-r-charge-concentration-3/work/spin-compound-relative-module.md) identifies its saturation module as

$$
N=\ker[P^{\mathsf T}:S(h)\otimes U^*\to S(2h)],
$$

with actual resolution

$$
0\longrightarrow S(-1)\xrightarrow{P}
S(h-1)\otimes U\longrightarrow N\longrightarrow0.
\tag{2}
$$

Both the scalar torsion of $Q_2$ and the saturation quotient are supported at the coefficient origin. Sheafifying the same exact sequence and twisting (2) gives

$$
\boxed{\widetilde Q_2\cong\widetilde N
\cong\mathcal E_\Omega(h-1).}
\tag{3}
$$

This also has a direct pointwise interpretation. The original alternating form induces a nondegenerate alternating pairing on the quotient of $U$ by its Pfaffian kernel line, with values in $\mathcal O(1)$. Consequently

$$
\mathcal E_\Omega\cong\mathcal E_\Omega^*(1),
\qquad
\widetilde Q_2\cong\mathcal E_\Omega^*(h).
\tag{4}
$$

The second identity is contraction by the actual kernel line on the target exterior square. It agrees with (3); it does not identify the graded module $Q_2$ with its sheaf of sections.

## Simultaneous nonzero cohomology for every net

The cohomology of (1) at twist zero is completely determined. The standard line-bundle groups on $\mathbb P^2$ give

$$
H^0(\mathcal O(-h))=H^1(\mathcal O(-h))=0,
\qquad H^1(\mathcal O)=H^2(\mathcal O)=0.
$$

Thus the actual bundle satisfies, for every net in the stated height-three locus,

$$
\boxed{
h^0(\mathcal E_\Omega)=2h+1,\qquad
h^1(\mathcal E_\Omega)=\binom{h-1}{2},\qquad
h^2(\mathcal E_\Omega)=0.}
\tag{5}
$$

The binomial in (5) is zero for $h=2$. For every $h\ge3$, the first two groups are both nonzero. This holds throughout the full actual-net family, not only at a matched spin witness. A generic change of the three original alternating matrices does not remove this special cohomology.

For reference, (1) gives

$$
\operatorname{ch}(\mathcal E_\Omega)
=(2h,h,-h^2/2),
\qquad c_2=h^2,
\qquad\mu=\tfrac12,
\qquad\Delta=\frac{2h+1}{8},
\tag{6}
$$

and

$$
\chi(\mathcal E_\Omega)=\frac{h(7-h)}2.
\tag{7}
$$

Here the third Chern-character coordinate is the coefficient of the square of the hyperplane class. Equations (6)–(7) are symbolic identities, not parameter samples.

## Why general-bundle interpolation does not apply directly

Coskun–Huizenga–Kopper prove that a general stable bundle on $\mathbb P^2$, tensored with an exceptional bundle, has at most one nonzero cohomology group. Their general tensor-product theorem also requires generality in the relevant stable-bundle moduli spaces and, in some cases, divisibility of one character. These hypotheses are explicit in [Theorem 1.6 and Theorem 1.2](https://arxiv.org/html/2008.10695#S1).

Taking the exceptional bundle to be $\mathcal O$, (5) shows that $\mathcal E_\Omega$ is not a general stable bundle of its Chern character when $h\ge3$. If a member is stable, it lies in the special cohomology locus; if it is unstable, the stable-bundle theorem is already inapplicable. No stability assertion is needed for this conclusion.

It would therefore be incorrect to replace the full actual-net genericity by genericity of a bundle in the entire moduli space, and then import a natural-cohomology or tensor-interpolation rank. A new theorem would have to apply to this correlated Pfaffian family itself, or prove that a specific desired open meets it despite its special cohomology.

There is a second independent issue. Even a useful theorem about $\widetilde Q_2$ would have to restore the scalar torsion and the actual higher-factor saturation quotient before computing the critical body Tor. Those terms are retained in the accepted saturation sequence and [corrected-factor connecting map](../../syk-r-charge-concentration-3/work/spin-compound-next-tor.md). Sheafification deletes them, while the raw exterior-body problem does not.

The bundle interpretation remains available for a more targeted theorem. The present calculation rules out an immediate application of general-moduli interpolation and redirects the uniform effort to the actual crossed-kernel and connecting equations. It proves no new vanishing range for RC.
