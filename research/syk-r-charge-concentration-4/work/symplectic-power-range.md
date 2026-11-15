# A larger uniform range for the symplectic-power seed

Date: 2026-11-15. Status: the exact evaluation minimum and the symbolic incidence comparison below prove the stronger power-seed range $q\ge3a+1$. The resulting centered-power propagation retains the same actual coefficient degeneration and all target boundaries. Independent review is pending. No new RC support range is asserted.

The [entry](../ENTRY.md) was reread in full. The complete primitive preimage and cohomological interface are those of [the original seed](symplectic-power-seed.md). The new input is the [exact highest-source evaluation rank](primitive-highest-evaluation-rank.md), including every primitive branch and its exceptional contraction. No finite physical parameter enumeration or numerical rank certificate is used.

## The sharper coefficient rank

Retain $a\ge2$, $n=q+1$, $\dim W=2n+1$, and a fixed maximal-rank quadratic $\beta$. The original literal preimage map is

$$
F_c:\Lambda^{a+1}W\longrightarrow
\Lambda^{n+a}W/\beta^a\Lambda^{n-a}W.
$$

For every nonzero source $b$, the exact evaluation theorem gives

$$
\boxed{
\operatorname{rank}\{c\longmapsto F_c(b)\}\ge\rho_{n,a},
\qquad
\rho_{n,a}=
\binom{2n-a-1}{n-a+1}
-\binom{2n-a-1}{n-2a-2}.
}
\tag{1}
$$

This minimum is attained at an isotropic decomposable source in the first primitive summand. The first binomial also equals $\binom{2n-a-1}{n-2}$ by symmetry. Every other highest source has at least this rank, including the exceptional first-summand $L^1$ branch. The symplectic Borel argument then gives (1) for every source, not merely its highest lines.

The full source dimension remains

$$
D_{n,a}=\binom{2n+1}{a+1}.
\tag{2}
$$

No source dimension or target boundary is reduced in making this improvement.

## A strict inequality at the symbolic boundary

We prove

$$
\boxed{\rho_{n,a}>D_{n,a}\qquad(a\ge2,\ n\ge3a+2).}
\tag{3}
$$

First set $n=3a+2$ and abbreviate

$$
A=\binom{5a+3}{2a+3},\qquad
B=\binom{5a+3}{a},\qquad
D=\binom{6a+5}{a+1}.
$$

Then $\rho_{3a+2,a}=A-B$. The exact ratio

$$
\frac AB=\prod_{i=1}^{a+3}\frac{4a+4-i}{a+i}
$$

has first factor $(4a+3)/(a+1)>3$. Every remaining factor is at least one, since its smallest ratio is $(3a+1)/(2a+3)\ge1$. Hence

$$
B/A<1/3.
\tag{4}
$$

Factor the other binomial as

$$
A=
\frac{\binom{5a+3}{a+1}\binom{4a+2}{a+2}}
{\binom{2a+3}{a+1}}.
$$

In the first ratio against $D$, each numerator-denominator factor is at least $(4a+3)/(5a+5)$. Also

$$
\frac{\binom{4a+2}{a+2}}{\binom{2a+3}{a+1}}
=\frac{3a+1}{a+2}
\frac{\binom{4a+2}{a+1}}{\binom{2a+3}{a+1}},
$$

and each factor in the latter binomial ratio is at least $(4a+2)/(2a+3)$. Thus

$$
\frac AD\ge
\frac{3a+1}{a+2}
\left[
\frac{(4a+3)(4a+2)}{(5a+5)(2a+3)}
\right]^{a+1}
>\frac74.
\tag{5}
$$

The bracket exceeds one because its numerator minus denominator is
$6a^2-5a-9=6(a-2)^2+19(a-2)+5>0$.
The remaining factor is at least $7/4$. Combining (4) and (5) gives

