# The actual first normal row after head elimination

Date: 2026-11-15. Status: the complete head elimination, correction-independent first-row condition, and prescribed deeper-repair boundary below have uniform derivations, pending independent review. They apply under the stated actual shifted-product injection. The companion primitive calculation supplies the remaining body rank.

The [entry](../ENTRY.md) was reread in full. Use the exact normal (18) in [the next terminal residual](next-terminal-tail-residual.md), the [second-relation product theorem](second-relation-cyclic-rank.md), and the canonical preimage quotient in [the null-power lemma](null-power-linear-preimage.md). Every old length-zero and length-one correction and the unrestricted skew repair are retained. No finite physical rank or enumeration is used.

## Actual hypothesis and normal

Let $c\ge2$, $M=M_{s,2c}$, $m=s+c$, $d=m-1$, and $h\ge c+2$. Put $l=h-1$, $b=h-c-1$, $n=b-1$,
\[
J=\{b,\ldots,l\},\qquad I=J\setminus\{l\},\qquad
F=\prod_{i\in I}f_i,\qquad G=f_lF.
\]
The nodes are distinct and nonzero. Assume the actual multiplication map
\[
\boxed{F:(N_1)_{m+2}\longrightarrow(N_1)_{s+2c+2}
\text{ is injective},\qquad N_r=\operatorname{Ann}(z^r).}
\tag{1}
\]
The second-relation theorem proves a nonempty node open satisfying (1) when
\[
c\ge3,\quad(c-2)s\ge3c+4,\qquad
(c,s)\notin\{(4,8),(6,6)\},\qquad
(s,c)\notin\{(4,c):c\ge12\}.
\tag{2}
\]
Its cyclic exceptions are not asserted generic failures. The present argument uses the actual hypothesis (1); the arithmetic range (2) is one established sufficient range.

The old star $a$ is nonzero precisely on $J$. Its explicit leading source is parameterized by $Q_i\in Q'$, $i\in I$, with $Q_l=0$ and $z:Q'\simeq P'$ injective. Write $R_i=zQ_i$. Retain the actual leading vector $u^0$ from the residual theorem, so
\[
Du^0=-GQ,\qquad u_i^0=0\ (i<b),\qquad
zu_i^0=-f_l(F/f_i)R_i\ (i\in I),\qquad zu_l^0=0.
\tag{3}
\]

A zero corrected normal at the added edge $e_n$ means that arbitrary old source corrections $q^1\in(N_2)_{d-1}^h$, $\rho^1\in(N_1)_d^h$ and a full skew repair $W\in\Lambda^2Y\otimes M_d$ satisfy
\[
\begin{aligned}
DWD^{\mathsf T}&=ya\wedge Du-yG e_n\wedge Q,\\
-z(DW)_{*,l}&=ya f_l\beta_l-ya_lD\beta,
\end{aligned}
\tag{4}
\]
where $\beta=zq^1$, $u=\rho^1-f_lq^1$, and $zu=-f_l\beta$. These are the full old-image equations, not a bare output test. Set $\mathsf P=DW$.

## Every earlier head source and repair row vanishes

The top right side of (4) vanishes on the whole auxiliary square $i,j\le n$. Triangular invertibility gives
\[
W_{ij}=0\qquad(i,j\le n).
\tag{5}
\]
Proceed through $i<n$, assuming every earlier head source and repair row is zero. In particular $\mathsf P_{i,n}=0$.

Applying $z^2$ to the top equation gives a homogeneous shifted row for $z^2\mathsf P_{ij}\in M_{m+2}$, beginning at $j=b$ and ending at $l$, of length $c+1$. Its initial zero comes from (5). Applying $z$ to the full root equation supplies the final zero. Hypothesis (1), with the accepted right-to-left row descent, gives
\[
\mathsf P_{ij}\in(N_2)_m\quad\text{for every }j.
\tag{6}
\]
Since the previous repair row vanishes, $f_iW_{ij}=\mathsf P_{ij}$. The canonical preimage quotient is
\[
\frac{\{w\in M_d:f_iw\in(N_2)_m\}}{(N_2)_d}
\simeq B_{m+1}/f_iB_m,\qquad
[w]\longmapsto[zf_iw],\qquad B=N_1\cap zM.
\tag{7}
\]
The actual old-source right side on row $i$ has no bare new-edge term. Applying $z$, using (6), $zu=-f_l\beta$, and the preceding zero source gives
\[
\boxed{f_jz\mathsf P_{ij}=a_jy f_if_l\beta_i\qquad(j\in J).}
\tag{8}
\]
Multiplication by $f_j$ is an isomorphism between the displayed adjacent degrees of $B/f_iB$: the two forms are distinct and the actual evaluation condition defining $B$ is retained. Thus (8) makes the defect (7) zero, proving $W_{ij}\in(N_2)_d$. This step uses the actual inhomogeneous source, not just homogeneous row equations.

