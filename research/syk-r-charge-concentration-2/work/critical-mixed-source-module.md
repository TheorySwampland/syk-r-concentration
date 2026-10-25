# Critical mixed source module

Date: 2026-10-25. Author: Lacia research team. Status: a uniform mixed-rank theorem inside the actual critical kernel, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used.

The [primitive mixed calculation](primitive-mixed-coefficient-family.md) supplies coefficient ranks for individual highest-weight sources. This note extends those ranks to every nonzero vector in an entire linear source module. All coefficient directions used in the estimate lie in the actual kernel $\ker D_a$, uniformly over that module. Thus the estimate concerns the mixed rank appearing in the [joint repair criterion](joint-critical-normal-quadric.md), rather than the unrestricted mixed operator.

## Statement

Let $p\ge3$, choose $0\le h\le p-1$, and put $t=p-h\ge1$. Let $U=V\oplus Y$ be symplectic, with $Y=V^*$ and

$$
\dim V=3p+5,
\qquad L=\sum_i x_i y_i.
\tag{1}
$$

Split the Darboux index set into $A,B,D$ with

$$
|A|=t+1,
\qquad |B|=2p+4,
\qquad |D|=h.
\tag{2}
$$

Write $X_B=\langle x_i:i\in B\rangle$ and similarly for the other blocks. Fix the pure coefficient

$$
\beta=y_B\in\Lambda^{2p+4}Y.
\tag{3}
$$

Consider the whole linear source space

$$
S=L^h x_A\Lambda^{t-1}X_B
\subseteq\Lambda^{2p}U/\mathbb CL^p,
\qquad
f=\dim S=\binom{2p+4}{t-1}.
\tag{4}
$$

The map in (4) is injective. Every nonzero source in it has Lefschetz height exactly $t$, and has Lagrangian thickness exactly $h$: its primitive factor $x_A b$ is nonzero and lies in a Lagrangian, while $h$ contractions of $L^hx_Ab$ are nonzero.

Use the actual row $R_\delta(a)$, the dual Gram $D_a$, the even Gram $G_\delta$, and

$$
N_{a,\beta}(\gamma)=\gamma R_\beta(a)+\beta R_\gamma(a)
\tag{5}
$$

as in the cited notes. For $1\le k\le t$, define a fixed coefficient space

$$
\Gamma_k=
\Lambda^{p+h+5-k}X_B
\otimes\Lambda^{t-1}Y_B
\otimes\Lambda^kY_A
\subseteq\Lambda^{2p+4}U.
\tag{6}
$$

**Uniform critical mixed-rank theorem.** For every nonzero $a\in S$,

$$
\boxed{
D_a\beta=0,
\qquad G_\beta a=0,
\qquad \Gamma_k\subseteq\ker D_a
\quad(1\le k\le t).
}
\tag{7}
$$

For every $1\le K\le t$, put

$$
\Gamma_{\le K}=\bigoplus_{k=1}^K\Gamma_k,
\qquad
M_{p,h,K}=
\sum_{k=1}^K
\binom{p+h+5}{k}\binom{t+1}{k}.
\tag{8}
$$

Then the actual mixed map satisfies

$$
\boxed{
\operatorname{rank}\bigl(N_{a,\beta}|_{\Gamma_{\le K}}\bigr)
\ge M_{p,h,K},
\qquad
\operatorname{rank}\bigl(N_{a,\beta}|_{\ker D_a}\bigr)
\ge M_{p,h,K}.
}
\tag{9}
$$

These bounds are uniform over every nonzero vector of the source module, including nondecomposable vectors. They do not assume that $a$ is generic in $S$.

## The common critical coefficient

For $b\in\Lambda^{t-1}X_B$, let $\iota_b\beta$ be contraction of the volume $\beta$ by $b$. Up to one nonzero scalar depending only on conventions,

$$
\boxed{
R_\beta(L^hx_Ab)
=\frac{h!}{(p-1)!}\,x_A\iota_b\beta.
}
\tag{10}
$$

