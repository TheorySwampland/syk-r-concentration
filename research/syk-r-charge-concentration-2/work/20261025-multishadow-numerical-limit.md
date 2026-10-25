# Actual shadow tower and numerical limit

Date: 2026-10-25. Author: Lacia research team.

Status: exact actual shadow identities, two further conormal reductions, and a proved limitation of their scalar numerical relaxation, awaiting independent review. The higher Kruskal–Katona and determinantal inequalities do not strengthen the existing penultimate-shadow cutoff by themselves, even after imposing the endpoint for zero linear annihilator. This is not a principal-cohomology or abstract-module counterexample. No ten-column theorem or new RC range is proved.

The [unit entry](../ENTRY.md) was reread in full. No finite exterior instance, enumeration, or numerical rank calculation is used. This follows the [penultimate-shadow theorem](20261025-penultimate-shadow-rank.md) and retains its actual cohomology quotients.

## Actual tower

Let $q\ge5$ be odd, let $\dim R=n=3q-2$, put $E=\Lambda R$ and $t=q-3$, and let $\gamma\in E_q$ be balanced. Write

$$
H=\operatorname{Ann}(\gamma)/(\gamma),\qquad A=H^q,\qquad B=H^{q+1}.
$$

For $0\ne b\in B$, put

$$
W_b=bA\subset E_{2q+1},\qquad r=\dim W_b=\rho(b),
$$

where the product is literal and independent of cycle representatives. Define

$$
d_k=\dim E_{t-k}b\qquad(0\le k\le t).
$$

Exterior duality and balanced principal generation give the exact identities

$$
\boxed{d_k=\dim E_kW_b.}
\tag{1}
$$

Indeed, the transpose of $E_{t-k}\to H^{2q-2-k}$, $F\mapsto Fb$, has image $bH^{q+k}$. The equality $H^{q+k}=E_kA$ identifies this image with $E_kW_b$. All incoming boundaries disappear only because the other factor is an actual $\gamma$-cycle.

The endpoints and elementary capacities are

$$
\begin{gathered}
d_0=r,\qquad d_t=1,\qquad d_{t-1}=n-\ell,
\qquad \ell=\dim\operatorname{Ann}_R(b),\\
d_k\le\min\left\{\binom n{t-k},\ r\binom nk\right\}.
\end{gathered}
\tag{2}
$$

The second capacity in (2) uses the literal multiplication $E_k\otimes W_b\to E_kW_b$.

Let $\partial_s$ denote the Kruskal–Katona lower-shadow function for $s$-subsets. Every stage satisfies

$$
\boxed{
\partial_{t-k+1}(d_{k-1})
\le d_k
\le(d_{k-1}-q-k+1)(2q-k-1),
\qquad1\le k\le t.
}
\tag{3}
$$

For the lower bound, apply the initial-monomial lower-shadow argument to the literal space $E_{k-1}W_b$, whose complementary exterior degree is $t-k+1$.

For the upper bound, the actual space $E_{t-k}b\subset H^{2q-2-k}$ embeds by vector multiplication into

$$
\operatorname{Hom}(R,E_{t-k+1}b).
$$

Every nonzero class in this space has vector-multiplication rank at least $q+k$. The same relative Cartan proof used in the linear-shadow theorem applies in degree $d=2q-2-k$: its unique primitive has degree $d+1-q\le q-2$, and its compatibility equation lies in the injective range through $q-1$. It gives an actual representative divisible by the volume of the linear annihilator, so that annihilator has dimension at most $d$. Hence the shadow rank is at least $n-d=q+k$.

The displayed matrix space therefore avoids rank at most $q+k-1$. The determinantal codimension bound gives the upper inequality in (3). At $k=1$ this is exactly the proved penultimate-shadow inequality.

## Numerical completion

The following statement concerns only the necessary scalar conditions (2)–(3). It does not construct a cohomology module or assert realizability by a balanced coefficient.

**Proposition.** Suppose $q\ge11$, $1\le r\le\binom nt$, $r\ge q+2$, and

$$
\partial_t(r)\le(r-q)(2q-2).
\tag{4}
$$

Then the complete tower of scalar inequalities (2)–(3) admits an integer sequence with the zero-annihilator endpoint $d_{t-1}=n$. Thus these higher scalar constraints alone give no additional rank exclusion beyond (4) in this range.

Take the first $r$ coordinate $t$-subsets in colex order on $n$ labels, and let $a_k$ be the cardinality of their lower $(t-k)$-shadow. This is a combinatorial formula valid for the whole parameter interval, not an enumeration of exterior instances. The colex shadow is again initial colex, so

$$
a_0=r,\qquad a_t=1,\qquad
a_k=\partial_{t-k+1}(a_{k-1}).
$$

