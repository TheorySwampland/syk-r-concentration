# Scalar coefficient four-spaces and the regular four-chain

Date: 2026-11-01. Status: the complete Borel normal-form list and the actual regular-chain calculations below have uniform derivations, pending independent review. They identify which scalar rank-four strata a larger spin witness would still have to exclude, and exhibit an exact depth-three obstruction for every even integer spin. They do not prove generic scalar rank-four exclusion or generic RC.

The unit [entry](../ENTRY.md) was reread in full. The scalar source and full harmonic target are the accepted modules used in [scalar-three-chain.md](scalar-three-chain.md). All representation labels and scalar depths remain symbolic. The calculations are not finite physical-parameter rank tests.

## Complete Borel four-space form

Put $d=s-1\ge2$ and

$$
S_d=\mathbb C[x,y,z]_d,
\qquad Ey=x,\quad Ez=2y,\quad Ex=0,
\qquad\Delta=xz-y^2.
$$

Its highest lines are

$$
\gamma_i=\Delta^ix^{m_i},\qquad m_i=d-2i\ge0.
\tag{1}
$$

Their weights differ by four, and every highest-weight space is one-dimensional. Define the following normalized chains whenever the displayed monomials exist:

$$
\begin{aligned}
v_{i,0}&=\gamma_i,\\
v_{i,1}&=\Delta^ix^{m_i-1}y,\\
v_{i,2}(\lambda)&=\Delta^ix^{m_i-2}
\left(\tfrac12y^2+\lambda\Delta\right),\\
v_{i,3}(\lambda)&=\Delta^ix^{m_i-3}
\left(\tfrac16y^3+\lambda y\Delta\right).
\end{aligned}
\tag{2}
$$

They satisfy $Ev_{i,j}=v_{i,j-1}$. There are two source-boundary conventions:

* If $m_i=1$, a three-step chain ends with $v_{i,2}=\Delta^iz/2$, and has no fourth vector.
* If $m_i=2$, a four-step chain exists only for $\lambda=1/6$, with $v_{i,3}=\Delta^iyz/6$. This follows by cancellation of the otherwise negative-power term $x^{-1}(1/6-\lambda)y^3$.

A Borel-stable four-space $W\subset S_d$ not contained in $\Delta S_{d-2}$ has exactly one of the following forms. Indices of distinct chain heads are distinct.

| Raising Jordan type | Complete form | Condition ensuring a nonzero top-Cartan projection |
| --- | --- | --- |
| $4$ | $\langle v_{0,0},v_{0,1},v_{0,2}(\lambda),v_{0,3}(\lambda)\rangle$ | The only head is $i=0$ |
| $3+1$ | $\langle v_{i,0},v_{i,1},v_{i,2}(\lambda),\gamma_j\rangle$ | $\min(i,j)=0$ |
| $2+2$ | $\langle\gamma_0,v_{0,1},\gamma_j,v_{j,1}\rangle$ | $j\ge1$, $m_j\ge1$ |
| $2+1+1$ | $\langle\gamma_i,v_{i,1},\gamma_j,\gamma_k\rangle$ | One of $i,j,k$ is zero; $m_i\ge1$ |
| $1+1+1+1$ | $\langle\gamma_0,\gamma_i,\gamma_j,\gamma_k\rangle$ | $0<i<j<k$ |

In type $3+1$, the parameter $\lambda$ is inessential when $j=i+1$, because its highest correction is already the separate line. Otherwise it is a genuine parameter. The short-source conventions after (2) are retained in every row. Apart from this parameter, no further highest correction occurs in dimension four.

**Proof of completeness.** The scalar decomposition is multiplicity-free. A homogeneous Jordan basis may be chosen for the nilpotent raising operator, with each chain head proportional to one of (1). A first preimage has weight two below its head; there is no highest vector at that weight, so it is uniquely $v_{i,1}$. A second preimage can add only the highest vector $\gamma_{i+1}$, giving $v_{i,2}(\lambda)$. There is again no highest vector two weights farther down, so its next preimage is forced and carries the same parameter, as in (2). Components from a higher scalar summand cannot appear: applying the needed raising power would give a nonzero component in that different summand rather than the prescribed head. The chain length cannot exceed $2m_i+1$, which gives the two short-source conventions.

Finally, the image of $W$ in the top Cartan quotient $S_d/\Delta S_{d-2}$ is a nonzero Borel submodule. Its head is $x^d$, so one chain head in $W$ is exactly $\gamma_0$. The five Jordan types of dimension four then give the table. $\square$

## Removing the common discriminant factor at a larger witness

For a full constant-corank-one spin-$j$ net on $R_j$ of dimension $2j+1$, a nonzero literal polynomial second-compound kernel of coefficient rank $t$ has

