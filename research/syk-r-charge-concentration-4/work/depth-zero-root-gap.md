# Surviving depth-zero roots have a uniform spin gap

Date: 2026-11-01. Status: the exact Clebsch–Gordan coordinate criterion and gap theorem below have complete uniform derivations. Together with the [actual lift-parity theorem](depth-zero-lift-parity.md), they eliminate every spin-two coupling between distinct surviving root sectors. They do not prove nonvanishing of the reduced self-normal.

The [entry](../ENTRY.md) was reread in full. The [Casimir compression theorem](depth-zero-casimir-compression.md) and the actual antisymmetric-lift criterion are used as inputs. No fixed-label table, finite physical-parameter enumeration or numerical rank computation is used.

## Full magnetic chain and its central compression

Let $c\ge2$, $h\ge2c-1$, and set

$$
M=c+1,\qquad H=h(h+1).
$$

The physical inequalities give $h\ge M$. In the weight-$M$ space of $R_h\otimes R_h$, use the orthonormal product basis

$$
|j\rangle=|h,j\rangle\otimes|h,M-j\rangle,
\qquad M-h\le j\le h.
\tag{1}
$$

The full total Casimir $\mathcal T=(\mathbf J_1+\mathbf J_2)^2$ is tridiagonal, with

$$
\mathcal T_{jj}=2H+2j(M-j),
$$

$$
\boxed{
b_j=\mathcal T_{j,j+1}
=\sqrt{[H-j(j+1)]
\,[H-(M-j)(M-j-1)]}.
}
\tag{2}
$$

All neighboring coefficients in the full index interval are positive. The central principal block on $j=1,\ldots,c=M-1$ is exactly $J_c$ from the compression theorem. Reflection $j\mapsto M-j$ is the exchange of the two physical spins.

For clarity, the link from the omitted coordinate $j=0$ to the first central coordinate is

$$
\boxed{b_0=\sqrt{H[H-M(M-1)]}>0.}
\tag{3}
$$

This remains positive when $h=M$, where $j=0$ is the endpoint of the full magnetic chain. No omitted boundary coefficient is presumed to vanish.

The full weight-$M$ eigenvectors are the normalized coupled states $|T,M\rangle$, once each for

$$
M\le T\le2h,
\qquad \mathcal T|T,M\rangle=T(T+1)|T,M\rangle.
$$

Write their product coordinates as

$$
F_T(j)=\langle h,j;h,M-j\mid T,M\rangle.
\tag{4}
$$

Since $h$ is integral, auxiliary exchange gives

$$
F_T(M-j)=(-1)^T F_T(j).
\tag{5}
$$

## Exact coordinate criterion for the selected root

Put

$$
f_T=F_T(0)=\langle h,0;h,M\mid T,M\rangle.
\tag{6}
$$

**Coordinate theorem.** For $M\le T\le2h$, the following are equivalent:

* $f_T=0$.
* $T(T+1)$ is an eigenvalue of $J_c$ whose central reflection sign is $(-1)^T$.

If $f_T=0$, equation (5) also gives $F_T(M)=0$. Restricting the full eigenvalue equation to $j=1,\ldots,M-1$ therefore gives the central Dirichlet eigenvalue equation. The restricted vector is nonzero: otherwise the full irreducible Jacobi recurrence would have consecutive zero coordinates and would force the entire coupled vector to vanish. Its reflection sign is (5).

Conversely suppose a nonzero central eigenvector $v$ has eigenvalue $T(T+1)$ and reflection sign $\varepsilon=(-1)^T$. A second-order Jacobi recurrence with the specified reflection sign has only one local solution up to scale at the center. If the center is an edge, its two central coordinates are related by $v_{r+1}=\varepsilon v_r$, and neither can vanish. If the center is a vertex, an odd solution has zero center and nonzero neighboring coordinate, while an even solution has nonzero center and its neighboring coordinate is fixed by the center equation. Vanishing of both necessary initial coordinates would force the whole solution to be zero.

The full coupled eigenvector $F_T$ has that same reflection sign. Its central coordinates are consequently proportional to those of $v$, and the recurrence propagates this proportionality throughout the central block. Subtract the central eigenvalue equation from the full equation at $j=1$. The only extra term is $b_0F_T(0)$. Equation (3) therefore gives $f_T=0$, proving the converse.

The [lift-parity theorem](depth-zero-lift-parity.md) identifies the actual antisymmetric root precisely with this reflection condition. Hence the surviving raw-compound root spins are exactly the zeros of the one coordinate sequence (6). This statement does not identify all crossed roots with zeros of that coordinate.

## The dual tridiagonal matrix

We next express $J_{1,z}$ in the coupled basis $|T,M\rangle$. Its diagonal is $M/2$, and phases can be chosen so that its neighboring entries are