The right side has degree $2p+6$ and is primitive: it has only $x$ factors on $A$, only $y$ factors on $B$, and no factors on $D$.

To verify (10), first take $b=x_H$ for a $(t-1)$-subset $H\subset B$, and put $C=B\setminus H$. In the product $L^hx_Ax_H\beta$, every term of $L$ outside $D$ vanishes because it repeats either an $x$ in $x_A$ or a $y$ in $\beta$. The surviving $L_D^h$ contributes $h!$. Conversely, in $L^{p-1}(x_Ay_C)$ the only surviving pairs are $H\cup D$, a set of size $p-1$, so the coefficient is $(p-1)!$. This proves (10) on a basis, with the contraction convention accounting for its ordering signs.

Contraction against the volume of $B$ is an isomorphism on the indicated degree. Consequently (10) proves injectivity in (4) and nonvanishing of the output for every nonzero source.

Both $a$ and its output in (10) contain $x_A$, so $aR_\beta(a)=0$. Also the output contains a nonzero-degree exterior form on $Y_B$, so $\beta R_\beta(a)=0$. These are exactly the first two identities in (7), with the same coefficient $\beta$.

## Critical coefficient directions

Every coefficient in (6) has no $X_A$ factors and has exactly $k$ $Y_A$ factors. Decompose it into components indexed by a $k$-subset $K_A\subset A$. Since $k\le t<|A|$, there is an index $i\in A\setminus K_A$.

The product of such a coefficient with $a=L^hx_Ab$ has $x_i$ as an unpaired factor: it contains $x_i$ and no $y_i$. The primitive projector and the inverse along the Lefschetz string preserve this property. This follows either from the pairwise wedge and contraction formulas, or from the diagonal symplectic torus weight $+1$ at index $i$.

Therefore every term of $R_\gamma(a)$ has at least one $x_A$ factor. Multiplication by $a$, which contains all of $x_A$, gives

$$
aR_\gamma(a)=0
\qquad(\gamma\in\Gamma_k).
\tag{11}
$$

The exterior adjoint identity $D_a\gamma=aR_\gamma(a)$ proves the final inclusion in (7). This is why the upper bound $k\le t$ matters. At $k=t+1$, all $A$ indices can be paired, and the preceding critical-kernel argument no longer applies.

## Uniform rank over the source module

For a decomposable basis source $b=x_H$, the earlier mixed calculation uses coefficients

$$
\gamma_{J,K_A}=x_Jy_Hy_{K_A},
\quad
J\subset B\setminus H,
\quad |J|=p+h+5-k,
\quad |K_A|=k.
\tag{12}
$$

They belong to $\Gamma_k$. The selected output coefficient has nonzero relative scalar

$$
1+(-1)^{t+1}\frac{(h+1)_k}{(p+1)_k},
\tag{13}
$$

whose two mixed terms were both computed in the cited note. The fraction is strictly between zero and one for $k\ge1$. This gives

$$
\binom{p+h+5}{k}\binom{t+1}{k}
\tag{14}
$$

independent images for that block.

The selected images for different $k$ are also independent. Their diagonal torus weight on $A$ is $+1$ on $A\setminus K_A$ and zero on $K_A$. Thus distinct subsets $K_A$, including subsets of different sizes, give different weights. Within one $K_A$, the different sets $J$ give the independent images already counted in (14). Summing over $k$ proves (9) at the basis source.

Now let $b$ be arbitrary and nonzero. The group $\mathrm{GL}(X_B)$ acts symplectically on $X_B\oplus Y_B$, preserves $L$, fixes $x_A$, and preserves every space $\Gamma_k$. It scales $\beta$ by a nonzero determinant character. Hence the rank in (9) is constant along its projective orbit on $\Lambda^{t-1}X_B$.

Choose a nonzero coordinate $b_H$ of $b$. Scale the basis vectors of $X_B$ outside $H$ by a parameter $s$, leaving those in $H$ fixed. As $s\to0$, the projective source tends to $[x_H]$: among the monomials of degree $t-1$, only $x_H$ has no index outside $H$. Matrix rank cannot increase under this specialization. Therefore the rank at $b$ is at least the rank just proved at $x_H$. This proves the uniform theorem without assuming decomposability or genericity.

