# Joint trace law of the Hamiltonian and the odd current

Status: every fixed mixed normalized trace moment of $G$ and $LV_8$ converges in disorder probability to the corresponding moment of two independent classical Gaussians with variances $1$ and $1536$. The proof retains their shared quartic coefficients and identifies the leading Wick components. It gives a quenched central-energy averaged current scale and a positive fraction of exact-state columns at that scale. It does not prove a vanishing maximum or independence after conditioning on an exact eigenvector. The derivation awaits independent review.

The [entry](../ENTRY.md) was reread in full. The inputs are the exact cubic coefficient representation and covariance in [odd-current-trace.md](odd-current-trace.md), and the connected-component counting mechanism of [odd-current-growing-trace-moment.md](odd-current-growing-trace-moment.md). No previous coefficient certificate or diagonalization is repeated.

## Joint moment statement

Let

$$
G=M^{-1/2}\sum_{|I|=4}g_I\Gamma_I,
\qquad M=\binom L4,
\qquad V=V_8,\qquad W=LV.
$$

Use the full normalized spin trace $\tau$. Let $w$ be any fixed noncommutative word with $p$ occurrences of $G$ and $q$ occurrences of $W$, in any order. If $Z,Y$ are independent real Gaussians with

$$
\mathbb EZ^2=1,\qquad\mathbb EY^2=1536,
$$

then

$$
\boxed{
\mathbb E\left|\tau w(G,W)-\mathbb E[Z^pY^q]\right|^2
=O_w(L^{-1}).
}
\tag{1}
$$

The constants may depend on the fixed word. This is not a growing-order estimate. The same limit holds for either parity trace once $L$ exceeds the fixed total Clifford degree of the word and of its squared trace expansion. In particular it applies along the target subsequence.

The limiting moment is zero if either $p$ or $q$ is odd. Otherwise it equals

$$
(p-1)!!(q-1)!!\,1536^{q/2},
$$

with $(-1)!!=1$. The order of the factors does not affect this limiting scalar, although the finite-$L$ operators are correlated and need not commute.

## Coefficient and pairing component

The odd current has an exact expansion over unordered triples of distinct quartets,

$$
V=M^{-3/2}\sum_{\{A,B,C\}}
c(A,B,C)g_Ag_Bg_C\,
\Gamma_{A\triangle B\triangle C}.
\tag{2}
$$

Its nonzero coefficients have uniformly bounded magnitude, Clifford output degree eight, and connected intersection graph on the three quartets. Repeated quartets cannot contribute to degree eight. The ten-pattern coefficient calculation in the cited trace note proves all these properties, including cancellation of the disconnected double-overlap class.

Expand a mixed word and apply Wick pairing to its Gaussian slots. A $G$ factor has one slot; a $W$ factor has three. A pairing within one $W$ factor forces two of its distinct quartets to coincide and therefore contributes zero. Every nonzero pairing consequently defines a loop-free multigraph on the factors, with degrees one and three respectively.

Consider a connected pairing component with $u$ ordinary factors and $v$ current factors. It has

$$
k=(u+3v)/2
$$

paired quartet variables. The three quartets incident to each current factor have a connected intersection graph. Choose one of their finitely many spanning trees before assigning physical labels; summing over those finite choices only changes a fixed-word constant. The resulting overlap graph on all $k$ quartet variables in the pairing component is connected. This also includes a component consisting of two ordinary factors: it has just one quartet variable.

A spanning tree gives at most $CL^4$ choices for its root quartet and $CL^3$ for each later quartet, since that quartet intersects its parent. Thus the component has at most

$$
C_wL^{3k+1}
$$

physical assignments. Equal quartets at different formal vertices and extra label intersections are allowed in this upper bound. The normalization, including the $L$ in each $W$, is $L^vM^{-k}$. Therefore its absolute contribution is at most

$$
\boxed{
C_wL^{v-k+1}=C_wL^{1-(u+v)/2}.
}
\tag{3}
$$

Both factor types have odd Gaussian degree, so the number $u+v$ is even in every pairing component. There are no one-factor components. A component of at least four factors consequently loses at least one power of $L$. This identifies all possible leading pairings.

## Leading two-factor components

A two-factor component can have the following types.

* Two $G$ factors pair once, with exact covariance $\mathbb EG^2=I$.
* A $G$ and a $W$ cannot form a component: the remaining two slots of $W$ would have to pair internally, giving zero.
* Two $W$ factors pair all three slots across the factors, with exact covariance

  $$
  \mathbb EW^2=L^2t_LI,
  \qquad L^2t_L=1536+O(L^{-1}).
  $$

For a fixed same-type pair partition of the word, restrict first to assignments with disjoint physical label unions for its different components. The output of a $G$ component is a degree-four Hermitian monomial appearing twice; the output of a $W$ component is a degree-eight Hermitian monomial appearing twice. Outputs from different components commute on these assignments, and each square is $I$. The normalized trace is therefore the product of the component covariances, independently of the order in the original word.

Removing the physical-disjointness restriction changes this contribution by $O_w(L^{-1})$. To see this, condition on each fixed combinatorial label pattern. At maximal label count, different components have free disjoint label sets. A shared physical label identifies at least two of their labels and reduces the total number of choices by a factor $L$. Patterns already below maximal count have that loss before the identification. There are only finitely many patterns at fixed word length. Clifford traces and coefficients are bounded in absolute value, so cancellation is not needed for this error estimate.