$$
\boxed{t\ge j+1.}
\tag{3}
$$

Indeed its values are decomposable bivectors $P_j(x)\wedge v(x)$. Choose $t$ independent values spanning the coefficient space. The sum of their supports has dimension at most $2t$ and contains the support of every value. Thus it contains the dense Pfaffian image, which spans all of $R_j$, giving $2j+1\le2t$.

On $R_j\otimes T$, generic invertibility of the half-spin factor and contraction by a fixed half-spin functional instead give $t\ge2j+1$, as in Lemma 1 of [scalar-three-chain.md](scalar-three-chain.md). The $T\otimes T$ block has no literal polynomial kernel. Consequently the reducible orthogonal witness with $j=4$ for even physical $h$ and $j=5$ for odd physical $h$, together with the paired half-spin multiplicity, excludes every rank-at-most-four scalar source whose coefficients have a common factor $\Delta$.

The target quotient is injective on $\Delta S_d$, so this is an actual scalar raw-source statement. It leaves exactly the non-$\Delta$ four-spaces in the table, together with the already controlled lower-rank degenerations.

## Actual regular-chain row

The remainder treats the regular four-chain in the first row of the table. Write its body coefficients as $\gamma,\beta,\theta,\eta$; thus

$$
\begin{aligned}
\gamma&=x^d,\qquad\beta=x^{d-1}y,\\
\theta&=x^{d-2}\left(\lambda xz+(\tfrac12-\lambda)y^2\right),\\
\eta&=x^{d-3}\left(\lambda xyz+(\tfrac16-\lambda)y^3\right).
\end{aligned}
\tag{4}
$$

At $d=2$, the convention is $\lambda=1/6$, $\eta=yz/6$. For a highest raw tensor

$$
a=A\gamma+B\beta+C\theta+D\eta,
$$

the auxiliary raising equations are

$$
RD=0,\quad RC=-D,\quad RB=-C,\quad RA=-B.
\tag{5}
$$

On $\Lambda^2\operatorname{Sym}^n\mathbb C^2$, with even $n\ge8$, use $\tau=t_1+t_2$, $\delta=t_2-t_1$. If $D=w_k=\delta^k$ has spin $J=n-k$, then $k$ is odd. A four-step chain requires $J\ge3$, and its complete form is

$$
\boxed{
\begin{aligned}
D&=\delta^k,\qquad C=-\tfrac12\tau\delta^k,\\
B&=\left(\tfrac18\tau^2+b\delta^2\right)\delta^k,\\
A&=-\left(\tfrac1{48}\tau^3+\tfrac b2\tau\delta^2\right)\delta^k.
\end{aligned}}
\tag{6}
$$

The free highest correction at the second preimage is the parameter $b$. There is no further correction at the third preimage, since auxiliary highest weights also differ by four. The spin-one auxiliary summand has no four-step preimage and is excluded before (6).

The six actual coefficients of $\Lambda^2(xF-yH-zE)$ are $FF,-FH,-FE,HH,HE,EE$. For transparent symbolic row calculations, their differential realization on the chart is

$$
\begin{aligned}
EE&=\partial_\tau^2-\partial_\delta^2,\\
HE&=2n\partial_\tau-2\tau EE,\\
HH&=n^2-2n(\tau\partial_\tau+\delta\partial_\delta)
+(\tau^2-\delta^2)EE,\\
FE&=n(\tau\partial_\tau-\delta\partial_\delta)
-\tfrac12(\tau^2+\delta^2)EE,\\
FH&=n^2\tau-n\left(\tfrac12(3\tau^2-\delta^2)\partial_\tau
+\tau\delta\partial_\delta\right)
+\tfrac12\tau(\tau^2-\delta^2)EE,\\
FF&=p\left[n^2-n(\tau\partial_\tau+\delta\partial_\delta)\right]+p^2EE,
\qquad p=(\tau^2-\delta^2)/4.
\end{aligned}
\tag{7}
$$

These are identities in the two original spin factors, not independent tensor operators.

## The nonzero-bottom branch

For $d\ge4$, the vector $\eta z^2$ is nonzero in the complete harmonic target for every $\lambda$. Its two monomials are the last two terms of the weight-seven harmonic relation; that relation also contains a nonzero monomial outside their span. For $d=3$, the same statement holds except at $\lambda=1/18$. Thus on this branch the exclusive bottom row gives $EED=0$, forcing $k=1$.

Put $k=1$ in (6). The weight-five body relation, normalized by the coefficient of $x^{d-1}yz^2$, is

$$
x^{d-1}yz^2+\frac43(d-1)x^{d-2}y^3z
+\frac4{15}(d-1)(d-2)x^{d-3}y^5=0.
\tag{8}
$$

