# Coarse joint law of the bath and cubic coupling

Status: a joint fixed-moment limit and its consequence for fixed spectral windows are derived below for the actual independent Gaussian coupling families. They describe a resolution above the resonant scale and do not establish eigenstate thermalization. The new arguments have not received independent review.

## Model and limit

Use $L=N-2$ bath Majoranas. Let $H_0$ be the quartic bath with coefficient variance $\binom N4^{-1}$, and let $Q_1,Q_2$ be independent variance-one Hermitian cubic Gaussian operators, independent of $H_0$, as in the [cavity decomposition](cavity-route.md). The expected spectral variance of $H_0$ is $a_0=\binom L4/\binom N4\to1$. Write $\tau_b$ for the normalized bath trace, or its restriction to either bath parity sector when the word is even.

Let $h$ be a standard real Gaussian scalar, and let $c_1,c_2$ be two abstract Hermitian Clifford generators with

$$
c_1^2=c_2^2=1,\qquad c_1c_2=-c_2c_1.
$$

They have the normalized two-dimensional Clifford trace $\tau_c$. The scalar $h$ is independent of them and commutes with them. For every fixed noncommutative polynomial $P$,

$$
\boxed{\tau_b P(H_0,Q_1,Q_2)
\longrightarrow \mathbb E_h\tau_c P(h,c_1,c_2)
\quad\text{in probability}.}
\tag{1}
$$

For even words the same statement holds in each bath parity sector. In particular, the leading coarse joint distribution is a classical Gaussian bath energy independent of a single fermionic mode. This statement does not assert that the matrices commute in operator norm or that their eigenvectors have a product structure.

## Fixed-word proof

Expand a fixed word of length $k$ in its independent Gaussian coupling labels. Wick pairing respects the three colors corresponding to $H_0,Q_1,Q_2$. Each paired label is a uniformly chosen quartic or cubic support. The probability that two distinct paired labels intersect is $O_k(L^{-1})$, by a union bound over the finitely many support pairs.

On the complementary event, the paired labels have disjoint supports. A quartic monomial commutes with every such label. Two different cubic labels anticommute. Each Hermitian monomial squares to the identity, so reducing the word yields exactly the sign of its crossings between cubic Wick pairs. The quartic pairings give ordinary Gaussian moments; the cubic pairings with these crossing signs give the Clifford Wick formula with covariance $\tau_c(c_ic_j)=\delta_{ij}$. The normalization of each quartic pair contributes $a_0$, tending to one. Every trace on the exceptional support-overlap event has modulus at most one. Thus the expected trace in (1) differs from its stated limit by $O_k(L^{-1})$.

For the variance, expand two copies of the trace, with complex conjugation on the second. If a Wick pair connects the two copies and all distinct paired labels are disjoint, its support appears once in each copy. That makes the Clifford trace in each copy vanish. The only leading nonzero pairings are therefore internal to the two copies separately, and their sum is the product of their means. The exceptional overlap event again contributes $O_k(L^{-1})$, so the variance tends to zero.

The parity-sector trace of a Clifford monomial differs from the full trace only when its support is all $L$ bath Majoranas. A fixed word has support size at most $4k$, so this possibility is absent for all sufficiently large $L$. Odd words have zero sector trace because they reverse parity. This proves the stated sector version.

The argument is a fixed-order statement. Its constants depend on the word length, and its disjoint-support simplification is unavailable when the number of paired labels is comparable to or larger than $\sqrt L$, as quantified in [the time-moment note](time-moment-route.md).

## Normalized coupling intensity

Set

$$
V=\frac12(Q_1+iQ_2)^*(Q_1+iQ_2).
$$

It is an even positive operator with $\mathbb EV=I$. In the limiting algebra,

$$
V_\infty=1+i c_1c_2,
\qquad (i c_1c_2)^2=1,
$$

so its spectral measure is $\tfrac12\delta_0+\tfrac12\delta_2$. The physical cavity block has $B^*B=v_NV$ on its domain, with $v_N=2\binom{N-2}{3}/\binom N4$.

The uniform cubic operator-norm bound in [cubic-coupling.md](cubic-coupling.md) makes $\|V\|$ bounded in probability. Equation (1) implies, for every fixed polynomial $p$ and integer $r\ge0$,

$$
\tau_b(p(H_0)V^r)
\longrightarrow
\mathbb E p(h)\,\tau_c(V_\infty^r),
\qquad
\|[p(H_0),V]\|_{2,\tau_b}\longrightarrow0
\tag{2}
$$

