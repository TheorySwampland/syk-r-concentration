# Incidence tangent and cubic obstruction at the even seed

Date: 2026-10-25. Author: Lacia. Status: direct analytical deduction, awaiting independent review. The unit entry was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used.

The full primitive derivative from [the saturation note](seed-radical-saturated-primitive-action-20261025.md) measures an exact coefficient-fiber codimension. At a general incidence point, a large part of the degree-$q$ annihilator is in the radical of its own triple-product tensor. In particular, derivative rank at most two forces the entire annihilator to have zero cube. The zero-derivative branch has a coefficient fiber open in the whole annihilator, strengthening the earlier leaf restricted to $W_a$.

## Generic incidence

Let $q\ge3$ be odd, $N=3q+1$, $p=q+1$, and $E=\Lambda V$. On the accepted full coefficient open $\mathcal U\subseteq E_q$, assume

\[
\ker(\beta:E_q\to E_{2q})=\mathbb C\beta,
\]

and shrink so that the raw product radical

\[
\mathcal R_\beta
=\{a\in\operatorname{Ann}(\beta)^p:
a\operatorname{Ann}(\beta)^p=0\}
\]

is a vector bundle of rank $d$. It contains $\beta V$. Form its total incidence space

\[
\mathcal I=\{(\beta,a):\beta\in\mathcal U, a\in\mathcal R_\beta\},
\qquad
X=\overline{\operatorname{pr}_a(\mathcal I)}\subseteq E_p.
\tag{1}
\]

The base is irreducible, so $\mathcal I$ and $X$ are irreducible. All assertions below about tangent rank and fiber dimension are made at a general point $(\beta,a)$: choose the locus where $X$ is smooth, the projection has its generic differential rank, and multiplication by $a$ has constant rank along the corresponding open of $X$. These are generic algebraic-incidence hypotheses, not assumptions about an isolated exceptional radical vector.

Write

\[
M=\binom Nq,
\quad K=\operatorname{Ann}(a)^q,
\quad k=\dim K,
\quad r=r_q(a)=M-k,
\quad T=T_aX.
\tag{2}
\]

The canonical full derivative map of the saturation note is

\[
G_a:K/\mathbb C\beta\longrightarrow
H_\beta^p/R_\beta,
\qquad s=\operatorname{rank}G_a.
\tag{3}
\]

## Exact differential rank

**Theorem.** At a general pair as above,

\[
\boxed{\qquad
\dim T=r+d+s,
\qquad
\dim F_a=k-s,
\qquad}
\tag{4}
\]

where $F_a$ denotes a general component of the coefficient fiber with $a$ fixed. Its linear span $L=\langle F_a\rangle$ satisfies

\[
\boxed{\qquad
L\subseteq K,
\quad\dim L\ge k-s,
\quad VL\subseteq T.
\qquad}
\tag{5}
\]

**Proof.** Extend $a$ to a local section of the raw-radical bundle, and denote its derivative by $D_a:E_q\to E_p$. The image of the differential of $\operatorname{pr}_a$ is

\[
T=D_a(E_q)+\mathcal R_\beta.
\tag{6}
\]

Differentiating $\beta a=0$ gives

\[
\beta D_a(\eta)=-\eta a.
\tag{7}
\]

Hence multiplication by $\beta$ maps $T$ onto $aE_q$, with image dimension $r$. Its kernel inside $T$ is

\[
\mathcal R_\beta+D_a(K).
\]

Modulo $\mathcal R_\beta$, the latter has dimension $s$ by the definition of $G_a$. This proves the first formula in (4). Since $\dim\mathcal I=M+d$, generic fiber dimension gives

\[
\dim F_a=M+d-(r+d+s)=k-s.
\]

Every coefficient $\gamma\in F_a$ satisfies $a\gamma=0$, so $F_a\subseteq K$. Also the inclusion $\gamma V\subseteq\mathcal R_\gamma$ supplies vertical tangent directions in the incidence at $(\gamma,a)$; their images lie in the fixed tangent space $T_aX$. Thus $\gamma V\subseteq T$ on the good fiber locus. Taking linear spans proves (5). $\square$

In particular, if $s=0$ at a general incidence point, then $F_a$ has dimension $k$ inside the $k$-dimensional vector space $K$. Its constructible image therefore contains a nonempty open subset of $K$. For this general $a$, every coefficient in that open retains $a$ as an actual raw radical vector. This conclusion concerns the generic zero-rank branch; it is stronger than, and has a stronger generic-incidence hypothesis than, the pointwise leaf $\beta+W_a$ in the saturation note.

## Cubic radical

The multiplication map by $a$ is an alternating form on $E_q$ under top-wedge duality: its two degree-$q$ inputs are odd. Its radical is $K$. Constancy of its rank along the chosen open of $X$ implies

\[
\boxed{\qquad T K^2=0\quad\text{in }E_N.\qquad}
\tag{8}
\]

For a direct proof, take $\dot a\in T$ and extend any $Q\in K$ to a local kernel section along a curve representing $\dot a$. Differentiating $aQ=0$ gives

\[
\dot a Q+a\dot Q=0.
\]