$$
\frac{\rho_{3a+2,a}}{D_{3a+2,a}}
>\frac23\cdot\frac74=\frac76>1.
\tag{6}
$$

This proves the whole boundary family at once, not a list of parameter checks.

## Two-step growth preserves the inequality

There is an exact nonnegative-walk interpretation of (1). It counts walks with steps $+1,-1$, of length

$$
N=2n-a-1,
$$

starting at height $2a-1$, ending at height $a+2$, and never going below zero. The unrestricted number is $\binom N{n-a+1}$. Reflecting at the first visit to height $-1$ changes the starting height to $-2a-1$; the bad-walk count is

$$
\binom N{n+a+1}=\binom N{n-2a-2},
$$

giving exactly (1).

Append either an up-down loop or a down-up loop to such a walk. Both are valid because the endpoint is positive. The two constructions are disjoint injections into walks of length $N+2$ with the same endpoints. Therefore

$$
\boxed{\rho_{n+1,a}\ge2\rho_{n,a}.}
\tag{7}
$$

On the other hand,

$$
\frac{D_{n+1,a}}{D_{n,a}}
=\frac{2n+3}{2n+2-a}\,
\frac{2n+2}{2n+1-a}
<\frac{36}{25}<2
\qquad(n\ge3a+2).
\tag{8}
$$

Each factor is at most $6/5$ at the lower boundary and decreases with $n$; the first is already strictly smaller. Equations (6)–(8) prove (3) throughout its stated range.

## The stronger actual seed

The original coefficient incidence has projective source dimension $D_{n,a}-1$. Equation (1) and the strict inequality (3) make its projection a proper closed subset of the full coefficient space. Hence for every odd $q\ge3a+1$, $a\ge2$, and any fixed maximal-rank $\beta$ on $\dim W=2q+3$, generic $c$ satisfies

$$
\boxed{
\{b\in\Lambda^{a+1}W:
cb\in\beta^a\Lambda^{q+1-a}W\}=0.
}
\tag{9}
$$

This retains the complete possible boundary primitive. If a $c$-cycle $\alpha$ has $\beta^a\alpha=cb$, equation (9) forces $b=0$, and the actual ambient Lefschetz injection forces $\alpha=0$. Consequently

$$
\boxed{
\beta^a:H_c^{q+1-a}\hookrightarrow H_c^{q+1+a}
\quad\text{for }a\ge2,\ q\ge3a+1.
}
\tag{10}
$$

The accepted first-power seed remains separate. Put

$$
m_3=\left\lfloor\frac{q-1}{3}\right\rfloor.
$$

For each fixed odd $q\ge5$, intersecting the finitely many full coefficient opens gives all powers $1\le a\le m_3$ for one fixed maximal-rank quadratic and generic $c$ in dimension $2q+3$.

The [actual hyperbolic extension](hyperbolic-exterior-extension.md) then propagates the simultaneous seed through

$$
\boxed{
p\ge q+1,\qquad a\ge1,\qquad
p+a\le q+1+m_3,\qquad \dim W=2p+1.
}
\tag{11}
$$

Its three-neighbor lower-power criterion and coefficient degeneration are unchanged. Every genuinely new propagation step has $a\le m_3-1\le h-2$, so it stays within the already proved free band even before using any later edge improvement. All dimensions in (11) remain below the first possible RC failure: $2p+1\le2q+2m_3+1<3q+3$. The necessary quotient concentration is therefore inherited, not assumed from universal RC.

The bound (1) is the exact uniform evaluation minimum, so this particular improvement cannot be continued indefinitely merely by finding a better universal minimum. Near $n/a=2$, its ratio to (2) decays exponentially: the first binomial has exponential rate $(27/4)^a$, while (2) has rate $(256/27)^a$, with ratio $(729/1024)^a$. Reaching powers close to $q/2$ through incidence would therefore require source-stratified rank information or another mechanism. This limitation concerns the sufficient incidence method, not a counterexample to the stronger seed or RC.
