# Two-point quadratic ideals have no critical body annihilator

Date: 2026-10-28. Status: the actual body annihilator theorem below is proved for every $h\ge2$. Independent review pending. Classification of auxiliary coefficient pencils remains a separate task.

Keep $r=h+1$, $Z=E_{2r}\otimes H$, and the actual ternary action
$S=\operatorname{Sym}(\operatorname{Sym}^2H)\to\Lambda Z$.
The source below is $\Lambda^{2h}Z=\Lambda^{2r-2}Z$. This note supplies a body constraint for the low coefficient-span analysis; it does not replace the auxiliary compound by generic matrices.

## Statement

Let $\Gamma\subset\mathbb P(S_1^*)$ be any zero-dimensional scheme of length two, including a nonreduced tangent scheme, and write $I_{\Gamma,2}\subset S_2$ for its four-dimensional quadratic ideal piece. Then

$$
\boxed{
\{\alpha\in\Lambda^{2r-2}Z:
f(B)\alpha=0\ \text{for every }f\in I_{\Gamma,2}\}=0.}
\tag{1}
$$

The argument treats the actual body forms and their graded action.

## A tangent scheme

Suppose $\Gamma$ is supported at p, with any nonzero projective tangent direction. Every linear form L vanishing at p has

$$
L^2|_\Gamma=0:
$$

its value is zero and its directional derivative is $2L(p)\,dL=0$. Thus $L^2\in I_{\Gamma,2}$ for the entire two-dimensional plane of linear forms vanishing at p.

The singular two-forms in the actual body three-space form a nonsingular projective conic. It contains no projective line, so that plane contains a nonsingular body form L. Its square is the Hard-Lefschetz isomorphism

$$
L^2:\Lambda^{2r-2}Z\xrightarrow{\sim}\Lambda^{2r+2}Z.
$$

Hence any $\alpha$ satisfying (1) is zero in the tangent case.

## Two distinct points and the first linear consequence

Now let $\Gamma=\{p,q\}$ with $p\ne q$, and let L be the equation of their joining line. Then $L S_1\subset I_{\Gamma,2}$. An annihilated source therefore satisfies

$$
\mathfrak m(L\alpha)=0.
\tag{2}
$$

The full actual body decomposition is level channel by channel. A channel meeting source degree $2r-2$ has bottom at most $2r-2$, hence its sole socle has physical degree at least
$4r-(2r-2)=2r+2$.
The vector $L\alpha$ in (2) has degree $2r$, so it cannot be a socle vector in any channel already present in the source. Consequently

$$
\boxed{L\alpha=0.}
\tag{3}
$$

This uses the source channels and the actual body level structure from [the body resolution](spin-body-tor.md); the new middle primitive channel, which begins in degree $2r$, is not silently added.

If L is nonsingular as a body form, its wedge map is injective below the middle degree, and (3) proves $\alpha=0$.

## The singular joining line

It remains to consider a singular L. A fixed binary coordinate change makes it $B_+$. Write

$$
Z=A\oplus C,\qquad
A=E\otimes a,\quad C=E\otimes b,\qquad
\dim A=\dim C=2r.
$$

The form $B_+$ is symplectic on A and zero on C; $B_-$ is symplectic on C; $B_0$ has bidegree $(1,1)$ and is symplectic on Z.

Decompose $\alpha=\sum_{a+b=2r-2}\alpha_{a,b}$ by these two exterior degrees. Since wedge multiplication by $B_+$ is injective on $\Lambda^aA$ for $a<r$, equation (3) implies

$$
\boxed{a\ge r,\qquad b\le r-2
\quad\text{on every nonzero component of }\alpha.}
\tag{4}
$$

Modulo the joining-line variable, the remaining quadratic equation of the two distinct points is a binary quadratic with distinct factors. Thus $I_{\Gamma,2}$ contains, modulo $B_+S_1$, an operator

$$
Q=(a_0B_0+b_0B_-)(c_0B_0+d_0B_-),
\qquad a_0d_0-b_0c_0\ne0.
\tag{5}
$$

Terms in $B_+S_1$ already kill $\alpha$, so $Q\alpha=0$.

If $a_0c_0\ne0$, normalize by the actual isomorphism
$M=B_0^2:\Lambda^{2r-2}Z\to\Lambda^{2r+2}Z$.
The endomorphisms

$$
M^{-1}B_0B_-,\qquad M^{-1}B_-^2
$$

strictly lower the finite A-minus-C weight by two and four respectively. Their indicated linear combination is therefore nilpotent, regardless of whether these compressed endomorphisms commute. Hence

$$
M^{-1}Q=a_0c_0 I+\text{a nilpotent weight-lowering map}
$$

is invertible. This proves $\alpha=0$ in that case.

If $a_0c_0=0$, the distinct-factor condition in (5) says that exactly one factor is a multiple of $B_-$. After a nonzero rescaling,

$$
Q=B_-B_0+tB_-^2.
\tag{6}
$$

Choose the smallest C degree b occurring in a nonzero component of $\alpha$. The output of C degree $b+3$ in $Q\alpha$ is exactly $B_-B_0\alpha_{2r-2-b,b}$; the $B_-^2$ term could contribute there only from source C degree $b-1$, which is absent.

The map $B_0$ is injective on source total degree $2r-2$. Its output on this component has C degree $b+1\le r-1$, by (4), and wedge multiplication by $B_-$ is injective in that C degree. Therefore $B_-B_0$ is injective on the selected component. Its output cannot vanish, contradicting $Q\alpha=0$.

This proves (1) also for the singular joining line. No individual singular body form was inverted.

## Actual auxiliary consequence

For a constant auxiliary bivector $A_0\in\Lambda^2U$, let $W_{A_0}\subset S_2$ be the correlated scalar coefficient span of
$\Lambda^2\Omega(x)(A_0)$.
A rank-one raw tensor $A_0\otimes\alpha$ in the ordinary second-compound kernel satisfies
$W_{A_0}\alpha=0$.

Whenever an actual auxiliary analysis gives

$$
W_{A_0}=I_{\Gamma,2}
$$

for a length-two scheme, theorem (1) excludes that tensor completely. The conclusion covers both secant and tangent schemes, including the singular-body joining-line case.

The theorem does not assert that every four-dimensional auxiliary span has this form. It is an exact body input for that structured classification. The remaining smaller spans, other quadratic pencils, and higher coefficient-flattening ranks are not addressed.

No finite physical instance, numerical rank calculation, independent re-review, RESULT edit, or commit was used.
