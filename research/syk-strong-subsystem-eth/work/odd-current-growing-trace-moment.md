# Growing trace moment of the odd current

Status: the two-edge tree structure gives a normalized Schatten-moment bound with constants uniform in the moment order. Its sharper trace-scale form remains valid through moment order proportional to $\sqrt L$. These are actual iid quartic estimates, obtained by retaining the Gaussian pairing graph and counting its connected components. They do not control the maximum over the exponentially many exact central states. The derivation awaits independent review.

The stronger successor [Gaussian moment bound](odd-current-gaussian-moment.md) gives $\mathbb E\tau V^{2m}\le[CmL^{-2}(1+m/L^2)^2]^m$ for every integer $m\ge1$. The present note retains an independent combinatorial proof that preserves the quartic correlations. The [central moment barrier](odd-current-central-moment-barrier.md) records the scope of trace bounds for exceptional fractions and exact-state maxima.

The [entry](../ENTRY.md) was read in full. Use the normalization of [odd-transfer-current.md](odd-transfer-current.md),

$$
G=M^{-1/2}\sum_{|A|=4}g_A\Gamma_A,
\qquad M=\binom L4,
\qquad
V=V_8=-2\mathsf P_8\sum_{i,j}d_iH_{ij}d_j.
\tag{1}
$$

The trace $\tau$ is normalized on full spin space or either parity sector. Every Clifford monomial appearing in the proof is unitary, so the trace bound used below holds in each case.

## Moment estimate

There are numerical constants $C_0,C_1<\infty$, independent of $L$ and the moment order, such that for every even $L\ge8$ and every integer $m\ge1$,

$$
\boxed{\qquad
\mathbb E\tau V^{2m}
\le \left(\frac{C_0}{L^2}\right)^m(6m-1)!!
\le \left(\frac{C_1m^3}{L^2}\right)^m.
\qquad}
\tag{2}
$$

Keeping the connected-component count improves this to

$$
\boxed{\qquad
\mathbb E\tau V^{2m}
\le \left(\frac{C_0m}{L^2}\right)^m
\exp\left(\frac{C_1m^2}{L}\right),
\qquad 1\le m\le\frac{\sqrt L}{2}.
\qquad}
\tag{3}
$$

In particular $\mathbb E\tau V^{2m}\le(Cm/L^2)^m$ throughout the indicated growing range, after increasing the universal constant. These estimates concern a genuine positive trace moment; neither a norm of an averaged operator nor a scalar covariance is substituted for it.

## Cubic coefficient and its path

Expanding the three primitive quartic factors in (1) gives an ordered cubic coefficient representation

$$
V=M^{-3/2}\sum_{A,B,C}b(A,B,C)g_Ag_Bg_C
\,\Gamma_{A\triangle B\triangle C}.
\tag{4}
$$

The coefficient vanishes unless the following properties hold:

* The three quartets $A,B,C$ are distinct. If any two coincide, their symmetric difference leaves a single quartet and the degree-eight projection is zero.
* The two endpoint quartets each meet the middle quartet: $A\cap B\ne\varnothing$ and $B\cap C\ne\varnothing$. In the derivative expression, the two contracted derivative labels supply those intersections.
* The output support has size eight.

There is a universal bound $|b(A,B,C)|\le B$. Indeed the derivative roots range over at most four labels in each of the two relevant intersections, and every resulting Clifford coefficient has unit magnitude; the common factor $-2$ only changes this fixed bound. The ordered representation retains the path $A$–$B$–$C$. It does not choose a new overlap graph after assigning the physical labels.

In the following estimates, the size-eight restriction and all sign cancellations may be discarded after taking absolute values. The distinct-quartet and path conditions are retained.

## Pairing graph and union bound

Expand $V^{2m}$ and apply Wick's rule to its $6m$ Gaussian slots. A pairing containing two slots from the same cubic factor forces two quartets in that factor to coincide, so it contributes zero by (4). Every remaining pairing defines a loop-free, three-regular multigraph on the $2m$ cubic factors: each factor has three Gaussian slots, and each paired slot pair is one edge. Parallel edges are permitted.

Consider a connected component of this pairing multigraph. If it has $n$ cubic-factor vertices, then it has $3n/2$ paired quartet variables. Hence $n$ is even; write $n=2s$. This component contains $3s$ formal quartet variables. Every original cubic factor joins its three incident quartet variables along the path fixed in (4). The resulting overlap graph on those $3s$ quartet variables is connected, because the original pairing component is connected and each of its cubic factors connects all three incident edges.

Choose a deterministic spanning tree of this overlap graph before assigning any physical labels. There are at most $L^4$ choices for its root quartet. Given the quartet at the parent of a tree edge, the child quartet must intersect it, so it has at most

$$
4\binom{L-1}{3}\le4L^3
$$

