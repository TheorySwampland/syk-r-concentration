# Reversible composition with a positive transfer anomaly

Status: a reversible Markov model on a countable weighted tree realizes a nonzero shared anomaly, the exact cubic-channel composition law, all the stated low transfer moments uniformly over source vertices, and compactly supported one-step and cubic transfers. This extends the [positive-measure compatibility construction](positive-transfer-pair.md) to reversible composition. It is an infinite, semifinite model, not a finite normalized-trace model, an iid quartic ensemble, or a Clifford channel. Those limitations are essential. The derivation awaits independent review.

The [entry](../ENTRY.md) was read in full. Fix $0<a\le1$ and put

$$
\theta=4\sqrt a,\qquad h=15a/64,\qquad
s=(492+h)/21,\qquad p=4s-37.
\tag{1}
$$

Let $u<v$ be the two roots of $t^2-st+p$, and set

$$
w_u=\frac{v-4}{u(v-u)},\qquad
w_v=\frac{4-u}{v(v-u)},\qquad
w_0=\frac{3(s-11)}p.
\tag{2}
$$

These are positive weights summing to one, as in the positive-pair construction. For the indicated range of $a$, $2<u<3<v<24$ and $w_0>3/5$. The root bounds follow by evaluating the quadratic at $2,3,4$; in particular its values at $2$ and $3$ are $2s-33>0$ and $s-28<0$. Also $23<s<24$ and $p<59$, so $w_0>36/59>3/5$.

## Skew transfer measure

Put $x_u=4\sqrt u$, $x_v=4\sqrt v$, and

$$
\delta_u=-\frac{\theta}{64\sqrt u(v-u)},
\qquad
\delta_v=\frac{\theta}{64\sqrt v(v-u)}.
$$

Define

$$
\nu_\theta=w_0\delta_0
+\frac{w_u+\delta_u}{2}\delta_{x_u}
+\frac{w_u-\delta_u}{2}\delta_{-x_u}
+\frac{w_v+\delta_v}{2}\delta_{x_v}
+\frac{w_v-\delta_v}{2}\delta_{-x_v}.
\tag{3}
$$

Every weight is positive. Indeed,

$$
\frac{|\delta_u|}{w_u}
=\frac{\theta\sqrt u}{64(v-4)}<1,
\qquad
\frac{|\delta_v|}{w_v}
=\frac{\theta\sqrt v}{64(4-u)}<1,
$$

using $\theta\le4$, $u<3$, $v>20$, and $v<24$. Its support is contained in $(-24,24)$.

The sign splits preserve every even moment. Their first and third moments are respectively zero and $\theta$, since

$$
\delta_ux_u+\delta_vx_v=0,
\qquad
\delta_ux_u^3+\delta_vx_v^3=\theta.
$$

Consequently the moments $m_j=\int x^j\,d\nu_\theta(x)$ satisfy

$$
\begin{gathered}
m_1=0,\quad m_2=16,\quad m_3=\theta,\quad
m_4=1024,\quad m_6=151552,\\
m_8=41943040+960\theta^2
=41943040+15360a.
\end{gathered}
\tag{4}
$$

The fifth and seventh moments are not prescribed by the input being modeled and are allowed to take their values from (3). In particular this construction does not assume vanishing odd transfer moments.

## Why triple composition preserves the anomaly

For three independent increments with law $\nu_\theta$, the sixth moment of their sum is

$$
\begin{aligned}
\int x^6\,d\nu_\theta^{*3}(x)
&=3m_6+90m_4m_2+90m_2^3+60m_3^2\\
&=2297856+60\theta^2
=2297856+960a.
\end{aligned}
\tag{5}
$$

The term $60m_3^2$ is the sum of the three multinomial terms of type $(3,3,0)$. Likewise the second and fourth moments of $\nu_\theta^{*3}$ are $48$ and $7680$. Equations (4)–(5) give

$$
m_8-16\int x^6\,d\nu_\theta^{*3}(x)=5177344.
\tag{6}
$$

Thus the shared anomaly has an elementary composition interpretation: a nonzero third transfer moment contributes positively to the cubic sixth moment. The scalar cancellation does not remove that contribution.

Translation by increments with law $\nu_\theta$ already gives a Markov composition model. It is not reversible with respect to Lebesgue measure because $\nu_\theta$ is skew. The next construction addresses reversibility explicitly.

## Weighted-tree realization

Write the four nonzero atom masses and increments of (3) as $(r_j,x_j)$, so $\sum_jr_j=1-w_0$ and $0<r_j<1$. Choose an integer $N\ge6$. Construct an infinite rooted tree as follows. At every vertex $v$:

* Put a holding-loop conductance $Nw_0$.
* For each nonzero atom $j$, attach $N$ new child vertices, each joined to $v$ by an undirected edge of conductance $r_j$.
* Assign each such child the energy $H(v)+x_j$, starting with $H$ equal to zero at the root.

Irrational masses cause no problem: they are edge conductances, and the number of children of each type is the integer $N$. If $c_v$ is the conductance of the parent edge, with $c_v=0$ at the root, the total conductance at $v$ is

