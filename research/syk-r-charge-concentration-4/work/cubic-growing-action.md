# A growing cubic action bound from actual quotient avoidance

Date: 2026-11-01. Status: the cubic extension of the accepted coefficient-codimension estimate and its odd-endpoint consequence are proved below; independent review is pending. They do not bound endpoint multiplicity or eliminate the complete curl relation. No finite physical-parameter calculation is used.

The unit entry was reread in full. The [actual cohomology codimension theorem](../../syk-r-charge-concentration-3/work/radical-residual-codimension.md), its quotient-avoidance criterion, the accepted lowest-degree factor theorem, and the [odd-endpoint action bridge](cubic-endpoint-action.md) are inputs. The former codimension theorem already applies to $q=3$; only its final growing estimate had been restricted to $q\ge5$.

## Even cubic predecessor

Let $V$ have dimension $2b+2$, and suppose a nonempty full-coefficient open of cubic forms $C_0\in\Lambda^3V$ has no cohomology below degree $b$. Set

$$
s=\left\lfloor\frac{\sqrt b}{48}\right\rfloor.
\tag{1}
$$

Assume first $s\ge1$, and put

$$
\ell=b-s,\qquad m=(2b+2)-\ell=b+2+s.
$$

For the actual cohomology discriminant

$$
Y_s(m,3)=\{F\in\Lambda^3\mathbb C^m:H_F^s\ne0\},
$$

the accepted theorem gives

$$
\operatorname{codim}Y_s(m,3)
\ge c_s(m,3)
\ge s\binom{\lfloor m/(2s)\rfloor}{3},
\tag{2}
$$

using its choice of $2s$ disjoint coefficient blocks. The incoming boundary quotient is already included in $Y_s$ and in that theorem.

All floor and binomial estimates remain valid cubically. Since $s\le\sqrt b/48\le b/48$, one has $m\ge b\ge48s$, and hence

$$
\left\lfloor\frac m{2s}\right\rfloor
\ge\frac m{4s},
\qquad
\left\lfloor\frac m{2s}\right\rfloor\ge3.
$$

For integers $d\ge3$, $\binom d3\ge(d/3)^3$. Therefore

$$
\begin{aligned}
c_s(m,3)
&\ge \frac{m^3}{1728s^2}\\
&\ge \frac{b^3}{1728}\frac{2304}{b}
=\frac43b^2.
\end{aligned}
\tag{3}
$$

The actual Grassmannian dimension is

$$
\ell m=(b-s)(b+2+s)
=b(b+2)-s(s+2).
\tag{4}
$$

The inequality needed is (3) greater than (4), not greater than $2b^2$. Since $s\ge1$ forces $b\ge48^2>6$,

$$
\frac43b^2>b(b+2)>\ell m.
\tag{5}
$$

This is the cubic improvement to the final estimate: the previous coarser comparison with $2b^2$ was unnecessary for the actual quotient flag.

## Simultaneous quotient exclusion and linear action

For a fixed $\ell$-plane $L\subset V$, restriction of cubic coefficients to $V/L$ is surjective. Combining (3)–(5) with the accepted quotient incidence proves, on a nonempty full-coefficient open,

$$
\boxed{H_{C_0\bmod L}^s(V/L)=0
\quad\text{for every }L\in\operatorname{Gr}(\ell,V).}
\tag{6}
$$

Intersect this open with the stipulated lower-gap open. If a nonzero $a\in H_{C_0}^b$ had linear annihilator of dimension at least $\ell$, choose an $\ell$-plane inside that annihilator. The accepted factor theorem identifies its annihilated bottom classes with

$$
\det L\otimes H_{C_0\bmod L}^{b-\ell}(V/L)
=\det L\otimes H_{C_0\bmod L}^{s}(V/L),
$$

contradicting (6). Thus

$$
\boxed{
\dim\operatorname{Ann}_V(a)\le b-s-1,\qquad
\operatorname{rank}(V\to H_{C_0}^{b+1},\ v\mapsto va)
\ge b+s+3
\quad(0\ne a\in H_{C_0}^b).}
\tag{7}
$$

This is simultaneous for every bottom class, including classes depending on the coefficient. It excludes all intrinsic annihilators with residual degree at most $s$ by using a single quotient dimension. No assumption of genericity for every quotient is substituted for the incidence argument.

When $s=0$, the derivation (2)–(7) is not used. The stronger fixed cubic floor $b+5$ from [the accepted low-stratum analysis](../../syk-r-charge-concentration-3/work/radical-annihilator-incidence.md) remains available for $b\ge6$. Combining it with (7) gives the convenient uniform statement

$$
\boxed{
b\ge6:\qquad
\operatorname{rank}(V\to H_{C_0}^{b+1},\ v\mapsto va)
\ge b+\max\left\{5,\ 3+\left\lfloor\frac{\sqrt b}{48}\right\rfloor\right\}
\quad(0\ne a\in H_{C_0}^{b}).}
\tag{8}
$$

All opens in this statement may be intersected with an available generic concentration open. No two-degree-generation or $P_0$ assumption is required for (7)–(8).

## Odd-endpoint quadratic action

At the cubic first-failure predecessor let $\dim W=2p+1$ and

$$
A=H_C^{p-1}(W).
$$

Split $W=V\oplus\mathbb Cz$ with $\dim V=2p$, and write $C=C_0+zB$. The accepted actual bridge injects $A$ into $H_{C_0}^{p-1}(V)$ and transfers the vector action there through the literal coefficient subspace $zV\subset\Lambda^2W$. Put $b=p-1$. Equation (7) therefore gives, when $s=\lfloor\sqrt{p-1}/48\rfloor\ge1$,

$$
\boxed{
m(a):=\operatorname{rank}(\Lambda^2W\to H_C^{p+1},\ D\mapsto Da)
\ge p+s+2
\quad(0\ne a\in A).}
\tag{9}
$$

Combined with the established floor $p+4$ for $p\ge7$, the full generic odd endpoint satisfies

$$
\boxed{
p\ge7:\qquad
m(a)\ge p+\max\left\{4,\ 2+\left\lfloor\frac{\sqrt{p-1}}{48}\right\rfloor\right\}
\quad(0\ne a\in A).}
\tag{10}
$$

The bridge retains the original odd coefficient and its incoming boundaries. In a first-failure argument, the even predecessor concentration needed for this bridge is already available in the smaller dimension.

## Scope

The improvement in (10) grows with $p$ and is an actual quadratic-action rank bound for every endpoint class. It can replace the fixed slice floor in coefficient-rank and curl-incidence arguments. It does not assert that the endpoint dimension is smaller than that rank, nor that an independently chosen matrix model realizes the action. Rank-two and rank-three curl relations, and their retained third correction, still require separate control.
