# First-return recursion for the transfer law

Research date: 2026-11-15. Status: the recipe decomposition and resulting Volterra identity are proved below as research derivations, pending independent review. This sharpens the fixed-grade transfer limit in [Liouvillian limit](liouvillian-limit.md); it is not a microscopic spectral universality theorem.

## Result

Write

\[
C_n=C_{1,n},\qquad C_0=1,
\]

for the single-root leading Wick count defined in the preceding note, and put

\[
D_r
=\sum_{r_1+r_2+r_3=r}
\frac{(2r)!}{(2r_1)!(2r_2)!(2r_3)!}
C_{r_1}C_{r_2}C_{r_3}.
\tag{1}
\]

Then

\[
\boxed{\qquad
C_n=\sum_{s+r=n-1}C_sD_r,\qquad n\ge1.
\qquad}
\tag{2}
\]

Moreover, every surviving leading Wick recipe has sign \(+1\). The recursion counts recipes directly; it does not depend on cancellation between positive and negative recipes.

For the characteristic function of the single-root transfer law,

\[
f(t)=\int_{\mathbb R}e^{itx}\,\mu_1(dx),
\]

the exact consequence is

\[
\boxed{\qquad
f'(t)=-16\int_0^t f(s)f(t-s)^3\,ds,\qquad f(0)=1.
\qquad}
\tag{3}
\]

The equation holds for every real \(t\), and throughout the sufficiently narrow complex strip where the moment-generating function is analytic.

## The separator invariant

A leading recipe starts with one active root vertex. A fresh quartic edge attaches to exactly one active old vertex and introduces three new vertices. All four vertices are toggled. Every edge is subsequently used exactly once more. An operation is allowed only when its edge has odd intersection with the current support.

The fresh-vertex rule makes the final hypergraph a rooted hypertree. Removing an edge separates its three fresh-vertex descendant components from the component containing its attachment vertex. No other edge connects these components: every later edge has only one old vertex.

The following elementary fact is decisive:

**An allowed internal quartic operation cannot change nonempty support to empty support.**

Indeed, if toggling a quartic \(A\) changed support \(U\) to the empty set, then \(U=A\), and \(|A\cap U|=4\) would be even. The commutator would therefore vanish. Also, no allowed operation can start from empty support, since its intersection with any edge is zero.

Consequently, on a component that has no remaining external operation, a finite sequence of allowed internal operations cannot end with empty support unless the component was already empty and there are no operations at all in that sequence. If there were any operations, the last one would contradict the preceding fact.

This statement concerns support updates themselves and uses no Wick sign.

## The first edge cannot close across a descendant

Let \(e\) be the first edge of a surviving single-root recipe. Write its vertices as

\[
e=\{v_0,v_1,v_2,v_3\},
\]

where \(v_0\) is the original root. Its first use removes \(v_0\) from the support and activates the three fresh roots \(v_1,v_2,v_3\).

Before the second use of \(e\), no other edge can attach to \(v_0\). It is inactive, no earlier edge other than \(e\) touches it, and a new edge can attach only to an active vertex. Therefore every operation strictly between the two uses of \(e\) belongs to one of the three descendant components rooted at \(v_1,v_2,v_3\).

Now inspect the moment immediately after \(e\)'s second use. In each descendant component, all later operations would be internal: removing \(e\) separates that component permanently from the original root, and the fresh-vertex rule prevents later reconnection. The final support in each such component is empty, because the full recipe ends at the original root.

The separator invariant therefore forces both of the following:

* Every descendant component is already empty immediately after the second use of \(e\).
* There are no operations in any of those components after that time.

In particular, \(e\) cannot close while any edge of a descendant component is still open. Such an edge would require a later internal second occurrence. This rules out the proposed crossing configuration directly, including configurations in which the immediate odd-intersection test at \(e\)'s closure would by itself permit two open overlapping children.

Since \(e\) toggles only \(v_i\) inside descendant component \(i\), that component's support immediately before the closure must be exactly \(\{v_i\}\). Its operations between the two uses of \(e\) thus constitute a complete single-root leading recipe.

After \(e\) closes, only the original root remains active. All subsequent operations form another single-root recipe, using fresh vertices distinct from every vertex already introduced.

## Bijection and sign

The preceding argument gives a unique decomposition of a surviving recipe into:

1. The opening use of the first edge.
2. Three complete single-root recipes, rooted at its three fresh vertices and arbitrarily interleaved.
3. The closing use of the first edge.
4. A single-root continuation at the original root.

