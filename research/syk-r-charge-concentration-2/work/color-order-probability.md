# Color order probability

This note analyzes the uniform random color order in the [colored matching construction](colored-matching-route.md). It records exact counting identities, an obstruction to treating the process as independent-edge greedy matching, and a heuristic reason to test balanced or adaptive orders. It proves no terminal upper bound of order \(\operatorname{poly}(q)D/d\).

## Exact parameter

Put \(k=q+1\), \(n=3k-1\), and

\[
D=\binom nk,\qquad d=\binom{2k-1}{k}.
\]

The graph is \(KG(n,k)\). An edge \(\{X,Y\}\) is colored by its complementary \((k-1)\)-set \(I=[n]\setminus(X\cup Y)\). There are exactly \(M=D/2\) colors, each containing exactly \(d\) edges, and each vertex has degree \(d\).

Every color class is an induced matching: its endpoints are the \(k\)-subsets of a fixed \(2k\)-set, and disjointness within that set means complementation. The graph is triangle-free, but its maximum codegree is large:

\[
\max_{X\ne Y}|N(X)\cap N(Y)|
=\binom{2k-2}{k}
=\frac{k-1}{2k-1}d.
\]

Here equality occurs when \(|X\cap Y|=k-1\). Neither independent edge priorities nor small maximum codegree can therefore be assumed.

After \(j\) colors have been processed, let \(U\) be the surviving vertex set and let \(e(U)\) be its induced edge count. Every surviving edge has an unprocessed color. Hence the exact conditional one-step drift under a uniform random remaining color is

\[
\mathbb E\bigl[|U_{j+1}|-|U_j|\mid U_j,\text{ processed colors}\bigr]
=-\frac{2e(U_j)}{M-j}.
\tag{1}
\]

Closing (1) requires control of the shape of \(U_j\), not only its size. In particular \(e(U)=0\) for a large intersecting family, so no deterministic lower bound comparable to \(d|U|^2/(2D)\) is available for arbitrary \(U\).

## Coordinate fluctuation

For a surviving family \(U\), define

\[
z_i(U)=|\{X\in U:i\in X\}|-\frac{k}{n}|U|.
\]

Suppose a color \(I\) removes \(m_I\) surviving pairs. If \(i\in I\), none of the removed vertices contains \(i\). If \(i\notin I\), exactly one endpoint of every removed pair contains \(i\). Therefore the following update is exact:

\[
z_i(U_{\rm new})-z_i(U)
=m_I\left(\frac{2k}{n}-\mathbf 1_{\{i\notin I\}}\right).
\tag{2}
\]

At the first step \(m_I=d\). For a uniform first color,

\[
z_i(U_1)=
\begin{cases}
2kd/n,&i\in I,\\
-(k-1)d/n,&i\notin I,
\end{cases}
\]

and consequently

\[
\mathbb E z_i(U_1)=0,\qquad
\mathbb E z_i(U_1)^2
=\frac{2k(k-1)}{n^2}d^2.
\tag{3}
\]

Thus a color step has coordinate fluctuation of order \(d\). Replacing its \(d\) matched pairs by independently prioritized edges loses this correlation.

There is also an exact two-step identity. For distinct colors \(I,J\), the number of their common matching-domain vertices is

\[
c(I,J)=\binom{k+1+|I\cap J|}{k}.
\]

Their union consists of isolated edges and paths of length two, as proved in [the color-order structure note](color-order-structure.md). Processing them from the full vertex set leaves

\[
|U_2|=D-4d+2c(I,J).
\]

Averaging over uniform distinct colors and double-counting the \(d(d-1)\) ordered incident color pairs at each vertex gives

\[
\mathbb E c(I,J)=\frac{D\,d(d-1)}{M(M-1)},\qquad
\mathbb E|U_2|=D-4d+\frac{2D\,d(d-1)}{M(M-1)}.
\tag{4}
\]

The two-step count agrees with the early quadratic depletion suggested by a mean-field model. It does not control the later coordinate fluctuations in (2).

## Heuristic diagnostic

The following argument is a heuristic, not a theorem about this process.

The simplest closure treats a surviving edge as having independent surviving endpoints and an unprocessed color. In the time variable \(t=j/M\), it gives

\[
\frac{du}{dt}\simeq-\frac dD u^2,\qquad
u(1)\simeq\frac{D}{1+d}.
\]

This would have the desirable exponential scale \((27/16)^q\), up to polynomial factors.

A two-class closure already shows a competing effect. Fix a ground coordinate \(i\), let \(x\) count survivors containing \(i\), let \(y\) count survivors omitting \(i\), and put

\[
r=\frac{k}{2k-1},\qquad c=1-r,\qquad
a=\frac{d}{D(2k-1)/n}.
\]

Using the initial cross-degree and internal degree of these two classes gives

\[
x'\simeq-axy,\qquad
y'\simeq-axy-acy^2.
\]

For \(z=x-ry\), this predicts

\[
z'\simeq-acyz.
\]

Near the balanced trajectory \(x=ry\), one has \(y'\simeq-ay^2\), so \(z\) decays only like \(y^c\), with \(c\) approaching \(1/2\). Its size relative to \(y\) increases during depletion. Combining this relative instability with the order-\(d\) batch noise in (2) suggests a possible terminal scale closer to \(d\) than to \(D/d\). No concentration estimate or asymptotic lower bound is established here.

The existing [experiment record](colored-matching-experiment.json) is consistent with a large difference between uniform random and optimized orders: its random baselines have minimum leaves \(14\) in \(100000\) cubic trials and \(162\) in \(1500\) quintic trials, whereas the stored optimized orders leave \(12\) and \(24\), respectively. These finite observations do not settle an asymptotic statement.

## Ordering direction

Equation (2) suggests controlling coordinate discrepancy when selecting the next color, rather than sampling a completely uniform permutation. Complete cyclic color orbits balance the unweighted coordinate incidences. The actual removed-pair counts \(m_I\) vary within an orbit, so unweighted balance alone does not cancel (2).

The [structure note](color-order-structure.md) supplies a rigorous tool for comparing such orders: every color-deletion map contracts symmetric difference, and swapping adjacent colors \(I,J\) changes the final survivor set by at most

\[
2\binom{k+1+|I\cap J|}{k}.
\]

For overlaps near \(q/3\), this is comparable to the available star allowance. The bound applies to one swap; it cannot be summed over exponentially many swaps without losing the desired scale. A useful next result would need either a global discrepancy cancellation, a direct adaptive potential argument, or a determinant construction for whole symmetry blocks. No such global estimate is claimed.
