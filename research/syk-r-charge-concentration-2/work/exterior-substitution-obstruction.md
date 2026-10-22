# Exterior substitution obstruction

Date: 2026-10-22. Status: direct algebraic deduction, without finite parameter enumeration or a multiplication-rank computation; not independently reviewed.

The unit [entry](../ENTRY.md) was read in full. This note excludes a scalable construction in which an odd form in abstract generators is evaluated at odd forms on disjoint blocks. The outer coefficient is completely arbitrary, and the local coefficients need not be monomials, invariant forms, or members of a particular sparse family. The result does not disprove generic RC and supplies no new RC parameter range.

## Module decomposition

Let $W$ be a finite-dimensional vector space and let $0\ne B\in\Lambda^sW$, with $s$ odd. Give $\Lambda W$ the structure of a module over $\Lambda(x)$ by making $x$ act as multiplication by $B$.

There is a homogeneous module decomposition

$$
\Lambda W
\cong
\bigoplus_\nu \bigl(\mathbb C u_\nu\oplus\mathbb C Bu_\nu\bigr)
\oplus\bigoplus_\mu\mathbb C h_\mu,
\tag{1}
$$

where $B h_\mu=0$, and the classes $[h_\mu]$ form a homogeneous basis of $H_B$. Moreover one free summand in (1) can be chosen to be exactly $\mathbb C1\oplus\mathbb CB$.

Indeed, choose a homogeneous complement to $\ker B$, then a homogeneous complement to $\operatorname{im}B$ inside $\ker B$. Multiplication by $B$ identifies the first complement with its image. Since $B\ne0$, the element $1$ can be included in the first complement. The claimed decomposition follows. This is a decomposition for the actual local coefficient, with no genericity hypothesis.

Now let

$$
V=\bigoplus_{i=1}^m W_i,
\qquad
\dim W_i=d_i,
\qquad
0\ne B_i\in\Lambda^sW_i,
$$

with the same odd $s\ge3$. Let $r\ge3$ be odd, $m\ge r$, and choose an arbitrary abstract exterior form

$$
F\in\Lambda^r\mathbb C^m.
$$

Evaluate it in the disjoint odd coefficients:

$$
C=F(B_1,\ldots,B_m)\in\Lambda^{q}V,
\qquad q=sr,
\qquad N=\sum_i d_i.
\tag{2}
$$

Tensoring (1) over the blocks gives a direct-sum decomposition preserved by every $B_i$ and therefore by $C$. All signs are the usual graded tensor signs. In particular, these are invariant direct summands of the physical complex itself; no spectral-sequence degeneration is required.

## Inactive block theorem

For each block choose a nonzero homogeneous class $[h_i]\in H_{B_i}^{a_i}$. For any subset $A\subseteq\{1,\ldots,m\}$ with $|A|=r-1$, consider the invariant summand

$$
M_A=
\bigotimes_{i\in A}(\mathbb C1\oplus\mathbb CB_i)
\otimes
\bigotimes_{i\notin A}\mathbb C h_i.
\tag{3}
$$

Each monomial of $F$ contains $r$ distinct generators, while only $r-1$ of them can act nontrivially on (3). Thus the differential vanishes identically on $M_A$. Because this is a direct summand, none of its vectors is a boundary from another summand. Consequently

$$
\boxed{
P_C(t)\ \succeq\
t^{\sum_{i\notin A}a_i}(1+t^s)^{r-1},
}
\tag{4}
$$

where $\succeq$ denotes coefficientwise inequality and $P_C(t)=\sum_p h_C^p t^p$.

In particular,

$$
\boxed{
h_C^{\sum_{i\notin A}a_i}>0.
}
\tag{5}
$$

These lower bounds hold for every outer coefficient $F$, including the most general degree-$r$ form, and for every choice of the nonzero local coefficients. A zero local coefficient merely makes the construction more degenerate and is unnecessary for the obstruction.

### A uniform local degree bound

