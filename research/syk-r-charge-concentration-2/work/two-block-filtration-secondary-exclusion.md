# Secondary filtration exclusion from two coefficient blocks

Date: 2026-10-25. Author: Lacia research team. Status: an actual two-block incidence theorem and a stronger proportional filtration range, awaiting independent review.

The unit [entry](../ENTRY.md) was reread in full and the Markdown style skill was applied. No finite exterior instance, enumeration, or numerical rank computation was used. This note continues the [Lagrangian filtration theorem](lagrangian-filtration-secondary-exclusion.md) and uses the [ordinary half-plane transfer](ordinary-carrier-secondary-exclusion.md#ordinary-half-plane-thickening).

One actual coefficient block generates a projected output, while another annihilates the source and supplies an affine cycle equation. Rank stratification charges the small-rank and zero-output branches as well, removing the quotient lower-gap prerequisite. The resulting theorem excludes filtration depth $\lfloor\theta p\rfloor$ for every fixed $0<\theta<1/4$ and all sufficiently large $p$. This improves the strict filtration entropy range ending below $1/5$ in the [one-equation estimate](proportional-carrier-secondary-exclusion.md#proportional-half-plane-filtration).

## Setup and finite criterion

Put

$$
q=2p+5,\qquad n=3p+6,\qquad N=2n=3q-3,
\qquad k=2p+1=q-4.
\tag{1}
$$

Fix a symplectic form $X$ on $W$, with $\dim W=N$, and set $H_0=X^p$. On the middle-isomorphism open, write

$$
\mathcal K_{H,\eta}=\ker(\eta H^{-1}\eta:\Lambda^kW\to\Lambda^{2q+1}W).
\tag{2}
$$

For an $n$-plane $U\subset W$, define

$$
\mathscr F_r(U)=(U)^{k-r}\cap\Lambda^kW.
\tag{3}
$$

Choose integers $i,r\ge0$ with $i+r\le p-1$, and put $f=p+6+r$. Define the following positive dimensions for $0\le h\le r$:

$$
\begin{aligned}
b_h&=\binom n{k-h}\binom nh,
\\
d_h&=\binom n{p+1+i-h}\binom n{p+5-i+h},
\\
t_h&=\binom n{2p+7+r+i-h}\binom n{2p+4-r-i+h},
\\
c_i&=\binom ni\binom n{q-i},
\qquad
c_f=\binom nf\binom n{q-f}.
\end{aligned}
\tag{4}
$$

Set

$$
\begin{aligned}
\lambda&=\frac{\sum_{h=0}^r b_h}{c_i}
+\max_{0\le h\le r}\frac{b_h}{d_h},
\\
\mu&=\frac{\sum_{h=0}^r d_h}{c_f}
+\max_{0\le h\le r}\frac{d_h}{t_h},
\qquad
\widehat\mu=\max(1,\mu),
\\
\kappa&=\widehat\mu^{-1}-\lambda,
\qquad
u_{p,r,i}=\binom{p+5}{i}\binom{3p+6-r}{q-i}.
\end{aligned}
\tag{5}
$$

**Finite criterion.** If

$$
\boxed{\kappa>0,\qquad \kappa u_{p,r,i}+1>n^2,}
\tag{6}
$$

then generic actual $\eta$ at $H_0=X^p$ satisfies

$$
\boxed{
\mathcal K_{H_0,\eta}\cap\mathscr F_r(U)=0
\quad\text{for every }U\in\operatorname{Gr}(n,W).
}
\tag{7}
$$

The bad coefficient locus has codimension at least $\kappa u_{p,r,i}+1-n^2$. The same exclusion holds on a nonempty joint open of full actual pairs $(H,\eta)$.

## Rank-stratum lemma

Here is the tensor estimate used twice in the proof. Let a compact group preserve a tensor

$$
T:C\otimes B\longrightarrow D,
\qquad
B=\bigoplus_h B_h,\qquad D=\bigoplus_h D_h,
$$

where $C$ is irreducible, the $B_h$ are pairwise inequivalent irreducibles, the $D_h$ are pairwise inequivalent irreducibles, and $T(C,B_h)\subseteq D_h$ is nonzero for each $h$.

Choose invariant Hermitian metrics and rescale each source summand so that the source Gram operator is the identity. Schur's lemma and traces then give coefficient Gram scalar

$$
\alpha=\frac{\dim B}{\dim C}
$$

and target Gram scalar $\beta_h=\dim B_h/\dim D_h$ on $D_h$.

If $Z_s\subset B$ is a smooth affine stratum where the coefficient slice $T(-,b):C\to D$ has rank $s$, then

$$
\boxed{
\dim Z_s\le
\left(\frac{\dim B}{\dim C}
+\max_h\frac{\dim B_h}{\dim D_h}\right)s.
}
\tag{8}
$$

To prove this, fix a point of the stratum. Differentiating local coefficient-kernel sections shows that the tensor vanishes after simultaneous restriction to the coefficient kernel, the source tangent space, and the target cokernel. The corresponding three Hermitian projections commute, and their product kills the tensor, so the sum of their squared projection norms is at most twice the tensor norm squared.

The coefficient projection contributes $\dim B-\alpha s$, the source projection contributes $\dim Z_s$, and the target projection contributes at least $\dim B-(\max_h\beta_h)s$. Their sum is at most $2\dim B$, proving (8). Smooth stratification gives the same dimension bound for the whole constant-rank locus.

## Generator block and the actual inverse

Fix first a Lagrangian splitting $W=V\oplus Y$ adapted to $X$. Decompose the actual coefficient by $V$-degree, and retain the block

$$
\eta_i\in C_i:=\Lambda^iV\otimes\Lambda^{q-i}Y.
\tag{9}
$$

The source filtration has the direct sum decomposition

$$
\mathscr F_r(V)=\bigoplus_{h=0}^r B_h,
\qquad
B_h=\Lambda^{k-h}V\otimes\Lambda^hY.
\tag{10}
$$

Ordinary multiplication sends $C_i\otimes B_h$ to bidegree $(k-h+i,q-i+h)$. Under $U(V)\times U(Y)$, the coefficient space and each source and target block are irreducible; the different blocks have distinct central characters. All wedge couplings are nonzero in the stated range.

Apply (8) to this ordinary multiplication tensor, before taking any inverse of $H_0$. Its target-block dimensions are $d_h$: taking complementary exterior degrees in $V$ and $Y$ gives exactly the products in (4). Therefore, if

$$
u(c)=\operatorname{rank}(\eta_i\mapsto\eta_i c),
$$

the affine source rank strata satisfy

$$
\boxed{\dim\{c:u(c)=u\}\le\lambda u.}
\tag{11}
$$

The actual inverse $H_0^{-1}$ maps these target blocks isomorphically to the output window

$$
\mathscr D_i
=\bigoplus_{h=0}^r
\Lambda^{p+1+i-h}V\otimes\Lambda^{p+5-i+h}Y.
\tag{12}
$$

Thus the coefficient map $\eta_i\mapsto H_0^{-1}(\eta_i c)$ has the same rank $u(c)$ and the same source rank strata as in (11). No Hermitian norm is transported through $H_0^{-1}$; only this invertible target identification is used.

Every nonzero $c$ has a nonzero component in some $B_h$. A leading bihomogeneous monomial in that component gives

$$
\begin{aligned}
u(c)
&\ge\binom{p+5+h}{i}\binom{3p+6-h}{q-i}
\\
&\ge u_{p,r,i}.
\end{aligned}
\tag{13}
$$

For fixed $c$ and all other coefficient blocks, the projection

$$
z=\operatorname{pr}_{\mathscr D_i}\bigl(H_0^{-1}(\eta c)\bigr)
\tag{14}
$$

is consequently an affine function of $\eta_i$ whose linear part has rank $u(c)$. Other coefficient blocks can contribute an arbitrary offset to (14); the argument retains that offset.

## Free cycle block and a second rank stratification

Use the second actual coefficient block

$$
\gamma=\eta_f\in C_f:=\Lambda^fV\otimes\Lambda^{q-f}Y,
\qquad f=p+6+r.
\tag{15}
$$

For every $c\in\mathscr F_r(V)$, each product with $\gamma$ has $V$-degree at least $k-r+f=3p+7>n$. Hence

$$
\gamma c=0,
\tag{16}
$$

and the whole output $d=H_0^{-1}\eta c$ is independent of $\gamma$.

Project the cycle equation $\eta d=0$ to the direct sum of target bidegrees

$$
\mathscr T_i
=\bigoplus_{h=0}^r
\Lambda^{2p+7+r+i-h}V\otimes\Lambda^{2p+4-r-i+h}Y.
\tag{17}
$$

Its dependence on $\gamma$ is exactly the ordinary multiplication $\gamma z$, with $z$ from (14). All remaining terms form an affine right side independent of $\gamma$. Output components outside $\mathscr D_i$ cannot contribute to these target bidegrees through this free coefficient block.

Apply (8) independently to

$$
C_f\otimes\mathscr D_i\longrightarrow\mathscr T_i,
\qquad(\gamma,z)\longmapsto\gamma z.
$$

The group is again $U(V)\times U(Y)$, and every block coupling is nonzero because $i+r\le p-1$. With

$$
\rho(z)=\operatorname{rank}(\gamma\mapsto\gamma z),
$$

the output rank strata satisfy

$$
\boxed{\dim\{z:\rho(z)=\rho\}\le\mu\rho.}
\tag{18}
$$

The Hermitian metrics used for (18) are chosen for this ordinary multiplication tensor. They need not agree with the metrics used for (11). The subsequent incidence uses only ranks and dimensions, so the two estimates remain compatible without any isometry assertion about $H_0^{-1}$.

## Affine incidence

Fix a projective source $[c]$ of rank $u=u(c)$ and all coefficient blocks other than $\eta_i$ and $\gamma$. The affine image in (14) has dimension $u$. On the rank-$\rho$ output locus, (18) bounds the possible image dimension by $\min(u,\mu\rho)$. The condition that (14) have such an output therefore costs at least

$$
u-\min(u,\mu\rho)
$$

conditions on $\eta_i$. For each resulting output, the projected cycle equation costs $\rho$ affine conditions on $\gamma$, or has no solution. Thus the total cost in these two actual coefficient blocks is at least

$$
u+\rho-\min(u,\mu\rho)\ge\frac{u}{\widehat\mu}.
\tag{19}
$$

The inequality follows by considering $\mu\rho\le u$ and $\mu\rho\ge u$; taking $\widehat\mu=\max(1,\mu)$ covers both $\mu<1$ and $\mu\ge1$.

The projective source rank stratum costs at most $\lambda u-1$ by (11). Hence the fixed-Lagrangian bad coefficient locus has codimension at least

$$
\boxed{\kappa u+1\ge\kappa u_{p,r,i}+1}
\tag{20}
$$

when $\kappa>0$. There are only finitely many integer ranks $u,\rho$, and the remaining coefficient blocks contribute equally to the incidence and ambient dimensions.

In particular the zero projected output is included: it has $\rho=0$, and its cost in (19) is all $u$ generator conditions. No quotient lower-gap hypothesis or prescribed nonzero lowest output is required.

The fixed-source-family bad coefficient locus is closed by projective source incidence. The proper degeneration principle in the ordinary carrier note transfers the bound (20) from a Lagrangian $V$ to every ordinary $n$-plane $U$. Allowing $U\in\operatorname{Gr}(n,W)$ costs $n^2$ parameters. This proves (6)--(7) and the stated coefficient codimension.

Finally the source filtration family over the ordinary Grassmannian is projective and independent of $X$. The usual closed incidence on the middle-isomorphism open in $H$ promotes the witness at $H_0$ to a nonempty open of full actual pairs $(H,\eta)$.

## Proportional depth

**Theorem.** For every fixed real number $0<\theta<1/4$, there is an integer $p_0(\theta)$ such that, for every $p\ge p_0(\theta)$, generic actual coefficients at $H_0=X^p$ satisfy

$$
\boxed{
\mathcal K_{H_0,\eta}\cap
\mathscr F_{\lfloor\theta p\rfloor}(U)=0
\quad\text{for every }U\in\operatorname{Gr}(n,W).
}
\tag{21}
$$

The conclusion also holds on a nonempty open of full actual pairs $(H,\eta)$.

Choose

$$
i=\lfloor p/2\rfloor,\qquad r=\lfloor\theta p\rfloor.
\tag{22}
$$

The required block inequalities hold for all sufficiently large $p$. Let $\mathsf h(x)=-x\log x-(1-x)\log(1-x)$ and define

$$
\mathfrak f(t)
=3\mathsf h\!\left(\frac{1+t}{3}\right)
+3\mathsf h\!\left(\frac{1-t}{3}\right),
\qquad 0\le t\le1.
\tag{23}
$$

This function decreases strictly for $t>0$ and is strictly concave:

$$
\mathfrak f'(t)
=\log\frac{(2-t)(1-t)}{(1+t)(2+t)},
\qquad
\mathfrak f''(t)<0.
\tag{24}
$$

The standard binomial entropy bounds, including bounded shifts and floors, give uniformly for $h/p=s\in[0,\theta]$,

$$
\begin{aligned}
\log b_h&=p\mathfrak f(1-s)+O_\theta(\log p),
\\
\log d_h&=p\mathfrak f(1/2-s)+O_\theta(\log p),
\\
\log t_h&=p\mathfrak f(1/2+\theta-s)+O_\theta(\log p),
\\
\log c_i&=p\mathfrak f(1/2)+O_\theta(\log p),
\\
\log c_f&=p\mathfrak f(\theta)+O_\theta(\log p).
\end{aligned}
\tag{25}
$$

At the endpoint $s=0$, the same logarithmic error follows directly from the binomial entropy inequalities; no uniform differentiability at zero is assumed.

For $\lambda$, the first term in (5) dominates exponentially. The source sum is largest at $s=\theta$, and the maximum of $\mathfrak f(1-s)-\mathfrak f(1/2-s)$ also occurs there by concavity. Its exponent is smaller than the first term's exponent. Thus

$$
\log\lambda
=p\bigl[\mathfrak f(1-\theta)-\mathfrak f(1/2)\bigr]
+O_\theta(\log p).
\tag{26}
$$

For $\mu$, its coefficient-Gram term has exponent $\mathfrak f(1/2-\theta)-\mathfrak f(\theta)<0$. Its target-Gram term is largest at $s=0$, because $\mathfrak f(t)-\mathfrak f(t+\theta)$ increases with $t$. Therefore

$$
\log\mu
=p\bigl[\mathfrak f(1/2)-\mathfrak f(1/2+\theta)\bigr]
+O_\theta(\log p).
\tag{27}
$$

In particular $\mu>1$ eventually. Combining (26)--(27),

$$
\boxed{
\log(\lambda\mu)
=p\bigl[\mathfrak f(1-\theta)-\mathfrak f(1/2+\theta)\bigr]
+O_\theta(\log p).
}
\tag{28}
$$

The coefficient of $p$ is strictly negative exactly in the stated range $\theta<1/4$, since $1-\theta>1/2+\theta$. Consequently $\lambda\mu\to0$ and

$$
\kappa\ge\frac1{2\mu}>0
\tag{29}
$$

for all sufficiently large $p$.

It remains to check that the positive codimension in (20) exceeds the moving-carrier cost. The uniform slice lower bound in (5) has entropy

$$
\log u_{p,r,i}
=p\left[\log2+(3-\theta)\mathsf h\!\left(\frac{3/2}{3-\theta}\right)\right]
+O_\theta(\log p).
\tag{30}
$$

The function $a\mapsto a\mathsf h(b/a)$ increases for fixed $0<b<a$. Since $3-\theta>5/2$, the coefficient in (30) is at least

$$
\log2+\frac52\mathsf h(3/5)
=\frac52\log5-\frac32\log3.
\tag{31}
$$

On the other hand, the coefficient in (27) is at most

$$
\mathfrak f(0)-\mathfrak f(1)=\log(27/4).
$$

Subtracting gives the strictly positive lower margin

$$
\boxed{
\frac12\log\frac{50\,000}{19\,683}>0.
}
\tag{32}
$$

Thus $u_{p,r,i}/\mu$ grows exponentially, and (29) implies $\kappa u_{p,r,i}+1>n^2$ eventually. The finite criterion proves (21) for every sufficiently large integer $p$, rather than only along a subsequence.

## Scope

The improvement comes from charging the actual low-rank output locus against the independent generator block before charging the free cycle equation. The same coefficient $\eta$ remains in both secondary multiplications, all other coefficient blocks remain unrestricted, and their affine contributions are retained.

The selected generator degree $i\sim p/2$ is sufficient for every fixed depth fraction below $1/4$. The endpoint and other block choices are not analyzed here. Ordinary carrier support bounds and the full secondary-kernel problem remain separate; the filtration family can contain forms of full ordinary support. No R-charge concentration theorem is claimed.
