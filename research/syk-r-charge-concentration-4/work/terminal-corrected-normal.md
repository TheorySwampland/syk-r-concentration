# Generic injection of the complete shortest-terminal mixed source

Date: 2026-11-15. Status: the complete corrected first normal and generic injection theorem below have uniform derivations, pending independent review. They close the entire $r=0$ terminal mixed-source problem, with all body multiplicities retained. They do not prove injection of the longer terminal source, the full star Schur operator, or the full compound.

The [entry](../ENTRY.md) was reread in full. The [tail-star rank theorem](terminal-tail-star-rank.md) supplies the exact old kernel, the bounded leakage-chain lemma, and the single-multiplier preimage lemma. The [actual mixed quotient](star-diagonal-primitive-factor.md) supplies the complete target and unique repair. These accepted derivations are used directly; no finite physical-parameter rank or enumeration is performed.

## The actual map and the theorem

Let $M=M_{s,2c}$, $s\ge0$, $c\ge1$, set $m=s+c$, $d=m-1$, $N=\operatorname{Ann}_M(z)$, and $p=s+1$. The complete null-annihilator module is $\mathcal C_{2c,s}$ shifted by $s$, so in its free range

$$
N_{s+j}=T_j\otimes P\quad(0\le j\le2c),
\qquad T=\mathbb C[x,y],\qquad \dim P=p.
\tag{1}
$$

Fix distinct nonzero nodes $t_0,\ldots,t_{h-1}$, put $f_i=x+t_i y$, and retain the actual rectangular chain $L$ and its top square block $D$. Let

$$
\mathcal U_0=Y\otimes N_d,\qquad
\mathcal Q=
\operatorname{coker}\left(
\Lambda^2L:\Lambda^2Y\otimes M_d
\longrightarrow\Lambda^2X\otimes M_{d+2}
\right).
$$

The complete shortest-terminal mixed map is

$$
\mathcal M_a:\mathcal U_0\longrightarrow\mathcal Q,
\qquad
u\longmapsto
\left[y\,a\wedge Du\right],
\tag{2}
$$

where $zu_i=0$ and thus $(Du)_i=f_i u_i$. The missing root coefficient of the unrepaired response vanishes literally. Its vanishing in (2) is exactly the existence of the unique full $\Lambda^2Y$ repair, with every root equation retained. The target is independent of the star coefficients, and (2) is linear in $a$.

**Theorem.** If $h\ge c+1$, there is a nonempty Zariski-open set of actual star coefficients on which

$$
\boxed{\mathcal M_a\text{ is injective on the entire }
\mathcal U_0=Y\otimes N_d.}
\tag{3}
$$

This open intersects the locus where all star coefficients are nonzero. The assertion holds for every fixed choice of distinct nonzero nodes. Its source dimension is $hc(s+1)$, with no coefficient-rank restriction. Tensoring retains every physical symplectic multiplicity.

## Old kernel and the added edge

Write $\ell=h-1$, $b=h-c-1$, and let $J=\{b+1,\ldots,\ell\}$ be the terminal set of $c$ indices. Choose an old star $a^0$ with

$$
a_i^0=0\ (i\le b),\qquad a_j^0\ne0\ (j\in J),
\qquad F=\prod_{j\in J}f_j.
$$

The exact tail theorem gives

$$
\boxed{
\ker\mathcal M_{a^0}
=\left\{u^0:
u_i^0=0\ (i\le b),\quad
u_j^0=(F/f_j)R_j\ (j\in J),\quad R_j\in P
\right\}.
}
\tag{4}
$$

Its dimension is $cp$. Add the actual preceding edge,

$$
a(\epsilon)=a^0+\epsilon e_b,
\qquad
\mathcal M_{a(\epsilon)}=\mathcal M_{a^0}+\epsilon\mathcal M_{e_b}.
\tag{5}
$$

The full corrected first normal on (4) is

$$
\overline{\mathcal M}_{e_b}:
\ker\mathcal M_{a^0}\longrightarrow
\mathcal Q/\operatorname{im}\mathcal M_{a^0}.
\tag{6}
$$

We prove it injective. The image quotient in (6) is the full old image of the complete map (2), not a selected body projection or only its constrained-repair image.

## A zero normal retains every source correction

Suppose $u^0$ from (4) has zero normal. By definition there is an arbitrary correction $v\in\mathcal U_0$, with no support restriction, such that

$$
\mathcal M_{e_b}u^0+\mathcal M_{a^0}v=0.
\tag{7}
$$

Consequently there is a full skew repair matrix $W=(W_{ij})$ with entries in $M_d$. Put $\mathsf P=DW$, so

$$
\mathsf P_{ij}=f_iW_{ij}+zW_{i-1,j}.
$$

The complete top and root equations are