For every odd $s\ge3$ and every $d\ge s$, the local complex of any nonzero $s$-form on $d$ variables has a nonzero cohomology class in some degree

$$
a\le \left\lfloor\frac{d-s}{2}\right\rfloor+1.
\tag{6}
$$

Here only top-wedge duality and the nonzero-index pattern from the [specified problem](../input/39-syk-r-charge-concentration.md) are used: there are $s$ nonzero residue indices for even $d$, and $s-1$ for odd $d$, the sole zero being the tied-center residue. This index fact is independent of RC.

To see (6), put $b=\lfloor(d-s)/2\rfloor+1$ and suppose that all cohomology in degrees at most $b$ vanishes. Duality then restricts the full support to $[b+1,d-b-1]$. For even $d$ this interval has $s-2$ integer degrees, and for odd $d$ it has $s-3$ integer degrees. It cannot meet all the $s$, respectively $s-1$, residues having nonzero Euler index. Euler–Poincaré gives a contradiction. An empty interval is treated in the same way.

Choose the classes in (5) with this degree bound. For arbitrary block dimensions,

$$
\boxed{
\min\{p:h_C^p\ne0\}
\le
\min_{|A|=r-1}
\sum_{i\notin A}
\left(\left\lfloor\frac{d_i-s}{2}\right\rfloor+1\right).
}
\tag{7}
$$

Thus the inactive blocks can be chosen to minimize the displayed actual cohomology-degree bound.

### Arbitrary block dimension

The whole substitution family fails RC whenever

$$
\boxed{N>q+6.}
\tag{7a}
$$

This assertion permits arbitrary $d_i\ge s$. Set $K=m-r+1$ and choose the $K$ smallest local bounds in (7). Their sum is at most $K/m$ times the sum of all bounds. Hence the forced degree satisfies

$$
2p\le\frac{m-r+1}{m}(N-ms+2m).
\tag{7b}
$$

Put $x=m-r\ge0$ and $y=N/m-s\ge0$. Subtracting the right side of (7b) from $N-q$ gives

$$
D=(s-2)x+(r-1)y-2.
\tag{7c}
$$

If $D\le0$, write $A=(s-2)x+(r-1)y\le2$. Since $s,r\ge3$, one has $x+2y\le A$ and $x\le2$. Therefore

$$
\begin{aligned}
N-q&=sx+ry+xy\\
&=A+2x+y+xy\\
&\le A+2x+3y\le3A\le6.
\end{aligned}
$$

Under (7a), this is impossible, so $D>0$ and $p<(N-q)/2$. The polynomial summand (4) also supplies a class at $p+s$. As explained below, these two degrees ensure a forbidden class in a nonzero-index residue even when $N$ is odd. Thus (7a) excludes the specified RC profile, not only closed-window concentration.

In particular, no composition of this form can reach the current first unresolved uniform range beyond $3q+2$. The stronger threshold $q+6$ is a consequence of the block decomposition itself and is not asserted to be optimal.

## Equal block consequence

Suppose $d_i=d$ for every $i$, so $N=dm$. Equations (5) and (6) give a nonzero class in a degree

$$
p\le (m-r+1)\left(\left\lfloor\frac{d-s}{2}\right\rfloor+1\right).
\tag{8}
$$

The simpler integer inequality

$$
\boxed{
(s-2)(m-r)+(r-1)(d-s)>2
}
\tag{9}
$$

therefore rules out the specified RC profile for every coefficient in (2). In fact,

$$
\begin{aligned}
N-q-2p
&\ge dm-sr-(m-r+1)(d-s+2)\\
&=(s-2)(m-r)+(r-1)(d-s)-2>0.
\end{aligned}
\tag{10}
$$

This places the forced class strictly below $(N-q)/2$. For even $N$ every residue has nonzero index. For odd $N$, put $L=(N-q)/2$. If $p$ belongs to the sole zero-index residue, then $L-p$ is a positive multiple of $q=sr$. But (4) also gives a nonzero class at $p+s$, with

$$
p+s<L,
\qquad
p+s\not\equiv L\pmod q.
\tag{10a}
$$

