# Secondary defect and lower-degree cohomology

Date: 2026-10-25. Author: Lacia.

Status: a general exact sequence and necessary conditions for a persistent secondary defect, awaiting independent review. The source of a generic secondary radical is itself an odd form of degree four lower. Retaining its actual cohomology gives a new descent constraint. This does not prove minimality of the secondary kernel or RC.

The [unit entry](../ENTRY.md) governs this exploration. No finite exterior instance, enumeration, or numerical rank calculation is used. The interval estimate below is a uniform binomial inequality, not a collection of exterior rank checks.

## Setup

Let $q\ge7$ be odd, let $N=3q-3$, and put $E=\Lambda W$ for $\dim W=N$. Take an actual even form $H\in E^{q-5}$ whose middle multiplication is an isomorphism

$$
H:E^{q+1}\xrightarrow{\sim}E^{2q-4}.
$$

For $\eta\in E^q$, use the [secondary operator](secondary-kernel-incidence.md)

$$
K_{\eta,H}=\eta H^{-1}\eta:E^{q-4}\longrightarrow E^{2q+1}.
$$

Work on the nonempty open where this operator has maximum rank in the full actual $(\eta,H)$ family. Write $h=\dim\ker K_{\eta,H}$ on that open. Every radical source $c$ gives $d=H^{-1}\eta c$ with

$$
Hd=\eta c,\qquad \eta d=0,\qquad cd=0,\qquad d^2=0.
\tag{1}
$$

The last two identities require the generic constant-rank hypothesis and full variation of $H$. They are established in the earlier note. Set

$$
\begin{gathered}
M=\binom Nq,\qquad P=\binom N{q-5},\\
A=\binom N{q+1},\qquad B=\binom N{q-4},\qquad F=\binom N4.
\end{gathered}
\tag{2}
$$

The forced sources $HW$ give $h\ge N$. No nonboundary or genericity hypothesis is imposed on an individual nonzero $c$.

## Actual coefficient slice

For a radical pair $(c,d)$, define the linear coefficient map

$$
\Sigma_{c,d}:E^q\oplus E^{q-5}\longrightarrow E^{2q+1}\oplus E^{2q-4},
\qquad
(\theta,\Phi)\longmapsto(\theta d,\theta c-\Phi d).
\tag{3}
$$

