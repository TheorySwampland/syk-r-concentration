# Spin raising constraint beyond rank two

Date: 2026-11-01. Status: the uniform structural exclusions below have complete derivations and await independent review. For the actual irreducible spin net, a highest raw tensor cannot have trivial body raising action at any coefficient rank. In every positive even body label, a highest rank-three raw tensor must have one three-step body raising chain; the other two Jordan types are excluded. A further body theorem confines every higher-label Borel three-space of quadratic shadow at most seven to a null maximal-weight coefficient.

These conclusions do not exclude the remaining three-step chain, establish eta injection, or decide RC. The [entry](../ENTRY.md) and exact problem retain their original scope. The [complete positive-label rank-two theorem](positive-label-rank-two.md) and the [higher-label adjacent-chain theorem](body-growth.md) are used as completed inputs, rather than reviewed again.

## Actual notation

Use the same net and full body modules as in the rank-two theorem:

$$
\Omega_*=xF-yH-zE,
\qquad U=\operatorname{Sym}^n\mathbb C^2,
\qquad n=2h\ge8.
\tag{1}
$$

The body raising derivation satisfies $Ex=0,Ey=x,Ez=2y$. Every positive even channel has its full source and target relations, the critical invariant-quadratic isomorphism $\Delta=xz-y^2$, and the complete binary null window. These facts apply componentwise to arbitrary full multiplicities and mixtures.

For a highest critical coefficient $\gamma$, the three possible quadratic ranks are

$$
\rho(\gamma)=3,5,6,
\tag{2}
$$

with $x\gamma=0$ in the rank-three case, $\operatorname{Ann}_2(\gamma)=\mathbb Cx^2$ in the rank-five case, and zero quadratic annihilator in the rank-six case. Every nonzero highest coefficient has $z^2\gamma\ne0$.

On the auxiliary polynomial chart, write

$$
\delta=t_2-t_1,\qquad\tau=t_1+t_2,\qquad p=t_1t_2,
\qquad w_k=\delta^k,
\tag{3}
$$

where $k=1,3,\ldots,n-1$. The vector $w_k$ has auxiliary highest weight $2(n-k)$. Distinct auxiliary highest weights differ by a multiple of four. The actual second compound has coefficients

$$
x^2FF-xyFH-xzFE+y^2HH+yzHE+z^2EE.
\tag{4}
$$

All mixed auxiliary symbols denote the symmetric sum on the two tensor factors.

## An auxiliary independence law

Direct differentiation gives

$$
\begin{aligned}
FFw_k&=n(n-k)p\delta^k-k(k-1)p^2\delta^{k-2},\\
HHw_{k+2}&=n(n-2k-4)\delta^{k+2}
-4(k+2)(k+1)p\delta^k.
\end{aligned}
\tag{5}
$$

Therefore

$$
\boxed{HHw_{k+2}\text{ and }FFw_k\text{ are independent}
\qquad(1\le k\le n-3,\ k\text{ odd},\ n\ge8).}
\tag{6}
$$

For $k\ge3$, the nonzero $p^2\delta^{k-2}$ coefficient in $FFw_k$ separates the vectors, including the possible zero of $n-2k-4$. For $k=1$, the $\delta^3$ coefficient in $HHw_3$ is $n(n-6)\ne0$. Thus no scalar resonance is omitted.

## Trivial body raising is excluded at every rank

**Theorem.** No nonzero highest raw tensor for the net (1), in any full sum of positive even body channels, has a body coefficient space on which $E$ acts as zero.

Write such a tensor using distinct auxiliary highest vectors and highest body coefficients. Multiplicity-freeness of $\Lambda^2U$ combines every repeated auxiliary highest weight into one coefficient, so the body weights are distinct and differ by positive multiples of four. Let $\gamma$ be the maximal-weight coefficient, of weight $w$.

If $\rho(\gamma)=6$, its output $x^2\gamma$ of weight $w+4$ is exclusive. Its raw row forces $FFw_j=0$, impossible. If $\rho(\gamma)=5$, the nonzero output $xy\gamma$ of weight $w+2$ is exclusive and forces $FHw_j=0$, also impossible by the actual spin formulas.

Thus $x\gamma=0$. The output $y^2\gamma$ has weight $w$. If the next body weight is at most $w-8$, or if no next coefficient exists, this output is exclusive and forces $HHw_j=0$, which never occurs. The next weight must be $w-4$.

Call that coefficient $\beta$. Its auxiliary coefficient is $w_k$, while the coefficient of $\gamma$ is $w_{k+2}$. All later body coefficients have weight at most $w-8$, so their quadratic outputs cannot enter the weight-$w$ row. That actual row is

