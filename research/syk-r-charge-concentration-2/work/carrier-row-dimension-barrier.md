# Carrier row dimension barrier

Date: 2026-10-27. Author: Lacia research team. Status: an exact obstruction to sequential carrier elimination and a quartic quotient-row reduction, awaiting independent review. The unit entry was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, numerical rank computation, or independent review was used.

The [three-plane theorem](three-plane-output-ideal-exclusion.md) first forces the carrier-degree-one source to be a forced source, then eliminates the higher carrier degrees. This strategy has a structural ceiling. At five planes its first row has an exponentially large kernel for every coefficient. Four planes remain dimensionally possible, but the earlier Gram estimate already fails there by a fixed asymptotic margin.

## First carrier row

Put

$$
q=2p+5,\qquad N=6p+12,\qquad H_0=X^p,
\qquad T_\eta=H_0^{-1}\eta.
\tag{1}
$$

For an isotropic $r$-plane choose

$$
W=F\oplus A\oplus R,\qquad
\dim F=\dim R=r,\qquad
\dim A=M_r=6p+12-2r,
\tag{2}
$$

$$
X=L+\sum_{i=1}^r x_i y_i,
\qquad Q=W/F=A\oplus R.
\tag{3}
$$

Here $L$ is symplectic on $A$, and $R$ is the radical of the quotient two-form. Suppose the quotient gap has already forced the carrier-degree-zero source to vanish in the first equation $\eta c=H_0d$, with $d\in(F)$. Its carrier-degree-one equations are then

$$
L^pu_i=\eta_0a_i,
\qquad
a_i\in\Lambda^{2p}Q,\quad
u_i\in\Lambda^{2p+5}Q,\quad
\eta_0=\eta\bmod F.
\tag{4}
$$

The full cokernel of multiplication by $L^p$ in (4) is concentrated in radical degree $r$ and equals

$$
\det R\otimes L^{p-1}P_A^{2p+7-r}.
\tag{5}
$$

Indeed, in radical degree $j$ the output domain has body degree $2p+5-j$, and its degree plus $p$ differs from the symplectic midpoint $3p+6-r$ by $r-1-j$. Multiplication is surjective for $j<r-1$, an isomorphism at $j=r-1$, and has precisely (5) as cokernel at $j=r$.

Thus the first carrier row is

$$
\boxed{
\mathcal R_{r,\eta_0}:
\Lambda^{2p}Q/\mathbb CL^p
\longrightarrow
\det R\otimes L^{p-1}P_A^{2p+7-r}.
}
\tag{6}
$$

The omitted scalar always maps to zero. For fixed $r$, the displayed primitive degrees are valid once $p$ is sufficiently large; all formulas needed below for $r=5$ are valid for every $p\ge1$.

## Exact five-plane obstruction

Set $r=5$ and

$$
M=6p+2,\qquad B_p=\binom M{2p}.
\tag{7}
$$

The source dimension of (6) is $\binom{M+5}{2p}-1$. Its target dimension is exactly

$$
\begin{aligned}
\dim P_A^{2p+2}
&=\binom M{2p+2}-\binom M{2p}\\
&=\left[
\frac{(4p+2)(4p+1)}{(2p+2)(2p+1)}-1
\right]B_p
=\frac{3p}{p+1}B_p.
\end{aligned}
\tag{8}
$$

The first two Vandermonde summands give

$$
\binom{M+5}{2p}
\ge B_p+5\binom M{2p-1}
=\left(1+\frac{10p}{4p+3}\right)B_p.
\tag{9}
$$

Consequently every actual coefficient satisfies

$$
\begin{aligned}
\dim\ker\mathcal R_{5,\eta_0}
&\ge\binom{M+5}{2p}-1-\dim P_A^{2p+2}\\
&\ge
\frac{2p^2+8p+3}{(4p+3)(p+1)}B_p-1
>\frac12B_p-1>0.
\end{aligned}
\tag{10}
$$

The middle coefficient exceeds $1/2$ because subtracting half its denominator leaves $(9p+3)/2>0$. Also $B_p\ge\binom{6p+2}{2}\ge28$ for $p\ge1$.

**Five-plane barrier.** For every $p\ge1$, the first carrier row at an isotropic five-plane has a nonforced kernel of dimension greater than $\tfrac12\binom{6p+2}{2p}-1$, independently of $\eta$. In particular it can never force $C_1\in H_0F$ by itself.

This kernel is exponential in $p$:

$$
\log B_p
=p\log\!\left(\frac{729}{16}\right)+O(\log p).
\tag{11}
$$

It is a genuine kernel of the entire first row, not merely of a restricted coefficient block or a selected primitive projection.

