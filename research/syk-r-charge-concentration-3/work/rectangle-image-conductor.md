# Exact normalization image and primitive placement

Date: 2026-10-28. Status: the complete residue-image classification, its smaller-square normal exact sequence, and the resulting primitive-placement criterion below are proved. The descended all-multiplier conductor is not proved zero. The unit entry was reread in full; no finite parameter enumeration or numerical rank computation was used.

The permitted coefficient space in [the restricted Koszul problem](rectangle-conormal-closure.md) is

$$
A_{n-1}=\alpha_{n-1}(S_{n-1})\subset R_{2n-2}.
$$

The [complete-intersection comparison](rectangle-ci-comparison.md) does not preserve this space merely by matching coefficient degree. This note gives an exact description of its complement in every root weight, using a first-order boundary of the actual square map. No tangent-cone quotient is taken.

## The canonical residue test

Fix $n\ge2$ and write

$$
R=\mathbb C[a_0,\ldots,a_n],\qquad
S=\mathbb C[B_0,\ldots,B_{2n}],
\qquad
\alpha(B_r)=b_r=\sum_{i+j=r}a_i a_j.
$$

Let $D=2n-2$. The established [binary-power theorem, Theorem 1.4](https://arxiv.org/html/2602.15175v2#S1.Thmtheorem1.4) says that $\alpha_n:S_n\to R_{2n}$ is an isomorphism and that $\alpha_{n-1}$ is injective. For $f\in R_D$, define

$$
H_f=\alpha_n^{-1}(b_0f),\qquad
\boxed{\pi_n(f)=H_f|_{B_0=0}\in\mathbb C[B_1,\ldots,B_{2n}]_n.}
\tag{1}
$$

Since $b_0=a_0^2$, this gives the exact membership criterion

$$
\boxed{f\in A_{n-1}\quad\Longleftrightarrow\quad\pi_n(f)=0.}
\tag{2}
$$

For if $f=\alpha_{n-1}(K)$, injectivity of $\alpha_n$ gives $H_f=B_0K$. Conversely, if $H_f=B_0K$, apply $\alpha$ and cancel the nonzero polynomial $a_0^2$ to obtain $f=\alpha_{n-1}(K)$.

Put $T=\mathbb C[B_1,\ldots,B_{2n}]$. The image of (1) is exactly

$$
\boxed{\mathcal E_n=\{p\in T_n:\alpha(p)\text{ is divisible by }a_0^2\}.}
\tag{3}
$$

Indeed, $H_f=B_0K+\pi_n(f)$ implies $\alpha(\pi_n(f))=a_0^2(f-\alpha K)$. Conversely, for $p$ in (3), the polynomial

$$
f_p=\alpha(p)/a_0^2\in R_D
\tag{4}
$$

satisfies $H_{f_p}=p$, so $\pi_n(f_p)=p$. Thus (4) gives an explicit section and

$$
\boxed{R_D/A_{n-1}\cong\mathcal E_n.}
\tag{5}
$$

The quotient in (4) is polynomial, not a localization or an unspecified choice of a representative.

## Complete first-jet description

Introduce

$$
v=B_1,\qquad C_j=B_{j+2}\ (0\le j\le2n-2),
\qquad u_j=a_{j+1}\ (0\le j\le n-1).
$$

Let

$$
R^- =\mathbb C[u_0,\ldots,u_{n-1}],\qquad
S^- =\mathbb C[C_0,\ldots,C_{2n-2}],
$$

and let $\alpha^-:S^-\to R^-$ be the actual smaller square map,

$$
\alpha^-(C_j)=d_j=\sum_{r+s=j}u_ru_s,
\qquad I^- =\ker\alpha^-.
$$

At $a_0=0$, the original square coordinates become $B_1=0$ and $B_{j+2}=d_j$. Their first normal derivatives are

$$
\frac12\partial_{a_0}B_1=u_0,
\qquad
\frac12\partial_{a_0}B_{j+2}=u_{j+1}\quad(0\le j\le n-2),
\tag{6}
$$

and zero for the remaining $C_j$ directions.

Every $p\in T_n$ has a unique decomposition

$$
p=J(C)+vK(C)+v^2L(v,C),
\quad J\in S^-_n,\quad K\in S^-_{n-1},\quad L\in T_{n-2}.
\tag{7}
$$

Define the actual normal map on the first smaller-square equation space by

$$
\boxed{
\mathcal N(J)=\sum_{j=0}^{n-2}u_{j+1}\,
\alpha^-_{n-1}\!\left(\partial_{C_j}J\right)
\in R^-_{2n-1},\qquad J\in I^-_n.}
\tag{8}
$$

**Theorem.** The polynomial (7) belongs to $\mathcal E_n$ if and only if

$$
\boxed{J\in I^-_n,\qquad u_0\alpha^-_{n-1}(K)+\mathcal N(J)=0.}
\tag{9}
$$

There is no further condition on $L$.

**Proof.** Divisibility of a polynomial in $a_0$ by $a_0^2$ is equivalent to vanishing of its value and first derivative at $a_0=0$. The value of $\alpha(p)$ is $\alpha^-(J)$. Half its first derivative is exactly $u_0\alpha^-(K)+\mathcal N(J)$ by (6). Terms containing $v^2$ already vanish to order two. These two conditions are both necessary and sufficient, proving the theorem. $\square$

The same binary-power theorem in dimension $n-1$ gives an isomorphism

$$
\alpha^-_{n-1}:S^-_{n-1}\xrightarrow{\sim}R^-_{2n-2}.
$$

This includes $n=2$, where it is the elementary degree-one linear-series map for the square of a binary linear form. Define

$$
W_n=\{J\in I^-_n:u_0\mid\mathcal N(J)\}.
$$

For $J\in W_n$, its only possible correction in (9) is

$$
\boxed{K_J=-(\alpha^-_{n-1})^{-1}\bigl(\mathcal N(J)/u_0\bigr).}
\tag{10}
$$

Consequently the entire normalization defect has the direct decomposition

$$
\boxed{
\mathcal E_n
=v^2T_{n-2}\ \oplus\ \{J+vK_J:J\in W_n\}.}
\tag{11}
$$

This treats every coefficient and every root weight. The smaller-square equation $J$ and its first-order correction $vK_J$ remain correlated. Setting $K_J$ to zero would replace (9) by a stronger and generally different condition.

## Surjectivity of the smaller normal boundary

The description above also determines the rank of the actual normal map modulo $u_0$ without a finite rank computation. Let

$$
\overline{\mathcal N}:I^-_n\longrightarrow
\mathbb C[u_1,\ldots,u_{n-1}]_{2n-1},
\qquad J\longmapsto\mathcal N(J)\bmod u_0.
$$

**Theorem.** For every $n\ge2$, this map is surjective, and

$$
\boxed{
0\longrightarrow W_n\longrightarrow I^-_n
\xrightarrow{\overline{\mathcal N}}
\mathbb C[u_1,\ldots,u_{n-1}]_{2n-1}
\longrightarrow0.}
\tag{12}
$$

**Proof.** The large power-map theorem and (5) give

$$
\dim\mathcal E_n
=\binom{3n-2}{n}-\binom{3n-1}{n-1}
=\binom{3n-2}{n-2}.
$$

The free term in (11) has dimension $\binom{3n-3}{n-2}$. Thus

$$
\dim W_n=\binom{3n-3}{n-3},
\tag{13}
$$

where a binomial coefficient with lower index $-1$ is zero. The smaller power map in degree $n$ is surjective, so

$$
\dim I^-_n
=\binom{3n-2}{n}-\binom{3n-1}{n-1}
=\binom{3n-2}{n-2}.
$$

By definition, the kernel of $\overline{\mathcal N}$ is $W_n$. Its rank is therefore $\binom{3n-3}{n-2}$, which equals the dimension of its displayed target. This proves surjectivity. $\square$

This rank statement is for the exact normal direction (8), including its specified division boundary. It is not a generic-matrix rank assumption and does not identify this map with an ordinary complete-intersection projection.

## An explicit excluded coefficient

The image criterion can exhibit actual failure of primitive placement at the required degree. Uniformly for $n\ge2$,

$$
\boxed{a_0^{2n-3}a_n\notin A_{n-1}.}
\tag{14}
$$

To prove it, use the formal square-root identity on $B_0\ne0$,

$$
\frac{a_n}{a_0}
=[z^n]\left(1+\sum_{j\ge1}\frac{B_j}{B_0}z^j\right)^{1/2}.
$$

Multiplying by $B_0^n$ gives a homogeneous degree-$n$ polynomial

$$
H=\sum_{k=1}^{n}\binom{1/2}{k}B_0^{n-k}
\sum_{j_1+\cdots+j_k=n\atop j_i\ge1}B_{j_1}\cdots B_{j_k}.
$$

Its square substitution is $a_0^{2n-1}a_n=b_0(a_0^{2n-3}a_n)$. Injectivity of $\alpha_n$ therefore identifies it with the unique $H_f$ in (1). Its residue is

$$
\pi_n(a_0^{2n-3}a_n)=\binom{1/2}{n}B_1^n\ne0,
$$

which proves (14). This example concerns the normalization coefficient space itself; it is not claimed to be an entire descended row cycle or an all-multiplier counterexample.

## Literal primitive-placement obstruction

Retain the actual half sequence $b_0,\ldots,b_n$ and the Koszul map $\delta_2$. For a cycle $z_Q$ with coefficient degree $n$, a degree-$n$ multiplier $h$ requires a primitive whose coefficient degree is $D=2n-2$. Suppose first that an ordinary primitive $k_h$ exists:

$$
\delta_2 k_h=h z_Q,\qquad
k_h\in R_D\otimes\Lambda^2E_0.
$$

Let $Z_{2,D}$ be the literal kernel of $\delta_2$ in this coefficient degree. Applying (1) coefficientwise gives the exact criterion

$$
\boxed{
\text{a permitted primitive exists for }h z_Q
\quad\Longleftrightarrow\quad
[\pi_n(k_h)]=0\text{ in }
\frac{\mathcal E_n\otimes\Lambda^2E_0}{\pi_n(Z_{2,D})}.}
\tag{15}
$$

Indeed, two ordinary primitives differ by an element of $Z_{2,D}$. A corrected primitive has every coefficient in $A_{n-1}$ exactly when its residue is zero, by (2). Thus (15) retains all higher Koszul ambiguities rather than testing one arbitrarily selected primitive.

If ordinary primitives exist for every $h\in R_n$, they may be selected linearly in $h$ by a linear splitting. The original all-multiplier condition then requires that the entire resulting map from $R_n$ to the quotient in (15) vanish. Neither a single multiplier nor ordinary exactness on a complete-intersection cone supplies this condition.

For the degree-specific socle test proposed for the restricted module, the same criterion applies to a coefficient-degree-$(2n-1)$ cycle $w$ and each of its linear multiples $a_iw$. Their primitive coefficients again have degree $D$. The residue space in that test is completely described by (9)–(12), but vanishing of those correlated obstruction classes has not been shown to force $w=0$.

## Remaining conductor

Equations (9)–(12) classify the actual normalization image defect in all weights and prove a surjective smaller-square normal boundary. Equation (15) states exactly how that defect enters primitive placement with all corrections retained. The ordinary Koszul homology obstruction remains separate when an ordinary primitive does not yet exist.

No proof currently excludes every descended all-multiplier annihilator, or every critical socle class of the restricted module. The complete-intersection comparison's automatic ordinary boundaries do not resolve (15). No nonzero descended conductor class, full rectangle kernel, or RC counterexample has been constructed.
