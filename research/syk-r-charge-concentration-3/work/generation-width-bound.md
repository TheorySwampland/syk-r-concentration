# Generator width and generic concentration

Date: 2026-10-28. Status: the module-theoretic implication below is proved. A uniform generator-width theorem for generic SYK cohomology is not proved. Independent review is pending.

The [universal coefficient identity](uniform-construction.md) already proves that every exterior form of degree at least q acts trivially on generic cohomology. The [two-degree seed law](cohomological-column.md) proves that generation in the bottom two degrees is preserved by every successful common-variable extension. Together with top-wedge duality, these facts identify a direct sufficient target for RC and quantify the generator defect required by any counterexample.

## General width inequality

Let H be a nonzero finite graded exterior module with a perfect compatible pairing

$$
H^i\times H^{N-i}\longrightarrow\mathbb C.
$$

Let p be its lowest nonzero degree. Suppose $\Lambda^{\ge q}V$ annihilates H, and let g be the largest degree of a minimal generator minus p. Then

$$
\boxed{N-2p\le q-1+g.}
\tag{1}
$$

Indeed all generators have degree at most $p+g$. Every nonzero monomial acting on a generator has exterior degree at most $q-1$, so the top nonzero degree is at most $p+g+q-1$. Duality identifies that top degree with $N-p$, proving (1).

In particular,

$$
\boxed{g\le1\quad\Longrightarrow\quad
\operatorname{supp}H\subseteq\{i:|2i-N|\le q\}.}
\tag{2}
$$

For even N and odd q, $N-2p$ is even, so (1) with $g\le1$ actually gives $N-2p\le q-1$, the integer form of the same closed window.

## Generic cohomology consequence

For the full generic coefficient C of the specified problem, coefficient differentiation gives $D\alpha=-C\partial_D\alpha$ for every constant q-form D and every universal cycle representative. Thus $\Lambda^{\ge q}V$ acts trivially after localization, as proved in the cited universal-relation note. The top-wedge pairing is perfect on this generic cohomology.

Consequently, a theorem saying that the generic cohomology is generated in its lowest two degrees for every allowed q,N would imply the closed-window statement and hence the all-N RC proposition. This target requires actual generator control; neither Euler indices nor collective faithfulness of coefficient actions proves it.

The implication must not be applied to an arbitrary special coefficient solely because its cohomology is generated in two degrees. The annihilation by all q-forms is a full-generic coefficient identity. In the common-variable construction, the new generation property is proved at the witness and then transferred to the appropriate generic cohomology-rank open.

## Defect depth forces new generators

Let

$$
\delta=\left\lceil\frac{N-q}{2}\right\rceil-p
$$

be the distance of the bottom cohomology below the closed window. If $\delta>0$, equation (1) forces

$$
\boxed{g\ge
\begin{cases}
2\delta,&N\text{ even},\\
2\delta+1,&N\text{ odd}.
\end{cases}}
\tag{3}
$$

At the first even wall $N=3q+3$, the inherited lower gap makes a hypothetical defect bottom equal to $p=q+1$. Such a defect therefore requires a minimal generator in degree at least $q+3$. Equivalently, by duality, it requires a socle class in degree at most $2q$. This is a necessary structural signature of the defect, not a proof that such generators or socle classes are absent.

The common-variable induction now has a stable generator-width condition: every successful step preserves $g\le1$. The unresolved operation remains the actual single-coefficient radical repair needed to make that step succeed. The generator-width observation does not replace it by an endpoint selector or establish a new RC range.
