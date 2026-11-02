# The exact cross kernel on a two-variable complete intersection

Date: 2026-11-01. Status: complete symbolic classification, pending independent review. The formula below includes every complete-intersection boundary and provides an explicit coefficient basis for the balanced defect. It concerns the cross block of the actual cycle pairing; the mixed block and the complete compound kernel remain separate.

The [entry](../ENTRY.md) was reread in full. The [cycle pairing reduction](cycle-pairing-reduction.md) supplies the actual cross operator. Restricting the actual two-flavor Lefschetz action to its complete-intersection summands is an input to this calculation. No physical parameter enumeration, sample matrix, or numerical rank is used.

## The complete-intersection problem

Let

$$
R=\mathbb C[x,z]/(x^{A+1},z^{B+1}),\qquad
A+B=2m,\qquad r=m-1,
$$

where $A,B\ge0$. Assume $h>r$, equivalently $h\ge m$. The cross operator is

$$
\boxed{
F=(w_0x+w_1z)(x\partial_{a_0}+z\partial_{a_1}):
\operatorname{Sym}^h(a)\otimes\operatorname{Sym}^{h-1}(w)\otimes R_{m-1}
\longrightarrow
\operatorname{Sym}^{h-1}(a)\otimes\operatorname{Sym}^{h}(w)\otimes R_{m+1}.}
\tag{1}
$$

All tensor factors and both truncations in $R$ are retained. If $m=0$, then $R_{m-1}=0$ and the kernel is zero. In the remainder take $m\ge1$ and $h\ge m$.

**Classification.** If $A\ne B$, then

$$
\boxed{\dim\ker F=h\bigl(\min(A,B)+1\bigr).}
\tag{2}
$$

If $A=B=m$, put $N=h-m$. When $N=0$, the kernel is zero. When $N>0$, let $d$ be the residue of $N$ in $\{0,1,\ldots,m\}$ modulo $m+1$, and define

$$
k=
\begin{cases}
0,&d=0,\\
\min(d-1,m+1-d),&1\le d\le m.
\end{cases}
$$

Then

$$
\boxed{\dim\ker F=k(m-k).}
\tag{3}
$$

In particular the balanced contribution is at most $\lfloor m^2/4\rfloor$, independent of $h$. The formulas include the zero-exponent boundaries $A=0$ or $B=0$, the balanced case $m=1$, and the initial auxiliary value $h=m$.

## An unequal complete intersection is a constant transport equation

Suppose $A<B$. Then $B-A\ge2$, so $A\le m-1$ and $B\ge m+1$. Multiplication by $z$ is an isomorphism between each of the three degrees

$$
R_{m-1}\xrightarrow{z}R_m\xrightarrow{z}R_{m+1}.
$$

All three spaces have dimension $A+1$. In the source basis $x^i z^{m-1-i}$ for $0\le i\le A$, the normalized operator

$$
J=z^{-1}x
$$

is the single nilpotent shift $J e_i=e_{i+1}$, with $Je_A=0$. The inverses here are only the two displayed graded isomorphisms, not localization of $R$.

After normalization by $z^2$, equation (1) becomes

$$
(w_0J+w_1I)(J\partial_{a_0}+\partial_{a_1})f=0.
$$

The first matrix is injective over the polynomial ring in $w$: its determinant is $w_1^{A+1}$, a nonzero polynomial. Therefore the exact kernel is

$$
\boxed{f(a,w)=(a_0I-a_1J)^h c(w),
\qquad c(w)\in R_{m-1}\otimes\operatorname{Sym}^{h-1}(w).}
\tag{4}
$$

The coefficient $c(w)=f(1,0;w)$ determines $f$ uniquely. It is arbitrary, proving (2). The case $A>B$ follows by interchanging $x,z$ and the corresponding auxiliary coordinates. This proof includes $A=0$ or $B=0$ without a separate limiting argument.

## The balanced boundary reduces to one polynomial parameter

Now let $A=B=m$. The source body degree $m-1$ is the full binary polynomial space. The target degree $m+1$ is its full polynomial space modulo precisely $x^{m+1}$ and $z^{m+1}$.