Each all-pair component partition thus contributes

$$
(L^2t_L)^{q/2}+O_w(L^{-1}).
$$

There are $(p-1)!!(q-1)!!$ same-type pair partitions when both counts are even, and none otherwise. All larger connected components are $O_w(L^{-1})$ by (3). This proves the mean convergence in (1), with error $O_w(L^{-1})$.

## Double trace and disorder fluctuations

Apply the same expansion to the product of a word trace and its complex conjugate. Terms with a pairing component of four or more factors are again $O_w(L^{-1})$. If all pairing components are pairs and each pair lies within a single trace, their leading contribution is the product of the two limiting moments.

If a pair connects the two traces, each trace contains only one copy of that component's nonempty degree-four or degree-eight output. When different pairing components have disjoint physical label unions, neither trace can reduce this output to the identity, and its normalized Clifford trace is zero. Any nonzero contribution must therefore have a physical-label collision between components, which again costs at least one power of $L$.

It follows that

$$
\mathbb E|\tau w|^2
=|\mathbb E[Z^pY^q]|^2+O_w(L^{-1}).
$$

Together with the mean estimate this proves (1). For a fixed word and sufficiently large $L$, no Clifford monomial in this argument has degree $L$, so parity restriction introduces no extra pseudoscalar trace. The proof therefore gives the same convergence in each parity sector.

As one consequence, the operators commute asymptotically only in normalized Hilbert–Schmidt mean:

$$
\mathbb E\tau([G,W]^\dagger[G,W])=O(L^{-1}).
\tag{4}
$$

This follows by expanding the commutator square into fixed mixed words whose limiting classical values cancel. It is not an operator-norm commutator estimate.

## Positive joint spectral measure

Even though $G$ and $W$ need not commute, their spectral projections define a positive probability measure

$$
\pi_L(dx,dy)=\tau\bigl(E_G(dx)E_W(dy)\bigr).
\tag{5}
$$

For atomic projections positivity follows from $\operatorname{Tr}(PQ)=\operatorname{Tr}(PQP)\ge0$. Its mixed moments are $\tau(G^pW^q)$, a special case of (1). Hence, in probability,

$$
\boxed{\pi_L\ \Longrightarrow\ \mathcal N(0,1)\otimes\mathcal N(0,1536).}
\tag{6}
$$

For completeness, second moments give tightness and higher fixed moments give uniform integrability of any fixed monomial. Along a subsequence on which the countable mixed moments converge almost surely, every weak limit has Gaussian marginals. Approximate each one-variable Fourier character in $L^2$ of its Gaussian marginal by polynomials. Cauchy–Schwarz then transfers the mixed-moment factorization to the joint characteristic function, which is the product of the two Gaussian characteristic functions. Thus the weak limit is unique; the standard subsequence criterion proves convergence in probability. The required polynomial density follows directly from the Gaussian exponential moments and Fourier uniqueness.

Equation (6) is a trace law for two correlated spectral resolutions. It is not a factorization of their random matrix distributions or a conditional law given an exact eigenstate.

## Central-energy consequence

Let $I$ be a fixed bounded interval with positive Gaussian mass $\rho_I$, and put $P_I=\mathbf1_I(G)$. Gaussian endpoints have zero limiting mass. Equations (1), (6), and higher-moment uniform integrability imply, for every fixed integer $r\ge1$,

$$
\boxed{
\tau(P_IW^{2r})
\xrightarrow{\Pr}\rho_I(2r-1)!!\,1536^r,
\qquad \tau P_I\xrightarrow{\Pr}\rho_I.
}
\tag{7}
$$

In particular, the average over the exact source states in that energy interval satisfies

$$
\boxed{
\frac{L^2\operatorname{Tr}(P_IV^2)}{\operatorname{rank}P_I}
\xrightarrow{\Pr}1536.
}
\tag{8}
$$

This is quenched central averaging, not a supremum. It complements the [correlated smooth-filter IBP estimate](odd-current-weighted-energy.md), which supplies an explicit annealed filter-dependent error at the same leading scale.

There is also a lower bound on the number of columns at their natural scale. In any orthonormal energy eigenbasis of the interval, write
$b_j=L^2\|V\psi_j\|^2=\langle\psi_j,W^2\psi_j\rangle$.
Its empirical mean tends to $1536$ by (8), while scalar Jensen and (7) give an empirical second moment at most $3\cdot1536^2+o_{\Pr}(1)$. For every fixed $0<\theta<1$, the elementary second-moment bound therefore yields

$$
\boxed{
\frac{\#\{j:E_j\in I,\ L^2\|V\psi_j\|^2\ge1536\theta\}}
{\operatorname{rank}P_I}
\ge\frac{(1-\theta)^2}{3}-o_{\Pr}(1).
}
\tag{9}
$$

The mean and the second-moment upper bound are basis independent, so (9) holds for every choice inside degenerate energy blocks. The target ensemble is almost surely simple, but no selection independence is used here.

The new result determines the typical trace scale and its macroscopic energy dependence. It is compatible with the established exponentially small fraction of columns above the much larger scale $\epsilon/L$. Such a fraction can still contain exponentially many exact states. Neither (6), (8), nor (9) bounds the maximum of $L\|VP_E\|^2$, and the original strong subsystem ETH statement remains unresolved.
