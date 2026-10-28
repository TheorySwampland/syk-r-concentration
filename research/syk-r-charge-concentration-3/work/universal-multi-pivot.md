# Compatibility of coefficient pivots

Date: 2026-10-28. Status: the monotonicity and model obstructions below are proved; no new universal vanishing theorem is claimed.

The unit [entry](../ENTRY.md) was reread in full. This final-level continuation follows the exact [highest-vector division theorem](matching-ray-threshold.md). It tests whether compatibility among many coefficient-pivot charts, together with torsionfreeness or reflexivity, forces every remaining large-tail constituent into an excluded representation face. No finite $(q,N)$ enumeration, numerical rank calculation, or independent audit is used. The Markdown style skill is applied to this note.

## Tail monotonicity under multiplication

Put $S=\operatorname{Sym}((\Lambda^qV)^*)$, $F^p=S\otimes\Lambda^pV$, $r=N-p$, and choose $V=W\oplus U$ with $\dim U=q$. For a highest vector in physical degree $p$, let $w$ be its weight under scaling $W$ and fixing $U$. The matching tail and division threshold are

$$
\tau_q=N-q-w,
\qquad
B=p-w=\tau_q+q-r.
\tag{1}
$$

**Proposition.** Let $R$ be an irreducible constituent of a graded equivariant $S$-module, with highest $W$ weight $w$. Every irreducible constituent in the image of $S_k\otimes R$ has highest $W$ weight at most $w$. Consequently coefficient multiplication cannot decrease $B$ or $\tau_q$.

**Proof.** The weight of every coefficient coordinate under this one-parameter subgroup is the negative of its number of $W$ indices, hence is nonpositive. Every weight of $S_k$ is therefore nonpositive. For the standard dominant highest weight of $R$, the sum over the first $N-q$ coordinates is maximal among all weights of $R$. Every weight of $S_k\otimes R$ has this sum at most $w$, including the highest weight of every summand. Equation (1) gives the conclusion. $\square$

The Cartan multiplication by $t=c_U$ is the equality case. It inserts one length-$q$ row and preserves the tail. Multiplication in other channels can only move farther from a low-tail exclusion. Changing the pivot conjugates both the Borel and the relevant highest vector; it does not make a single fixed polynomial vector divisible by every pivot coordinate.

This is a restriction on the proposed method, not a statement that the remaining representations actually occur in universal cohomology.

## A symbolic-power model

Let $Z_1\subset\Lambda^qV$ be the common-linear-factor variety and $J=I(Z_1)$. The [incoming support theorem](universal-determinantal-support.md) proves that $J$ is prime and that the generic point of $Z_1$ is smooth for the present range. For an integer $k\ge1$, define

$$
M_k=J^{(k)}\otimes\Lambda^pV\subset F^p,
\tag{2}
$$

where $J^{(k)}=J^kS_J\cap S$ is the symbolic power. This is a nonzero equivariant torsion-free module of generic rank $\binom Np$.

Every decomposable coordinate pivot $t$ is outside $J$: its own volume form lies in $Z_1$ and has $t=1$. Since $J^{(k)}$ is $J$-primary,

$$
t^e\alpha\in M_k\quad\Longrightarrow\quad\alpha\in M_k.
\tag{3}
$$

Thus every highest-vector division from the shear theorem stays inside $M_k$, for every conjugate pivot chart. In particular this model obeys the same exact highest-multiplicity stabilization along all Cartan insertion rays.

Its representation support can nevertheless avoid any prescribed finite strip of the excluded faces. To see this, fix a line $\mathbb C u$ and write the coefficient variables as $x$ for terms containing $u$ and $y$ for terms avoiding $u$. A generic point of the linear fiber $y=0$ has unique linear factor and is a smooth point of $Z_1$. Every polynomial in $J^{(k)}$ vanishes to order at least $k$ there.

Suppose a degree-$m$ coefficient constituent has positive dual Schur label $\eta$. An extremal vector of that constituent has $x$ degree $\eta_1$ and $y$ degree $m-\eta_1$. If $m-\eta_1<k$, differentiating exactly that many times in the $y$ variables yields a nonzero polynomial in $x$ while symbolic-power vanishing requires it to vanish identically on the fiber. Therefore

$$
\eta_1\le m-k.
\tag{4}
$$

After tensoring the positive dual with $\Lambda^rV$, the exterior Pieri rule gives every total label $\nu$ the bound

$$
\nu_1\le m-k+1.
$$

Since $|\nu|=qm+r$ and its first $q$ rows have total size at most $q\nu_1$, its matching transpose satisfies