$$
a\,HHw_{k+2}\otimes y^2\gamma
+b\,FFw_k\otimes x^2\beta=0,
\qquad a,b\ne0.
\tag{7}
$$

Independence (6) forces $y^2\gamma=0$, contradicting the binary null window. This proves the theorem at every coefficient rank, without a shadow assumption.

In particular, the rank-three Jordan type $1+1+1$ is absent. This conclusion is stronger than an enumeration of the possible three auxiliary highest labels.

## A chain and an independent highest coefficient

Consider a highest rank-three tensor with body raising type $2+1$:

$$
a=A\otimes\gamma+B\otimes\beta+D\otimes\eta,
\qquad E\beta=\gamma,\quad E\gamma=E\eta=0.
\tag{8}
$$

Normalize the chain so that

$$
B=w_k,\qquad A=-\tfrac12\tau w_k,\qquad D=\lambda w_l,
\qquad\lambda\ne0.
\tag{9}
$$

These are forced by the highest-tensor equation. There is no auxiliary highest vector two weights below $w_k$, so no free term can be added to $A$. If $w=\operatorname{wt}(\gamma)$, then

$$
\operatorname{wt}(\eta)-w=-2+2(l-k).
\tag{10}
$$

The case $l=k$ makes $B,D$ proportional and gives coefficient rank at most two. It is excluded by the rank hypothesis. The remaining alternatives are $l\le k-2$, when the chain head is maximal, and $l\ge k+2$, when $\eta$ is maximal.

The following actual formulas will be used. Put $K=k(k-1)$ and $a_k=n(n-k-1)$. Then

$$
\begin{aligned}
FF(\tau w_k)&=a_kp\tau\delta^k-Kp^2\tau\delta^{k-2},\\
FH(\tau w_k)&=a_k\delta^{k+2}
(4a_k-2n-2K)p\delta^k-8Kp^2\delta^{k-2},\\
HH(\tau w_k)&=n(n-2k-2)\tau\delta^k
-4Kp\tau\delta^{k-2},\\
FHw_k&=n(n-k)\tau\delta^k-2Kp\tau\delta^{k-2}.
\end{aligned}
\tag{11}
$$

In particular $FF A\ne0$ for every allowed $k$. Also $FH A$ and $FF B$ are independent: their leading $\delta^{k+2}$ term separates them when $k\le n-3$, and direct comparison of their two remaining coefficients separates them when $k=n-1$. Finally,

$$
\boxed{HH A\text{ and }FH B\text{ are independent when }k\ge3.}
\tag{12}
$$

Their determinant in the basis $\tau\delta^k,p\tau\delta^{k-2}$ is a nonzero multiple of $n(n+2)K$.

### The chain head cannot be maximal

Suppose $l\le k-2$, so $\operatorname{wt}(\eta)\le w-6$. The weight-$w+4$ row contains only $FF A\otimes x^2\gamma$, hence $x^2\gamma=0$. The next row is

$$
-FH A\otimes xy\gamma+FF B\otimes x^2\beta=0.
$$

The independence after (11) gives $xy\gamma=x^2\beta=0$. The full null window then gives $x\gamma=0$.

At body weight $w$, the independent highest coefficient $\eta$ still cannot contribute. The raw equation is

$$
HH A\otimes y^2\gamma-FH B\otimes xy\beta=0.
\tag{13}
$$

For $k\ge3$, (12) contradicts $y^2\gamma\ne0$. The only remaining value is $k=1$, but then $l\le k-2$ is impossible. This excludes the entire chain-head-maximal branch for every positive even body label.

### The maximal independent coefficient must be null and adjacent

Now suppose $l\ge k+2$. If $\eta$ has quadratic rank six, its highest output is exclusive and gives an impossible $FF D=0$. If it has rank five and $l\ge k+4$, its highest nonzero output is again exclusive and gives $FH D=0$.

For $l=k+2$ and rank-five $\eta$, its highest row is a combination of $FH w_{k+2}$ and $FF(\tau w_k)$. These are independent. For $k\ge3$ the second vector has a nonzero $p^2\tau\delta^{k-2}$ term while the first does not; for $k=1$ the first has a nonzero $\tau\delta^3$ term while the second does not. Thus rank five is impossible as well.

Consequently $x\eta=0$. If $l\ge k+4$, its output $y^2\eta$ is exclusive and gives $HH D=0$. The only remaining configuration is therefore

$$
\boxed{l=k+2,\qquad x\eta=0,\qquad
\operatorname{wt}(\eta)=w+2.}
\tag{14}
$$

The weight-$w+4$ row also gives $x^2\gamma=0$.

### Every higher label is excluded when the auxiliary index is at least three

The body-weight-$w+2$ equation is

$$
-FH A\otimes xy\gamma
+FF B\otimes x^2\beta
+HH D\otimes y^2\eta=0.
\tag{15}
$$