The [second-variation constraint](secondary-kernel-second-variation.md#coefficient-syzygy-bound) on the generic radical is

$$
\operatorname{rank}\Sigma_{c,d}
\le\left\lfloor\frac{A+B-h}{2}\right\rfloor.
\tag{4}
$$

Here is the linear-algebra mechanism. On $U=E^{q-4}\oplus E^{q+1}$ consider the actual symmetric bilinear pencil whose quadratic form is

$$
Q_{\eta,H}(c,d)=2\int\eta c d-\int H d^2.
$$

Its radical consists exactly of the pairs satisfying the first two equations in (1). The middle isomorphism identifies that radical with $\ker K_{\eta,H}$, so the induced symmetric form on the quotient by the radical is nondegenerate of dimension $A+B-h$.

For a fixed radical vector $u=(c,d)$, a coefficient direction sends $u$ to a covector annihilating the radical. Differentiate local radical sections in two arbitrary coefficient directions. The second derivative of their identically zero quadratic pairing says that the two resulting covectors pair to zero under the inverse form on that quotient. Thus the full space of coefficient-direction covectors is totally isotropic. Its dimension is at most half the quotient dimension. Exterior duality identifies its dimension with the rank of (3), proving (4). This uses the actual linear pencil; its coefficient entries have not been replaced by independent matrix variables.

Consequently

$$
\dim\ker\Sigma_{c,d}\ge\Delta_q+\frac h2,
\qquad
\Delta_q:=M+P-\frac{A+B}{2}
=\frac{5(M-B)}{2(q+1)}
=\frac{25(3q-2)}{8(4q^2-1)}M.
\tag{5}
$$

These are real-valued lower bounds on integer dimensions; ceilings can be added. The identities follow from

$$
\frac AM=2-\frac5{q+1},\qquad
\frac BM=\frac{(q-2)(q-3)}{4(4q^2-1)},\qquad
\frac PB=\frac{q-4}{2(q+1)}.
$$

In particular $\Delta_q\sim75M/(32q)$. The coefficient slice must have a large kernel, not merely contain its given point $(\eta,H)$.

## Exact descent through the source form

The following construction applies to any $c\in E^{q-4}$ and $d\in E^{q+1}$ with $cd=0$, independently of their origin in (1). Since $q-4$ is odd, multiplication by $c$ is a differential. Denote its actual cohomology by

$$
H_c=\operatorname{Ann}(c)/(c).
$$

Every $\Phi d$ is a $c$-cycle. Define

$$
J_d:E^{q-5}\longrightarrow H_c^{2q-4},
\qquad \Phi\longmapsto[\Phi d].
\tag{6}
$$

If $\Phi\in\ker J_d$, choose $\theta\in E^q$ satisfying

$$
\theta c=\Phi d.
\tag{7}
$$

The choice of $\theta$ is unique modulo $\operatorname{Ann}(c)^q$. Hence there is a well-defined linear secondary map

$$
\mathcal S_d:\ker J_d\longrightarrow
E^{2q+1}/\bigl(d\operatorname{Ann}(c)^q\bigr),
\qquad \Phi\longmapsto[d\theta].
\tag{8}
$$

**Exact sequence.** Projection to $\Phi$ gives

$$
0\longrightarrow
\operatorname{Ann}(c)^q\cap\operatorname{Ann}(d)^q
\longrightarrow\ker\Sigma_{c,d}
\longrightarrow\ker\mathcal S_d
\longrightarrow0.
\tag{9}
$$

Indeed, a pair in the coefficient kernel satisfies (7) and $d\theta=0$, so its projection lies in $\ker\mathcal S_d$. Conversely, if the class in (8) vanishes, a change of $\theta$ by an element of $\operatorname{Ann}(c)^q$ makes $d\theta=0$. The fiber at $\Phi=0$ is exactly the intersection displayed on the left. This proves both surjectivity and the stated kernel. In particular, actual integrability and its remaining secondary equation are both retained.

Now suppose the lower-degree form has the specific exactness property

$$
H_c^q=0.
\tag{10}
$$

Then $\operatorname{Ann}(c)^q=cE^4$, and $cd=0$ implies $d\operatorname{Ann}(c)^q=0$. The target of (8) is therefore the literal exterior space $E^{2q+1}$, and (9) becomes

$$
0\longrightarrow cE^4\longrightarrow\ker\Sigma_{c,d}
\longrightarrow\ker\mathcal S_d\longrightarrow0.
\tag{11}
$$

Combining (5), (11), and $\dim cE^4\le F$ gives the necessary condition

$$
\boxed{\quad
\dim\ker J_d\ \ge\ \dim\ker\mathcal S_d
\ \ge\ \Delta_q+\frac h2-F.
\quad}
\tag{12}
$$

Thus even when the source has the expected lower-degree exactness, the output must have many annihilating multipliers in its actual $c$-cohomology. As $q\to\infty$,

$$
\frac{\Delta_q}{P}
=\frac{25(q+1)(3q-2)}{(q-2)(q-3)(q-4)}
\sim\frac{75}{q},
\qquad \frac FP\longrightarrow0.
\tag{13}
$$

No assertion that $c$ or $d$ is generic in its own coefficient space is used or implied.

## A uniform source obstruction

**Theorem.** For every odd $7\le q\le83$, at a generic constant-rank point of the full $(\eta,H)$ family, every nonzero $c\in\ker K_{\eta,H}$ satisfies

$$
\boxed{H_c^q\ne0.}
\tag{14}
$$

This includes the forced sources in $HW$. It constrains any extra source and every representative obtained by adding a forced source.

If (10) held, then (11) and $\dim\ker\mathcal S_d\le P$ would give $\dim\ker\Sigma_{c,d}\le F+P$. In contrast, (5) gives a strictly larger number throughout the stated interval, because

$$
M-\frac{A+B}{2}>F.
\tag{15}
$$

For a uniform proof of (15), put $\varepsilon_q=(M-(A+B)/2)/M$. Since $B/M<1/16$,

$$
\varepsilon_q>\frac5{2(q+1)}-\frac1{32}.
$$

For $7\le q\le15$, this is at least $1/8$, while binomial unimodality gives

$$
\frac MF\ge\frac{\binom N7}{\binom N4}
=\frac{(N-4)(N-5)(N-6)}{210}
\ge\frac{14\cdot13\cdot12}{210}>8.
$$

For $17\le q\le41$, one has $\varepsilon_q>19/672>1/36$, and the same ratio is at least $44\cdot43\cdot42/210>36$.

Finally, for $43\le q\le83$, the exact expression is

$$
\varepsilon_q=
\frac{-q^3+84q^2-q-26}{8(q+1)(4q^2-1)}.
$$

Its numerator is at least $q^2-q-26>q^2/2$, so $\varepsilon_q>1/[64(q+1)]\ge1/5376$. Meanwhile $N\ge126$ gives $M/F\ge122\cdot121\cdot120/210>5376$. This completes (15) on the entire odd interval and proves (14).

## General shifted middle family

The same descent works uniformly when the gap between the two odd coefficient degrees is any positive even integer. Let $q,r$ be odd with $3\le r\le q$, put

$$
N=2q+r+1,\qquad
\eta\in E^q,\quad H\in E^{r-1},\quad
c\in E^r,\quad d\in E^{q+1},
$$

and require $H:E^{q+1}\to E^{q+r}$ to be an isomorphism. A symplectic power witnesses this nonempty condition. The generic radical again satisfies $Hd=\eta c$, $\eta d=cd=d^2=0$. Put $M=\binom Nq$, $B=\binom Nr$, and let $h$ be its generic radical dimension. The same coefficient slice now has domain $E^q\oplus E^{r-1}$, and its kernel satisfies

$$
\dim\ker\Sigma_{c,d}\ge
\frac{(q+1-r)(M-B)}{2(q+1)}+\frac h2.
\tag{16}
$$

Indeed $\binom N{q+1}/M=1+r/(q+1)$ and $\binom N{r-1}/B=r/[2(q+1)]$, so this is exactly the same dimension difference as in (5).

The exact sequence (9) replaces $cE^4$ by $cE^{q-r}$ and uses the actual multiplier map

$$
J_d:E^{r-1}\longrightarrow H_c^{q+r}.
$$

If $H_c^q=0$, it follows that

$$
\dim\ker J_d\ge
\frac{(q+1-r)(M-B)}{2(q+1)}+\frac h2-\dim(cE^{q-r}).
\tag{17}
$$

For $r<q$ the first term is positive. At $r=q$, corresponding to the bottom middle map on the accepted $N=3q+1$ seed, it vanishes exactly. That source also has the incoming forced line $\mathbb C\eta$, with output zero; the comparison here concerns the coefficient-kernel margin, not a claim that $HW$ is the whole forced kernel in that case. Thus the large margin of the shifted families does not persist unchanged at that seed. The cohomological target in every case is precisely one step below the RC window, since $N-r=2q+1$.

## Relation to RC

Write $r=q-4$. The source $c$ has interaction degree $r$ on $N=3r+9$ variables. Its degree $q=r+4$ lies strictly below the closed RC window, since

$$
2q=2r+8<N-r=2r+9.
$$

Thus (14) places every persistent source in the corresponding lower-degree nonconcentration locus. This does not refute RC for interaction degree $r$: these sources are coefficient-dependent special forms, and the locus may still be proper. Nor does knowing generic RC for degree $r$ automatically exclude a radical whose sources all lie in that exceptional locus.

More precisely, write $\mathcal B_{r,q}=\{c\in E^r:H_c^q\ne0\}$, a closed cone by semicontinuity. For $7\le q\le83$, the entire linear space $\ker K_{\eta,H}$ lies in this cone and contains $HW$. Thus every translate $c+HW$ through a persistent radical source remains in $\mathcal B_{r,q}$. Controlling linear spaces in this lower-degree bad locus that contain the moving $N$-plane $HW$ is a concrete stronger target than testing whether one source is exceptional. No maximality theorem for those linear spaces is proved here.

For larger $q$, the exact descent (9) remains valid, and (12) remains a necessary condition whenever (10) holds. A productive continuation must control either the lower-degree exceptional locus containing the source space, or the actual multiplier kernel and secondary map in (6)–(8). Replacing them by arbitrary matrices would lose the constraint being studied.