Conversely, any data of this form produce an allowed recipe. During the interleaving, each component has precisely its own single-root support process. At the closing time the first edge intersects the current support in its three fresh roots, so its intersection is odd. The closure restores the original root and empties the three descendant components. The continuation then starts in the required state.

The three fresh vertices are distinguished by the symbolic labels used in the original recipe enumeration. This is compatible with counting physical fresh triples as unordered: fixing their three physical indices gives a canonical correspondence with the three symbolic vertex labels, and later attachment choices distinguish their roles.

No edge crosses the first edge's pair. Edges in distinct descendant components are disjoint, so crossings created by interleaving have positive commutation sign. The continuation begins after the first pair has closed. Induction on the number of pairs now proves that every surviving recipe has total sign \(+1\). More generally, every crossing that survives this recursion is between disjoint commuting branches.

## Counting the decomposition

Suppose the three interior recipes contain \(r_1,r_2,r_3\) pairs, with \(r=r_1+r_2+r_3\). Their \(2r\) operations can be interleaved in

\[
\frac{(2r)!}{(2r_1)!(2r_2)!(2r_3)!}
\]

ways. Renumbering edge labels in order of global first appearance is unique and gives no additional factorial factor. Summing over the three recipe sizes gives exactly \(D_r\) in (1), which is also the three-root count from the forest convolution theorem.

If the continuation contains \(s\) pairs, the total number is

\[
n=1+r+s.
\]

The closing position of the first edge is fixed by the interior length, namely \(2r+2\). The continuation is concatenated after it; it is not interleaved with the interior. Therefore its contribution is \(C_sD_r\), and summing proves (2).

## Volterra identity

The existing transfer-limit theorem gives finite exponential moments near zero and

\[
f(t)=\sum_{n\ge0}
\frac{(-16)^nC_n}{(2n)!}\,t^{2n}
\]

in a neighborhood of the origin. Equation (1) means

\[
f(t)^3=\sum_{r\ge0}
\frac{(-16)^rD_r}{(2r)!}\,t^{2r}.
\]

Termwise integration is justified by convergence there. For \(s+r=n-1\),

\[
\int_0^t
\frac{u^{2s}}{(2s)!}
\frac{(t-u)^{2r}}{(2r)!}\,du
=\frac{t^{2n-1}}{(2n-1)!}.
\]

Thus (2) identifies the coefficient of every \(t^{2n-1}\) in \(f'\) with the corresponding coefficient of the right side of (3).

To extend beyond the initial Taylor disk, choose a strip \(|\operatorname{Im}t|<\epsilon\) on which \(f\) is holomorphic, using the established exponential moment. The function

\[
t\int_0^1 f(tu)f(t(1-u))^3\,du
\]

is holomorphic on that strip and equals the Volterra integral on the real axis. The identity theorem extends (3) throughout the connected strip, hence to every real \(t\). No large-order asymptotic estimate beyond the already proved exponential integrability is required.

## Exact coefficient record

Applying (1)–(2) with integer arithmetic gives

| \(n\) | \(C_n\) | \(D_n=C_{3,n}\) |
| --- | ---: | ---: |
| 0 | 1 | 1 |
| 1 | 1 | 3 |
| 2 | 4 | 30 |
| 3 | 37 | 561 |
| 4 | 640 | 16536 |
| 5 | 17968 | 704244 |
| 6 | 744022 | 40973142 |
| 7 | 42581413 | 3126614295 |
| 8 | 3216727804 | 303241401300 |

These recurrence values were calculated on 2026-11-15 with dependency-free Python through uv and are now reproduced by [liouvillian-moment.py](liouvillian-moment.py). Its extended check was run successfully:

~~~sh
uv run python research/syk-sine2-universality/work/liouvillian-moment.py
~~~

The first five \(C_n\), and the corresponding three-root counts, agree with the independent finite Wick-recipe enumeration and component-convolution calculation. The higher entries are consequences of the proved recursion, not additional independent enumeration evidence.

## Scope

The result supplies a closed first-return equation for the annealed transfer limit at scale \(N^{-1/2}\). It also removes a potential ambiguity in its signed recipe: overlapping open descendants cannot be bypassed by closing their ancestor, because their separated components could never return to empty support.

Analytic consequences of (3), including a uniform square-root interval bound for the limiting transfer measure, are proved in [Liouvillian regularity](liouvillian-regularity.md). The recursion itself does not supply uniform shrinking-energy conditioning, microscopic transition-frame matching, canonical central density, or a Sine₂ eigenvalue limit.
