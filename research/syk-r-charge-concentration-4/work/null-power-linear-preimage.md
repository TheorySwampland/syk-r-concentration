# The exact critical linear preimage defect

Date: 2026-11-15. Status: the actual preimage quotient, its binary evaluation model at null power two, and the general defect formula below have uniform derivations, pending independent review. They specify a repair interface; they do not prove the rank of the length-one mixed quotient.

The [entry](../ENTRY.md) was reread in full. Use the actual [null-square module](null-square-terminal-module.md), the [critical single-multiplier lemma](terminal-tail-star-rank.md), the shifted defect in [the next terminal repair](next-terminal-repair.md), and the [complete CI branching](body-cross-kernel.md). No finite instance or numerical rank is used.

## The critical square-null preimage is a node evaluation

Put $M=M_{s,2c}$, $m=s+c$, $d=m-1$, and

$$
N_r=\operatorname{Ann}_M(z^r),\qquad
B=N_1\cap zM=zN_2,\qquad f=x+ty,\quad t\ne0.
$$

The quotient of the actual critical preimage by its expected square-null part is

$$
E_f^{(2)}=
\frac{\{w\in M_d:fw\in(N_2)_m\}}{(N_2)_d}.
\tag{1}
$$

There is a canonical isomorphism

$$
\boxed{
E_f^{(2)}\xrightarrow{\sim}B_{m+1}/fB_m,
\qquad [w]\longmapsto[zfw].
}
\tag{2}
$$

In particular its dimension is $s+1$. The right side is a literal one-node binary quotient in the actual module $B$, whose free-window description is $T_j\otimes P'\oplus YT_{j-1}p_0$ with $Y=2y$. It is not an independently chosen $s+1$-dimensional correction space.

For the proof, the exact sequence $0\to N_1\to N_2\xrightarrow{z}B[+1]\to0$ and injectivity of $f$ on the relevant free pieces give

$$
0\to (N_1)_m/f(N_1)_d
\to (N_2)_m/f(N_2)_d
\to B_{m+1}/fB_m\to0.
\tag{3}
$$

Their dimensions are respectively $p,2p,p$, where $p=s+1$. Multiplication by $f:M_d\to M_m$ is injective, and $\dim M_m/fM_d=p$. The critical single-multiplier lemma says

$$
(N_1)_m\cap fM_d=f(N_1)_d.
$$

Thus the first space in (3) maps isomorphically onto $M_m/fM_d$. The natural map from the middle space of (3) to $M_m/fM_d$ is consequently surjective, and its kernel projects isomorphically onto the last space. Multiplication by $f$ identifies that kernel with (1). This proves (2), including well-definedness under every change by $(N_2)_d$.

The same reasoning gives a concrete way to construct the defect class: lift a proposed node class through (3), subtract its unique class in $(N_1)_m/f(N_1)_d$ to remove its projection to $M_m/fM_d$, and invert the actual injective critical map $f$ onto its image. The output is unique modulo $(N_2)_d$.

## Exact defect at every null power

For $r\ge1$, define the corresponding preimage quotient $E_f^{(r)}$ by replacing $N_2$ with $N_r$ in (1). The map $[w]\mapsto z^rw$ identifies it exactly with

$$
\ker(f:M_{m+r-1}\to M_{m+r})\cap z^rM_d.
\tag{4}
$$

Choose the other null form $x'$ in the secant plane $\langle f,z\rangle$ so that $f=x'+\beta z$, $\beta\ne0$. In the actual CI decomposition, a component is $R_{\mu+j,\mu-j}$, with $c\le\mu\le s+c$ and $-c\le j\le c$. Its degree corresponding to $M_{m+r-1}$ is $\mu+r-1$.

The kernel of $f$ at that degree is the diagonal Lefschetz spin-$r-1$ highest line. It occurs exactly when $|j|\le r-1\le\mu$. An explicit vector is

$$
\psi_{\mu,j}^{(r)}=
x'^{r-1+j}z^{r-1-j}
\sum_{i=0}^{\mu-r+1}(-\beta^{-1})^i
x'^i z^{\mu-r+1-i}.
\tag{5}
$$

The smallest $z$ exponent in (5) is $r-1-j$, with nonzero coefficient. Therefore (5) lies in $z^rM_d$ exactly when $j\le-1$. In that case division of (5) by $z^r$ is a literal polynomial in the CI rectangle and supplies a critical representative of the defect. Direct multiplication by $x'+\beta z$ cancels the interior terms; the remaining boundary terms vanish at the two CI truncations.

Distinct CI components remain independent, so counting exactly these negative-$j$ constituents yields

$$
\boxed{
\dim E_f^{(r)}=
\min(c,r-1)\,
\max\{0,s+c-\max(c,r-1)+1\}.
}
\tag{6}
$$

Thus $E_f^{(1)}=0$, while $\dim E_f^{(2)}=s+1$. The latter is exactly the shifted defect already retained in the next-terminal note; equation (2) now identifies its actual node quotient. Formula (6) shows why the same unrestricted linear-preimage argument cannot simply be repeated at higher null power.

## What two actual multipliers would supply

If $f,g$ are independent and $1\le r\le c$, then the two-plane annihilator theorem applies at degree $m+r-1<s+2c$. Hence

$$
\boxed{
fw,gw\in(N_r)_m\quad\Longrightarrow\quad w\in(N_r)_d.
}
\tag{7}
$$

Indeed, the single actual vector $z^rw$ is killed by both forms. For a skew repair matrix $W$, a sufficient condition is $D(z^rW)=0$: the transposed condition also holds, and induction from the upper-left auxiliary corner makes each entry simultaneously killed by its two distinct diagonal forms, so (7) forces $z^rW=0$.

The full length-one repair equations do not directly give this sufficient condition. They give only $D(z^2W)D^{\mathsf T}=0$ and $D(z^2W)e_{h-1}=0$, together with the specific inhomogeneous source shape. The [terminal leakage obstruction](second-leakage-tail-obstruction.md) supplies nonzero actual solutions of those weaker homogeneous equations, even with support in one terminal row and column. Thus neither (2) nor (7) deletes the propagated defect without a further argument using the actual length-one source and its old-image quotient.