possible choices. Thus a component containing $3s$ formal quartet variables has at most

$$
4^{3s-1}L^{9s+1}
\tag{5}
$$

quartet assignments. Equal numerical quartets at distinct formal vertices and additional physical-label intersections are allowed in this upper bound. They cause no independence assumption or counting omission.

If the pairing graph has $c$ components, summing their parameters gives $\sum s=m$. Equation (5) bounds the full label count by

$$
4^{3m-c}L^{9m+c}.
\tag{6}
$$

Every component has $s\ge1$, so $c\le m$. Equivalently the physical support union has at most $9m+c\le10m$ labels. This conclusion follows from the fixed spanning forest; no assumption that all path contractions use distinct physical labels is needed.

The normalized trace of any product of the output Clifford monomials in (4) has absolute value at most one. The coefficient product is bounded by $B^{2m}M^{-3m}$. For $L\ge8$, $M\ge c_0L^4$ with a numerical $c_0>0$. Therefore the contribution of every fixed Wick pairing is bounded by

$$
C^mL^{-3m+c}=C^mL^{-2m}L^{c-m}.
\tag{7}
$$

There are $(6m-1)!!$ pairings. Dropping the factor $L^{c-m}\le1$ proves (2).

## Connected-component refinement

Let $k_s$ denote the number of components containing $2s$ cubic factors. Then

$$
\sum_{s\ge1}s k_s=m,
\qquad c=\sum_{s\ge1}k_s.
$$

The number of partitions of the $2m$ labelled cubic factors into these component sizes is

$$
\frac{(2m)!}{\prod_s((2s)!)^{k_s}k_s!}.
$$

Within a specified block of $2s$ factors there are at most $(6s-1)!!$ Gaussian-slot pairings. This overcounts by allowing disconnected pairings and loops inside the block, which is harmless for an upper bound on the number of connected, loop-free components of the specified sizes. Combining with (7) gives

$$
\mathbb E\tau V^{2m}
\le C^mL^{-2m}(2m)!
\sum_{\substack{k_s\ge0\\\sum s k_s=m}}
\prod_s\frac1{k_s!}
\left[
\frac{(6s-1)!!}{(2s)!L^{s-1}}
\right]^{k_s}.
\tag{8}
$$

There is a universal $A$ such that

$$
\frac{(6s-1)!!}{(2s)!}\le A^s s^s.
\tag{9}
$$

For example, use $(6s-1)!!\le(6s)^{3s}$ and $(2s)!\ge(2s/e)^{2s}$. Since $\sum s k_s=m$, the entire factor $A^m$ is absorbed into the universal constant in (8).

Let

$$
S_m=\sum_{\substack{k_s\ge0\\\sum s k_s=m}}
\prod_s\frac1{k_s!}
\left[\frac{s^s}{L^{s-1}}\right]^{k_s}.
$$

Set $h=\sum_{s\ge2}s k_s$, so $k_1=m-h$. Using $m!/(m-h)!\le m^h$ and then dropping the constraint $h\le m$ gives

$$
\begin{aligned}
m!S_m
&\le\sum_{k_2,\ldots,k_m\ge0}
\prod_{s=2}^m\frac1{k_s!}
\left[\frac{m^s s^s}{L^{s-1}}\right]^{k_s}\\
&=\exp\left(\sum_{s=2}^m\frac{m^s s^s}{L^{s-1}}\right).
\end{aligned}
\tag{10}
$$

For $2\le s\le m$, $s^s\le s^2m^{s-2}$. Thus, with $u=m^2/L$,

$$
\sum_{s=2}^m\frac{m^s s^s}{L^{s-1}}
\le\sum_{s=2}^m s^2u^{s-1}
\le C u,
\qquad 0\le u\le\frac14.
\tag{11}
$$

Combining (8)–(11) and $(2m)!/m!\le(2m)^m$ proves (3).

## Scope of the gain

The leading component pattern is $k_1=m$: the cubic factors are paired in $m$ pairs, and each pair has at most $3!=6$ loop-free slot matchings. Its pairing count is $(2m-1)!!6^m$, with the $m^m$ growth seen in (3). A connected component containing $2s$ cubic factors loses $s-1$ powers of $L$ compared with $s$ separate paired components. The refinement retains those losses instead of replacing every diagram by the worst label count.

No moment constant in (2) or (3) depends on a hidden fixed-order tensor estimate. The stated growing range follows from the explicit finite combinatorics. On the other hand, the argument does not prove (3) at moment order proportional to $L$: the sum in (11) is only controlled here when $m^2/L$ is bounded by $1/4$. The estimates do not condition on a spectral projector of $G$, and their normalized trace cannot be converted to a maximum over exponentially many exact eigenstates without an additional quantitative step. Central source weighting and the distinction between a vanishing exceptional fraction and an exact-state maximum are treated separately.