Thus one of the two forced degrees $p$ and $p+s$ is off-window in a nonzero-index residue. This addresses the omitted odd-dimensional residue explicitly and proves failure of the individual-coefficient RC profile in either parity.

In particular (9) always holds when $N>3q+2$. To check this without scanning parameters, put $x=m-r\ge0$ and $y=d-s\ge0$. If (9) failed, then

$$
(s-2)x+(r-1)y\le2.
$$

For $y=0$, this gives $sx\le2s\le2sr+2$. For $y\ge1$, the inequalities $s,r\ge3$ force $y=1$, $r=3$, and $x=0$, so $N-q=3$. Either case contradicts

$$
N-q=sx+ry+xy>2sr+2.
$$

Hence this entire family cannot provide an RC witness beyond the accepted uniform theorem's current $N\le3q+2$ boundary.

The conclusion is stronger than a fixed-core obstruction in one respect: the number of blocks, their dimensions, the local coefficients, and the full outer polynomial can all vary. Increasing the complexity of $F$ cannot repair (3), because its differential is identically zero there for degree reasons.

## Free block consequence

There is also an invariant summand obtained by using $\mathbb C1\oplus\mathbb CB_i$ in every block. It is exactly the exterior algebra in the abstract generators, with exterior grading multiplied by $s$. Consequently

$$
\boxed{
P_C(t)\ \succeq\ P_F(t^s),
}
\tag{11}
$$

where the right side is the actual cohomology polynomial of multiplication by $F$ on $\Lambda\mathbb C^m$. Applying (6) to $(m,r)$ gives the further universal bound

$$
\min\{p:h_C^p\ne0\}
\le s\left(\left\lfloor\frac{m-r}{2}\right\rfloor+1\right).
\tag{12}
$$

This applies to unequal block dimensions as well. It excludes concentration whenever twice the right side is smaller than $N-q$. Even an eventual proof of abstract RC for $F$ would not remove this embedded cohomology; the degree rescaling and the physical ambient dimension must still be compatible.

## Weighted substitution

The invariant-summand argument also applies when the local odd degrees $s_i$ differ, including when the total interaction order $q$ is prime. Give the abstract generator $x_i$ weight $s_i$, and let $F$ be any weighted-homogeneous exterior polynomial of weight $q$. Let $\mathcal H$ be the collection of subsets indexing its nonzero monomials. If $A$ contains no member of $\mathcal H$, then the physical differential again vanishes on the summand with free strings in $A$ and local cohomology lines elsewhere. Thus

$$
\boxed{
P_C(t)\ \succeq\
t^{\sum_{i\notin A}a_i}
\prod_{i\in A}(1+t^{s_i}),
\qquad
a_i\le\left\lfloor\frac{d_i-s_i}{2}\right\rfloor+1.
}
\tag{13}
$$

For instance, $\sum_{i\in A}s_i<q$ suffices to make $A$ contain no monomial support, regardless of the coefficients of $F$. Equation (13) is a support-hypergraph obstruction, without assuming equal weights or a complete outer polynomial.

If its lowest degree $p$ is below $(N-q)/2$ and $A$ contains an index with $0<s_i<q$, it excludes the specified RC profile in both parities by the same two-degree argument: a forbidden $p$ in the zero-index residue has $L-p\ge q$, so $p+s_i<L$ gives a nonzero-index forbidden degree. No general threshold as sharp as (7a) is claimed for arbitrary weights.

## Remaining construction question

The obstruction concerns coefficients that are polynomials solely in one odd generator from each disjoint block. Terms that use partial local forms or additional local generators can leave this invariant decomposition and may remove the forced summand. Their actual coupling is a separate problem.

Thus a successful tensor construction beyond the known range must break the one-generator-per-block architecture. Equations (3) and (11) identify the precise invariant subcomplexes that must be coupled, instead of merely reporting that a particular coefficient choice has insufficient rank. No construction accomplishing that coupling uniformly has been established here.