The actual row has coefficients

$$
\left(\tfrac14-6b,\quad n[-\tfrac13+(n-2)\lambda],
\quad n(n-2)[\tfrac16-\lambda]\right)
$$

in those three monomials. Its vanishing forces

$$
\boxed{
\lambda=\frac{2d+5n-14}{6(n-2)(d+3)},\qquad
b=\frac1{24}-\frac{5n(n-4)}{48(d-1)(d+3)}.}
\tag{9}
$$

The two weight-four equations then vanish identically. After applying the complete harmonic relations at weights three and two, their remaining rows are respectively

$$
\frac5{144}\,G_{n,d}\,\delta^3,
\qquad -\frac5{96}\,G_{n,d}\,\tau\delta^3,
$$

where

$$
\boxed{G_{n,d}=
\frac{n(n-4)(2d-n+4)(2d+3n-6)}{(d-1)(d+3)}.}
\tag{10}
$$

The two highest body rows are harmonic relations, and the two lowest auxiliary rows vanish at $k=1$, so this accounts for the entire raw equation. Consequently, for $n\ge8,d\ge3$ on this branch, a raw four-chain exists exactly when

$$
\boxed{n=2d+4,}
\tag{11}
$$

with the parameters (9). Its coefficient rank is exactly four, since the four body and auxiliary coefficients have distinct weights and are nonzero. This occurs at scalar depth $s=j-1$ for auxiliary spin $j=n/2$, the same depth already obstructed by the known rank-one spin resonance. It is a special-witness failure.

In particular, the $j=4,5$ auxiliary exterior-square blocks have no regular four-chain at any scalar depth $s\ge5$.

## The exceptional bottom-zero chain at degree three

At $d=3$, the exceptional value is $\lambda=1/18$. Its complete body space is

$$
\langle x^3,x^2y,x^2z+8xy^2,xyz+2y^3\rangle.
$$

Retain every auxiliary index in (6), and put $J=n-k$, $W=(k+1)(k+2)$. Collecting the full target quotient with (7) reduces the raw equation to three scalar polynomials:

$$
\begin{aligned}
Q&=10J(J+1)-n(n+2),\\
P&=72bW+7J(J+1)-n^2-11n-18,\\
Z&=12b\bigl(2J(J-3)-n^2+4\bigr)+n-6.
\end{aligned}
\tag{12}
$$

For example, the coefficient at one quotient weight gives $Q$ alone; two others give $P$ and $P+Q$. The remaining polynomial coefficients are linear combinations of these and $Z$. Thus a kernel requires $P=Q=Z=0$, with every harmonic target relation retained.

Write $P_0=P-72bW$ and $H=2J(J-3)-n^2+4$. Eliminating $b$ gives

$$
R=-P_0H+6(n-6)W=0.
$$

Its exact remainder modulo $Q$ is

$$
\boxed{
R\equiv-\frac6{25}n(n+2)
\bigl(60J+n(n+2)+120\bigr)\pmod Q.}
\tag{13}
$$

The right side is strictly negative for the present $n\ge8,J\ge3$. Hence the bottom-zero chain is excluded uniformly, including every interior auxiliary index and every highest correction.

The same bottom-zero exclusion also applies to the auxiliary spin-three witness $n=6$. Equations (6)–(13) do not divide by $n-6$ or any representation endpoint: the only elimination divisor is $W=(k+1)(k+2)\ne0$. A four-chain has $J\ge3$, hence $k+3\le n$, so every chart polynomial in (6) remains an actual bihomogeneous tensor at $n=6$. The spin-one summand still has no four-step preimage. More directly, its necessary equation is already impossible:

$$
Q=10J(J+1)-48\ge72>0\qquad(J\ge3).
$$

Thus there is no $n=6$ degeneration in the degree-three, $\lambda=1/18$ argument. This is a direct range consequence of the symbolic formula, not a new physical-parameter rank calculation.

## Exact depth-three regular-chain obstruction

At $d=2$, the body parameter is necessarily $\lambda=1/6$, and the complete chain is

$$
\gamma=x^2,\quad\beta=xy,\quad
\theta=(xz+2y^2)/6,\quad\eta=yz/6.
\tag{14}
$$

For the full auxiliary chain (6), put again $J=n-k\ge3$, $W=(k+1)(k+2)$. The complete harmonic quotient now reduces to two scalar equations

$$
\begin{aligned}
P&=24bW+5J(J+1)-(n+2)(2n+3)=0,\\
Z&=24b\bigl(5J(J-3)-2n^2-n+10\bigr)
+(n+J-5)(n+J+6)=0.
\end{aligned}
\tag{15}
$$