The second and third auxiliary vectors are independent by (6). Thus $xy\gamma\ne0$, and the three body vectors in (15) must be proportional: if the auxiliary rank were three, all would vanish; at auxiliary rank two its relation space is one dimensional. In particular

$$
xy\gamma=t y^2\eta,
\qquad t\ne0.
$$

Both $x\gamma$ and $y\eta$ lie in the middle-degree null window, so its $y$ injection gives

$$
x\gamma=t y\eta.
\tag{16}
$$

At the next body weight the actual row becomes

$$
HH A\otimes y^2\gamma-FH B\otimes xy\beta
+(HE D-tFE A)\otimes yz\eta=0.
\tag{17}
$$

For $k\ge3$, independence (12) forces $y^2\gamma$ to be a scalar multiple of $yz\eta$. Multiplying this relation by $x$ and using (16) gives

$$
t y^3\eta=0.
\tag{18}
$$

For every higher label $b=2c\ge4$, the full null window includes the starting binary degree $c-1$ and the ending degree $c+2\le2c$. Therefore $y^3\eta\ne0$. This contradiction excludes (14) for all $k\ge3$ in every higher label, with no exceptional arithmetic value left over.

It is unnecessary to decide the determinant of the three auxiliary vectors in (15). Its possible vanishing merely gives the proportionality that is contradicted in (18).

### The remaining auxiliary index one

Set $k=1$, so $B=\delta$, $A=-\tau\delta/2$, and $D=\lambda\delta^3$. The full rows (15) and (17) give

$$
\begin{aligned}
x\gamma&=t y\eta,
&t&=-\frac{2\lambda(n-6)}{n-2},\\
x^2\beta&=v y^2\eta,
&v&=\frac{24\lambda-n(2n-5)t}{n(n-1)},\\
xy\beta&=a_n y^2\gamma+b_n yz\eta,
&a_n&=-\frac{n-4}{2(n-1)},\qquad
b_n=\frac{12\lambda}{n(n-1)}.
\end{aligned}
\tag{19}
$$

The coefficients follow by collecting the independent auxiliary directions $\delta^3,p\delta,\tau\delta$. Since $n\ge8$ and $\lambda\ne0$, one has $t\ne0$.

Multiply the second relation by $y$ and the third by $x$. The null equation $x\eta=0$ and the first relation imply

$$
(v-a_nt)y^3\eta=0.
\tag{20}
$$

But direct rational simplification gives

$$
\boxed{\frac vt-a_n
=-\frac{3(n-4)(n-2)^2}{2n(n-6)(n-1)}\ne0.}
\tag{21}
$$

The same full null-window injection excludes (20) for every $c\ge2$. This closes the auxiliary index-one branch in all higher even labels.

### The second label two

The $b=2$ null window does not extend to the ending degree in (18) or (20). Its actual remaining equations nevertheless give a separate contradiction.

At depth zero, the source is $V_2$. The nonzero null highest vector $\eta$ has weight two, whereas (14) would require a highest vector $\gamma$ of weight zero. There is no such vector.

At positive depth $s$, the unique highest critical null line is $\eta=\alpha_s=x^se^2$, up to scaling. Its required weight-$2s$ highest neighbor is proportional to

$$
\theta_s=x^{s-1}(ye^2-xef).
$$

For $k\ge3$, equation (17) still forces $y^2\gamma$ to be proportional to $yz\eta$. The complete second-label-two plane calculation says that a successor with this property lies on the canonical line of coefficient ratio $[2s:3]$ in the basis $x^{s-1}ye^2,x^sef$. A highest neighbor has instead ratio $[1:-1]$. These ratios never agree for $s\ge1$. Thus the $k\ge3$ branch is excluded here too.

For $k=1$, retain (19) and the next actual row, which is

$$
xz\beta+(n-2)y^2\beta
=yz\gamma+\frac{6\lambda}{n}z^2\eta.
$$

After normalizing the nonzero $\lambda$, these are exactly the equations of the [complete second-label-two hook obstruction](label-two-hook-obstruction.md). That theorem excludes them uniformly for every $s\ge1,n\ge8$. Its proof retains the full target relation, solves a nonsingular four-coordinate source system, and obtains two necessary polynomial conditions $P(n,s)=Q(n,s)=0$. Their explicit nonzero polynomial combination excludes every parameter in the range, including depth one through its actual missing-coordinate constraint. No potentially resonant compound operator is inverted.

This completes the type-$2+1$ exclusion in every positive even body label. The second-label-two step uses its actual coefficient relation in place of the unavailable longer binary-window injection.

## Rank-three consequence at the fixed witness

**Theorem.** For the actual net (1), a highest coefficient-rank-three raw tensor in any full sum of positive even body channels $b\ge2$ must have body raising Jordan type $3$.