Multiply by any $Q'\in K$. The second term vanishes because $aQ'=0$, proving (8). This is the actual constant-rank tangent equation for multiplication by $a$.

Combining (5) and (8) gives $VLK^2=0$. The product $LK^2$ has degree $3q=N-1$, and multiplication by all vectors detects every form of this degree. Therefore

\[
\boxed{\qquad LK^2=0\quad\text{literally in }E_{3q}.\qquad}
\tag{9}
\]

Define the triple-product radical

\[
Z_a=\{u\in K:uK^2=0\}.
\tag{10}
\]

Equations (5) and (9) show

\[
\boxed{\qquad
L\subseteq Z_a,
\qquad \operatorname{codim}_K Z_a\le s.
\qquad}
\tag{11}
\]

Because $q$ is odd, the triple product is alternating. It factors through the actual quotient by (10):

\[
\Lambda^3(K/Z_a)\longrightarrow E_{3q}.
\]

Consequently,

\[
\boxed{\qquad
\dim(K^3)\le\binom{s}{3},
\qquad
s\le2\ \Longrightarrow\ K^3=0.
\qquad}
\tag{12}
\]

Here the binomial is interpreted as zero for $s<3$. Thus a nonzero triple-product image forces derivative rank at least three; more generally its dimension forces the corresponding lower bound through (12). This is an actual exterior-product obstruction, not an arbitrary symmetric-pencil example. The target has degree $N-1$, so the vanishing is not automatic from the ambient dimension.

For the zero-rank branch, (11) gives $Z_a=K$ directly. The low-rank extension in (12) also treats ranks one and two without claiming that their coefficient fibers fill $K$.

## Coefficient reconstruction

There is a simple exact reconstruction which may be useful in controlling the family of possible raw radicals:

\[
\boxed{\qquad
\operatorname{Ann}(\mathcal R_\beta)^j=0\quad(0\le j<q),
\qquad
\operatorname{Ann}(\mathcal R_\beta)^q=\mathbb C\beta.
\qquad}
\tag{13}
\]

Indeed, if $u\mathcal R_\beta=0$, then $u\beta V=0$. For $\deg u\le q$, the form $u\beta$ has degree at most $2q<N$, so annihilation by every vector forces $u\beta=0$. The accepted lower gap and degree-$q$ exactness yield (13). Conversely, $\beta$ annihilates the raw radical by definition. In particular the projective coefficient is recovered from the raw-radical subspace. This does not supply a dimension bound for the moduli of such subspaces.

## Quantitative consequence

The strongest raw-radical estimate in this batch is proved in [the cross-annihilation and shadow note](seed-radical-cross-annihilation-bound-20261025.md). Let $x_q$ be the unique real solution of

\[
\binom{x_q}{q+1}=M-1,
\qquad B_q=\binom{x_q}{2q}.
\]

Then

\[
d\le B_q,
\qquad
\dim R_\beta\le B_q-N.
\tag{14}
\]

The reason the Lovász–Kruskal–Katona theorem applies is the actual product inclusion $\mathcal R_\beta E_{q-1}\subseteq\beta E_q$, whose right side has dimension $M-1$. A joint exterior degeneration preserves that closed inclusion; complementing its monomial support converts the upper shadow into the lower shadow of a family of $2q$-sets. This application does not require a common-factor condition to survive degeneration. The cited note retains the proof and verified primary source. The earlier [exterior Hilton–Milner estimate](seed-radical-hilton-milner-bound-20261025.md) remains a separate valid bound.

Exterior shadow growth gives $\dim(VL)\ge\alpha\dim L$, where $\alpha=(2q+1)/(q+1)$. Therefore (4)–(5) imply

\[
\alpha(k-s)\le M-k+d+s,
\]

and hence the strongest resulting coupled estimate is

\[
\boxed{
k-s\le\frac{q+1}{3q+2}(M+B_q),
\qquad
r_q(a)+s\ge
\frac{(2q+1)M-(q+1)B_q}{3q+2}.
}
\tag{15}
\]

Writing

\[
\tau=2^{-\log 2/\log(3/2)},
\]

the shadow note proves $B_q/M\to\tau$. Consequently

\[
\limsup\frac{k-s}{M}\le\frac{1+\tau}{3},
\qquad
\liminf\frac{r_q(a)+s}{M}\ge\frac{2-\tau}{3}.
\tag{16}
\]

These are generic incidence estimates for every value of $s$, not only the zero-image branch. For bounded $s$, they bound $\dim K/M$ asymptotically by $(1+\tau)/3$. The conclusion that the coefficient fiber is open in the entire $K$ still requires $s=0$, and the conclusion $K^3=0$ established above requires $s\le2$.

When $s\le2$, the separate [matching-bound note](cube-zero-exterior-matching-bound-20261025.md) also applies by (12). The stronger estimate (15) uses the additional actual radical-incidence structure; it does not prove a stronger matching theorem for arbitrary cube-zero subspaces. None of these estimates eliminates the generic zero-rank branch or bounds the common primary radical on the polynomial scale required by the existing extension criterion. The new information is the exact fiber codimension, the cubic obstruction-rank condition, the coefficient reconstruction, and the coupled rank lower bound (15).