One way to see completeness is to divide the six quotient rows by $\delta^{k-2}$ on the dense chart $\delta\ne0$. This is a calculation of polynomial identities after multiplying back, including $k=1$; it does not localize the body module. Their nonzero polynomial parts are proportional to

$$
\tau\delta^2(P\tau^2+Z\delta^2),\quad
\delta^2(3P\tau^2+Z\delta^2),\quad
\tau\delta^2P,\quad\delta^2P.
$$

The remaining row is zero. Thus no extra target equation is omitted.

Solving the first equation in (15) for $b$, the numerator of $WZ$ factors exactly as

$$
-3(2J+n)(n+2-2J)
\bigl(n(n+2)+4-2J(J-1)\bigr).
\tag{16}
$$

Accordingly, the full depth-three regular-chain kernel occurs exactly when

$$
\boxed{
J=\frac{n+2}{2}
\quad\text{or}\quad
2J(J-1)=n(n+2)+4,}
\tag{17}
$$

subject to odd $J$ and $3\le J\le n-1$. In each case $b$ is fixed by (15), and the resulting tensor has coefficient rank exactly four.

The first alternative is an immediate infinite obstruction for every even integer auxiliary spin $j=n/2\ge4$:

$$
\boxed{J=j+1,\qquad k=j-1,\qquad
b=\frac{3j-4}{24j}.}
\tag{18}
$$

The second alternative is the norm-seven Pell condition already encountered in [the positive-label spin resonance](spin-rank-propagation.md), now inside the scalar depth-three regular chain. These are actual fixed-net kernels, not generic-net claims.

In particular, replacing the small even-spin summand by any larger even-spin summand does not by itself give a scalar rank-four witness at depth three. The $j=4$ branch of the proposed larger reducible witness meets this obstruction. A different actual net, an appropriate deformation, or a separate depth-three argument is required.

## The mixed and half-spin block

All regular four-chains on $R_j\otimes T$ are excluded, uniformly in $d\ge2$ and $n=2j>1$. Use chart variables $t,u$ of degrees $n,1$.

If the last auxiliary highest coefficient is $D=u-t=\delta$, the complete chain is

$$
C=-t\delta,\quad B=\tfrac12t^2\delta,\quad A=-\tfrac16t^3\delta.
$$

The next-lowest raw row is

$$
(n-1)\eta yz-\theta z^2=0.
\tag{19}
$$

For $d\ge4$, its three displayed monomials are independent in the target because the harmonic relation has an additional monomial. Their coefficients first force $\lambda=0$ and then $(n-1)/6=0$, impossible. At $d=3$, the full relation is $x^2z^3+6xy^2z^2+8y^4z=0$; the two quotient conditions from (19) give the nonzero residual $(n^2+2n+21)/(6(n+6))$. At $d=2$, equation (14) and the full relation $xz^3+6y^2z^2=0$ give residual $(n+3)/6$. Thus this highest line never contributes a kernel.

For the other highest line $D=1$, all auxiliary chains have one parameter $q$:

$$
\begin{aligned}
C&=-(1+q)t+qu,\\
B&=(\tfrac12+q)t^2-qtu,\\
A&=-(\tfrac16+\tfrac q2)t^3+\tfrac q2t^2u.
\end{aligned}
$$

Use the weight-four harmonic relation $x^dz^2+4dx^{d-1}y^2z+\frac43d(d-1)x^{d-2}y^4=0$. Set $Y=(1+q)\lambda$. The $u$ components of its raw coefficient triple are

$$
Y,\qquad(1+3q)/2-(n+1)Y,\qquad
-n(1+3q)/6+nY.
$$

Proportionality to the harmonic relation forces

$$
(n+2d)(n+2d-2)Y=0,
$$

then $q=-1/3$ and $\lambda=0$. The corresponding $t$ components would require $3n+8d-2=0$, again impossible. This treats every parameter and does not assume a nonzero bottom body square.

Finally, $T\otimes T=V_2\oplus V_0$ has no raising chain of length four at all. Thus it contributes no regular-chain highest tensor.

## Remaining scalar rank-four task

The normal-form table is complete, but only its regular-chain row is resolved here. The other four raising types retain their displayed free parameters and arbitrary source depths. For the $j=4,5$ larger witness, common-$\Delta$ coefficient spaces and every mixed regular chain are already excluded, and the exterior-square regular chain is excluded at all depths $s\ge5$.

The exact exceptional depths above must be treated with different actual-net input. In particular the depth-three obstruction (18) persists for every even integer spin, so increasing that spin alone cannot solve the problem. None of these special-witness kernels proves a generic scalar rank-four defect or changes the all-$q$, all-$N$ RC target.