$$
\boxed{\tau_q(\nu')\ge r+qk-q.}
\tag{5}
$$

Also $(M_k)_m=0$ for $m<k$, because a nonzero polynomial of degree below $k$ cannot vanish to order $k$ at a smooth point. Choosing $k$ large therefore gives arbitrary finite coefficient cutoff, arbitrary fixed tail lower bound, and arbitrary finite exclusion of the extreme rows $\nu_1=m+1,m,m-1,\ldots$, while retaining positive generic rank and all coordinate-pivot division identities. At the first wall, already $k=6$ makes (5) equal to $\tau_q\ge7q+2$.

The module $M_k$ is not reflexive: $Z_1$ has codimension at least two and the reflexive hull of its rank-one ideal factor is $S$. Thus reflexivity requires a separate model.

## A free model from a discriminant

For $3\le q\le N-q$, the projective dual of the Plücker Grassmannian is a hypersurface. This fact is stated for all $q\ge3$ in the introduction and beginning of Section 1 of [Holweck, *Singularities of duals of Grassmannians*, arXiv:1206.1038](https://arxiv.org/pdf/1206.1038), with attribution there to the classical Grassmannian duality result. Apply it to $\operatorname{Gr}(q,V^*)\subset\mathbb P(\Lambda^qV^*)$. Its dual is an irreducible $\mathrm{GL}(V)$-stable hypersurface in $\mathbb P(\Lambda^qV)$, so its equation is a nonzero irreducible homogeneous polynomial

$$
D\in S_d,
\qquad
\mathbb C D\cong\det(V)^{-a},
\qquad
aN=qd.
\tag{6}
$$

Here $a$ is a positive integer. The degree $d$ is greater than one: a linear dual hypersurface would, by biduality, have a point as its dual rather than the Grassmannian. No formula for $d$ is needed.

For every $k\ge1$, set

$$
P_k=D^kF^p\subset F^p.
\tag{7}
$$

This module is free, hence reflexive, and has positive generic rank $\binom Np$. Because the irreducible polynomial $D$ is not linear, it is coprime to every decomposable coordinate pivot. Therefore $P_k$ is saturated with respect to every such pivot and inherits every highest-vector division and ray stabilization exactly as in (3).

At coefficient degree $m=kd+s$, the determinant-dual labels of $P_k$ have the form

$$
\nu=ak(1^N)+\rho,
\qquad
\mathbb S_\rho V\subset\operatorname{Sym}^s(\Lambda^qV)\otimes\Lambda^rV.
$$

The ordinary exterior tensor bound $\rho_1\le s+1$ gives

$$
\boxed{\nu_1\le m-k(d-a)+1.}
\tag{8}
$$

Since $d-a=d(1-q/N)>0$, this avoids arbitrarily many extreme-row faces as $k$ increases. The tail satisfies

$$
\boxed{
\tau_q(\nu')
\ge ak(N-q)+\max(0,r-q).}
\tag{9}
$$

Indeed, adding the rectangle $ak(1^N)$ contributes exactly $ak(N-q)$ beyond the first $q$ rows. For $\rho$, the total size $qs+r$ and bound $\rho_1\le s+1$ give $\tau_q(\rho')\ge r-q$, while the tail is always nonnegative. The module begins in degree $kd$.

Equations (8)--(9) and the degree cutoff show that even freeness, reflexivity, positive generic rank, all conjugate pivot compatibilities, and every fixed coefficient/tail/extreme-row cutoff can coexist. The model satisfies the same ambient representation constraints as the universal complex. It does not satisfy the actual cycle equation and is not offered as a cohomology construction or an RC counterexample.

## Saturation still distinguishes the actual kernel

Let $G$ be the incoming quotient at physical degree $q+1$. The actual cohomology is

$$
\mathcal H^{q+1}=\ker\bigl(G\longrightarrow S(1)\otimes\Lambda^{2q+1}V\bigr).
$$

Consequently $G/\mathcal H^{q+1}$ is torsion-free: the actual kernel is saturated with respect to every nonzero polynomial, not merely the decomposable pivots. The models (2) and (7) are not saturated submodules of the ambient free module, and the variant $D^kG\subset G$ is not saturated in $G$. They therefore do not dispose of this stronger actual-kernel property.

The result isolates a precise remaining direction. A successful multi-pivot argument must use the actual outgoing cycle equation or this stronger saturation to force descent by a non-coordinate polynomial, or derive a new constraint on the large-tail slice classes. Weyl changes of pivot, Cartan multiplication, reflexivity, and fixed representation exclusions alone do not supply that mechanism. No common non-coordinate divisor of the actual large-tail classes has been proved here.