Define the proposed numerical completion by

$$
d_k=a_k\quad(0\le k\le t-2),\qquad
d_{t-1}=n,\qquad d_t=1.
\tag{5}
$$

Because $r\ge q+2>t+1$, the initial family contains all $t$-subsets of a $(t+1)$-set. Every shadow of uniformity $2,\ldots,t-1$ consequently has cardinality at least

$$
\binom{t+1}{2}=\binom{q-2}{2}\ge3q-2=n.
\tag{6}
$$

The last inequality is equivalent to $(q-1)(q-10)\ge0$. Thus all entries $d_1,\ldots,d_{t-2}$ are at least $n$.

The lower-shadow inequalities hold with equality until the last modification. At that step the colex shadow has at most $n$ vertices, and the final inequality is $\partial_1(n)=1$.

The first upper inequality is exactly the assumed condition (4). For all later steps, put $s=t-k$. One has

$$
d_k\le(s+1)d_{k-1}.
$$

For the unchanged shadows this merely counts the $(s+1)$ possible one-element deletions of each $(s+1)$-set. It also holds at the two modified endpoints because $d_{k-1}\ge n$ there.

Whenever $d\ge n$, the difference between the determinantal upper bound and this elementary deletion bound is

$$
\begin{aligned}
&(d-q-k+1)(2q-k-1)-(q-k-2)d\\
&\qquad=(q+1)d-(q+k-1)(2q-k-1)\\
&\qquad\ge q^2-qk+k^2+4q-3>0.
\end{aligned}
\tag{7}
$$

This proves every higher upper inequality in (3).

Finally, all capacity bounds in (2) are retained. The unchanged shadow counts satisfy

$$
a_k\le\binom n{t-k},\qquad
a_k\le r\binom tk\le r\binom nk.
$$

The modified entries are $n=\binom n1$ and $1=\binom n0$, and satisfy the second capacities as well. This proves the proposition, including its canonical endpoints and both generation capacities.

The proposition leaves the actual compatibility of these shadows, the Cartan quotient formulas, and the full quadratic kernel module untouched. Any stronger conclusion must use such additional structure, rather than iterating only the numerical inequalities above.

## Degree-one quotient loss

There is an actual quotient estimate for the first step above the bottom cohomology. If $C\subset A$ has codimension $r\ge q+1$, then

$$
\boxed{
\dim\bigl(B/(RC)\bigr)\le(r-q)(2q-2).
}
\tag{8}
$$

Indeed, the dual of $B/(RC)$ is

$$
\{w\in H^{2q-3}:Rw\subset C^\perp\},
$$

where $C^\perp\subset H^{2q-2}$ has dimension $r$. Every nonzero such $w$ has vector-multiplication rank at least $q+1$, so the same determinantal argument proves (8). If $r\le q$, this quotient is zero.

This is a degree-$(q+1)$ quotient bound. The first loss in the existing conormal decomposition is instead $H^{2q-3}/(E_tC_b)$. Equation (8) does not identify these two losses or propagate to the latter with a constant factor.

## Bounded-rank tangent space

Retain the actual paired kernels

$$
J_b=\ker(E_t\to A^*),\qquad
C_b=\ker(A\xrightarrow{\ b\ }E_{2q+1}),
$$

both of codimension $r$, and put $W_b=bA$. The affine tangent candidate from the conormal calculation is

$$
T_b=(J_bC_b)^\perp
=\{v\in B:vC_b\subset W_b\}.
$$

It is an actual linear subspace of $B$, and

$$
\boxed{
\dim T_b=\kappa(b),\qquad
\rho(v)\le2r\quad(v\in T_b).
}
\tag{9}
$$

To see the rank bound, restrict the literal map $a\mapsto va$ to $C_b$. Its image has dimension at most $r$ because it lies in $W_b$. The remaining quotient $A/C_b$ also has dimension $r$, so it contributes at most another $r$ dimensions. The literal transpose identity identifies this total rank with $\rho(v)$.

Thus the desired bound $\kappa(b)\le10r$ can also be viewed as a dimension bound for these particular bounded-rank linear spaces in the actual multiplier tensor. Ordinary unrestricted-matrix bounds do not give the required constant. Equation (9) retains the same coefficient, the same class $b$, and both of its paired kernels.

## Remaining requirement

The actual additions are the complete tower (1)–(3), the degree-$(q+1)$ quotient estimate (8), and the bounded-rank tangent reformulation (9). The numerical completion proves that higher scalar shadow iteration does not yield an additional rank cutoff on its own. It is not a counterexample to a theorem about balanced principal cohomology. Controlling the actual relations inside $T_b$, or propagating (8) using the full quadratic kernel presentation, remains necessary for a ten-column rank-stratum bound.