$$
\boxed{
a_T=\langle T+1,M|J_{1,z}|T,M\rangle
=\frac12\sqrt{
\frac{[(T+1)^2-M^2]
[(2h+1)^2-(T+1)^2]}
{(2T+1)(2T+3)}}.
}
\tag{7}
$$

There are no other off-diagonal entries. Every $a_T$ is strictly positive for

$$
M\le T\le2h-1,
$$

while the endpoint coefficients are $a_{M-1}=a_{2h}=0$.

Here is a derivation retaining the exact normalization. Put $\mathbf W=\mathbf J_1-\mathbf J_2$ and $\mathbf J=\mathbf J_1+\mathbf J_2$. Then

$$
\mathbf W^2=4H-\mathbf J^2,
\qquad \mathbf J\cdot\mathbf W=0.
$$

The vector operator $\mathbf W$ has only adjacent-spin blocks: the rank-one selection rule permits $T-1,T,T+1$, and its odd exchange parity excludes the diagonal block. Since $J_{1,z}=(J_z+W_z)/2$, this already gives the diagonal $M/2$.

Let $r_T$ be the squared Hilbert–Schmidt norm of the complete vector block from spin $T$ to spin $T+1$, summed over its three Cartesian components. Tracing $\mathbf W^2$ on spin $T$ gives the exact recurrence

$$
r_{T-1}+r_T=(2T+1)[4H-T(T+1)],
\qquad r_{-1}=0.
$$

Its solution is

$$
\boxed{r_T=(T+1)[(2h+1)^2-(T+1)^2].}
\tag{8}
$$

The vector-operator ladder relations fix the zero-component magnetic dependence to be

$$
\langle T+1,M|W_z|T,M\rangle
=q_T\sqrt{(T+1)^2-M^2}.
$$

By rotational invariance, the squared norm of the full vector block is three times that of its $z$ component. Summing over $M=-T,\ldots,T$ gives

$$
r_T=(2T+1)(T+1)(2T+3)q_T^2.
$$

Combining this with (8), and dividing by two to pass from $W_z$ to $J_{1,z}$, proves (7). In particular the last nonzero link and the first nonzero link are both strictly positive in the stated physical range.

## A nonzero diagonal excludes close coordinate zeros

The product vector $|h,0\rangle\otimes|h,M\rangle$ is a zero-eigenvalue vector of $J_{1,z}$. Its coordinates in the coupled basis are $f_T$, up to the harmless real phase choice used in (7). Therefore

$$
\boxed{
-\frac M2 f_T
=a_T f_{T+1}+a_{T-1}f_{T-1},
\qquad M\le T\le2h.
}
\tag{9}
$$

This is a genuine irreducible Jacobi recurrence on the entire coupled interval. Its coordinate vector is nonzero and has squared norm one.

The endpoint coordinates $f_M$ and $f_{2h}$ cannot vanish. Either vanishing would force the next coordinate to vanish by the corresponding boundary row of (9), and then force every coordinate to vanish by propagation.

Two consecutive interior zeros are likewise impossible: the row at one of them forces the next outward coordinate to vanish, and recurrence propagation reaches an endpoint. Finally, if

$$
f_T=f_{T+2}=0,
$$

the middle row of (9) gives $-(M/2)f_{T+1}=0$. Since $M=c+1>0$, the middle coordinate is also zero, reducing to the excluded consecutive-zero case.

**Gap theorem.** Any two distinct zeros of (6) satisfy

$$
\boxed{|T-T'|\ge3.}
\tag{10}
$$

When $h=M$, the coordinate $j=0$ is itself an endpoint of the original magnetic Jacobi matrix. Every full magnetic eigenvector has nonzero endpoint coordinate, so the selected root set is empty in that boundary case. The general argument above remains valid there.

## Consequence for the actual spin-two normal

By the coordinate theorem and the actual lift-parity criterion, (10) applies to every pair of distinct root sectors that survive in the antisymmetric raw compound. A spin-two operator can connect $R_T$ to $R_{T'}$ only when $|T-T'|\le2$. Consequently

$$
\boxed{
\pi_{T'}\dot{\mathcal C}_{G}\pi_T=0
\quad\text{for every actual spin-two direction }G
\text{ and distinct surviving roots }T,T'.
}
\tag{11}
$$

The normal is therefore block diagonal on the entire surviving radical, uniformly in $c$ and $h$. The unresolved all-label normal problem is reduced to its self-coefficients $\kappa_c(h,T)$, with no hidden coupling between nearby surviving roots.

The compression already gives $T\ge c+2\ge4$ for such roots. Thus the exceptional spin-three quadrupole is absent. If all surviving self-coefficients are proved nonzero, the [quadrupole theorem](quadrupole-repair.md), followed by finite intersection of the corresponding open subsets of the same direction space, supplies one invertible actual normal on the whole kernel. Nonvanishing of those self-coefficients is not proved here.