The type $1+1+1$ is excluded by the all-rank theorem, and type $2+1$ is excluded by (8)–(21) and the second-label-two argument. All source and target relations and complete multiplicities are retained. For a mixture, choose a nonzero component of the retained null coefficient $\eta$ and a multiplicity functional not killing it. Every actual multiplication relation projects to that same component. The higher-label null-window contradiction or the second-label-two coefficient contradiction then applies, so mixing cannot repair the source.

This is a restriction on a highest tensor of a closed raw-kernel locus. It does not say that every vector of the raw kernel has that Jordan type. A nonempty rank-at-most-three projective kernel locus would have a highest point; the established rank-two exclusion makes that point rank exactly three, so the remaining fixed-point problem is one three-step chain.

## A three-space with small shadow has a null head

There is also a body-only statement. Let $\mathcal S$ be a Borel-stable three-dimensional subspace of the full higher-label critical module, and suppose

$$
\dim S_2\mathcal S\le7.
\tag{22}
$$

**Theorem.** Every maximal-weight coefficient of $\mathcal S$ is killed by $x$. In particular $\mathcal S$ has a coefficient of quadratic rank three.

First, a maximal highest coefficient $\gamma$ of rank six cannot belong to a Borel plane of shadow at most seven. In a chain plane $E\beta=\gamma$, the target $S_2\gamma$ is a five-step Borel chain plus the line $\Delta\gamma$. The vector $\Delta\beta$ is new because its raising image is $\Delta\gamma$. Also $z^2\beta\ne0$, since $E^5(z^2\beta)=120x^2\gamma\ne0$; its weight is lower than every weight of $S_2\gamma$ and different from that of $\Delta\beta$. This gives shadow at least eight. For a plane of two highest coefficients, distinct maximal-chain weights leave at most the invariant-product line in the intersection. If their weights and leading $x^2$ outputs coincide, subtracting a multiple produces a rank-three or rank-five highest coefficient and again gives shadow at least eight. Thus rank six is impossible under (22).

Suppose next that the maximal highest coefficient $\gamma$ has rank five and weight $w$. Its shadow is the direct sum of a four-step Borel chain $J_4(w+2)$ and the line $\Delta\gamma$. The invariant-product space $\Delta\mathcal S$ has no weight above $w$. Its intersection with that four-step chain is zero, because every nonzero submodule of the chain contains its weight-$w+2$ highest line. Therefore

$$
\Delta\mathcal S\cap S_2\gamma=\mathbb C\Delta\gamma.
$$

The dimensions in (22) force the exact Borel decomposition

$$
\boxed{S_2\mathcal S=J_4(w+2)\oplus\Delta\mathcal S.}
\tag{23}
$$

The first summand has weights $w+2,w,w-2,w-4$. Consider the three possible raising Jordan types of $\mathcal S$.

* For type $1+1+1$, a lowest-weight highest coefficient of weight below $w$ would have $z^2$ image below every weight in (23), impossible for a nonzero highest coefficient. If all three source weights equal $w$, the map $z^2$ sends their three-dimensional highest space to the single weight-$w-4$ line of (23), again giving an impossible highest vector killed by $z^2$.
* For type $2+1$, if the independent highest line is below the chain bottom, its $z^2$ image is absent from (23). Otherwise the chain bottom has absent $z^2$ image. The latter contradicts the complete higher-label adjacent-chain theorem in [body-growth.md](body-growth.md).
* For type $3$, choose $E\theta=\beta$, $E\beta=\gamma$. The target (23) has no weights below $w-4$, so $yz\theta=z^2\theta=0$. Raising the latter equation gives $z^2\beta=0$, again contradicting the adjacent-chain theorem.

Thus rank five is impossible as well. The highest-line trichotomy leaves rank three, which is exactly the null condition $x\gamma=0$. Applying the argument to every nonzero vector of the maximal-weight source space proves the stated full-head assertion.

This fixed-space theorem does not imply that an arbitrary three-space of shadow seven has a null coefficient. A Borel degeneration can create such a coefficient. In an actual rank-three argument, the null head must be retained and treated in the same fixed-net raw equation.

## Remaining interface

For every positive even label, the remaining rank-three fixed-point source is one three-step chain. Unlike rank two, its auxiliary lift can include an additional highest vector four weights below the last coefficient; multiplicity-freeness does not remove that term. The [highest-support analysis](spin-highest-support.md) retains this coupling.

Under the extra higher-label shadow bound (22), the top body coefficient is null. This is a useful first row for the actual recurrence, not a complete exclusion of the recurrence. The remaining regular rank-three chain, its larger-shadow branch, every higher coefficient rank, eta incidence, and the full corrected differential remain separate obligations.