All terms now lie in the proved free cover of $N_2$. Cancel $f_i$ in the original top equation to obtain
\[
f_jW_{ij}+zW_{i,j-1}=-ya_ju_i\qquad(j\in J).
\tag{9}
\]
Modulo $N_1$, every one of the $c+1$ active factors $f_j$ divides $u_i$. Its $Q'$ coefficients have degree $c$, and its $q_*$ coefficient has degree $c-1$, so $u_i\in(N_1)_d$. Repeating (9) in the free $N_1$ module gives $u_i=0$, since those coefficients have degree $c-1$. Then $zu_i=-f_l\beta_i$ implies $\beta_i=0$, and (9) forces the repair row to vanish.

The lift redundancy permits $q_i^1=\rho_i^1=0$ without changing the actual correction source. Thus
\[
\boxed{u_i=\beta_i=0,\qquad W_{ij}=0\text{ for every }j,\qquad i<n.}
\tag{10}
\]
All cancellations above stay in the initial free windows: the highest $N_2$ degree is $s+c+1\le s+2c-1$, and the highest $N_1$ degree needed for (8) is $s+c+2\le s+2c$.

## The new row loses its old source correction

At row $n$, (10) removes every previous-row term. The same shifted-row argument gives $P_j:=\mathsf P_{nj}=f_nW_{nj}\in(N_2)_m$. Applying $z$ to the top equation gives
\[
\boxed{f_jzP_j=a_jy f_nf_l\beta_n-yG R_j\qquad(j\in J),}
\tag{11}
\]
where $R_l=0$. For $j\in I$, reduction modulo $f_j$ shows $f_j\mid\beta_n$: its second term is already divisible, and $a_j,y,f_n,f_l$ are coprime to $f_j$. All $c$ factors of $F$ therefore divide a coefficient of degree $c-1$, so $\beta_n=0$. Consequently $u_n\in(N_1)_d$.

Equation (11) now gives $zP_j=-y(G/f_j)R_j$ for $j\in I$ and $zP_l=0$. By (3),
\[
P_j-yu_j^0\in(N_1)_m.
\]
Subtract $yDu^0=-yGQ$ from the top equation. The difference's $z$ term vanishes, leaving
\[
f_j(P_j-yu_j^0)=-ya_jf_nu_n\qquad(j\in J).
\]
All $c+1$ active forms divide $u_n\in T_{c-1}\otimes P$, so
\[
\boxed{u_n=\beta_n=0,\qquad f_nW_{nj}=P_j=yu_j^0\quad(j\in J).}
\tag{12}
\]
Arbitrary corrections in all later rows remain allowed. None was restricted to prove (12).

## Correction-independent primitive test and deeper boundary

Let $f=f_n$ and let $\Pi_f=I-f(f^2)^{-1}f$ be the actual middle Lefschetz projector along $fM_d$. A zero full normal must satisfy
\[
\boxed{\Psi_f(Q):=(\Pi_f(yu_j^0))_{j\in J}=0.}
\tag{13}
\]
Thus its kernel on the $cs$-dimensional leading source is contained in $\ker\Psi_f$, a finite actual primitive map with no remaining old-source variable. In the ordering of $I$ its rows are lower bidiagonal:
\[
\begin{aligned}
\Psi_j={}&-\Pi_f\!\left(y\frac{G}{f_j}Q_j\right)
+\Pi_f\!\left(y\frac{G}{f_jf_{j-1}}zQ_{j-1}\right)\quad(j\in I),\\
\Psi_l={}&\Pi_f\!\left(y\frac{F}{f_{l-1}}zQ_{l-1}\right).
\end{aligned}
\tag{14}
\]
The second term in the first row is omitted. Every quotient is a literal polynomial.

Modulo $f=f_n$, each old form is a nonzero scalar multiple of $y$. Therefore each diagonal map in (14) is a nonzero scalar multiple of the same actual map
\[
\boxed{Q'\longrightarrow M_m/fM_d,\qquad Q\longmapsto[y^{c+1}Q].}
\tag{15}
\]
Once (15) is known injective, (14) kills $Q_b,Q_{b+1},\ldots,Q_{l-1}$ successively. This identifies the exact body rank needed by the full corrected normal; dimensions alone were not used as its proof.

If (12) is soluble, the canonical preimage quotient also fixes the new row's deeper repair:
\[
\boxed{
[zf_nW_{nj}]=-[y(G/f_j)R_j]\in B_{m+1}/f_nB_m\quad(j\in I),
\qquad [zf_nW_{nl}]=0.
}
\tag{16}
\]
Through $E_f^{(2)}\simeq\ker f\cap z^2M_d$, this determines $z^2W_{nj}$. The node evaluation of $yG/f_j$ is nonzero, and $z:Q'\to P'$ is injective. Thus the combined map from the $cs$ parameters to the prescribed classes (16) is injective. Any parameter surviving the primitive test would require this specific nonzero first-row leakage; it cannot be altered by the old source corrections.

## Scope

Under the actual product hypothesis (1), the inhomogeneous normal equations force the complete head vanishing (10), the new-row identity (12), and the primitive test (13). The additional injectivity of (15) makes the full corrected normal on the explicit $cs$ family injective. It is supplied by a separate actual body calculation, not by the homogeneous product theorem.

The old star may have further unrestricted kernel beyond that explicit family. Consequently this result alone is not generic injection of the complete length-one mixed map. It does not discard other old kernels, longer terminal sources, or the full star Schur problem.