in probability. The second assertion follows by expanding the squared normalized Hilbert–Schmidt norm as a fixed polynomial and using that $h$ commutes with $V_\infty$.

## Conditioning on a fixed bath-energy window

Let $I$ be a fixed bounded interval with Gaussian mass $p_I>0$, and put $P_I=\mathbf1_I(H_0)$ in one bath parity sector. Then

$$
\tau_b(P_I)\longrightarrow p_I,
\qquad
\|[P_I,V]\|_{2,\tau_b}\longrightarrow0,
$$

and for every fixed $r\ge1$,

$$
\frac{\tau_b(P_IV^r)}{\tau_b(P_I)}
\longrightarrow\frac{2^r}{2}.
\tag{3}
$$

To justify the functional calculus, approximate $\mathbf1_I$ by polynomials in Gaussian $L^2$. The disorder-averaged spectral measure of $H_0$ converges to the Gaussian law and has uniformly bounded moments of each fixed order. Hence the expected squared approximation error at $H_0$ converges to its Gaussian value, as in the [spectral-coefficient approximation argument](spectral-coefficient.md). On an event where $\|V\|\le K$, replacing the spectral test by its polynomial approximation changes a trace against $V^r$ by at most $K^r$ times the normalized $L^2$ approximation error, and changes the commutator norm by at most $2K$ times that error. First choose $K$ with arbitrarily high probability using the cubic norm bound, then improve the polynomial approximation. This extends (2) and proves (3).

Because the commutator in (3) tends to zero and $\|V\|$ is bounded in probability, telescoping products shows

$$
\tau_b((P_IVP_I)^r)-\tau_b(P_IV^rP_I)\longrightarrow0.
$$

Thus the empirical measure of the compression $P_IVP_I$, normalized by its dimension on $\operatorname{Ran}P_I$, obeys

$$
\boxed{\mu_{P_IVP_I\,|\,\operatorname{Ran}P_I}
\Longrightarrow\frac12\delta_0+\frac12\delta_2
\quad\text{in probability}.}
\tag{4}
$$

This excludes an operator-norm isometry of the cubic coupling on any fixed positive-mass bath-energy window. For example, for every fixed $0<\varepsilon<1$, the fraction of compressed coupling eigenvalues below $\varepsilon$ tends to $1/2$. There are exponentially many coherent directions in that window with small relative coupling, despite the uniform coupling-strength statement for individual independent bath eigenvectors.

## The weak-coupling projection in a fixed window

Define $R=\mathbf1_{[0,1)}(V)$. The threshold is in the gap of the limiting two-point measure; no finite-$N$ spectral gap is assumed. Polynomial approximation in the joint moment statement, using boundedness in probability of $V$, gives

$$
\tau_b(R)\to\frac12,\qquad
\|[P_I,R]\|_{2,\tau_b}\to0,\qquad
\tau_b(P_IR)\to\frac{p_I}{2}.
$$

Therefore the principal-angle compression has the limit

$$
\boxed{\mu_{P_IRP_I\,|\,\operatorname{Ran}P_I}
\Longrightarrow\frac12\delta_0+\frac12\delta_1.}
\tag{5}
$$

Replacing $R$ by the projector onto the lower half of the singular values changes only $o_{\Pr}(d_b)$ dimensions, because the fraction below the fixed threshold tends to $1/2$. The same fixed-window limit then holds. This relates (5) to the numerical convention in the [resonant probe](resonant-probe.md).

The endpoints in (5) differ from the nontrivial angle distribution of independent Haar subspaces. The coarse energy projection and the weak-coupling projection become almost commuting in normalized trace. Their eigenbases can nevertheless be strongly mixed on much finer energy scales.

## Resolution boundary

Statements (3)–(5) use a fixed interval with positive limiting mass. They do not apply to $N$-dependent windows of width $c/\sqrt N$. After such a restriction the dimension normalization tends to zero, while the first nonvanishing support-overlap terms become significant relative to the window. The fixed-order disjoint-support limit deliberately discards precisely the terms responsible for transport on the resonant scale.

The [resonant transport calculation](resonant-transport.md) keeps interaction overlaps and measures motion between the cubic branches. The present coarse law and that nonzero transport are compatible: bath-energy changes are small in variance-one units but order one after multiplication by $\sqrt N$. Establishing the joint law at that latter resolution, with estimates strong enough for every coupled eigenvector, remains an open step in this exploration.
