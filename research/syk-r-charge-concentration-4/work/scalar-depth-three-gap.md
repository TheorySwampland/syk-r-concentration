# Separation of scalar depth three kernel spins

Date: 2026-11-01. Status: complete symbolic separation of the stable matched-spectrum candidate spins and exclusion of spin three for $h\ge5$, pending independent review. The actual representation-boundary determinants and the joint $h=4$ normal are separate inputs to the full-channel injection theorem. No physical parameter pair or numerical exterior rank is sampled.

The [entry](../ENTRY.md) was read in full. The full scalar body is $M_{3,0}$, with critical source $S_2=R_2\oplus R_0$ and actual quotient target $S_4/\mathcal H_4$. Its [symbolic spectrum implementation](scalar_depth_three.py) uses the perfect quotient pairing from $(Y^2-4XZ)^3$.

## Candidate equations

Put $n=2h\ge8$, $N=n(n+2)=4h(h+1)$, and $B=T(T+1)$. The scalar-depth-three odd stable determinant has nonzero prefactor times

$$
\begin{aligned}
P(N,B)={}&64B^4-(144N+512)B^3
+(112N^2+256N+768)B^2\\
&+(-34N^3+80N^2-192N)B
+3N^4-12N^3-96N^2.
\end{aligned}
\tag{1}
$$

The physical odd stable range is $3\le T\le n-3$. The even stable candidates satisfy one of

$$
T=h\text{ with }h\text{ even},
\qquad T(T+1)=2h(h+1)+2\text{ with }T\text{ even}.
\tag{2}
$$

Each equation in (2) has at most one nonnegative solution. The analysis below is slightly stronger than separation within the stable ranges: it treats all positive odd roots of (1), and all positive even roots in (2), before deleting any absent representation summand. It does not infer a boundary determinant by retaining an absent summand.

## Two odd candidates at distance two

The exact resultant with respect to $N$ is

$$
\begin{aligned}
&\operatorname{Res}_N\bigl(P(N,T(T+1)),P(N,(T+2)(T+3))\bigr)\\
={}&402653184\,T^4(T-7)(T-5)(T-3)(T+1)^3(T+2)^3(T+3)^4\\
&\qquad\times(T+6)(T+8)(T+10)(2T+3)^4\,F(T),
\end{aligned}
\tag{3}
$$

where

$$
F(T)=T^4+6T^3+253T^2+732T-704.
$$

This last factor is positive for every real $T\ge1$: writing $T=x+1$ gives

$$
F(x+1)=x^4+10x^3+277x^2+1260x+288.
\tag{4}
$$

Thus two positive odd candidates at distance two require $(T-3)(T-5)(T-7)=0$. Their common $N$ is determined without a parameter search. Over $\mathbb Q[N,T]$, the exact reduced lexicographic Gröbner basis is

$$
\boxed{
\left\langle
P(N,T(T+1)),\ P(N,(T+2)(T+3)),\ (T-3)(T-5)(T-7)
\right\rangle
=\langle N-80,\ (T-3)(T-5)(T-7)\rangle.}
\tag{5}
$$

The resulting positive physical solution of $n(n+2)=80$ is $n=8$, or $h=4$. Consequently no two odd stable kernel candidates are at distance two when $h\ge5$.

For a compact check of the symmetry in (3), set $w=T(T+3)$. The same resultant is

$$
402653184\,w^4(w-70)(w-40)(w-18)(w+2)^3(4w+9)^2
(w^2+244w-704).
$$

The factors $w-18,w-40,w-70$ are exactly the three algebraic possibilities retained in (5). This does not add any physical summand at a boundary.

## An odd candidate adjacent to an even candidate

Write the even spin as $e$. If it belongs to the first family in (2), then $N=4e(e+1)$ and $e=h\ge4$. Direct substitution in the actual quartic gives

$$
\begin{aligned}
P(4e(e+1),(e-1)e)
&=-128e^3(e-4)(e-1)(e+1)(e+2)(e+5),\\
P(4e(e+1),(e+1)(e+2))
&=-128e(e-4)(e-1)(e+1)^3(e+2)(e+5).
\end{aligned}
\tag{6}
$$

The only positive physical possibility is $e=4$, again $h=4$.

For the second even family, $N=2e(e+1)-4$. Since $N\ge80$, the even spin has $e\ge6$. The corresponding exact identities are

$$
\begin{aligned}
P(2e(e+1)-4,(e-1)e)
&=-32e(e-6)(e-2)(e-1)^2(e+2)(e+7),\\
P(2e(e+1)-4,(e+1)(e+2))
&=32(e-6)(e-1)(e+1)(e+2)^2(e+3)(e+7).
\end{aligned}
\tag{7}
$$

The only physical possibility is $e=6$, which gives $N=80$ and $h=4$. Hence no odd candidate is adjacent to an even candidate for $h\ge5$.

These substitutions are eliminations along whole symbolic resonance families. They are not finite checks at selected $(q,N)$.

## The two even families

If both even families occur, write their spins as $h<e$. Their difference is a positive even integer. If $e-h=2$, the second equation in (2) becomes

$$
(h+2)(h+3)=2h(h+1)+2,
\qquad (h-4)(h+1)=0.
$$

Thus the only physical gap-two pair is $h=4$, with even spins four and six. For every $h\ge5$, any two distinct even kernel candidates are at distance greater than two.

## The small-spin normal exception

The quadrupole repair theorem excludes total spin three from its nonsingular conclusion, so that label must be treated explicitly. Equation (1) gives

$$
\begin{aligned}
P(N,2)&=N(N-8)(3N^2-56N+64),\\
P(N,12)&=3(N-80)(N^3-60N^2+864N-2304).
\end{aligned}
\tag{8}
$$

The first is positive for $N\ge80$. For the second, writing $N=80+x$ makes its cubic factor

$$
x^3+180x^2+10464x+194816>0\qquad(x\ge0).
\tag{9}
$$

Thus the odd algebraic candidate set has no spin one in the active range, and spin three occurs only at $h=4$. Both even families already have spin greater than three for $h\ge4$.

## Uniform conclusion and the exceptional joint kernel

**Theorem.** For every integer $h\ge5$, all distinct stable matched-kernel candidate spins from (1)--(2) have distance greater than two, and every such spin is greater than three.

An actual relative spin-two normal therefore has no cross term between distinct stable candidate kernel representations in this range. Once the self-projected reduced normal is proved nonzero on each complete matched kernel representation, the [quadrupole repair theorem](quadrupole-repair.md) can be applied simultaneously to the finitely many separated blocks.

At $h=4$, separation is false. In addition to the two even candidates four and six, the odd algebraic polynomial has roots at spins three, five, seven, and nine. The stable odd representations three and five are present. The actual upper boundary must decide the other odd labels. A normal argument at $h=4$ must retain the complete joint kernel and all allowed cross terms; it cannot be reduced to separate quadrupoles, and in particular cannot retain only the even pair.

The complete exact resultant, family substitutions, and ideal reduction are generated by [scalar_depth_three_gap.py](scalar_depth_three_gap.py) and saved in [scalar-depth-three-gap.json](scalar-depth-three-gap.json). Both the size and total-spin variables remain symbolic throughout these eliminations. This note supplies no assertion about the remaining self-normal coefficients or the actual boundary matrices, and does not by itself prove generic channel injection or RC.