$$
\begin{aligned}
f_j\mathsf P_{ij}+z\mathsf P_{i,j-1}
={}&y\bigl(
a_i^0f_jv_j-a_j^0f_iv_i
+\delta_{ib}f_ju_j^0-\delta_{jb}f_iu_i^0
\bigr),\\
z\mathsf P_{i,\ell}={}&0\qquad(0\le i\le\ell).
\end{aligned}
\tag{8}
$$

An index $-1$ means zero. These are precisely the unrestricted repair of (7), including the last root row. The right side belongs to $N_{m+1}$.

For every pair $i,j\le b$, the right side of (8) is zero: both old star coefficients vanish there, and the old source also vanishes there. Triangular invertibility of the top compound therefore gives

$$
\boxed{W_{ij}=0\qquad(i,j\le b).}
\tag{9}
$$

This retained support condition is what keeps the corrected normal below the first binary relation.

## The full normal repair lies in the free null-annihilator window

Proceed through the rows $i=0,\ldots,\ell-1$. Suppose all earlier rows have already been shown to lie in $N_d$.

If $i\le b$, start the leakage recurrence at $q=b+1$. Equation (9) gives $z\mathsf P_{i,q-1}=0$. If $i>b$, start at $q=i+1$; skewness, the zero diagonal, and the earlier null-annihilated rows again give $z\mathsf P_{i,q-1}=0$.

Apply $z$ to the first equation in (8), and set $R_j=z\mathsf P_{ij}$. Every right side disappears. The resulting recurrence is

$$
f_jR_j+zR_{j-1}=0\quad(q\le j\le\ell),
\qquad R_{q-1}=0,\qquad R_\ell=0.
\tag{10}
$$

Its length is at most $c$ in every row. The bounded leakage-chain lemma from the tail theorem therefore gives $R_j=0$, using only binary degrees at most $2c$. Hence $\mathsf P_{ij}\in N_m$.

For $j>i$, the preceding row has $zW_{i-1,j}=0$, so $f_iW_{ij}=\mathsf P_{ij}\in N_m$. The single-multiplier preimage lemma then forces $W_{ij}\in N_d$. This completes the row induction and proves

$$
\boxed{W\in\Lambda^2Y\otimes N_d.}
\tag{11}
$$

Neither the arbitrary correction $v$ nor the full old-image quotient was removed in this argument. An unrestricted repair has been shown to lie in $N_d$ as a consequence of the exact first-normal support (9).

## The remaining generator coefficient vanishes

Now use the pair $(b,j)$ for $j\in J$. Equations (8), (11), and (4) give an equality in the actual free binary window:

$$
\boxed{
f_bf_jW_{bj}
=y\left(FR_j-a_j^0f_bv_b\right).
}
\tag{12}
$$

Reduce modulo $f_b$. The forms $y$ and $F$ are coprime to $f_b$, because the nodes are distinct and $f_b=x+t_b y$. The coefficient $R_j$ lies in the degree-zero generator space $P$. Thus (12) forces $R_j=0$ for every $j\in J$. Equation (4) gives $u^0=0$.

This proves that the complete normal (6) is injective. In particular its rank is exactly $c(s+1)$.

## Generic injection and scope

For a finite linear matrix family $A_0+\epsilon A_1$, injectivity of the induced map $\ker A_0\to\operatorname{coker}A_0$ implies generic full column rank. One may choose a complement to $\ker A_0$, eliminate its invertible old-image block, and obtain a remaining block whose leading coefficient is $\epsilon$ times that injective normal. A suitable maximal minor therefore has a nonzero leading coefficient.

Applying this to (5) proves (3). Since the same minor is a polynomial in the unrestricted star coefficients, its nonvanishing open intersects the open where every coefficient is nonzero. The proof supplies one actual full-rank direction for the complete $r=0$ mixed map, with no discarded moving source or repair.

The unrestricted star with $c+1$ active edges can have longer leakage recurrences on arbitrary sources. The normal calculation avoids that issue for a precise reason: the old residual vanishes on the entire initial auxiliary square, and this forces (9). It does not assert that every unrestricted repair at a $c+1$-edge star is null-annihilated.

At $h=c$, the tail theorem retains a $c(s+1)$-dimensional $r=0$ kernel and there is no preceding edge. The present theorem therefore keeps the strict hypothesis $h\ge c+1$. For the physical positive-label range, this excludes only the familiar smallest primitive boundary when it occurs.

Finally, the normal quotient in (6) concerns the full old image of (2). It is not the cokernel of the entire star operator with all longer first-factor sources allowed as additional corrections. The theorem eliminates a kernel supported wholly on the shortest terminal source. Mixtures with longer terminal sources, other first-factor sources, and the other star component remain part of the full compound problem.