## General fixed carrier dimension

For fixed $r$, let $B_{p,r}=\binom{M_r}{2p}$. Adjacent-binomial asymptotics give

$$
\frac{\binom{M_r+r}{2p}-1}{B_{p,r}}
\longrightarrow\left(\frac32\right)^r,
\tag{12}
$$

$$
\frac{\dim P_A^{2p+7-r}}{B_{p,r}}
\longrightarrow
2^{7-r}-2^{5-r}
=3\,2^{5-r}.
\tag{13}
$$

Therefore

$$
\boxed{
\frac{\dim\operatorname{source}\mathcal R_r}
{\dim\operatorname{target}\mathcal R_r}
\longrightarrow\frac{3^r}{96}.
}
\tag{14}
$$

Four is the last fixed carrier dimension for which this first row is not ruled out asymptotically by its dimensions: $3^4=81<96$, whereas $3^r>96$ for every $r\ge5$. Any route to quotient-row injection in growing annihilator degree must retain a substantial nonforced first-carrier source space and use its coupled later equations. The sequential conclusion $C_1\in H_0F$ cannot be its first step.

This is a limitation of that elimination strategy. It does not disprove a higher-plane output theorem: later carrier equations can impose additional conditions on the large kernel in (10).

## Four-plane Gram obstruction

At $r=4$, put $M=6p+4$ and $B=\binom M{2p}$. The first row is

$$
\Lambda^{2p}(A\oplus R)/\mathbb CL^p
\longrightarrow\det R\otimes L^{p-1}P_A^{2p+3}.
\tag{15}
$$

Its source and target are asymptotic to $81B/16$ and $6B$, respectively, so dimensions alone permit injection.

The coefficient restriction used in the earlier carrier arguments would be

$$
\Lambda^{4-j}R\otimes P_A^{2p+1+j},
\qquad 0\le j\le4.
\tag{16}
$$

There is one invisible scalar source summand in radical degree four; removing it changes no asymptotic dimension below. On the remaining source, normalize the Gram operator to the identity as before. The radical-degree-zero coefficient block receives source trace $B-1$ and has dimension $\dim P_A^{2p+1}\sim3B/2$. The target receives the total source trace. Hence the standard coefficient-plus-target Gram slope tends to

$$
\boxed{
\frac23+\frac{81/16}{6}
=\frac{145}{96}>1.
}
\tag{17}
$$

Thus increasing $p$ does not make this particular rank-stratum estimate prove the four-plane row. A different rank-stratum bound, a more informative coefficient restriction, or a coupled repair argument is required. No four-plane injection is asserted here.

## Quartic blade quotient-row reduction

The four-plane issue is exactly the decomposable quartic stratum of the proposed higher-degree quotient row. Let $F$ be a four-plane, let $h\in\det F\setminus\{0\}$, and assume the ordinary quotient gap

$$
\bar\eta:\Lambda^j(W/F)\hookrightarrow\Lambda^{q+j}(W/F)
\qquad(0\le j\le5).
\tag{18}
$$

Under this hypothesis, the following two assertions are equivalent:

$$
T_\eta^{-1}((F)^{q+1})=H_0F,
\tag{19}
$$

$$
hT_\eta c\in\eta E^5
\quad\Longrightarrow\quad c\in H_0W.
\tag{20}
$$

For $(19)\Rightarrow(20)$, write $hT_\eta c=\eta b$ with $b\in E^5$. Carrier filtration and (18) force $b\in(F)^4=hW$, so $b=hv$ for some $v\in W$. Since $h$ is even,

$$
hT_\eta(c-H_0v)=0.
\tag{21}
$$

The annihilator of the blade $h$ is $(F)$, so (19) gives $c-H_0v\in H_0F$ and hence $c\in H_0W$.

Conversely, if $T_\eta c\in(F)$, its product with $h$ is zero. Assertion (20) gives $c=H_0v$. Reducing $T_\eta c=\eta v$ modulo $F$ and using the degree-one gap in (18) forces $v\in F$. This proves (19).

The gap (18) is an ordinary low-source-degree condition; the unresolved step is the four-plane output assertion itself. In particular, the already established cubic quotient row does not supply (20) by formal multiplication alone.

## Scope

The note proves an exact exponential five-plane row kernel and the fixed-carrier dimension limit (14). It also identifies the quartic decomposable quotient-row problem with the four-plane output problem under the stated quotient gap. These results explain why annihilator-degree growth needs coupled higher-carrier information, beyond the successful three-plane sequence.

No higher-degree quotient-row injection, full secondary-kernel minimality, or R-charge concentration conclusion is claimed.