Write

$$
\delta=x\partial_{a_0}+z\partial_{a_1}.
$$

An untruncated polynomial source $f$ represents a kernel vector of (1) exactly when

$$
(w_0x+w_1z)\delta f=x^{m+1}g_x(a,w)+z^{m+1}g_z(a,w).
\tag{5}
$$

The two right-hand coefficients have $a$ degree $h-1$ and $w$ degree $h$. Since the right side is divisible by $w_0x+w_1z$, setting $x=-w_1z/w_0$ and using coprimality of $w_0,w_1$ gives a unique polynomial $P(a,w)$ such that

$$
g_z=w_1^{m+1}P,\qquad
g_x=(-1)^m w_0^{m+1}P.
$$

Its bidegree is

$$
\deg_aP=h-1,\qquad\deg_wP=h-m-1=N-1.
$$

Dividing (5) gives the exact equation

$$
\boxed{
\delta f=Q_m(x,z;w)P(a,w),\qquad
Q_m=\sum_{j=0}^m(-1)^jw_0^jw_1^{m-j}x^jz^{m-j}.}
\tag{6}
$$

The identity $(w_0x+w_1z)Q_m=w_1^{m+1}z^{m+1}+(-1)^mw_0^{m+1}x^{m+1}$ verifies the converse. Thus no possible CI boundary class is discarded in (6).

If $h=m$, then $P$ would have negative $w$ degree, so it is zero. The injectivity of $\delta$ proved next then gives the initial zero kernel in (3).

## The full image condition for the directional derivative

Expand

$$
f=\sum_{j=0}^{m-1}x^jz^{m-1-j}f_j(a,w),
\qquad
P=\sum_{i=0}^{h-1}p_i(w)\frac{a_0^ia_1^{h-1-i}}{i!(h-1-i)!}.
$$

Use the same divided-power basis of degree $h$ in the $f_j$. If $g=\delta f$ and $g_{j,i}$ denotes its coefficient of $x^jz^{m-j}a_0^ia_1^{h-1-i}/(i!(h-1-i)!)$, then

$$
g_{j,i}=f_{j,i}+f_{j-1,i+1},
\tag{7}
$$

with coefficients outside the actual ranges set to zero. This decomposes into scalar chains indexed by $i+j$.

For $h\ge m$, every chain is injective. The only chains with an additional target coordinate have index $\kappa=m,\ldots,h-1$; each has the single image condition

$$
\sum_{j=0}^m(-1)^jg_{j,\kappa-j}=0.
$$

To see that these are all conditions, for $\kappa<m$ solve (7) forward from $j=0$; for $m\le\kappa\le h-1$ solve forward and retain the last compatibility equation; and for $\kappa\ge h$ solve backward from $j=m$. The number of source and target entries agrees in the two outer ranges. This also proves that a compatible $g$ has a unique preimage $f$.

Substituting (6) cancels the two alternating signs. Its exact condition is therefore

$$
\boxed{
\sum_{j=0}^m w_0^jw_1^{m-j}p_{\kappa-j}(w)=0,
\qquad m\le\kappa\le h-1.}
\tag{8}
$$

Consequently the balanced kernel is in bijection with the solutions of (8), followed by the unique coefficient reconstruction (7). This proves in particular that the untruncated directional kernel contributes no overlooked class in the range $h\ge m$.

## The coefficient lattice splits into square band blocks

Assume $N=h-m>0$, and expand

$$
p_i(w)=\sum_{\ell=0}^{N-1}c_{i,\ell}w_0^\ell w_1^{N-1-\ell}.
$$

Equation (8) preserves the difference $\rho=i-\ell$. For $\rho<0$ or $\rho>m$, the corresponding coefficient block is triangular with diagonal entries one, so it has zero kernel.

For each $0\le\rho\le m$, the unknown coefficients are exactly

$$
v_j=c_{\rho+j,j},\qquad 0\le j\le N-1.
$$

The full block has the $N$ equations