## An actual joint coefficient pencil

Suppose in addition that

$$
2K<h+6.
\tag{15}
$$

Every coefficient in $\Gamma_{\le K}$ has $V$-degree at least $p+h+5-K$. Consequently the affine-tail theorem applies to the whole source space $S\subset\mathscr F_h(V)$:

$$
\gamma R_\gamma(a)=0
\quad(a\in S,\ \gamma\in\Gamma_{\le K}).
\tag{16}
$$

For the actual coefficient $\delta=\beta+\gamma$, the critical equation holds identically for all sources in $S$, while the radical equation is exactly linear in $\gamma$:

$$
\boxed{
D_a\delta=0,
\qquad
G_\delta a=0
\Longleftrightarrow
N_{a,\beta}(\gamma)=0
\quad(a\in S).
}
\tag{17}
$$

For every fixed projective nonzero source, (9) imposes at least $M_{p,h,K}$ linear conditions on this coefficient pencil. Proper incidence over $\mathbb P(S)$ therefore gives

$$
\boxed{
\operatorname{codim}_{\Gamma_{\le K}}
\{\gamma:\exists,0\ne a\in S, G_{\beta+\gamma}a=0\}
\ge M_{p,h,K}-f+1.
}
\tag{18}
$$

The codimension in (18) is relative to the displayed coefficient pencil. It is not asserted to be the codimension in the full actual coefficient space.

There is a uniform range where (18) is strictly positive. If $2t<h+6$, take $K=t$. Put $P=p+h+5=2p-t+5$. Vandermonde gives

$$
M_{p,h,t}
=\sum_{k=1}^t\binom Pk\binom{t+1}k.
\tag{19}
$$

This counts the $(t+1)$-subsets of disjoint sets of sizes $P$ and $t+1$ that meet both sets. Count additionally a chosen element from each side inside such a subset. Every fixed pair has

$$
\binom{P+t-1}{t-1}=\binom{2p+4}{t-1}=f
$$

completions, whereas any subset has at most $(t+1)^2/4$ cross-pairs. Hence

$$
M_{p,h,t}
\ge\frac{4P}{t+1}f>4f,
\tag{20}
$$

since $P=2p-t+5\ge t+5$. Thus a generic coefficient in this actual pencil has no nonzero radical source anywhere in $S$, and the relative bad-pencil codimension is greater than $3f+1$.

For example, the integer condition $h\ge\lceil2p/3\rceil$ ensures $2t<h+6$. No asymptotic entropy optimization or finite exterior computation is needed for this pencil theorem.

## Relation to the repair criterion

At the common joint point $(a,\beta)$, the rank denoted $m$ in the joint repair criterion obeys the uniform bound (9). However the other mixed rank has a specific degeneration on this coefficient slice:

$$
N_{a,\beta}^*|_S=0.
\tag{21}
$$

Indeed, for $u\in S$, both $uR_\beta(a)$ and $aR_\beta(u)$ contain a repeated factor from $x_A$. Thus $n_S=0$ at this point. The theorem gives actual mixed directions inside $\ker D_a$, but it does not supply a lower bound for $m+n_S$ on every joint-critical coefficient stratum.

The estimate (9) applies for all $h$ and therefore includes whole source families of high Lefschetz height $t$, beyond individual highest-weight lines. The positive pencil range just proved has smaller height and overlaps source families already controlled by earlier one-sided arguments. Its new content is the simultaneous common-coefficient linearization and the uniform critical-kernel mixed rank, not a claimed new solution of the remaining high-height secondary problem.

To obtain full coefficient-incidence exclusion, one must control degeneration of this mixed rank as the actual joint coefficient varies, or prove a sufficiently large normal-quadratic rank on that whole source stratum. Neither follows from one coefficient pencil, so no generic full secondary-kernel or RC conclusion is asserted here.