$$
\pi(v)=N+c_v,\qquad 0\le c_v\le1.
$$

Let $P$ be the Markov transition kernel obtained by dividing every incident conductance by $\pi(v)$. It is reversible because

$$
\pi(v)P(v,w)=\pi(w)P(w,v)
$$

on every edge. Accordingly $P$ is self-adjoint on $\ell^2(\pi)$. The measure $\pi$ is infinite; it is not a normalized probability measure.

At every vertex the one-step energy-increment law is

$$
\nu_v=\frac{N}{N+c_v}\nu_\theta
+\frac{c_v}{N+c_v}\delta_{-x_{\mathrm{parent}(v)}},
\tag{7}
$$

with the second term absent at the root. It differs from $\nu_\theta$ in total variation by at most $1/N$, uniformly over all vertices. At each step, the forward-or-holding part has law exactly $\nu_\theta$, independently of the current vertex. Coupling at the successive steps therefore shows that the three-step increment law differs from $\nu_\theta^{*3}$ in total variation by at most $3/N$. All one-step increments have modulus less than $24$ and all three-step increments have modulus less than $72$.

It follows that each fixed moment in (4), and each fixed three-step moment in (5), has an error $O_k(72^k/N)$ uniformly over every source vertex. No stationary average or typical-source qualification is used here. At the root the one-step moment equalities are exact.

## Exact finite-size channel composition

For the actual Clifford channels, the combinatorial identity is

$$
\Sigma_1^3=\alpha_L\Sigma_3+\beta_L\Sigma_1,
\qquad
\alpha_L=\frac{(L-1)(L-2)}{L^2},\qquad
\beta_L=\frac{3L-2}{L^2},\qquad \alpha_L+\beta_L=1.
\tag{8}
$$

The model can obey this exact relation while retaining positivity. Since $w_0>3/5$ and $N\ge6$,

$$
P(v,v)=\frac{Nw_0}{N+c_v}>\frac12.
$$

Thus $Q=P-\tfrac12 I$ has nonnegative kernel, and
$P^2-\tfrac14I=Q+Q^2$ has nonnegative kernel. For every $L\ge12$, $\beta_L<1/4$, so

$$
K_{3,L}=\frac{P^3-\beta_LP}{\alpha_L}
\tag{9}
$$

is a positive Markov kernel: its numerator is $P(P^2-\beta_LI)$, a product of kernels with nonnegative entries, and its row sum is $1-\beta_L=\alpha_L$. It is reversible with respect to $\pi$, since it is a real polynomial in the self-adjoint kernel $P$. Equation (8) holds exactly with $(\Sigma_1,\Sigma_3)=(P,K_{3,L})$.

Choose $N=L^2$. Equations (4)–(7) and (9) then give, uniformly over every source vertex,

$$
\begin{aligned}
M_{1,8}&=41943040+15360a+O(L^{-2}),\\
M_{3,6}&=2297856+960a+O(L^{-1}),\\
M_{1,8}-16M_{3,6}&=5177344+O(L^{-1}).
\end{aligned}
\tag{10}
$$

The second and fourth cubic transfer moments are $48+O(L^{-1})$ and $7680+O(L^{-1})$. The lower single-channel even moments in (4) have errors $O(L^{-2})$. All constants are uniform over source vertices; they may depend on the fixed moment order. The $O(L^{-1})$ terms in (10) come from the exact finite-size composition weights, rather than from a loss of positivity.

## Analytic bound and precise scope

Put $G=H/\sqrt L$. The positive kernels $P$ and $K_{3,L}$ have transfer support at most $24$ and $72$ in physical energy $\sqrt L(G'-G)$. Their Stinespring transfer columns therefore satisfy, simultaneously at every nonnegative integer order $m$,

$$
\|W_{1,m}\|\le24^m,
\qquad
\|W_{3,m}\|\le72^m.
\tag{11}
$$

For example the edge-space Stinespring isometry sends a source function to its value at the source endpoint, with measure $\pi(v)P(v,w)$; the $m$th transfer column multiplies by $(H(w)-H(v))^m$. Equation (11) is immediate from the bounded increment support. The same construction applies to $K_{3,L}$.

These bounds are stronger than the inherited factorial transfer-column bounds with physical constant $a_L>266$. They also imply all corresponding exponential transfer-tail bounds. Because this model is commutative, its transfer-measure inequalities hold as operator inequalities under every source compression, including arbitrary coherent vectors in a source energy window; a shift of the window center costs only the usual factor $e^{tw}$.

The construction demonstrates that positivity, bounded analytic transfer columns, reversible composition, and the listed uniform moment identities can coexist with a fixed positive anomaly. It does not construct Majorana generators, their mixed Jacobian tensors, a finite-dimensional normalized trace, or iid quartic coefficients. In particular it does not prove that the anomaly survives in SYK. A deterministic implication using those additional finite Clifford or iid structures is still possible, but it must use information beyond the transfer constraints realized here.