$$
\boxed{
\sum_{j=\max(0,r-\rho)}^{\min(N-1,r+m-\rho)}v_j=0,
\qquad 0\le r\le N-1.}
\tag{9}
$$

This retains both finite endpoints of the coefficient lattice. For example the two extreme blocks $\rho=0,m$ are the upper and lower triangular cases and contribute nothing.

Subtract consecutive rows and extend $v_j=0$ outside $0\le j<N$. Equation (9) is equivalent to

$$
\boxed{
v_{j+m+1}=v_j\quad(-\rho\le j\le N-\rho-2),
\qquad\sum_{j=0}^{\min(N-1,m-\rho)}v_j=0.}
\tag{10}
$$

Thus all entries on a surviving residue class modulo $m+1$ are equal. A residue touching either exterior zero range is killed. The first-row equation is one sum over the surviving residues.

## Exact block nullity and an explicit basis

Put $L=m+1$ and let $d=N\bmod L$ lie in $\{0,\ldots,m\}$. The surviving residue set for the block $\rho$ can be written explicitly as follows:

$$
\mathcal R_\rho=
\begin{cases}
\{m-\rho\},&d=0,\\[2pt]
\{0,\ldots,\min(d-1,m-\rho)\},&1\le d\le\rho+1,\\[2pt]
\{d-\rho-1,\ldots,\min(d-1,m-\rho)\},&\rho+2\le d\le m.
\end{cases}
\tag{11}
$$

An interval here has its ordinary integer meaning. Every displayed surviving residue occurs among $0,\ldots,N-1$. The same formula works when $N<L$: the exterior zero conditions remove the residues not yet present, as well as the residues connected to an absent endpoint.

One direct verification of (11) is to note that the left exterior zeros kill residues $L-\rho,\ldots,L-1$, while the right exterior zeros kill the cyclic interval $N,\ldots,N+m-\rho-1$ modulo $L$. Their complement, restricted to the actual coefficient interval, is exactly (11).

All solutions of (9) are now

$$
v_j=\gamma_{j\bmod L},\qquad
\gamma_r=0\ (r\notin\mathcal R_\rho),\qquad
\sum_{r\in\mathcal R_\rho}\gamma_r=0.
\tag{12}
$$

In particular, choose one residue $r_0\in\mathcal R_\rho$. For each other residue $r$, the sequence that is $+1$ on $j\equiv r$, $-1$ on $j\equiv r_0$, and zero elsewhere is a basis vector. Substitution into the $c_{i,\ell}$, then (8), (6), and the unique reconstruction (7), gives an explicit basis of the original balanced cross kernel.

Counting (11) yields

$$
\boxed{
\nu_\rho=
\begin{cases}
0,&d=0,\\
\min(d-1,m+1-d,\rho,m-\rho),&1\le d\le m.
\end{cases}}
\tag{13}
$$

No matrix evaluation is used in this count: it is the number of surviving residue variables minus the single relation in (12).

Set $k$ as in (3). Summing (13) over $0\le\rho\le m$ gives

$$
\begin{aligned}
\dim\ker F
&=\sum_{\rho=0}^m\min(k,\rho,m-\rho)\\
&=\sum_{j=1}^k(m-2j+1)
=k(m-k).
\end{aligned}
$$

This proves the balanced classification, its periodicity, and the uniform upper bound.

## The actual-body consequence and remaining pairing

When the full physical body is restricted to the two independent null-form Lefschetz actions, each actual complete-intersection summand contributes exactly (2) or (3), multiplied by its retained multiplicity. No independent replacement of the two body operators is made in this calculation.

The unequal strings produce entire transported boundary families, not only the individual $x$- and $z$-annihilator lines. The balanced strings can have an additional periodic kernel even though the untruncated polynomial kernel is absent. Both features must be included before applying the actual mixed map $H_0$ from the cycle reduction.

This note does not assert that those cross-kernel classes survive the full compound. Their interaction with $H_0$ and $P_0$ remains the next condition. Conversely, dropping the unequal-string families or the balanced residue defects would change the actual source of that condition.
